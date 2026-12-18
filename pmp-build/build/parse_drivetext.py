"""Parse Google Drive's OCR text of a quiz PDF (questions + 'The correct answer is:' lines)."""
import re, json, sys, difflib
sys.path.insert(0, "/home/claude/build")
from parse_mocks import match, norm

NOISE = re.compile(r"^(PMP Exams|What s\w*|Question \d+|M\d+Q\d+.*|[a-dA-D]\.?|O\s*[a-dA-D]\.?.*|O+|ย|TIA|LA|TI|ן|.{0,3})$")

def parse(text, prefix):
    blocks = re.split(r"The correct answers? (?:is|are)\s*:\s*", text)
    out = []
    for bi in range(1, len(blocks)):
        prev = blocks[bi - 1]
        ans = blocks[bi].split("\n")[0].strip()
        lines = [l.strip() for l in prev.split("\n")]
        # cut to the part after the previous answer's own echo; keep the last question's lines
        start = 0
        for i, l in enumerate(lines):
            if re.match(r"^(Question \d+|M\d+Q\d+)", l): start = i
        # find first 'A.' after the stem
        ai = next((i for i in range(len(lines)) if re.match(r"^A\.(\s|$)", lines[i])), None)
        if ai is None: continue
        qstart = max([i for i in range(ai) if re.match(r"^(Question \d+|M\d+Q\d+)", lines[i])] or [0])
        stem_lines = [l for l in lines[qstart:ai] if len(l) > 25 and not NOISE.match(l)]
        # de-dup repeated stem lines
        seen, stem = set(), []
        for l in stem_lines:
            k = l[:60]
            if k not in seen: seen.add(k); stem.append(l)
        opts, cur, want = {}, None, "A"
        for l in lines[ai:]:
            m = re.match(r"^([A-F])\.\s*(.*)$", l)
            if m and m.group(1) == want:
                cur = want; want = chr(ord(want) + 1)
                if len(m.group(2)) > 2: opts[cur] = m.group(2)
                continue
            if cur and cur not in opts and l and not NOISE.match(l) and len(l) > 2:
                opts[cur] = l
            elif cur and cur in opts and l and not NOISE.match(l) and len(l) > 12 and not re.match(r"^[A-F]\.", l) and len(opts[cur]) < 60 and l[0].islower():
                opts[cur] += " " + l
        options = [opts[k] for k in sorted(opts)]
        stemt = "\n".join(stem)
        k, sc = match(ans, options)
        n = len(out) + 1
        out.append(dict(n=n, stem=stemt, options=options, ans_text=ans, answer=k, score=round(sc, 2), why=""))
    return out

if __name__ == "__main__":
    t = open(sys.argv[1]).read()
    qs = parse(t, sys.argv[2])
    bad = [(q["n"], len(q["options"]), q["score"], q["ans_text"][:40]) for q in qs if len(q["options"]) < 3 or not q["answer"] or q["score"] < 0.75 or len(q["stem"]) < 30]
    print(len(qs), "questions; problems", len(bad)); [print("  ", b) for b in bad]
    json.dump(qs, open(sys.argv[3], "w"), ensure_ascii=False, indent=0)
