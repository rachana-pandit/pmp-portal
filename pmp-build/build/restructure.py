import re
import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
if _HERE not in _sys.path: _sys.path.insert(0, _HERE)   # so sibling modules import under python3 -I
# Project root: override with PMP_ROOT, else the folder containing build/
_ROOT = _os.environ.get("PMP_ROOT") or _os.path.dirname(_HERE)
def _P(*parts): return _os.path.join(_ROOT, *parts)
"""Turn the item-based library into: quizzes (one per question file) + study files (one readable page each)."""
import json, sys, re
src = json.load(open(sys.argv[1]))
items, sources = src["items"], {s["id"]: s for s in src["sources"]}
by = {}
for i in items: by.setdefault(i["src"], []).append(i)

def qnum(i):
    m = re.search(r"(\d+)", i.get("title", "") or i["id"])
    return int(m.group(1)) if m else 0

QUIZ_IDS = ["mock1a", "mock1c"] + [s for s in sources if s.startswith("d-") and s not in ("d-notebook", "d-slides")]
quizzes = []
for sid in QUIZ_IDS:
    s = sources[sid]; qs = sorted([i for i in by[sid] if i["kind"] == "question"], key=qnum)
    out = []
    for i in qs:
        q = dict(id=i["id"], n=qnum(i), stem=i["stem"], options=i["options"], answer=i["answer"], why=i.get("why", ""))
        for k in ("case", "caseTitle", "flag", "multi"):
            if i.get(k): q[k] = i[k]
        out.append(q)
    nums = [q["n"] for q in out]
    summ = s["summary"].split(" Most common tasks")[0]
    summ = re.sub(r"\s*—\s*all now playable here\.?", ".", summ)
    quizzes.append(dict(id=sid, name=s["name"], group=s.get("group", "Other"), origin=s.get("origin", ""), url=s.get("url", ""),
                        summary=summ, count=len(out), questions=out))

# ---------- merge banks the user wants together ----------
def merge(new_id, name, group, parts):
    qs, urls = [], []
    for pid, lab in parts:
        z = next(z for z in quizzes if z["id"] == pid)
        for q in z["questions"]:
            q = dict(q); q["ref"] = f"{lab} · Q{q['n']}"; qs.append(q)
        quizzes.remove(z)
    for k, q in enumerate(qs, 1): q["n"] = k
    quizzes.append(dict(id=new_id, name=name, group=group, origin="Google Drive · Study_group", url="", count=len(qs), questions=qs,
                        summary=f"{len(qs)} questions merged from {len(parts)} files: " + ", ".join(l for _, l in parts) + "."))
merge("m-domains", "People, Process & Business domain questions", "Domain questions",
      [("d-people_p2", "People Part 02"), ("d-people_p3", "People Part 03"), ("d-people_p4", "People Part 04"),
       ("d-process_p1", "Process Part 01"), ("d-process_p2", "Process Part 02"), ("d-process_p3", "Process Part 03"),
       ("d-business_p1", "Business Part 01"), ("d-business_p2", "Business Part 02")])
merge("m-agile", "Agile questions (21–100)", "Agile & hard questions",
      [("d-agile_21-40", "Agile 21–40"), ("d-agile_41-60", "Agile 41–60"), ("d-agile_61-80", "Agile 61–80"), ("d-agile_81-100", "Agile 81–100")])
merge("m-hard", "Hard questions (1–120)", "Agile & hard questions",
      [("d-hard_1-50", "Hard 1–50"), ("d-hard_51-70", "Hard 51–70"), ("d-hard_71-100", "Hard 71–100"), ("d-hard_101-120", "Hard 101–120")])
for z in quizzes:
    if z["id"] in ("d-mentor", "d-quality", "d-risk"): z["group"] = "Domain questions"
    if z["id"] in ("mock1a", "mock1c"): z["group"] = "Mock tests"

sys.path.insert(0, _HERE); import mt1p5_q
_m1p5 = []
for x in mt1p5_q.Q:
    q = dict(id=f"m1p5-{x['n']:03d}", n=x["n"], stem=x["q"], options=x["o"], answer=x["a"], why=x["e"])
    if isinstance(x["a"], list): q["multi"] = len(x["a"])
    _m1p5.append(q)
_m1lo, _m1hi = _m1p5[0]["n"], _m1p5[-1]["n"]
quizzes.append(dict(id="mock1e", name=f"Mock 1 — Part 5 (Q{_m1lo}–{_m1hi})", group="Mock tests", origin="Uploaded in chat", url="",
    count=len(_m1p5), questions=_m1p5,
    summary=f"Questions {_m1lo}–{_m1hi} of Mock Test 01 (PMBOK), each with the answer and a full explanation."))

import json as _pmijson
try:
    _pmi = _pmijson.load(open(_P("pmiqa.json")))
except FileNotFoundError:
    _pmi = None
if _pmi:
    for _dom, _qid, _pre in [("People", "pmi-people", "pp"), ("Process", "pmi-process", "pr"), ("Business Environment", "pmi-biz", "pb")]:
        _pq = []
        for x in _pmi[_dom]:
            q = dict(id=f"{_pre}-{len(_pq)+1:03d}", n=len(_pq)+1, stem=x["stem"], options=x["options"], answer=x["answer"], why=x["why"])
            if isinstance(x["answer"], list): q["multi"] = len(x["answer"])
            if x.get("flag"): q["flag"] = x["flag"]
            if x.get("contra"): q["contra"] = True
            _pq.append(q)
        quizzes.append(dict(id=_qid, name=f"PMI Exam Prep — {_dom} ({len(_pq)} Qs)", group="PMI Authorized Exam Prep",
            origin="PMI Authorized PMP Exam Prep", url="", count=len(_pq), questions=_pq,
            summary=f"Official-style scenario questions for the {_dom} domain, scored, each with the correct answer and a short rationale. A few questions in red had no answer key in the source, so the answer is my best PMP-mindset inference."))

# ---------- new uploaded quizzes (Build & Lead, Plan & Manage Schedule, Mock parts 6–8) ----------
try:
    _nqcache = json.load(open(_P("build","newquiz_data.json")))
except FileNotFoundError:
    import newquiz as _nq
    _nqcache = {k: _nq.load(dict(_nq.FILES)[k], k) for k, _ in _nq.FILES}
# tables that live only inside an image in the source — transcribed so the question is answerable
_TABLES = {
    ("m6", "104"): dict(head=["Activity", "Optimistic (days)", "Most Likely (days)", "Pessimistic (days)"],
        rows=[["A", "4", "8", "12"], ["B", "5", "7", "8"], ["C", "10", "11", "14"], ["D", "3", "6", "9"], ["E", "4", "5", "8"]]),
    ("m6", "105"): dict(head=["End of Sprint 2 Status", "A", "B", "C", "D", "E"],
        rows=[["Backlog", "24", "18", "9", "14", "25"], ["Story Points", "5", "5", "10", "10", "5"]]),
    ("m8", "158"): dict(head=["Feature", "User Story", "Estimated Story Points"],
        rows=[["Cost Analysis", "As the property manager, I want to be able to determine profitability.", "4"],
              ["Multiple reservations per guest", "As the reservation manager, I want to be able to block time for multiple units.", "3"],
              ["Capacity overview", "As the reservation manager, I want to be able to see capacity at a glance.", "2"],
              ["Property check-in/out", "As the front desk clerk, I want to be able to check guests in and out quickly.", "2"],
              ["Scheduling calendar", "As the maintenance manager, I want to be able to prioritize repair and maintenance work.", "1"]]),
}
# charts that live only inside an image in the source
_CHARTS = {
    ("m6", "106"): dict(title="Project progress", labels=["Point 1", "Point 2", "Point 3", "Point 4", "Point 5"],
        values=[10, 40, 65, 85, 100], max=100, min=0, unit="%", limit=100, limitLabel="Upper limit"),
}
# drag-and-drop (matching) questions — rebuilt as scored match questions
_MATCH = {
    ("m6", "103"): dict(
        match=["Automation", "Assistance", "Augmentation"],
        choices=["Low-complexity tasks needing little human input in the final output — e.g. report generation, document analysis, call summaries; reusable standard prompts.",
                 "Tools complement the work and build ideas iteratively; early results must be reviewed and refined — e.g. drafting a risk register or a schedule with buffers.",
                 "Enhances existing capabilities for strategic, complex work — e.g. balancing a portfolio for ROI or risk forecasting; used as a brainstorming partner."],
        answer=[0, 1, 2]),
    ("m8", "155"): dict(
        match=["First", "Second", "Third", "Fourth", "Fifth"],
        choices=["Forming", "Storming", "Norming", "Performing", "Adjourning"],
        answer=[0, 1, 2, 3, 4]),
}
def _mkq(parsed, qid, fk=None):
    out = []
    for r in parsed:
        n = len(out) + 1
        mm = _MATCH.get((fk, str(r["sno"])))
        if r.get("skip") and not mm:
            continue
        if mm:
            q = dict(id=f"{qid}-{n:03d}", n=n, stem=r["stem"], match=mm["match"], choices=mm["choices"], answer=mm["answer"], why=r["why"])
            out.append(q)
            continue
        ans = r["idx"][0] if len(r["idx"]) == 1 else list(r["idx"])
        q = dict(id=f"{qid}-{n:03d}", n=n, stem=r["stem"], options=r["options"], answer=ans, why=r["why"])
        if isinstance(ans, list):
            q["multi"] = len(ans)
        tbl = _TABLES.get((fk, str(r["sno"])))
        if tbl:
            q["table"] = tbl
        cht = _CHARTS.get((fk, str(r["sno"])))
        if cht:
            q["chart"] = cht
        if r.get("flag"):
            q["flag"] = r["flag"]
        if r.get("contra"):
            q["contra"] = True
        out.append(q)
    return out
_newspec = [
    ("blt", "Build and Lead a Team", "Domain questions", "Google Drive · Study_group", ["blt1", "blt2", "blt3"],
     "Scenario questions on building and leading a project team — motivation theories, leadership styles, team development and conflict — each scored with a full explanation."),
    ("d-sched", "Plan and Manage Schedule", "Domain questions", "Google Drive · Study_group", ["sched"],
     "Scenario questions on planning and managing the schedule — agile velocity and iterations, dependencies and compression — each scored with a full explanation."),
]
for _qid, _name, _grp, _org, _parts, _summ in _newspec:
    _parsed = [r for p in _parts for r in _nqcache[p]]
    _qs = _mkq(_parsed, _qid)
    _skipped = sum(1 for p in _parts for r in _nqcache[p] if r.get("skip"))
    quizzes.append(dict(id=_qid, name=_name, group=_grp, origin=_org, url="", count=len(_qs), questions=_qs, summary=_summ))
# figures embedded in Mock Part 9 (burndown, traceability, weighted scoring, risk, cumulative flow)
_M9IMGS = {1: ["mq9/img1.png"], 2: ["mq9/img2.png", "mq9/img3.png"], 3: ["mq9/img4.png"],
           4: ["mq9/img5.png"], 5: ["mq9/img6.png"], 13: ["mq9/img7.png", "mq9/img8.png", "mq9/img9.png"]}
for _mk, _part, _rng in [("m6", "6", "Q101–120"), ("m7", "7", "Q121–140"), ("m8", "8", "Q141–160"), ("m9", "9", "")]:
    _parsed = _nqcache[_mk]
    _qs = _mkq(_parsed, f"mock1{_mk}", _mk)
    if _mk == "m9":
        for _q in _qs:
            if _q["n"] in _M9IMGS:
                _q["imgs"] = _M9IMGS[_q["n"]]
    _ndd = sum(1 for q in _qs if q.get("match"))
    _note = f" Includes {_ndd} drag-and-drop matching question{'s' if _ndd>1 else ''}." if _ndd else ""
    _nm = f"Mock 1 — Part {_part}" + (f" ({_rng})" if _rng else "")
    quizzes.append(dict(id=f"mock1-p{_part}", name=_nm, group="Mock tests", origin="Uploaded in chat", url="",
        count=len(_qs), questions=_qs, summary=f"{len(_qs)} questions of Mock Test 01 (PMBOK), each with the answer and a full explanation.{_note}"))
# Agile question series (answer key only — no written explanations in the source)
_agile = [r for k in ("ag1", "ag2") for r in _nqcache.get(k, [])]
if _agile:
    _aqs = _mkq(_agile, "agile")
    quizzes.append(dict(id="agile-series", name=f"Agile Question Series ({len(_aqs)} Qs)", group="Agile practice", origin="Uploaded in chat", url="",
        count=len(_aqs), questions=_aqs, summary="Scenario questions on agile/adaptive delivery, scored with the correct answer. These came with an answer key only, so there's no written explanation for each."))

# ---------- Visakh's simulation mocks (OCR) ----------
import difflib
VM = json.load(open(_P("mocks","parsed.json")))
VM["6"] = json.load(open(_P("mocks","m6.json")))
MURL = {"1": "1sNpxxGHBMajo_eJzA5nZ0rW17MprXiYs", "2": "1espi5TRYTGDztHnmaE6Uqz1pZ2S8Si9a", "3": "1naZOU_nF8rpJtQPh8to78T0brSlIHm-f",
        "4": "1ESWQAa4aj-dmu8ujBcJQXfoxS2I4Y8K6", "5": "1jTyST1K55nW27XEgUJ4TQ_YN5y_dRSeh", "6": "1MxX0Fa6nHPlkApN3OgjUYnrYYuHzg_CM"}
for m in "123456":
    out, skipped = [], 0
    for q in VM[m]:
        if q.get("reveal"):
            out.append(dict(id=f"vm{m}-{q['page']}", n=0, stem=q["stem"].split("\n")[0] + "\n\n(Drag-and-drop matching question in the original. Try to match them in your head, then reveal.)",
                            options=[], reveal=q["reveal"], why=q.get("why", ""))); continue
        if len(q["options"]) < 3 or not q["answer"] or q["score"] < 0.8 or len(q["stem"]) < 25: skipped += 1; continue
        opts = list(q["options"]); ans = q["answer"]
        if len(ans) == 1 and q.get("ans_text") and difflib.SequenceMatcher(None, q["ans_text"].lower(), opts[ans[0]].lower()).ratio() > .8:
            opts[ans[0]] = q["ans_text"].rstrip()
        rec = dict(id=f"vm{m}-{q['page']}", n=0, stem=q["stem"], options=opts, answer=ans if len(ans) > 1 else ans[0],
                   why=q.get("why") or "Answer key only — no written explanation in the source.")
        if len(ans) > 1: rec["multi"] = len(ans)
        out.append(rec)
    for k, q in enumerate(out, 1): q["n"] = k
    note = f" {skipped} page{'s' if skipped != 1 else ''} couldn't be read reliably and {'were' if skipped != 1 else 'was'} left out." if skipped else ""
    quizzes.append(dict(id=f"vmock{m}", name=f"Mock {m}", group="Simulation mocks (Visakh)", origin="Google Drive · Simulation Quiz Folder",
                        url=f"https://drive.google.com/file/d/{MURL[m]}/view", count=len(out), questions=out,
                        summary=f"{len(out)} questions read from the scanned PDF, with the answer key{' and explanations' if m != '6' else ''}.{note}"))
sys.path.insert(0, _HERE); import fix180
mi = fix180.apply(json.load(open(_P("m180","final.json"))))
nimg = sum(1 for q in mi if q.get("match"))
quizzes.append(dict(id="most180", name="Most Important PMP Questions (180)", group="Simulation mocks (Visakh)", origin="Uploaded in chat",
    url="https://drive.google.com/file/d/1bOHQu7PkRsoyUZpqeRRJIFYXffMbsH5q/view", count=len(mi), questions=mi,
    summary=f"All 180 questions with answers and explanations, including {nimg} drag-and-drop matching questions and 4 chart questions."))
rc = json.load(open(_P("build","recent.json")))
quizzes.append(dict(id="recent", name="Recent commonly questioned topics", group="Simulation mocks (Visakh)", origin="Visakh's repository doc",
    url="https://docs.google.com/document/d/1XJv2O1qqh9Soq25jkR2fiBt_lIKf3L8B0NtHTG4TRnI/edit", count=len(rc), questions=rc,
    summary=f"{sum(1 for x in rc if not x.get('reveal'))} scored questions from the 'recently asked' section, plus {sum(1 for x in rc if x.get('reveal'))} drag-and-drop, chart and calculation ones to reveal."))
sys.path.insert(0, _HERE); import matches
print("matching/converted:", matches.apply(quizzes))
import acs
cr, sh = acs.build(items)
import crack_q, openpyxl as _ox
_cwb = _ox.load_workbook(_P("drive","acecrack.xlsx"), read_only=True, data_only=True)
_cnote = {int(r[1]): str(r[3]).strip() for r in _cwb["Crack"].iter_rows(min_row=2, values_only=True) if r[1] and r[3]}
_cmind = {int(r[1]): " ".join(str(r[0]).split()).strip(" ,") for r in _cwb["Crack"].iter_rows(min_row=2, values_only=True) if r and r[0] and r[1]}
cq = []
for i, x in enumerate(crack_q.Q, 1):
    why = x["e"] + (f"\n\nMindset: {x['m']}" if x["m"] else "")
    q = dict(id=f"crk-{i:02d}", n=i, stem=x["q"], options=x["o"], answer=x["a"], why=why)
    if isinstance(x["a"], list): q["multi"] = len(x["a"])
    cq.append(q)
quizzes.append(dict(id="crack", name="Crack — Sheet 1 (60 questions)", group="Your ACE · Crack · Shift notes", origin="Video transcript (uploaded in chat)",
    url="https://youtu.be/wDK3-P1oYLs", count=len(cq), questions=cq,
    summary=f"All 60 questions from the Crack video, scored, with Visakh's explanation and the mindset behind each answer."))
import shift_q
_snote = {int(r[0]): str(r[2]).strip() for r in _cwb["Shift"].iter_rows(min_row=2, values_only=True) if r and isinstance(r[0], (int, float)) and len(r) > 2 and r[2]}
sq = []
for x in shift_q.Q:
    n = x["n"]
    why = x["e"] + (f"\n\nMindset: {x['m']}" if x["m"] else "")
    q = dict(id=f"shf-{n:02d}", n=n, stem=x["q"], options=x["o"], answer=x["a"], why=why)
    if isinstance(x["a"], list): q["multi"] = len(x["a"])
    sq.append(q)
quizzes.append(dict(id="shift", name=f"Shift ({len(sq)} questions)", group="Your ACE · Crack · Shift notes", origin="Video transcript (uploaded in chat)",
    url="https://www.youtube.com/watch?v=FDtyiDhNBRs", count=len(sq), questions=sq,
    summary=f"All {len(sq)} questions from the Shift video, scored, with Visakh's explanation and the mindset behind each answer. Numbers follow the Shift sheet (it has no Q45, Q46 or Q69)."))
import ace_q, openpyxl
_wb = openpyxl.load_workbook(_P("drive","acecrack.xlsx"), read_only=True, data_only=True)
_notes = {}
for r in _wb["ACE"].iter_rows(min_row=2, values_only=True):
    if r[0] is None or not str(r[0]).replace(".", "").isdigit(): continue
    bits = [str(x).strip().replace("\n", "; ") for x in r[4:9] if x and str(x).strip()]
    mine = str(r[1]).strip() if r[1] else ""
    _notes[int(float(r[0]))] = (mine, bits)
aq = []
for i, x in enumerate(ace_q.Q, 1):
    why = x["e"] + (f"\n\nMindset: {x['m']}" if x["m"] else "")
    q = dict(id=f"ace-{i:02d}", n=i, stem=x["q"], options=x["o"], answer=x["a"], why=why)
    if isinstance(x["a"], list): q["multi"] = len(x["a"])
    aq.append(q)
quizzes.append(dict(id="ace", name="ACE — 60 Must-Know Questions", group="Your ACE · Crack · Shift notes", origin="Video transcript (uploaded in chat)",
    url="https://www.youtube.com/watch?v=6OTxjjhxqKE", count=len(aq), questions=aq,
    summary=f"All 60 questions from the ACE video, scored, with Visakh's explanation and the mindset behind each answer. {sum(1 for q in aq if q.get('multi'))} are choose-two or choose-three."))
_mn = {}
for r in _cwb["Mock"].iter_rows(values_only=True):
    if not r: continue
    if r[0] == "Mock 2": break
    if r[0] and str(r[0]).replace(".", "").isdigit() and len(r) > 1 and r[1]: _mn[int(float(r[0]))] = str(r[1]).strip()
for z in quizzes:
    if z["id"] == "vmock1":
        for q in z["questions"]:
            if q["n"] in _mn and not (len(_mn[q["n"]]) > 40 and _mn[q["n"]].lower()[:60] in (q.get("why") or "").lower()): q["why"] = (q.get("why") or "") + f"\n\nYour note: {_mn[q['n']]}"
import sheet2_q
s2 = []
for x in sheet2_q.Q:
    q = dict(id=f"s2-{x['n']:02d}", n=x["n"], stem=x["q"], options=x["o"], answer=x["a"], why=x["e"] + (f"\n\nMindset: {x['m']}" if x["m"] else ""))
    if isinstance(x["a"], list): q["multi"] = len(x["a"])
    s2.append(q)
quizzes.append(dict(id="sheet2", name="Sheet 2 — Full length exam 2 (Q1–135)", group="Your ACE · Crack · Shift notes", origin="Video transcript (uploaded in chat)",
    url="https://www.youtube.com/watch?v=X4MMWXhMgf8", count=len(s2), questions=s2,
    summary=f"Questions 1–135 of Visakh's Sheet 2 (full length exam 2), scored, with his explanation and the mindset behind each answer. Questions in red have a contradiction, a disputed answer or reconstructed options."))
import importlib
for _mod, _qid, _pre, _title, _url in [
    ("sheet3_q", "sheet3", "s3", "Sheet 3 — Full length exam 3", "https://www.youtube.com/watch?v=9xbuUC45CYw"),
    ("sheet4_q", "sheet4", "s4", "Sheet 4 — Full length exam 4", "https://www.youtube.com/watch?v=8JrjhZtafPg"),
]:
    try:
        _m = importlib.import_module(_mod)
    except ModuleNotFoundError:
        continue
    _qs = []
    for x in _m.Q:
        q = dict(id=f"{_pre}-{x['n']:03d}", n=x["n"], stem=x["q"], options=x["o"], answer=x["a"], why=x["e"] + (f"\n\nMindset: {x['m']}" if x["m"] else ""))
        if isinstance(x["a"], list): q["multi"] = len(x["a"])
        _qs.append(q)
    _lo, _hi = min(x["n"] for x in _m.Q), max(x["n"] for x in _m.Q)
    quizzes.append(dict(id=_qid, name=f"{_title} (Q{_lo}–{_hi})", group="Your ACE · Crack · Shift notes", origin="Video transcripts (uploaded in chat)",
        url=_url, count=len(_qs), questions=_qs,
        summary=f"Questions {_lo}–{_hi} of Visakh's {_title.split(' — ')[0]}, scored, with his explanation and the mindset behind each answer. Questions in red have a contradiction, a disputed answer or reconstructed options."))
import contra
for z in quizzes:
    for q in z["questions"]:
        note = contra.FLAGS.get(z["id"], {}).get(q.get("n"))
        if note: q["flag"] = note; q["contra"] = True
import ocrfix
_n, _fixed = ocrfix.apply(quizzes); print("ocr word fixes in", _n, "fields:", sorted(_fixed.items())[:80])
GORDER = ["Mock tests", "Simulation mocks (Visakh)", "Domain questions", "Agile & hard questions", "Your ACE · Crack · Shift notes"]
quizzes.sort(key=lambda z: (GORDER.index(z["group"]) if z["group"] in GORDER else 9, z["name"]))

# ---------- study files: one page each, built from sections ----------
files = []
def F(sid, name=None, summary=None, sections=()):
    s = sources[sid]
    files.append(dict(id=sid, name=name or s["name"], origin=s.get("origin", ""), url=s.get("url", ""), summary=summary or s["summary"], sections=list(sections)))

ev = sorted([i for i in by["evm"] if i["kind"] == "formula"], key=lambda i: i["id"])
drills = [i for i in by["evm"] if i["kind"] == "card"]
F("evm", summary="Your earned value formula sheet: each measure with its formula, meaning, the worked example and the exam angle.",
  sections=[dict(h="Formulas", kind="table", head=["Measure", "Formula", "Meaning, example and exam angle"],
                 rows=[[i["title"], i["formula"], i["body"]] for i in ev]),
            dict(h="Practice drills on the same numbers", kind="qa", rows=[[c["front"], c["back"]] for c in drills])])
m = sorted(by["mind"], key=lambda i: i["id"])
F("mind", summary="The 18 PM mindset principles from your scanned sheet.",
  sections=[dict(h="PMP mindset principles", kind="olist", rows=[i["body"] for i in m])])
hd = [i for i in by["hoover"] if i["kind"] == "note"]; hc = [i for i in by["hoover"] if i["kind"] == "card"]
F("hoover", summary="My short summary of the 9-page Kwak et al. (2014) paper on the Hoover Dam project, written in my own words. Open the original for the full text.",
  sections=[dict(h=i["title"], kind="p", body=i["body"]) for i in hd] + [dict(h="Quick recall", kind="qa", rows=[[c["front"], c["back"]] for c in hc])])

nb = by["d-notebook"]
def pick(prefix): return sorted([i for i in nb if i["id"].startswith(prefix)], key=lambda i: i["id"])
ace = [i for i in nb if i["id"].startswith("nb-ace") and i["id"] != "nb-ace"]
acesum = next(i for i in nb if i["id"] == "nb-ace")
F("d-notebook", summary="Your own study log from the Google Sheet, kept as one page in the same order as its tabs.",
  sections=[dict(h="Mindsets", kind="olist", rows=[i["body"] for i in pick("nb-mind")]),
            dict(h="Crack — lessons from Sheet 1 (60 questions)", kind="qa", rows=[[re.sub(r"^Crack ", "", i["title"]), i["body"]] for i in pick("nb-crack")]),
            dict(h="Shift — lessons", kind="qa", rows=[[re.sub(r"^Shift ", "", i["title"]), i["body"]] for i in pick("nb-shift")]),
            dict(h=acesum["title"], kind="p", body=acesum["body"].split("\n\n")[0]),
            dict(h="ACE — questions you missed", kind="qa", rows=[[i["title"].replace(" — missed", ""), i["body"]] for i in sorted(ace, key=lambda i: i["id"])]),
            dict(h="Mock 1 — your notes", kind="qa", rows=[[i["title"].replace(" — your note", ""), i["body"]] for i in pick("nb-mock")]),
            *[dict(h=i["title"], kind="p", body=i["body"]) for i in pick("nb-term")]])
sys.path.insert(0, _HERE); import theory
rp = by["repo"]
link = next(i for i in rp if i["kind"] == "link")
qa = sorted([i for i in rp if i["kind"] == "card" and i["id"].startswith("rp-q") or i["id"] == "rp-comm"], key=lambda i: i["id"])
F("repo", summary="Everything from the class resource doc in one page: the recordings, playlists and folder links; the full 'recently/commonly questioned' theory (BDD/TDD/CI-CD, WSJF, EI, stakeholder grids, leadership styles, schedule behaviours, risk parameters, TCPI, IDIQ, balanced scorecard and more); and the 'recently asked' questions with the doc's answers.",
  sections=[dict(h="Recordings, playlists and folders", kind="links", rows=link["links"]),
            *theory.SECTIONS,
            dict(h="Recently asked questions (answers as given in the doc)", kind="qa", rows=[[i["front"], i["back"] + ("\n\n⚠ " + i["flag"] if i.get("flag") else "")] for i in qa])])
files.append(dict(id="golden-circle",
    name="Simon Sinek — The Golden Circle (TED, 2009)",
    origin="YouTube video",
    url="https://www.youtube.com/watch?v=fMOlfsR7SMQ",
    summary="The why > how > what framework Visakh keeps coming back to. On the exam, start from the 'why' — the purpose or business need — before the 'how' and the 'what'.",
    sections=[
        dict(h="Watch it", kind="links", rows=[
            {"label": "Simon Sinek — The Golden Circle (TED, 2009)", "url": "https://www.youtube.com/watch?v=fMOlfsR7SMQ"}]),
        dict(h="The idea", kind="p", body="Sinek draws three rings: WHY in the middle (your purpose — the reason the work exists), HOW around it (the approach that delivers on that purpose), and WHAT on the outside (the thing you actually produce). Most people and organisations think and communicate from the outside in — what, then how, and rarely why. The ones that inspire do the opposite: they start from why, and the how and what follow from it."),
        dict(h="Why it matters for the PMP", kind="p", body="Visakh uses this to explain how to read exam scenarios. When a question hands you a problem, resist jumping to the 'what' (the deliverable, the tool, the immediate fix). Ask the 'why' first — the business value, the purpose, the reason behind the request — because the correct PMP answer is almost always the one that protects or clarifies the why before acting on the what. It is the same instinct as 'no idea → get an idea' and 'analysis over action': understand the purpose, then choose the response that serves it."),
    ]))
files.append(dict(id="cheat-sheet",
    name="PMP cheat sheet — formulas & exam facts",
    origin="StarAgile blog",
    url="https://staragile.com/blog/pmp-cheat-sheet",
    summary="A quick-reference page: exam structure, the standard formulas (EVM, PERT, CPM, communication channels, EMV) in my own words, and the exam-day tips worth remembering. Open the original for the full write-up.",
    sections=[
        dict(h="Read the full cheat sheet", kind="links", rows=[
            {"label": "StarAgile — PMP cheat sheet and formulas (2026)", "url": "https://staragile.com/blog/pmp-cheat-sheet"}]),
        dict(h="Exam at a glance", kind="defs", rows=[
            ["Questions", "180 questions, 230 minutes (about 75 seconds each)."],
            ["Domains", "People 42%, Process 50%, Business Environment 8%."],
            ["Eligibility", "35 hours of PM training, plus 36 months' experience with a bachelor's degree or 60 months with a high-school diploma (experience within the last eight years)."],
            ["2026 emphasis", "Heavier on agile and hybrid approaches, so don't skip the agile content."]]),
        dict(h="The 10 knowledge areas", kind="defs", rows=[
            ["Integration", "Ties all the pieces together — the project charter, the plan, and change control."],
            ["Scope", "Defines and controls exactly what is and isn't part of the project."],
            ["Schedule", "Plans and controls when the work gets done."],
            ["Cost", "Estimates, budgets and controls the money."],
            ["Quality", "Makes sure the deliverables meet the agreed requirements."],
            ["Resource", "Acquires, develops and manages the team and physical resources."],
            ["Communications", "Plans, creates and distributes the right information to stakeholders."],
            ["Risk", "Identifies, analyses and responds to uncertainty, good or bad."],
            ["Procurement", "Buys or contracts goods and services from outside the project."],
            ["Stakeholder", "Identifies and keeps the people affected by the project engaged."]]),
        dict(h="The 5 process groups", kind="defs", rows=[
            ["Initiating", "Authorise the project or phase — charter and initial stakeholders."],
            ["Planning", "Define scope, refine objectives and build the plan to reach them."],
            ["Executing", "Do the work and coordinate the people and resources."],
            ["Monitoring & Controlling", "Track progress, compare to plan and manage changes."],
            ["Closing", "Finalise and formally close the project or phase."]]),
        dict(h="Terms worth knowing", kind="defs", rows=[
            ["Agile", "Iterative, incremental delivery that adapts to change over following a fixed plan."],
            ["Artifact", "Any document or deliverable produced by the project (charter, plan, register)."],
            ["Baseline", "The approved version of scope, schedule or cost that actuals are measured against."],
            ["Business case", "The justification for the project — the value and need that make it worth doing."],
            ["Change control", "The formal process for reviewing, approving and recording changes (via the CCB in predictive projects)."],
            ["Critical path", "The longest sequence of dependent tasks — it sets the shortest possible project duration."],
            ["Deliverable", "A unique, verifiable product, result or capability the project produces."],
            ["EVM", "Earned value management — measures cost and schedule performance against the plan."],
            ["Float / slack", "How long a task can slip without delaying the project (total float) or the next task (free float)."],
            ["Gate review", "A checkpoint at the end of a phase to decide whether to continue."],
            ["Hybrid approach", "A mix of predictive and agile methods on the same project."],
            ["Milestone", "A significant point or event in the project — zero duration."],
            ["Monte Carlo simulation", "A technique that runs many scenarios to model schedule or cost risk."],
            ["Risk register", "The living list of identified risks with their analysis and responses."],
            ["QA vs QC", "Quality assurance builds quality into the process; quality control inspects the output."],
            ["Retrospective", "An agile review where the team reflects on how to improve next iteration."],
            ["Product owner", "In Scrum, owns and prioritises the product backlog and represents the business."],
            ["Scrum master", "A servant leader who removes impediments and coaches the team on the process."],
            ["Sprint", "A fixed-length iteration (usually 1–4 weeks) that produces a usable increment."],
            ["Stakeholder", "Anyone who can affect or is affected by the project."],
            ["WBS", "Work breakdown structure — the deliverables broken down into manageable work packages."],
            ["Program", "A group of related projects managed together for benefits you can't get separately."],
            ["Portfolio", "All the projects and programs grouped to meet strategic goals."],
            ["Scope creep", "Uncontrolled changes or additions to scope without adjusting time or cost."]]),
        dict(h="Formulas — Earned Value Management", kind="table", head=["Measure", "Formula"], rows=[
            ["PV — planned value", "BAC × Planned % Complete"],
            ["EV — earned value", "BAC × Actual % Complete"],
            ["AC — actual cost", "Total actual costs incurred to date"],
            ["CPI — cost performance index", "EV ÷ AC"],
            ["SPI — schedule performance index", "EV ÷ PV"],
            ["CV — cost variance", "EV − AC"],
            ["SV — schedule variance", "EV − PV"],
            ["EAC — estimate at completion", "BAC ÷ CPI"],
            ["EAC (atypical variance)", "AC + (BAC − EV)"],
            ["EAC (re-estimate)", "AC + Bottom-up ETC"],
            ["ETC — estimate to complete", "EAC − AC"],
            ["VAC — variance at completion", "BAC − EAC"],
            ["TCPI (target = BAC)", "(BAC − EV) ÷ (BAC − AC)"],
            ["TCPI (target = EAC)", "(BAC − EV) ÷ (EAC − AC)"]]),
        dict(h="Formulas — PERT", kind="table", head=["Measure", "Formula"], rows=[
            ["Expected duration", "(O + 4M + P) ÷ 6"],
            ["Standard deviation", "(P − O) ÷ 6"],
            ["Variance", "Standard Deviation²"]]),
        dict(h="Formulas — Critical Path Method", kind="table", head=["Measure", "Formula"], rows=[
            ["ES — early start", "Maximum Early Finish of predecessors"],
            ["EF — early finish", "Early Start + Duration − 1"],
            ["LF — late finish", "Minimum Late Start of successors"],
            ["LS — late start", "Late Finish − Duration + 1"],
            ["Total float", "LS − ES  or  LF − EF"],
            ["Free float", "Minimum ES of successors − EF of current activity"],
            ["Project duration", "Length of the critical path"]]),
        dict(h="Formulas — Cost Management", kind="table", head=["Measure", "Formula"], rows=[
            ["ROI", "(Gain − Investment) ÷ Investment × 100%"],
            ["NPV — net present value", "Σ( Cash Flow ÷ (1 + Discount Rate)ᵗ )"],
            ["Payback period", "Investment ÷ Annual Cash Flow"],
            ["IRR — internal rate of return", "The discount rate at which NPV = 0"],
            ["Control account", "Sum of the work packages"],
            ["Project budget", "Cost Baseline + Management Reserves"]]),
        dict(h="Formulas — Risk Management", kind="table", head=["Measure", "Formula"], rows=[
            ["EMV — expected monetary value", "Probability × Impact"],
            ["Risk priority number", "Probability × Impact × Detection"],
            ["Decision tree expected value", "Σ( Probability × Outcome Value )"]]),
        dict(h="Formulas — Quality & Communication", kind="table", head=["Measure", "Formula"], rows=[
            ["Control limits", "Mean ± 3 Standard Deviations"],
            ["Standard deviation", "√( Σ(x − μ)² ÷ n )"],
            ["Number of communication channels", "n(n − 1) ÷ 2"]]),
        dict(h="A note on the CPM formulas", kind="p", body="This page uses its own convention for some critical-path formulas (for example EF = ES + Duration − 1 and LS = LF − Duration + 1), which can differ from PMBOK or other references depending on whether days are counted inclusively. Verify them against an authoritative source before relying on them in a calculation."),
        dict(h="ITTO cheat sheet (Inputs, Tools & Outputs)", kind="p", body="ITTO stands for Inputs, Tools & Techniques, and Outputs. Rather than memorise every one, focus on the high-frequency processes and understand the logical flow — an output of one process is usually an input to the next."),
        dict(h="How to use this cheat sheet effectively", kind="olist", rows=[
            "Mnemonics — turn lists into a memorable phrase.",
            "Colour-coding — group related items visually.",
            "Spaced repetition — review at increasing intervals.",
            "Active recall — test yourself instead of re-reading.",
            "Timed practice — rehearse the exam's pace."]),
        dict(h="Exam tips & strategies", kind="olist", rows=[
            "Time management — about 75 seconds per question.",
            "Flag and move — don't get stuck; return to hard questions later.",
            "Take the scheduled breaks.",
            "Build your own cheat sheet — writing it is itself the study."]),
        dict(h="Common mistakes to avoid", kind="olist", rows=[
            "Misreading key words — 'first', 'best', 'next'.",
            "Confusing similar terms.",
            "Neglecting agile content.",
            "Poor time management.",
            "Changing answers without reason."]),
    ]))
files.append(dict(id="staragile",
    name="StarAgile class notes (Vishak)",
    origin="StarAgile recorded classes",
    url="",
    summary="My running notes from Vishak's live PMP classes, organised by lesson — the exam overview, the big picture of how projects run, and stakeholders. More is added as the course continues.",
    sections=[
        dict(h="About these notes", kind="p", body="This page collects my notes from Vishak's StarAgile PMP classes, written up from the recordings in my own words. The notes are organised by lesson — open a lesson to read it. Vishak teaches by mindset and examples rather than from a book, so the notes keep his framing."),
        dict(h="Lesson 1 — Introduction & the exam", kind="p", grp=1, body="The exam overview and how Vishak wants you to approach it."),
        dict(h="The exam at a glance", kind="defs", rows=[
            ["Length", "180 questions in 240 minutes — about four hours."],
            ["Pace", "Roughly 80 seconds per question (240 min ÷ 180), so reading speed matters."],
            ["Pre-test", "10 of the 180 are unscored 'pre-test' questions, mixed in — you can't tell which."],
            ["Scoring", "No negative marking, but blind guessing won't pass you; reason each one out."],
            ["Breaks", "Two 10-minute breaks. Once you submit a section you can't go back to it."],
            ["Domains", "People, Process, Business Environment. (Official weights are People 42%, Process 50%, Business Environment 8%; Vishak stressed that business-environment awareness matters more than its small weight suggests.)"],
            ["Recent change", "From July 2025, case-study questions were added. 'AI' in questions is just scenario dressing (ML/automation context), not new content."]]),
        dict(h="Question types you'll see", kind="defs", rows=[
            ["Multiple choice", "One correct answer."],
            ["With a graph", "Read a chart, then answer from it."],
            ["Multiple response", "Select two / three / all that apply (options A–E)."],
            ["Case study", "Two paragraphs followed by a set of about four or five questions."],
            ["Matching", "Match scenarios to responses or definitions."],
            ["Point-and-click", "Click the region on a graphic — e.g. where the project is behind schedule."],
            ["Pull-down", "Fill-in-the-blank with a dropdown of options."]]),
        dict(h="Vishak's approach to the exam", kind="olist", rows=[
            "Every question is scenario-based — there's nothing to memorise.",
            "At heart there are only two questions: 'what should the PM do next?' and 'what could the PM have done?'",
            "Questions overlap topics; they aren't confined to one lesson.",
            "Learn the PM mindset, not bookish rules — tailor PMBOK rather than follow it rigidly.",
            "The question pattern may change, but the mindset carries you; be an active listener and note-taker."]),
        dict(h="Lesson 2 — The Big Picture", kind="p", grp=1, body="An eagle's-eye view of how projects run — from what a project is through to portfolio, program & project. (Lesson 2 ends at Portfolio, program & project.)"),
        dict(h="What a project is", kind="p", body="A project is a temporary initiative that creates value — a unique product, service or result — with a defined scope and fixed time, cost and resources. Contrast it with operations, which recur: 'figuring out a new delivery route' is a project (it has a scope and an end); a routine report that comes and goes is operations."),
        dict(h="The project life cycle", kind="olist", rows=[
            "Aspiration & ideation — an idea from business, product, portfolio, marketing or sales. Not from the PM: project managers execute, they don't come up with the ideas.",
            "Business case — the justification (money and strategic fit), prepared by the initiator. Vishak's funnel: ~100 ideas → ~19 approved business cases → ~7 prioritised.",
            "Project charter — the official announcement of the project, its goal, the PM and the team; unveiled on the day of kickoff; prepared by the initiator. It's the reference point for every later document.",
            "Planning — detailed scope, schedule, cost, resources and risk, once the team is formed (months or years on mega-projects).",
            "Execution — doing the work.",
            "Closure — formally closing the project.",
            "Throughout: monitoring & controlling — checking actuals against the plan."]),
        dict(h="Business case, charter & scope", kind="defs", rows=[
            ["Business case", "The 'why' — justification plus financial and strategic alignment. Prepared by the initiator."],
            ["Project charter", "The official kickoff document: goal, PM, team, high-level schedule. Prepared by the initiator, not the PM; accountability stays with the initiator. It's the foundation for all later documents. (Full contents in the next section.)"],
            ["Scope document", "Comes later, after the team forms and detailed scoping is done — not clear on day one. On kickoff you only have a broad scope."]]),
        dict(h="Project charter — contents", kind="olist", rows=[
            "Names: project sponsor, project manager, key stakeholders.",
            "Project description, including preliminary requirements and measurable objectives.",
            "Business needs, including financial goals or milestones.",
            "Summary schedule and milestones.",
            "Assumptions, boundaries and constraints — including overall risk, approval requirements, and approved budget.",
            "Information from the business case, including success and exit criteria."]),
        dict(h="Predictive vs adaptive vs hybrid", kind="table", head=["Aspect", "Predictive (waterfall)", "Adaptive (agile)"], rows=[
            ["Other names", "Waterfall, traditional, conventional, planned-run, sequential", "Agile"],
            ["Planning", "Plan fully, then execute", "Start small and evolve"],
            ["Scope / cost / schedule", "Fixed up front", "Not fixed — change is expected"],
            ["Key document", "The detailed plan", "Product backlog → prioritise → MVP → releases"],
            ["Changes", "Resisted; handled through formal change control", "Welcomed each iteration"],
            ["Review", "Phase gates", "End of each sprint (definition of done)"],
            ["Value delivery", "Big bang at the end", "Incremental, through the life cycle"],
            ["Examples", "Dam, highway, airport, aerospace, construction", "Netflix, Zoom, Uber, app / cloud / software"]]),
        dict(h="Hybrid", kind="p", body="Hybrid is a mix of predictive and adaptive — and in reality, Vishak says, no company is purely one or the other, so almost everything is hybrid. Common patterns: a mostly-predictive project with a bit of adaptive (e.g. IoT automation inside a construction project), a mostly-adaptive project with a clear predictive portion, or a project that starts adaptive (while things are uncertain) and switches to predictive once there's clarity. For the exam, though, state the clean framework: construction / aircraft / metro = predictive; Zoom / WhatsApp / Netflix = adaptive."),
        dict(h="Governance & the phase-gate framework", kind="p", body="Governance is senior management or the client supervising progress at key milestones — not every day. In predictive projects this is the phase-gate framework: each phase ends in a gate (also called a governance gate, kill point or toll gate). At the gate, leadership reviews how the previous phase performed against its commitments and approves the plan and budget for the next phase. The number of gates varies by company. The PM is the one presenting — the 'hero' of the review — and is typically measured on how far the gate slipped on timeline and budget. In adaptive projects there's no such rigidity: you review at the end of each sprint against the definition of done, and a group of sprints makes a release."),
        dict(h="Two dimensions of project success", kind="defs", rows=[
            ["Delivery (old view)", "The iron triangle — scope, schedule, budget, quality. Necessary, but no longer enough on its own."],
            ["Value / outcome", "ROI, sales, new customers, new markets, innovation, or meeting a compliance need. Measured after completion. Both dimensions are needed."]]),
        dict(h="Success — the worked examples", kind="defs", rows=[
            ["Sydney Opera House", "A predictive project that ran from ~$7M to $102M and 4 to 14 years — a project-management failure — yet an iconic value success."],
            ["Montreal overpass", "Built to plan but demolished soon after — a business-case / need failure."],
            ["Hoover Dam", "A classic execution success (Vishak's example of a project done right)."]]),
        dict(h="The PMO (Project Management Office)", kind="defs", rows=[
            ["What it is", "A central office coordinating across projects. It may support, control or direct; it can be a peer, a superior, or support staff to the PM. Not every organisation has one."],
            ["Responsibilities", "Resource management, setting the development approach / methodology, training & oversight, compliance awareness (via SMEs), document management, and cross-project coordination and dashboards."]]),
        dict(h="EEF & OPA", kind="defs", rows=[
            ["EEF — Enterprise Environmental Factors", "Per the slide: conditions outside the team's immediate control that influence, constrain or direct the portfolio, program or project — both internal and external to the organisation. Internal examples (Vishak): hierarchy, restructuring, mergers/acquisitions. External examples: market and semiconductor prices, COVID, war. The PM keeps an eye outside through a network of SMEs."],
            ["OPA — Organizational Process Assets", "Per the slide: the implicit inputs and assets an organisation uses to run the business — business plans, processes, policies, protocols and knowledge. It splits into two groups: (1) processes, policies & procedures (e.g. leave process, reimbursement, templates), and (2) the corporate knowledge base (historical project information and lessons learned)."],
            ["OPA is both input and output", "OPA feeds every stage of a project, and it's also an output — when you do something better than the standard, push that improved process or lessons-learned back to the central repository."]]),
        dict(h="Portfolio, program & project", kind="defs", rows=[
            ["Project", "A temporary initiative with a clear scope."],
            ["Program", "A group of interrelated projects managed together to handle their interdependencies and shared resources."],
            ["Portfolio", "A collection of projects and operations run like a 'mini-CEO' — e.g. Apple's iPhone / MacBook / iPad lines. It sustains the business and spawns new projects."],
            ["Note", "PMP covers program management too; per Vishak, PGMP isn't essential."]]),
        dict(h="Lesson 3 — Stakeholders, vision & outcome", kind="p", grp=1, body="Identifying, classifying and dealing with the people around a project."),
        dict(h="Who a stakeholder is", kind="p", body="A stakeholder is anyone who can affect, or be affected by, the project — positively or negatively. That includes people who dislike the project. Examples: the team, vendors, the client, regulators and government bodies, end users, employees, managers and the sponsor. Vishak's recurring point: most projects fail because of people issues, not funding or technology — so understanding stakeholders is central to the whole course."),
        dict(h="Stakeholder register", kind="p", body="Capture each stakeholder's name, title, internal/external status, expectation, interest/influence, and attitude (leading, supportive, neutral or resistant). Think beyond the job title — look at their real authority, their genuine interest, and their influence on the outcome. You identify stakeholders through brainstorming, one-to-one meetings and surveys, then analyse them with the power-interest grid and the salience model."),
        dict(h="Power–interest grid", kind="html", html='<div class="pigrid"><div class="pi-y">POWER</div><div class="pi-cells"><div class="q-ks"><b>Keep satisfied</b><span>high power · low interest</span></div><div class="q-mc"><b>Manage closely</b><span>high power · high interest</span></div><div class="q-mo"><b>Monitor</b><span>low power · low interest</span></div><div class="q-ki"><b>Keep informed</b><span>low power · high interest</span></div></div><div class="pi-x">INTEREST →</div></div>'),
        dict(h="Each quadrant — strategy & examples", kind="table", head=["Quadrant", "Strategy", "Vishak's examples", "What to do"], rows=[
            ["High power, high interest", "Manage closely", "Senior leadership, sponsor", "The hardest group to handle. Pre-align key approvers one-to-one before a gate review."],
            ["High power, low interest", "Keep satisfied", "Auditors, tough / adamant clients", "Keep them satisfied; engage resistant ones well before a gate review."],
            ["Low power, high interest", "Keep informed", "Team members, downstream/business users, 'good friends'", "Share progress proactively, or they feel left out."],
            ["Low power, low interest", "Monitor", "Competitors, low-hierarchy or barely-involved people", "Keep an eye out — they can couple with high-power people when something goes wrong."]]),
        dict(h="Other ways to map stakeholders", kind="p", body="The same four quadrant labels work on a power/influence grid or an impact/influence grid — just change the axis labels. Add a third dimension, attitude, and it becomes a 'cube' for finer analysis. When you plot people, place them by role, not by name."),
        dict(h="Directions of influence", kind="defs", rows=[
            ["Upward", "To management — flag what's critical and needs their intervention."],
            ["Downward", "To the team — cascade the vision and keep energy and motivation up."],
            ["Outward", "To clients, end users and vendors — a different language for each."],
            ["Sideward", "Horizontally — other PMs and functional managers (e.g. block or negotiate a shared resource in advance)."]]),
        dict(h="Salience model", kind="html", html='<div class="salience"><svg class="venn" viewBox="0 0 420 360" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Salience model: overlap of Urgency, Legitimacy and Power"><circle cx="160" cy="150" r="108" fill="#6b4fc0" fill-opacity="0.30"/><circle cx="260" cy="150" r="108" fill="#6b4fc0" fill-opacity="0.30"/><circle cx="210" cy="242" r="108" fill="#6b4fc0" fill-opacity="0.30"/><text x="112" y="112" text-anchor="middle" font-size="16">URGENCY</text><text x="308" y="112" text-anchor="middle" font-size="16">LEGITIMACY</text><text x="210" y="344" text-anchor="middle" font-size="16">POWER</text><text x="210" y="200" text-anchor="middle" font-size="11">DEFINITIVE</text></svg><div class="venn-cap">Where all three overlap, you have a definitive stakeholder.</div></div>'),
        dict(h="Salience model — the three attributes", kind="defs", rows=[
            ["The three attributes", "Power, legitimacy and urgency — drawn as a Venn of three overlapping circles."],
            ["Power", "Level of authority."],
            ["Legitimacy", "Appropriate involvement or proximity — how genuinely involved a stakeholder is in the project work. (Vishak's angle: a legitimate right to ask — e.g. procurement needs the drawings on time so the vendor can deliver.)"],
            ["Urgency", "Level of required attention and detail, time constraints, and high stakes. (Vishak's angle: people who surface their needs only at the last minute.)"],
            ["Hardest combination", "Power + urgency — be proactive and ask them ahead of time."],
            ["Definitive stakeholder", "Has all three at once — the centre of the Venn."]]),
        dict(h="Salience — a note on the product owner", kind="p", body="The slide applies this to the product owner in agile: are they familiar, interested and engaged enough with the project to make decisions and move it forward?"),
        dict(h="Kickoff & the first communication", kind="p", body="The first communication on a project is the kickoff meeting. The initiator (not the PM) organises it and presents the project charter to the PM and team — so the PM often sees the charter for the first time on kickoff day. A client kickoff announces the project, the high-level vision, the sponsor, key stakeholders and the PM; an internal kickoff clarifies roles and responsibilities (high-level only), presents the planning done — the product backlog in adaptive — and sets direction. It's high-level; don't confuse it with detailed scope."),
        dict(h="Assessing the project environment — leadership style", kind="defs", rows=[
            ["Predictive projects", "Lean directive/authoritative — clear directions ('this team does this'); servant leadership doesn't fit well here."],
            ["Adaptive projects", "Team first, servant leadership — act as a facilitator, not a manager; supported by a self-organising, empowered team (hence the Scrum Master)."],
            ["Complex projects", "Need a collaborative or transformational style — more communication."],
            ["Urgency / little time", "Calls for decisive, autocratic leadership, at least short term (Vishak's Titanic image: the captain assigns teams and moves, no time to poll). 'Autocratic' here just means deciding without polling everyone — not being a tyrant."]]),
        dict(h="Understanding your team's needs", kind="p", body="Use emotional intelligence to read the team's mood, stress and motivation, and find the root cause when people are down (low morale may need a coaching or transformational style). A pure taskmaster who only checks progress can be replaced by AI; the human value is motivating people and painting the big picture — 'today it's barren land, in three years a mega-factory stands here'. As AI spreads, the PM's edge is emotional intelligence."),
        dict(h="Organizational culture", kind="defs", rows=[
            ["Authoritarian vs participative", "Authoritarian = clear hierarchy and approval chains; participative = flat, startup-like, everyone on the floor. Match your style to the culture — 'when in Rome, do as the Romans do'."],
            ["Stakeholder expectations", "Senior stakeholders expect more structured updates and control; tailor what you give to each audience."],
            ["Cadence / rhythm", "Keep a proper periodicity — weekly, monthly or milestone reviews."]]),
        dict(h="Team building", kind="p", body="Most knowledge work could be done remotely, yet teams still travel and meet — for team building. It builds cohesion and solidarity, which lift performance; good leadership facilitates bonding, which raises unity, trust and empathy, and shifts focus from the individual to the team. It can be formal or informal, 30 minutes or several days — a lunch, a resort day, trekking. Co-location (everyone working from one place for a week or two, or a dedicated 'war room') makes people drop their functional identity and think as one project team. Companies invest in it because otherwise people burn out."),
        dict(h="Communication approaches — interactive, push, pull", kind="defs", rows=[
            ["Interactive", "Two-way and live (meeting, call, Zoom). Best for negotiation, resolving conflict, root-cause analysis and brainstorming — feeling and building on ideas don't carry over email. The richest form."],
            ["Push", "You send it out (email, an app or office notification, an urgent weather-style alert). The receiver may not get it or may misread it. Good for an urgent broadcast or a record of a decision; don't start an email for every small thing — rule of thumb: more than four emails in a thread, switch to a call."],
            ["Pull", "You put it in a shared place (e.g. SharePoint) and people retrieve it when they need it. Good for stable, periodic information (minutes, recordings) — one email pointing to the location beats emailing the minutes every time."]]),
        dict(h="The sender–receiver model & noise", kind="p", body="A classic (old) model: the sender encodes a message, the receiver decodes and acknowledges it, and 'noise' distorts it along the way. Noise is broader than a bad phone line — a missing email attachment (technological), cultural differences in how people address each other, a generational gap, a professional-discipline barrier (engineers, sales and finance all speak 'English' but don't follow each other), gender, and personality biases. The takeaway in the AI era: whatever the channel, check whether the other side is digesting the message the way you intend."),
        dict(h="Stakeholder engagement plan vs communication management plan", kind="defs", rows=[
            ["First, the distinction", "'Dash management plans' (scope, schedule, risk, procurement management plans) are a predictive thing — that's why predictive is 'plan-driven'. Each is a guideline for how you'll handle that area."],
            ["Stakeholder engagement plan", "Strategic: you observe and profile each stakeholder and their stake. A sponsor cares about ROI and strategic alignment and wants crisp communication; a team member cares about value delivery, workload and work-life balance; legal cares about patents and NDAs. You brainstorm how to handle each and document it. (Analogy: deciding how you'll handle your kids, spouse or in-laws.)"],
            ["Communication management plan", "Actionable: built from the engagement plan — the cadence and content. E.g. team members get a one-hour review on Tuesdays/Thursdays with a raw Excel; the sponsor gets a 15-minute weekly one-to-one with a one-slide status/risk/issues/plans deck; functional managers get a weekly half-hour on team utilisation. Engagement is strategic; communication is how it boils down to who, what, how, and how much."]]),
        dict(h="Stakeholder engagement assessment matrix", kind="p", body="A grid of current vs desired engagement for each stakeholder, across five states: unaware → resistant → neutral → supportive → leading. You assess where each person or group is now and where you want to move them — e.g. employees facing a new ERP are usually resistant and you must move them to at least neutral; auditors start unaware and you move them to aware/neutral (supportive isn't needed). 'Leading' means going the extra mile for the project (in the batch, the few who volunteer to run sessions). Mark stakeholders by number or code, not by name — if 'local community — resistant' leaked it would cause trouble, so keep it confidential. The matrix shows current and desired state; how you actually move someone from resistant to supportive is your own judgement — which is why AI won't replace the PM."),
        dict(h="Lesson 4 — Team conflict management & knowledge", kind="p", grp=1, body="Roles and structures, RACI, how teams form and mature, leadership and motivation, emotional intelligence, and handling conflict."),
        dict(h="Roles & responsibilities", kind="defs", rows=[
            ["Why they matter", "Clear responsibilities prevent confusion and enable collaboration — 'divide and collaborate', not divide and rule. Roles are always tailored to context; there's no rigid rule that only X prepares Y."],
            ["Project manager", "Plans and drives execution."],
            ["Sponsor", "Funds the project and provides strategic direction; seeks funding when needed."],
            ["Customer", "Finally receives the value from the project."],
            ["Product owner", "Owns prioritisation (an adaptive concept). Can't also be the PM — that's a conflict of interest. (Sponsor / customer / product owner can overlap.)"],
            ["Project team", "Execute the work — design, build deliverables, validate the MVP or prototype."]]),
        dict(h="Organization structures", kind="defs", rows=[
            ["Functional", "Run as day-to-day operations; there may be no 'project manager' role, just a project coordinator for the odd initiative. Low power and visibility for a PM."],
            ["Projectized", "The opposite extreme — the PM is the hero with real authority (add team members, approve budget), but owns full responsibility if it fails. Examples: airports, railways, dams, metros. 'With great power comes great responsibility.'"],
            ["Matrix", "In between (50/50, or 30/70 etc.). The classic sign is dual reporting — to a functional boss and a project/business boss."]]),
        dict(h="RACI", kind="p", body="Map the work breakdown structure (WBS) to people: R = Responsible (does the work), A = Accountable (answerable — e.g. the gate review is the PM's accountability), C = Consulted, I = Informed. 'Informed' isn't everyone — only the people that activity concerns (a released drawing informs the production manager if built in-house, or procurement if bought out). You build it once for the project, not every time. Extensions: RACI-D (D = decision-maker) and RASCI (S = support / secondary). RACI is a predictive tool — a pure self-organising agile team has no RACI (the team decides who does what); if your 'agile' team keeps one, you're really doing hybrid."),
        dict(h="Tuckman's stages of group development", kind="defs", rows=[
            ["Forming", "Team meets; everyone polite and in their own world — good as individuals but not yet mingling. PM runs purposeful, personal icebreakers (hobbies, city, interests — not 'which project did you work on')."],
            ["Storming", "Work starts and friction peaks — clashing styles surface. PM uses team-building activities and co-location / a war room to rebuild cohesion."],
            ["Norming", "People stop dwelling on others' negatives and start valuing each other's strengths — the settling-in, realisation stage."],
            ["Performing", "Peak productivity; the team runs like a well-oiled machine with no friction. PM shifts to tracking and reporting rather than emotional support."],
            ["Adjourning (mourning)", "The project ends and people feel the loss. Celebrate — an outing, recognition, awards beyond salary — and keep good memories."]]),
        dict(h="Team charter & ground rules", kind="p", body="The unwritten 'vibe' a team settles into, written down: shared values, behaviour guidelines, conflict-resolution measures, meeting frequency. In this batch the ground rules are 'turn your video on', 'raise your hand to avoid chaos', 'join 15 minutes early'. Some companies call it a teaming agreement — a commitment, e.g. not to leave mid-project. It's different from the project charter."),
        dict(h="Servant leadership", kind="p", body="A servant leader is a facilitator, not a manager: arranges the right coaching/training, removes impediments, focuses on accomplishment (never 'who did it wrong?' — PMP options that hunt for the culprit are wrong), and creates more servant leaders. It maps to the Scrum Master. Ideally the team comes to the leader only when blocked (daily stand-ups are a Scrum-process thing, not the same as the trait). It's mainly an adaptive thing — in predictive it's 'not much applicable' — but it's a trait, not a process (Ratan Tata and APJ Abdul Kalam led predictively yet served)."),
        dict(h="Motivation theories", kind="defs", rows=[
            ["Maslow's hierarchy of needs", "Physiological → safety → love → esteem → self-actualisation. People give 100% only once the lower needs are met (unmet basics → chaos; job insecurity hits 'safety'; feeling unvalued hits 'love'; being stuck in a role hits 'esteem')."],
            ["Herzberg's two-factor theory", "Hygiene factors (salary, work environment) are mandatory first; only then do motivators (recognition, advancement, engagement) work. Similar in spirit to Maslow."],
            ["McGregor's Theory X / Theory Y", "Theory X = assume people dislike work and need directing (micromanager); Theory Y = people are self-driven and want satisfaction (servant leader). Mostly Y works; use a little X for inexperienced teams. Tailor to the person."],
            ["McClelland's achievement motivation", "Three drivers — achievement (love the work itself; motivate with challenge), affiliation (love being associated with something; motivate with 'this project is reviewed by the CEO'), and power (love the title; motivate with a better designation)."]]),
        dict(h="T-shaped skills", kind="p", body="Deep expertise in one area plus broad ability across others. In a Scrum team you pick T-shaped people (one deep in UI/UX, another deep in DB, each decent at the other) so they can cover for each other — reducing single-point dependence and, over several sprints, deepening everyone's skills. The team self-organises who picks up what; the PM facilitates rather than assigns. Tune your CV to read as T-shaped — no one wants a single-skill vertical expert."),
        dict(h="Emotional intelligence domains", kind="defs", rows=[
            ["Self-awareness", "Recognise your own strengths, weaknesses and what makes you happy, sad or angry (put your own oxygen mask on first)."],
            ["Self-management", "Regulate yourself — adaptability is key; steer toward what works and away from what doesn't."],
            ["Social awareness", "Read others — empathy and organisational awareness."],
            ["Relationship management", "Act on it — coaching, resolving conflict, inspiring people. Also resilience (bounce back fast) and empathy ('I can relate to what you're going through'), which is not sympathy ('poor guy')."]]),
        dict(h="Managing conflict — the causes", kind="olist", rows=[
            "Competition for resources, equipment or people.",
            "Differences in objectives, values or opinions.",
            "Disagreement over role requirements, work activities and individual approaches ('I didn't know that was my responsibility').",
            "Communication breakdown — a PMI survey put about 67% of failed projects down to this.",
            "Projects are unique and the team hasn't worked together before (the Tuckman effect)."]),
        dict(h="Lee's levels of conflict", kind="olist", rows=[
            "Problem to solve — everyone still working toward a fix; taken lightly. Even a World War began as a small problem left unsolved.",
            "Disagreement — the problem accumulates and people start polarising ('he's always like that').",
            "Contest — the two sides can't agree and it becomes a contest or 'case' (contesting in court).",
            "Fight or flight — unhappy with the contest, people either fight or run away.",
            "Intractable situation — people form groups; a point of no return (a 'cold World War').",
            "The PM's job is to catch conflicts early and stop them escalating; some conflict is inevitable and even healthy."]),
        dict(h="Conflict management approaches (5)", kind="defs", rows=[
            ["Smooth / accommodate", "The 'placebo effect' — the problem still exists but the pain is removed. A leader pacifies you so you walk away feeling fine without anything changing (you chase a headcount for months, the CHRO gives you a crisp meeting, and suddenly 'it was a small thing, let's go for tea'). Town halls work the same way — you leave energised, nothing actually changed."],
            ["Withdraw / avoid", "Don't put your head into every petty fight. If Q and R escalate an email war (to A and B, who back their own people), a program leader who personally settles it will be taken for granted and won't have time to drive the program strategically. Instead act behind the scenes — phone A and B separately; your hand shouldn't be visible. (Like a CEO kept in CC who purposely stays silent — action still happens, but the communication is deliberately cold.)"],
            ["Compromise / reconcile", "A loose, temporary mid-way deal where both sides are only 'sort of' happy and neither has a better option. PM needs raw material at $30 / 40 days; the best vendor offers $60 / 80 days; they meet around $45 and both carry on, each ready to leave for a better deal. Like bargaining at a shop — it can break anytime."],
            ["Force / direct", "You decide and instruct — no partiality between two parties; it's you vs the team ('this is the plan, follow me'). Use it when there's no time for a quick decision (the Titanic captain after the iceberg doesn't run a stand-up — he directs: move women and kids, jettison items; jettison = purposely throwing weight off a ship or aircraft), when the other side lacks experience in this specific area (a 7-year analyst new to coding), or when team members are emotionally down (don't ask their opinion, just decide). Also how turnaround leaders fix a loss-making company in 2–3 years."],
            ["Collaborate / problem-solve", "Bring in multiple viewpoints — call everyone together and discuss until a genuine win-win. Can take hours, days, or years (diplomats of warring countries, the Cauvery river dispute, mergers & acquisitions, the Toyota–Suzuki collaboration). The best technique: both sides are truly happy and the outcome is sustainable, but it's slow."]]),
        dict(h="Compromise vs collaborate · and the 'best' approach", kind="p", body="Compromise = nobody is really happy, it's temporary and can break anytime. Collaborate = everybody is happy; it takes long but becomes sustainable. There is no single 'best' approach — PMP is situational, so pick what fits. It ties back to assessing the project environment: high complexity → collaborative leadership; high urgency → authoritative (force/direct)."),
        dict(h="Knowledge: explicit vs tacit", kind="defs", rows=[
            ["Explicit", "Anything that can be put in a book, slide or curriculum — this course and the PMI material. Easy to gain (sessions, Udemy, YouTube)."],
            ["Tacit", "What can't be documented — gained from a good boss, mentor or colleague, from discussions and from experience. PMP (explicit) doesn't guarantee a successful PM; many successful PMs aren't certified, and many certified ones aren't successful. 'Gray hair matters.' Knowing which conflict approach to apply is tacit; the five approaches themselves are explicit. (India over-focused on tacit and failed to document — no case studies of how the Taj Mahal or the great temples were built.)"]]),
        dict(h="Gaining tacit knowledge", kind="olist", rows=[
            "Interact in sessions and join 15 minutes early; a batch is only as powerful as its students.",
            "Use the batch WhatsApp group with a tag — company, domain, city — so people discover connections and share referrals and opportunities.",
            "Join special interest groups and PMI chapters (Mumbai, Pune, etc.), virtual events and trainings.",
            "Organise your own peer sessions (CSM, SAFe, Kanban) rather than one-to-one chats.",
            "Shadowing / job shadowing — attend a leader's meetings and sit on their emails during a transition (like kings grooming their heir)."]),
        dict(h="Levels of knowledge management", kind="defs", rows=[
            ["Individual", "Ask curiosity questions — learn how your work connects to other departments, don't just do the task."],
            ["Project", "Capture learning each cycle: retrospective sessions (what went well / what went wrong) in adaptive; a lessons-learned register in predictive."],
            ["Organization", "Lessons-learned registers roll up into a lessons-learned repository, which is part of OPA (Organizational Process Assets). SOPs (Standard Operating Procedures) evolve out of lessons learned; aviation and defence lean on strict SOPs plus redundancy (multiple independent checks) for safety."]]),
        dict(h="Lesson 5 — Planning (scope, prioritisation, value, risk & finance)", kind="p", grp=1, body="Moving from setting the context into actual planning — scope, requirements prioritisation, adaptive backlogs, business value, risk management, and finance."),
        dict(h="Product scope vs project scope", kind="defs", rows=[
            ["Product scope", "WHAT you deliver — the features, functions and characteristics of the product. It comes from the 'initiator' family (product manager/owner, customer, client, business analyst, sponsor, CEO/board) — not from the PM or team. Defined first."],
            ["Project scope", "HOW you deliver those features. Comes after the product scope is defined."]]),
        dict(h="Scope vs business value", kind="p", body="Scope is what you deliver (making you PMP-certified); value is the outcome you're really after (a better job). Value can be tangible, intangible or both. A good PM connects scope to value but can't be held accountable if the value isn't realised — a metro is built but trains run empty; a CRM is delivered but the sales team won't adopt it. Since July 2026 PMI gives business value more weight, so be aware of it and look outside. Who decides value and go/no-go: the sponsor, product leader, board, steering committee or governance — never the PM (PMs present data; management decides). Value is re-assessed at gate reviews throughout; aerospace will stop a project mid-way if cost no longer justifies benefit."),
        dict(h="Definition of Ready (DoR) & Definition of Done (DoD)", kind="defs", rows=[
            ["Definition of Ready", "Entry criteria before a task can start — e.g. three years' experience plus ~100 hours of self-study before starting this course. In predictive it's called entry criteria."],
            ["Definition of Done", "A checklist at the end confirming the work is properly built, tested and live — an agile term, from the team's perspective ('done' = completed, not just 'did'). In predictive we instead say exit criteria / acceptance criteria. The DoD must be informed by the DoR."]]),
        dict(h="Work Breakdown Structure (WBS)", kind="p", body="A predictive tool: break a big project into smaller and smaller pieces until a piece can't be broken further (the lowest level is the work package). It applies to anything — a wedding, an event, a dam, a road, an aircraft, even this training batch. Its purpose is to build the schedule and timeline. It's a team effort and can take months or years. Not used in adaptive (you don't go to that level) — and a product backlog is NOT a WBS: a backlog is just a list of wanted items, with no work-package or timeline clarity."),
        dict(h="WBS dictionary", kind="p", body="The detail behind each WBS element — WBS code, description of work, assumptions and constraints, responsible organisation, milestones, cost and acceptance criteria. Think of it as presenter notes for every box in the WBS. It's about the HOW, not just the WHAT (a system-requirement spec covers the what; the dictionary adds the method of compliance). Rarely maintained in practice (people find it tedious), but valuable: if someone leaves, a replacement can pick up exactly where they left off with no heavy handover. It is NOT the project charter — a charter is just a one- or two-page document."),
        dict(h="Requirements prioritisation techniques", kind="defs", rows=[
            ["MoSCoW", "Must have, Should have, Could have, Won't have. 'Won't have' matters (like in-scope / out-of-scope in predictive). WhatsApp example: messaging = must, groups/community = should, calling = could."],
            ["Kano model", "Delighters/exciters (wow factors), satisfiers (performance), dissatisfiers (basic must-be), and indifferent. Over time delighters decay into satisfiers and then dissatisfiers — a phone camera was once a 'wow', now it's expected. Dissatisfiers must be met."],
            ["Paired comparison analysis", "The brain handles only two choices at a time (the perfume-shop story; websites that compare just two products). Compare two at a time and let the winner advance, tournament-style."],
            ["100-point method", "Each evaluator distributes 100 points across the features; add them up (cumulative, not average) and the highest total wins."],
            ["Value vs effort / cost matrix", "Plot value against effort (or cost) in four quadrants and pick high-value, low-effort items."]]),
        dict(h="Who prioritises — and an AI aside", kind="p", body="Prioritisation is the product owner's responsibility; the PM or program manager only facilitates (the team can estimate effort, but not set priority). The deck labels MoSCoW as predictive, but it's really more adaptive. AI aside ('price association'): AI can weigh more than two options at once, so it's handy for creative prompts — e.g. 'design a kid-friendly chair shaped like an elephant with the functionality of a bird' — give all the context in one rich prompt rather than drip-feeding it."),
        dict(h="Fixed vs flexible scope", kind="defs", rows=[
            ["Fixed scope", "Predetermined and constant through the life cycle — predictive / plan-driven. Changes must go through a change request and a change control board (CCB)."],
            ["Flexible scope", "Adapts and changes through the life cycle — adaptive. It can continue as long as the customer has money."]]),
        dict(h="Monitoring scope — baselines", kind="p", body="Predictive: the scope statement + WBS + WBS dictionary together form the scope baseline — one of three baselines (scope, cost, schedule) — and you measure performance against it. Adaptive: scope evolves (roadmap → release backlog → iteration backlog), so there is no baseline; instead you check each sprint against the Definition of Done."),
        dict(h="Adaptive scope planning — backlogs, sprints & ceremonies", kind="olist", rows=[
            "Backlogs cascade: product backlog (everything to be done) → release backlog (what goes into a release / MVP) → sprint (iteration) backlog. The product owner prioritises.",
            "A sprint is time-boxed (1–4 weeks); its duration is fixed and cannot change mid-sprint, and the same cadence repeats — one Friday ends, the next Monday starts (no gap).",
            "A release is meaningful output pushed to customers; the first is the MVP (minimum viable product). Releases aren't rigidly timed — only when there's something worth shipping.",
            "Ceremonies: sprint planning (goal, DoD, stories, effort — product owner + Scrum Master + dev team); daily stand-up (15 min, just the ~9–10 team members: yesterday / today / impediments); sprint review (progress, DoD met?, optional demo); retrospective (what went well / wrong / could be better). Backlog refinement (grooming), roughly twice a week, plus look-ahead planning prepares upcoming sprints.",
            "Velocity: capacity is measured in story points (say ~40 a sprint); after a few sprints you learn the team's average velocity (how story points are calculated comes later).",
            "Hierarchy: Epic → Features → Stories → Tasks. Agile has no baseline (scope changes), and duration can extend as items are added — as long as the customer funds it; yet most agile projects still have a defined end point (the platform is ready) even while features keep being added."]),
        dict(h="Value realisation — predictive vs adaptive", kind="defs", rows=[
            ["Predictive", "Scope, requirements and risk are defined early, and benefits are delivered only at the end — you can't realise value progressively."],
            ["Adaptive", "Benefits are delivered incrementally → faster feedback and continuous learning, skills boosted (a self-organising team teaches each other), less failure/rework, and earlier ROI."]]),
        dict(h="OKRs — Objectives & Key Results", kind="p", body="Objective = a clear, action-oriented, aspirational statement that gives direction. Key Results = specific, time-bound, measurable, realistic outcomes that track progress toward it. Example — Objective: 'improve customer satisfaction'; Key Results: raise NPS from 50 to 70 by end of Q2, cut support response time from 24 to 12 hours, and hit 90% post-support satisfaction."),
        dict(h="Benefit-measurement metrics", kind="defs", rows=[
            ["Benefit–cost ratio (BCR)", "B/C greater than 1 is good (equivalently C/B less than 1) — just read the direction right."],
            ["NPV (Net Present Value)", "Accepted if NPV > 0; between two projects pick the higher NPV. Future cash flows are discounted by (1 + discount factor)^N — like compound interest, but dividing."],
            ["ROI (Return on Investment)", "Good if greater than 0 — benefit exceeds cost."],
            ["IRR (Internal Rate of Return)", "In %, good if above the cost of capital; between two projects pick the higher IRR (a higher NPV usually means a higher IRR)."],
            ["Exam note", "These are project-selection criteria used at management level, not the PM's job — and no calculation is needed in the exam (questions just give values and ask which project is preferred). A cash-flow chart shows cumulative spending (negative outflow), cumulative income (revenue) and net cash flow (revenue − spending), with break-even where income overtakes spending."]]),
        dict(h="Risk — what it is", kind="p", body="A risk is an uncertain future event or condition that, if it occurs, has a positive OR negative impact — it may happen, it's not certain (that's what separates a risk from an impediment, which has already happened). Positive-risk examples: preparing hard for an interview raises your chances; dates left to ripen become more valuable. The PM facilitates; identifying risk is a team effort (SMEs, leaders, past PMs, surveys)."),
        dict(h="Ways to identify risk", kind="defs", rows=[
            ["Brainstorming & interviews", "Talk to people individually or as a group; do your own SWOT analysis."],
            ["Assumptions & constraints analysis", "Validate every assumption ('I assumed I could attend every weekend') — a broken assumption is a risk."],
            ["Fishbone (Ishikawa) & checklists", "Cause-and-effect diagrams and checklists of what has gone wrong before; review documents and dependencies; mine lessons learned from past projects."],
            ["Prompt list", "A structured keyword list that steers a brainstorm so it doesn't wander — the famous one is PESTEL (Political, Economic, Social, Technological, Legal, Environmental). Spend a fixed slot on each category in turn (e.g. a village protesting a polluting factory = a social risk)."],
            ["Risk breakdown structure (RBS)", "A WBS-style hierarchy for risks — building → floors → flats → rooms — breaking risk identification down level by level."],
            ["Affinity diagram", "How a distant event ripples to you — a war in the Middle East hitting Indian hotels, or US tariffs on China affecting your business."],
            ["Delphi technique", "Anonymous expert input (not one-to-one) — circulate a sheet or use anonymous votes so opinions stay confidential and no one is influenced."],
            ["FMEA & influence diagram", "FMEA (Failure Mode & Effects Analysis) asks 'what if this fails?'; an influence diagram maps connected systems and their knock-on effects (a tyre blowing on take-off can hit far more than the aircraft)."]]),
        dict(h="Risk appetite vs risk threshold", kind="defs", rows=[
            ["Risk appetite", "'Hunger' for risk — an emotional tolerance that varies by person and organisation (a conservative 150-year-old firm agonises over every small change; a well-funded, experimental young company says 'great idea, let's do it')."],
            ["Risk threshold", "That appetite converted into hard numbers — how much delay actually counts as 'late', or a tolerance band like ±0.5%. It's situational: a nuclear plant or an aircraft tolerates far less variation than a cement factory."]]),
        dict(h="Stacy matrix", kind="p", body="Categorises work on two axes — technology (certainty) and requirements (agreement). Close agreement + near-certain technology = simple, predictive (building another Burj-Khalifa-style tower in India — just needs money). As both move away from agreement and certainty it becomes complex and needs adaptive planning (moderately adaptive like Zoom/WhatsApp, which update every few months, vs highly adaptive like ChatGPT/Claude, shipping new versions every couple of weeks). Both far from agreement and certainty = chaos (Elon-Musk-style ventures: self-driving cars, reusable rockets, Starlink)."),
        dict(h="Qualitative risk analysis", kind="p", body="You can't respond to 1,000 risks, so you funnel them down. For each risk the team agrees — by consensus, not one person — a probability and an impact on a scale (1–5 or 1–10), then multiplies them to get the Risk Score / RPN (Risk Priority Number). Prioritise by taking the top 10, the top 20%, or everything above an RPN threshold; a probability–impact matrix (customised per project) shows each risk's RPN, and ties are settled by brainstorming. Crucial point most people miss: assigning numbers does NOT make this quantitative — it's still qualitative. The numbers only carry people's judgment, so risk is people-driven, not data-driven. (Exam questions may drop risk IDs into such a matrix and ask which to tackle first — highest RPN — or give least importance — lowest RPN.)"),
        dict(h="Quantitative risk analysis", kind="defs", rows=[
            ["Scope for the exam", "Low priority — no calculation is tested, it's usually done by BAs/data scientists rather than the PM, so just carry a broad idea."],
            ["Monte Carlo simulation", "Feed in many data points and get a probability distribution of outcomes (like recording thousands of two-dice throws to predict the next). Used in casinos, car design, stock buy/sell decisions and Primavera scheduling; it links to three-point estimating (covered under schedule)."],
            ["Sensitivity analysis", "The tornado diagram — shows which risks most affect cost or schedule, separating positive from negative risks against the project's duration."],
            ["Decision tree analysis", "Choose between options using Expected Monetary Value (EMV = probability × impact), summed across the branches and net of cost — e.g. luxury vs economy airline; pick the branch with the better EMV."]]),
        dict(h="Responding to threats (negative risks)", kind="defs", rows=[
            ["Avoid", "Eliminate the risk entirely — don't fly at all, or fully quarantine. The risk won't happen."],
            ["Mitigate", "Reduce the probability or impact — a mask, seatbelt or helmet (99%, never 100%)."],
            ["Transfer", "Move ownership to a third party — insurance (or a reinsurer) or a vendor. The risk still exists; only its ownership shifts."],
            ["Escalate", "Beyond your authority — hand it to senior management as a last resort (don't trouble the sponsor for small things)."],
            ["Accept", "'Do nothing' — live with unavoidable or leftover risks. The opposite of avoid: in avoid the risk won't happen, in accept it well may. (Positive risks have parallel responses: exploit, enhance, share, escalate, accept.)"]]),
        dict(h="Secondary vs residual risk", kind="defs", rows=[
            ["Secondary risk", "A NEW risk created by your own response — a painkiller's side effects, or an over-sensitive airbag harming a child. 'Comes with side effects.' Logged in the same register, noted as secondary to the original risk."],
            ["Residual risk", "The leftover risk that remains after your response — you can cut the probability (say 90% → 5%) but never fully erase it (King Parikshit; the 'world's safest' Volvo crushed by a falling steel load; catching COVID despite double masks). Both are always negative. Assign a risk owner to every response or it just sits in the register."]]),
        dict(h="Risk is mainly a predictive concern", kind="p", body="Heavy risk ceremony belongs to predictive projects. The Agile Manifesto favours individuals and interactions over processes and tools, working software over comprehensive documentation, customer collaboration over contract negotiation, and responding to change over following a plan — so agile keeps risk light and surfaces issues as impediments instead. (A risk may happen in the future; an impediment has already happened.)"),
        dict(h="Reserves — contingency vs management", kind="defs", rows=[
            ["Contingency reserve", "For KNOWN risks — each one identified in the risk register and costed. It is part of the cost baseline, the PM manages it, and it adjusts as the project progresses."],
            ["Management reserve", "For UNKNOWN risks ('only God knows' — a COVID, a flood). It sits OUTSIDE the cost baseline and needs senior/CEO approval to use."],
            ["How they stack up", "Cost baseline = WBS work-package costs + contingency reserve. Project budget = cost baseline + management reserve. (Ingersoll Rand scaled management reserve by risk: localisation 20%, new-product development 40%, innovation 60% of cost baseline — innovation, like the Bajaj CNG bike, is the riskiest.)"]]),
        dict(h="Cost of non-compliance", kind="olist", rows=[
            "Don't over-worry about compliance / legal / regulatory / standard keywords — learn them by talking to people (the PMO or governance team, which varies by company).",
            "If you're not compliant, expect: financial penalties, schedule delays, legal action, negative publicity, and loss of trust."]),
        dict(h="Cost baseline & the S-curve", kind="p", body="Predictive has three baselines — cost, schedule and scope. Build the cost baseline like this: finalise scope → WBS → estimate each work package's cost → roll it up into a planned-value table (cumulative, week by week) → plot it, and the shape is the S-curve. Actual spend is tracked against it, and an overrun near the end may draw on the management reserve. Funding itself is released phase-wise (a step curve) at gate reviews, each approving the next phase — like paying for a house in construction stages."),
        dict(h="Resource costing — predictive vs adaptive", kind="defs", rows=[
            ["Predictive", "Map specific resources (skills, schedule) to needs. 'The project is a stage — people come and go', which makes the budget harder to pin down."],
            ["Adaptive", "Use a blended rate — an average hourly rate for the ~10-person Scrum team (× hours × sprints) rather than digging into individual salaries."]]),
        dict(h="Study plan, mindset & the exam", kind="p", grp=1, body="How Vishak wants you to study, the mindset he keeps coming back to, and the pass mark."),
        dict(h="Mindset takeaways", kind="olist", rows=[
            "Project managers execute; they don't come up with the ideas.",
            "Don't trouble the sponsor for small things — escalate only when it's truly beyond your control.",
            "Be proactive, not reactive.",
            "Most projects fail over people issues, not money or technology.",
            "Watch for extreme or rigid wording in options ('must', 'always') — usually wrong.",
            "Delivering to scope isn't enough — protect the value.",
            "Tailor PMBOK; don't follow it rigidly."]),
        dict(h="On the pass mark & scoring", kind="p", body="PMI hasn't published a pass percentage, so don't chase a number — you can't tell mid-exam whether you're at 140/180. Treat each question as its own situational problem (Vishak's image: like Arjuna, focus on the eye of the bird, not the surroundings): answer it, move on. With the mindset right, his students often finish with 10–20 minutes to spare. Any specific 'pass %' you hear is a rumour."),
        dict(h="How Vishak wants you to study", kind="olist", rows=[
            "No books — don't study from the PMBOK (6th / 7th edition). Learn by listening and interacting in the sessions.",
            "Watch the Ace, Crack and Shift videos (each is long — around 5–6 hours). Method: pause, attempt the question yourself, then listen to the explanation.",
            "Apply for the exam from day one — don't wait for the course to finish.",
            "Plan about 100 hours of self-study, ramping up from week 3 (around the 19th).",
            "Protect your weekends — the course runs Saturday and Sunday; don't let New-Year travel break your momentum, or you'll be restarting in February."]),
        dict(h="A few more reminders", kind="defs", rows=[
            ["Charter checks", "Always review a charter's assumptions, constraints and dependencies."],
            ["Mindset takes time", "You won't 'get' the PMP mindset in the first class — it builds over the course."],
            ["PMP supports, it doesn't replace domain skill", "Know your own domain (construction, automobile, IT…) well; PMP supports you but won't make up for not understanding the work, or people will mislead you on what's feasible."],
            ["'Jellyfish'", "The batch's polite signal (a euphemism) that a discussion has drifted off-topic and should move on."]]),
        dict(h="On AI and the PMP", kind="p", body="Vishak's take: tools come and go, but people and process come first — project management hasn't fundamentally changed since the Egyptians built the pyramids. AI only plays a role in the middle; how you prompt it and how you interpret its output are what matter. He doesn't rate PMI's CPMAI course (it keeps changing) — instead, use ChatGPT or Claude directly to automate repetitive work. In an interview, say tools come and go and that you're a quick, enthusiastic learner."),
        dict(h="Application & interview tips", kind="olist", rows=[
            "Draft your exam application in your own words first (put in 20+ minutes of real effort), then use ChatGPT or Claude to expand it into a PMBOK/PMI-aligned write-up — paste it into Word, tweak, and upload.",
            "Watch the application-process video fully (don't fast-forward) before you draft.",
            "For interviews, frame your past work as project stories — even if your title was business analyst or operations manager — and keep your CV updated.",
            "Treat interviews as a performance; lead with 'I'm a quick learner', not 'I'm not into projects.'"]),
    ]))
order = ["repo", "staragile", "d-notebook", "evm", "mind", "hoover", "golden-circle", "cheat-sheet"]
files.sort(key=lambda f: order.index(f["id"]))
for _f in files:
    if _f.get("id") == "d-notebook":
        _f["sections"] = [x for x in _f["sections"] if not str(x.get("h","")).startswith(("ACE 60-question video", "ACE — questions you missed", "Mock 1 — your notes", "Crack — lessons", "Shift — lessons"))]
        _f["summary"] = re.sub(r",? your ACE score log \(\d+/\d+\) with the annotated misses", ", the ACE questions you missed", _f.get("summary",""))
# strip ".xlsx" (and file-name underscores) from quiz names and descriptions
def _clean(t):
    if not isinstance(t, str) or ".xlsx" not in t.lower(): return t
    t = re.sub(r"\.xlsx", "", t, flags=re.I)
    return t.replace("_", " ").strip()
for z in quizzes:
    for k in ("name", "summary", "origin", "description"):
        if k in z: z[k] = _clean(z[k])
for f in files:
    if isinstance(f, dict):
        for k in ("name", "title", "summary", "description"):
            if k in f: f[k] = _clean(f[k])
json.dump(dict(updated=src["updated"], quizzes=quizzes, files=files), open(sys.argv[2], "w"), ensure_ascii=False, separators=(",", ":"))
print(len(quizzes), "quizzes,", sum(q["count"] for q in quizzes), "questions;", len(files), "study files")
for q in quizzes: print(" ", q["id"], q["count"], "|", q["summary"][:90])
