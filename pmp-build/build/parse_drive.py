import openpyxl, re, json, sys
D = "/home/claude/drive/"
# file id -> (filename, sheet with answers, display name, bank kind, domain hint, drive id)
BANKS = [
 ("people_p2","Questions+ Answer&Explanation","People Domain — Part 02","people","1omuczRWfLYNRpYAAw_id9ce-5emYq88v"),
 ("people_p3","Questions+ Answer&Explanation","People Domain — Part 03","people","1QzN1p0q8GFY4qmKsnEFt-Vxhnan4RCiC"),
 ("people_p4","Questions+ Answer&Explanation","People Domain — Part 04","people","1PVstYpjEJ3GYFug65DM2gP8HAZpPhJOe"),
 ("mentor","Questions+ Answer&Explanation","Mentor and Collaborate With Stakeholders","people","1K9OOvKzGYKaAlB9IBj9U8xaY9J-m90dO"),
 ("process_p1","Questions+ Answer&Explanation","Process Domain — Part 01","process","1O2kSBHHdBS_gpBzY_L_u39q6Y7zKnbQZ"),
 ("process_p2","Questions+ Answer&Explanation","Process Domain — Part 02","process","1nF0FjH1zrLDvDwCY1mVcd7nc8IIn9ObO"),
 ("process_p3","Questions+ Answer&Explanation","Process Domain — Part 03","process","14HM9sHVmDOUy9eMTk13l3GCUATYOtJL6"),
 ("quality","Questions+ Answer&Explanation","Plan and Manage Quality of Product and Deliverables","quality","1y4UnY66rhgB3jd-BPpXTKuVQG4we-Go7"),
 ("business_p1","Questions+ Answer&Explanation","Business Environment Domain — Part 01","business","1jWWc6nWXkKzmSBNYFRMWxzLQiOIjikMX"),
 ("business_p2","Questions+ Answer&Explanation","Business Environment Domain — Part 02","business","1ngcKwVZaqnRuan7opNSV5VSqwVCZkY5T"),
 ("risk","Questions+ Answer&Explanation","Assess and Manage Risk","risk","1OvyxEh1nBoKIWKoIVsycZo9t0JGyVR_l"),
 ("agile_21-40","With Answers","100 Agile Questions — 21 to 40","agile","15NSyWoYOK3LBa9MCupeBT7at8vACtrMB"),
 ("agile_41-60","With Answers ","100 Agile Questions — 41 to 60","agile","1hn0DXZP77rcp_TK4hkk2Y5q4Fw7NKtwl"),
 ("agile_61-80","With Answers","100 Agile Questions — 61 to 80","agile","1cbYzNsKEfd9UgdWcIHzPDRqolL3PYuDa"),
 ("agile_81-100","With Answers","100 Agile Questions — 81 to 100","agile","1Y_Ishn4TeQaLrrr59SyMlj9Zgtu14Skf"),
 ("hard_1-50","Answers","Hard Questions — 1 to 50","hard","18t1Aooi9TyrsT_xGjSUnR32ia3Wxnulb"),
 ("hard_51-70","Answers","Hard Questions — 51 to 70","hard","1Qdsxw2GljNry8zx8pWDublKKXMdgtlwY"),
 ("hard_71-100","Answers","Hard Questions — 71 to 100","hard","1Ow04pfr_-eg1Uxbyqg9b9p5dG4Ujlg3O"),
 ("hard_101-120","With Answers","Hard Questions — 101 to 120","hard","1S53gPjyMw2p7Cphbk_ORVQwCYjhrfxAf"),
]
OPT = re.compile(r"(?:^|\n)\s*\*?\(?([A-E])\s*[\.\):]\s*", re.M)

def clean(s):
    s = str(s).replace("\r", "").replace("*", "")
    s = re.sub(r"[ \t]+\n", "\n", s)
    return re.sub(r"\n{3,}", "\n\n", s).strip()

def split_q(q):
    q = clean(q)
    q = re.sub(r"^Question\s+\d+\s*\n+", "", q)
    ms = list(OPT.finditer(q))
    # find a run starting at A with consecutive letters
    for i, m in enumerate(ms):
        if m.group(1) != "A": continue
        run = [m]; want = "B"
        for n in ms[i+1:]:
            if n.group(1) == want: run.append(n); want = chr(ord(want)+1)
        if len(run) >= 3:
            stem = q[:run[0].start()].strip()
            opts = []
            for k, r in enumerate(run):
                end = run[k+1].start() if k+1 < len(run) else len(q)
                opts.append(re.sub(r"\s+", " ", q[r.end():end]).strip())
            return stem, opts
    return q, []

def parse_ans(a):
    """returns (letters list, explanation)"""
    if a is None: return [], ""
    a = clean(a)
    m = re.match(r"^(?:Solution\s*:?\s*|\d+\s*[\.:]\s*|Answer\s*:?\s*)?([A-E](?:\s*(?:,|and|&)\s*[A-E])*)\b[\.\s:✅]*", a)
    if not m: return [], a
    letters = re.findall(r"[A-E]", m.group(1))
    rest = a[m.end():].strip()
    return letters, rest

out = {}
for fid, sheet, name, kind, did in BANKS:
    wb = openpyxl.load_workbook(D + fid + ".xlsx", data_only=True)
    ws = wb[sheet]
    qs, case, probs = [], None, []
    for r in ws.iter_rows(min_row=3, values_only=True):
        n, q, a = (list(r) + [None]*3)[:3]
        extra = [c for c in r[3:] if c not in (None, " ", "")]
        if not q or not str(q).strip(): continue
        if n is None or str(n).strip() == "":
            if len(str(q)) > 200 and not a: case = clean(q); continue
            continue
        num = re.sub(r"\D", "", str(n).split(".")[0]) or str(n)
        stem, opts = split_q(q)
        letters, why = parse_ans(a)
        if extra and not why: why = clean(" ".join(map(str, extra)))
        rec = dict(n=int(num) if num.isdigit() else num, stem=stem, options=opts, letters=letters, why=why)
        if not opts or not letters or any(ord(l)-65 >= len(opts) for l in letters):
            probs.append((num, len(opts), letters, str(a)[:60]))
        qs.append(rec)
    out[fid] = dict(name=name, kind=kind, drive=did, qs=qs)
    print(f"{fid:14} {len(qs):3} qs  problems={len(probs)} {probs[:4]}")
json.dump(out, open("/home/claude/build/drive_raw.json", "w"), ensure_ascii=False, indent=0)
