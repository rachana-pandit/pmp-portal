import openpyxl, re

FILES = [
    ("blt1", "/mnt/user-data/uploads/e653a9af-Build_and_Lead_a_Team_Part_1.xlsx"),
    ("blt2", "/mnt/user-data/uploads/aca2704b-Build_and_Lead_a_Team_Part_2.xlsx"),
    ("m6", "/mnt/user-data/uploads/d134ea65-Mock_Test_01-PMBOK_08-_Part_06.xlsx"),
    ("m7", "/mnt/user-data/uploads/bb8f4d35-Mock_Test_01-PMBOK_08-Part_07.xlsx"),
    ("m8", "/mnt/user-data/uploads/ed393d37-Mock_Test_01-PMBOK_08-Part_08.xlsx"),
    ("m9", "/mnt/user-data/uploads/3163ceb4-Mock_Test_01-PMBOK_08-Part_09.xlsx"),
    ("blt3", "/mnt/user-data/uploads/c6b4aecf-Build_and_Lead_a_Team_Part_3.xlsx"),
]
# answer-key-only files (no written explanation): col0 S.No, col1 question+options, col2 "N. X"
AGILE_FILES = [
    ("ag1", "/mnt/user-data/uploads/05c2ab87-120_Agile_Series_Part_1_1-30_with_Answers.xlsx"),
    ("ag2", "/mnt/user-data/uploads/cd9b4d09-120_Agile_Question_Series_Part_2_Qn_31-60_with_Answers.xlsx"),
    ("sched", "/mnt/user-data/uploads/aa882c14-Plan_and_Manage_Schedule.xlsx"),
]
OPT = re.compile(r"^([A-H])[.\):]\s*(.*)")
SOL = re.compile(r"S?olution\s*[:\-]?\s*", re.I)
SOLTEXT = re.compile(r"S?olution\s*[:\-]?\s*[A-H][.)]\s*(.+)")
# questions whose source cell had no answer key — best PMP-mindset inference
OVERRIDE = {
    ("m7", "135"): (["B"], "The source had no answer key for this one. B (nominal group technique) is my best PMP-mindset inference: it gathers input from every stakeholder equally and defuses conflict among strong opinions."),
}

def parse_options(qcell):
    """Return (stem, [options]). Options are lines beginning A. B. C. ..."""
    lines = [l.rstrip() for l in qcell.split("\n")]
    stem, opts, cur, started = [], [], None, False
    nextL = ord("A")
    for l in lines:
        m = OPT.match(l.strip())
        if m and ord(m.group(1)) == nextL:
            if cur is not None:
                opts.append(cur.strip())
            cur = m.group(2)
            started = True
            nextL += 1
        elif started:
            cur = (cur + " " + l.strip()).strip() if l.strip() else cur
        else:
            stem.append(l)
    if cur is not None:
        opts.append(cur.strip())
    return "\n".join(stem).strip(), opts

def parse_answer(acell):
    """Return (answer_letters list, restated-option-text, has_key)."""
    m = SOL.search(acell)
    if not m:
        return [], "", False
    seg = acell[m.end():]
    # the answer letters sit before the first '. ' or newline
    cuts = [p for p in (seg.find(". "), seg.find("\n")) if p != -1]
    head = seg[:min(cuts)] if cuts else seg
    # dedupe standalone A–H letters, preserving order
    letters, seen = [], set()
    for x in re.findall(r"(?<![A-Za-z])([A-H])(?![A-Za-z])", head):
        if x not in seen:
            seen.add(x); letters.append(x)
    st = SOLTEXT.match(acell.lstrip())
    restated = (st.group(1).split("\n")[0].strip() if st else "")
    return letters, restated, True

def load(path, fkey):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    names = wb.sheetnames
    sheet = next((n for n in names if "answer" in n.lower()), None) or (names[1] if len(names) > 1 else names[0])
    ws = wb[sheet]
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    out = []
    for r in rows[2:]:
        sno, qcell, acell = r[0], r[1], r[2]
        if qcell is None or acell is None:
            continue
        sno = str(sno).strip()
        stem, opts = parse_options(str(qcell))
        if len(opts) < 2:
            out.append(dict(sno=sno, stem=stem, options=opts, idx=[], why=str(acell).strip(), skip="dragdrop"))
            continue
        ov = OVERRIDE.get((fkey, sno))
        if ov:
            letters, note = ov
            flag = note; restated = ""; why = str(acell).strip()
        else:
            letters, restated, has_key = parse_answer(str(acell))
            why = str(acell).strip()
            flag = None if has_key else "Source had no answer key."
        # a correct option can be missing from the stem but present in the solution text
        for L in letters:
            i = ord(L) - ord("A")
            if i == len(opts) and restated:
                opts.append(restated)
        idx = [ord(x) - ord("A") for x in letters if ord(x) - ord("A") < len(opts)]
        rec = dict(sno=sno, stem=stem, options=opts, idx=idx, why=why)
        if flag:
            rec["flag"] = flag
            rec["contra"] = True
        out.append(rec)
    return out

def load_agile(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    names = wb.sheetnames
    ws = wb[next((n for n in names if "answer" in n.lower()), names[-1])]
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    hi = next((i for i, r in enumerate(rows) if r and any(c and str(c).strip().lower() == "s.no" for c in r)), 1)
    out = []
    for r in rows[hi + 1:]:
        r = tuple(r) + (None,) * 3
        sno, qcell, acell = r[0], r[1], r[2]
        if not qcell or not acell:
            continue
        stem, opts = parse_options(str(qcell))
        if len(opts) < 2:
            continue
        seg = re.sub(r"^\s*\d+\s*[.)]*\s*", "", str(acell))
        letters, seen = [], set()
        for x in re.findall(r"(?<![A-Za-z])([A-H])(?![A-Za-z])", seg):
            if x not in seen:
                seen.add(x); letters.append(x)
        idx = [ord(x) - ord("A") for x in letters if ord(x) - ord("A") < len(opts)]
        rec = dict(sno=str(sno).strip(), stem=stem, options=opts, idx=idx,
                   why="Correct answer: " + ", ".join(chr(65 + i) for i in idx) + ".\n\n(The source gave an answer key only — no written explanation.)" if idx else "Answer key only.")
        if not idx:
            rec["flag"] = "Source gave no clear answer key."; rec["contra"] = True
        out.append(rec)
    return out

if __name__ == "__main__":
    for k, p in FILES:
        qs = load(p, k)
        scored = [q for q in qs if not q.get("skip")]
        dd = [q["sno"] for q in qs if q.get("skip")]
        no_ans = [q["sno"] for q in scored if not q["idx"]]
        multi = [q["sno"] for q in scored if len(q["idx"]) > 1]
        flagged = [q["sno"] for q in scored if q.get("flag")]
        print(f"{k}: {len(scored)} scored (+{len(dd)} drag-drop skipped {dd}) | opt counts {sorted(set(len(q['options']) for q in scored))} | no-ans {no_ans} | multi {multi} | flagged {flagged}")
