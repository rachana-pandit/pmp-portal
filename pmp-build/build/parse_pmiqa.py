import re, json
raw = open('/mnt/user-data/uploads/38454137-attachment.txt', encoding='utf-8', errors='replace').read()
L2I = {c:i for i,c in enumerate('ABCDEFGH')}

def parse_options(after):
    # find all label positions, keep consecutive chain from first
    ms = list(re.finditer(r'([A-H])\.\s', after))
    if not ms: return []
    chain = []
    exp = None
    for m in ms:
        L = m.group(1)
        if exp is None:
            exp = L2I[L]; chain.append(m)
        elif L2I[L] == exp+1:
            exp += 1; chain.append(m)
    opts = []
    for i,m in enumerate(chain):
        s = m.end()
        e = chain[i+1].start() if i+1 < len(chain) else len(after)
        txt = re.sub(r'\s+',' ', after[s:e]).strip()
        txt = re.sub(r'\s*(Answer Key|Check your answer|Rationale).*$','',txt).strip()
        if txt: opts.append(txt)
    return opts

# QUESTIONS
qs = {}
for ch in re.split(r'Check your answer', raw):
    if 'What should the project manager' not in ch and 'Which actions should the project manager' not in ch:
        continue
    marks = list(re.finditer(r'(\d\.\d+)\s*Question\s*(\d+)', ch))
    if not marks: continue
    m = marks[-1]; task, n = m.group(1), int(m.group(2))
    body = ch[m.end():]
    pm = re.search(r'(What should the project manager (?:do|recommend)\?|Which actions should the project manager take[^?]*\?)', body)
    if not pm: continue
    scenario = re.sub(r'\s+',' ', body[:pm.start()]).strip()
    after = body[pm.end():]
    multi = 'Select all that apply' in pm.group(1) or 'Select all that apply' in after
    qs[(task,n)] = dict(scenario=scenario, options=parse_options(after), multi=multi)

# ANSWERS via "Return to X.Y Question N" markers
ans = {}
pos = 0
for rm in re.finditer(r'Return to\s*(\d\.\d+)\s*Question\s*(\d+)', raw):
    task, n = rm.group(1), int(rm.group(2))
    block = raw[pos:rm.start()]; pos = rm.end()
    corrects = re.findall(r'Why\s*([A-H])\s*is\s*correct', block)
    if corrects:
        ans[(task,n)] = corrects

out = {'People':[], 'Process':[], 'Business Environment':[]}
dom = {'1':'People','2':'Process','3':'Business Environment'}
skipped = []
for key in sorted(qs, key=lambda k:(float(k[0]), k[1])):
    task, n = key; q = qs[key]
    if key not in ans: skipped.append((task,n,'no ans')); continue
    idxs = sorted(set(L2I[c] for c in ans[key]))
    if len(q['options'])<2: skipped.append((task,n,'opts%d'%len(q['options']))); continue
    if any(i>=len(q['options']) for i in idxs): skipped.append((task,n,'idx oob opts=%d %s'%(len(q['options']),idxs))); continue
    answer = idxs if (q['multi'] or len(idxs)>1) else idxs[0]
    out[dom[task.split('.')[0]]].append(dict(task=task,n=n,scenario=q['scenario'],options=q['options'],answer=answer,multi=bool(q['multi'] or len(idxs)>1)))
json.dump(out, open('/tmp/pmiqa.json','w'), ensure_ascii=False)
for d in out: print(d, len(out[d]))
print('skipped(%d):'%len(skipped), skipped)
s=out['People'][0]; print('--- sample',s['task'],'---'); print(s['scenario'][:110])
for i,o in enumerate(s['options']): print(' ','ABCDE'[i], o[:65])
print('answer', s['answer'])
