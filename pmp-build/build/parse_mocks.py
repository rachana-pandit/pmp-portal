import json, re, sys, difflib

def norm(s): return re.sub(r"[^a-z0-9 ]", "", re.sub(r"-\s+", "-", s.lower())).strip()
OPTL = re.compile(r"^\s*(?:[O0o©@®]\s*)?\(?([a-fA-F])[a-fA-F]?\s*[\.\),:]\s+(.*)$")

def parse_q(t):
    t = t.replace("’", "'").replace("|", "I")
    lines = [l.rstrip() for l in t.split("\n")]
    head = re.match(r"\s*M\s*\d\s*Q\s*(\d+)\s*", lines[0] if lines else "")
    n = None
    for l in lines[:3]:
        m = re.search(r"M\s*\d+\s*Q\s*(\d+)", l)
        if m: n = int(m.group(1)); break
    stem, opts, cur = [], [], None
    for l in lines:
        m = OPTL.match(l)
        if m and (not opts and m.group(1).lower() == "a" or opts and ord(m.group(1).lower()) - 97 == len(opts)):
            opts.append(m.group(2).strip()); cur = "o"; continue
        if cur == "o":
            if l.strip() == "": cur = "gap"; continue
            opts[-1] += " " + l.strip()
        elif cur == "gap":
            if l.strip(): opts[-1] += " " + l.strip(); cur = "o"
        else:
            stem.append(l)
    stem = "\n".join(stem).strip()
    stem = re.sub(r"^\s*M\s*\d+\s*Q\s*\d+\s*[:.\-]?\s*", "", stem)
    stem = re.sub(r"[ \t]+", " ", stem); stem = re.sub(r"(?<![.?:!\n])\n(?!\n)", " ", stem); stem = re.sub(r"\n{2,}", "\n\n", stem)
    opts = [re.sub(r"\s+", " ", o).strip() for o in opts]
    fixed = []
    for o in opts:
        nxt = chr(97 + len(fixed) + 1)
        parts = re.split(r"\s" + nxt + r"\.\s", o, maxsplit=1)
        fixed.extend(parts)
    opts = fixed
    return n, stem, opts

def parse_a(t):
    t = re.sub(r"[ \t]+", " ", t.replace("’", "'"))
    m = re.search(r"The correct answers? (?:is|are)\s*:?\s*(.*)$", t, re.S | re.I)
    if not m:
        paras = [x.strip() for x in t.strip().split("\n\n") if x.strip()]
        if len(paras) >= 2: return re.sub(r"\s+", " ", paras[-1]), re.sub(r"\s+", " ", " ".join(paras[:-1]))
        return None, re.sub(r"\s*\n\s*", " ", t).strip()
    ans = re.sub(r"\s+", " ", m.group(1)).strip()
    expl = re.sub(r"\s+", " ", t[:m.start()]).strip()
    return ans, expl

def match(ans, opts):
    if not ans or not opts: return None, 0
    parts = [ans]
    best = []
    na = norm(ans)
    scores = [difflib.SequenceMatcher(None, na, norm(o)).ratio() for o in opts]
    k = max(range(len(opts)), key=lambda i: scores[i])
    def cover(o):
        o = norm(o)
        if not o: return 0
        mm = difflib.SequenceMatcher(None, na, o).find_longest_match(0, len(na), 0, len(o))
        return mm.size / len(o)
    if len(opts) >= 5 or "," in ans:
        hits = [i for i, o in enumerate(opts) if cover(o) >= 0.75]
        if len(hits) >= 2: return hits, 1.0
    if scores[k] >= 0.6: return [k], scores[k]
    tail = [i for i, o in enumerate(opts) if cover(o) >= 0.8 and len(norm(o)) > 10]
    if len(tail) == 1: return tail, 0.9
    # multi-answer: try each option contained in the answer text
    hits = [i for i, o in enumerate(opts) if len(norm(o)) > 8 and (norm(o)[:40] in na)]
    if len(hits) >= 2: return hits, 1.0
    return [k], scores[k]

if __name__ == "__main__":
    out = {}
    for m in sys.argv[1:]:
        data = json.load(open(f"/home/claude/mocks/ocr{m}.json"))
        qs, probs = [], []
        for i, p in enumerate(data, 1):
            n, stem, opts = parse_q(p.get("q", ""))
            ans, expl = parse_a(p.get("a", ""))
            k, sc = match(ans, opts)
            if not opts and ans and ("—" in ans or ">" in ans or " - " in ans or "=" in ans):
                stem = re.sub(r"Choose\.*\s*\+?|:\s*$", "", p.get("q", ""), flags=re.M)
                stem = re.sub(r"\n{2,}", "\n", re.sub(r"[ \t]+", " ", stem)).strip()
                ans_lines = re.sub(r",\s*(?=[A-Z])", "\n", ans)
                qs.append(dict(page=i, n=i, stem=stem, options=[], reveal=ans_lines, why=expl, answer=None, score=1)); continue
            rec = dict(page=i, n=i, stem=stem, options=opts, ans_text=ans, why=expl, answer=k, score=round(sc, 2))
            if len(opts) < 3 or not k or sc < 0.75 : probs.append((i, n, len(opts), sc, (ans or "")[:50]))
            qs.append(rec)
        out[m] = qs
        print(f"mock {m}: {len(qs)} pages, problems {len(probs)}")
        for p in probs: print("   ", p)
    json.dump(out, open("/home/claude/mocks/parsed.json", "w"), ensure_ascii=False, indent=0)
