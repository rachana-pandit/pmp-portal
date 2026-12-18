import re, json, wordfreq, wordninja
raw = open('/mnt/user-data/uploads/38454137-attachment.txt', encoding='utf-8', errors='replace').read()
L2I = {c:i for i,c in enumerate('ABCDEFGH')}
KNOWN=set(wordfreq.top_n_list('en',120000))
KNOWN|={'stakeholder','stakeholders','reprioritize','reprioritise','prioritisation','organisational','minimise','maximise','realise','realised','realisation','behaviour','behaviours','prioritize','prioritization','proactively','deliverables','deliverable','subteams','workstream','workstreams','backlog','colocation','noncompliance','postimplementation','midexecution','handoffs','decisionmaking','escalation','rework'}
def desplit(tok):
    m=re.match(r'^(\W*)([A-Za-z]+)(\W*)$',tok)
    if not m: return tok
    pre,core,post=m.groups(); low=core.lower()
    if len(core)<10 or low in KNOWN: return tok
    parts=wordninja.split(low)
    if len(parts)<2: return tok
    j=' '.join(parts)
    if core[0].isupper(): j=j[0].upper()+j[1:]
    return pre+j+post
def clean(s):
    s=re.sub(r'\s+',' ',s).strip()
    s=re.sub(r'([a-z,;:.?!)])([A-Z])',r'\1 \2',s)
    s=' '.join(desplit(t) for t in s.split(' '))
    return re.sub(r'\s+',' ',s).strip()
def parse_options(after):
    ms=list(re.finditer(r'([A-H])\.\s',after));chain=[];exp=None
    for m in ms:
        L=m.group(1)
        if exp is None: exp=L2I[L];chain.append(m)
        elif L2I[L]==exp+1: exp+=1;chain.append(m)
    o=[]
    for i,m in enumerate(chain):
        s=m.end();e=chain[i+1].start() if i+1<len(chain) else len(after)
        t=re.sub(r'\s*(Answer Key|Check your answer|Rationale).*$','',re.sub(r'\s+',' ',after[s:e]).strip()).strip()
        if t:o.append(clean(t))
    return o
qs={}
for ch in re.split(r'Check your answer',raw):
    if 'What should the project manager' not in ch and 'Which actions should the project manager' not in ch: continue
    mk=list(re.finditer(r'(\d\.\d+)\s*Question\s*(\d+)',ch))
    if not mk: continue
    m=mk[-1];task,n=m.group(1),int(m.group(2));body=ch[m.end():]
    pm=re.search(r'(What should the project manager (?:do|recommend)\?|Which actions should the project manager take[^?]*\?)',body)
    if not pm: continue
    qs[(task,n)]=dict(scenario=clean(body[:pm.start()]),options=parse_options(body[pm.end():]),multi=('Select all that apply' in pm.group(1) or 'Select all that apply' in body[pm.end():]))
ansletters={}; rats={}; pos=0
for rm in re.finditer(r'Return to\s*(\d\.\d+)\s*Question\s*(\d+)',raw):
    blk=raw[pos:rm.start()];pos=rm.end();key=(rm.group(1),int(rm.group(2)))
    c=re.findall(r'Why\s*([A-H])\s*is\s*correct',blk)
    if c: ansletters[key]=c
    pr={}
    for rr in re.finditer(r'Why\s*([A-H])\s*is\s*(correct|incorrect)\s*:?\s*(.*?)(?=Why\s*[A-H]\s*is\s*(?:correct|incorrect)|$)',blk,re.S):
        pr[rr.group(1)]=(rr.group(2),clean(rr.group(3)))
    if pr: rats[key]=pr
OV={('1.6',3):'B',('1.6',4):'C',('1.7',1):'A',('1.7',2):'B',('1.8',3):'ABD',('1.8',4):'D',('2.9',1):'B',('2.9',2):'C',('3.3',5):'B'}
INFER=set(OV)
for k,v in OV.items(): ansletters[k]=list(v)
if ('1.1',1) in qs and len(qs[('1.1',1)]['options'])>=3:
    qs[('1.1',1)]['options'][2]="Ask the sponsor to document the vision formally for more immediate alignment."
dom={'1':'People','2':'Process','3':'Business Environment'}
out={'People':[],'Process':[],'Business Environment':[]}
for key in sorted(qs,key=lambda k:(float(k[0]),k[1])):
    task,n=key;q=qs[key]
    if key not in ansletters: continue
    idxs=sorted(set(L2I[c] for c in ansletters[key]))
    if len(q['options'])<2 or any(i>=len(q['options']) for i in idxs): continue
    answer=idxs if (q['multi'] or len(idxs)>1) else idxs[0]
    corr=", ".join(chr(65+i) for i in idxs)
    lines=["Correct answer: %s."%corr,""]
    pr=rats.get(key)
    if pr:
        for i in range(len(q['options'])):
            L=chr(65+i)
            if L in pr:
                verdict,txt=pr[L];lines.append(("✓" if verdict=="correct" else "✗")+" %s. %s"%(L,txt))
    else:
        lines.append("(The source document did not include this question's answer key; the answer above is my best PMP-mindset inference.)")
    d=dict(task=task,n=n,stem="(%s Q%d) %s"%(task,n,q['scenario']),options=q['options'],answer=answer,multi=bool(q['multi'] or len(idxs)>1),why="\n".join(lines).strip())
    if key in INFER: d['flag']="Answer inferred from PMP mindset — the source omitted this question's answer key.";d['contra']=True
    out[dom[task.split('.')[0]]].append(d)
json.dump(out,open('/tmp/pmiqa.json','w'),ensure_ascii=False)
for k in out:print(k,len(out[k]))
print('--- sample ---');print(out['People'][0]['stem'][:120]);print();print(out['People'][0]['why'][:500])
