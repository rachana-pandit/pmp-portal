"""Builds items + sources for the Drive folder, the notebook sheet, the slides and the repository doc.
Imported by gen.py: exposes ITEMS, SOURCES."""
import json, re, openpyxl
TODAY = "2026-12-06"
D = "/home/claude/drive/"
raw = json.load(open("/home/claude/build/drive_raw.json"))
ITEMS, SOURCES = [], []

# ---------------- task classifier ----------------
KW = {
 "P1": r"\bvision\b|shared goal|common goal|\bmission\b|north star|purpose of the project",
 "P2": r"conflict|disagree|argu(e|ment)|dispute|tension|clash|friction|confront",
 "P3": r"servant|self-organi|coach|mentor|morale|motivat|empower|ground rules|team charter|emotional intelligence|team member[s]? (is|are) (not|under)|underperform|recogni[sz]|reward|team-building|team building|onboard|psychological safety|leadership style",
 "P4": r"stakeholder register|identify (the |new )?stakeholder|new stakeholder|power/interest|power-interest|power/influence|stakeholder engagement|stakeholder analysis|raci|engagement assessment",
 "P5": r"expectation|steering committee|competing (priorities|demands)|align(ing)? (the )?stakeholders|different priorities",
 "P6": r"customer feedback|client (request|feedback|complain)|customer (complain|satisf|request)|unhappy|dissatisf|demo to|sprint review",
 "P7": r"knowledge|lessons learned|tacit|explicit|knowledge transfer|documentation for future",
 "P8": r"communicat|report(s|ing)?\b|status (update|report|meeting)|newsletter|email|information radiator|language|time zone|remote team|distributed",
 "PR1": r"project management plan|development approach|delivery approach|predictive, hybrid|hybrid approach|adaptive approach|tailor|methodolog|life ?cycle|suitability filter|charter",
 "PR2": r"scope|requirement|\bwbs\b|work breakdown|backlog refinement|user stor|acceptance criteria|definition of done|\bdod\b|gold plating|scope creep",
 "PR3": r"\bvalue\b|\bmvp\b|minimum viable|benefit|business case|\broi\b|outcome|prioriti[sz]|wsjf|moscow|incremental delivery|early delivery",
 "PR4": r"resource|staff|allocat|availability|functional manager|skill|capacity|overallocat|leveling|smoothing|team size",
 "PR5": r"vendor|supplier|contract|procure|subcontract|seller|\bbid\b|\brfp\b|\brfq\b|purchase|third.party|outsourc",
 "PR6": r"budget|\bcost\b|costs|\bcpi\b|\beac\b|\betc\b|\bbac\b|earned value|funding|financ|reserve|cash|expense|capital",
 "PR7": r"quality|defect|\btest|audit|control chart|inspect|\bbug|pareto|fishbone|ishikawa|run chart|checklist|tolerance",
 "PR8": r"schedul|critical path|duration|milestone|delay|\bfloat\b|estimat|velocity|sprint planning|crash|fast.?track|deadline|behind schedule|\bspi\b",
 "PR9": r"burn.?down|burn.?up|progress|\bkpi|metric|dashboard|status of the project|performance (report|measure)|variance|cumulative flow|tracking",
 "PR10": r"closure|clos(e|ing) (the )?(project|phase|out)|handover|hand over|transition to operations|final (acceptance|deliverable)|release the (project )?team|sign.?off",
 "BE1": r"governance|\bpmo\b|project management office|policy|policies|approval authority|organizational process asset|escalation path|decision.making authority",
 "BE2": r"complian|regulat|legal|\blaw|sustainab|environmental|safety|ethic|code of (ethics|conduct)|privacy|gdpr|data protection|licen[cs]",
 "BE3": r"change request|change control|\bccb\b|baseline|change log|integrated change|scope change|change management plan",
 "BE4": r"impediment|blocker|blocked|issue log|\bissue\b|issues|obstacle|bottleneck",
 "BE5": r"\brisk|uncertain|contingency|threat|opportunit|monte carlo|probability|risk register|mitigat|risk appetite|risk threshold",
 "BE6": r"retrospective|continuous improvement|root cause|process improvement|kaizen|improve the process|inspect and adapt|lessons",
 "BE7": r"organizational change|transformation|culture|adopt|resist|merger|acquisition|readiness|change management(?! plan)|transition to agile",
 "BE8": r"market|competitor|economic|tariff|political|external|currency|exchange rate|inflation|industry trend|geopolit|new legislation",
}
KW = {k: re.compile(v, re.I) for k, v in KW.items()}
DOMAIN_TASKS = {"people": [f"P{i}" for i in range(1, 9)], "process": [f"PR{i}" for i in range(1, 11)], "business": [f"BE{i}" for i in range(1, 9)]}
ALL = sum(DOMAIN_TASKS.values(), [])

def classify(stem, correct="", why="", allowed=None, default=None):
    allowed = allowed or ALL
    q = stem.split("\n")[-1] if "\n" in stem else stem  # the actual ask
    score = {}
    for t in allowed:
        s = 3 * len(KW[t].findall(stem)) + 2 * len(KW[t].findall(correct)) + 1 * len(KW[t].findall(why[:600])) + 2 * len(KW[t].findall(q))
        if s: score[t] = s
    if not score: return default
    return max(score, key=lambda t: (score[t], -allowed.index(t)))

def approach(text, kind):
    if kind == "agile": return "Agile"
    a = len(re.findall(r"\bagile|scrum|sprint|backlog|iteration|kanban|product owner|velocity|story point|retrospective|standup|stand-up", text, re.I))
    p = len(re.findall(r"predictive|waterfall|\bccb\b|change control board|critical path|\bwbs\b|work breakdown|baseline|gantt", text, re.I))
    if a and p: return "Hybrid"
    return "Agile" if a else "Predictive" if p else None

def tidy_why(w):
    w = re.sub(r"\n{3,}", "\n\n", w.strip())
    return w.replace("\n\nThe other options are incorrect.\n\n", "\n\nWhy not the others:\n").replace("The other options are incorrect.", "Why not the others:")

# special fixes
FIX = {
 ("people_p2", 24): dict(stem="A project manager is working on an internal project and notices that the visions and goals of other department leaders are not clear. This creates confusion and ambiguity within the project team, and it is becoming difficult to distinguish between the wishlist and in-scope items.\n\nWhich document should the project manager review to clarify this situation?",
                          options=["Communication plan", "Project charter", "Risk register", "Stakeholder engagement plan"], letters=["B"]),
 ("hard_101-120", 104): dict(options=["Implement a detailed timeline with key milestones and delivery dates", "Utilize progressive elaboration and flexible planning techniques", "Adopt iterative planning with regular evaluation and adjustments", "Use detailed estimation methods derived from a comprehensive work breakdown structure (WBS)"], letters=["B", "C"],
                             note="The source lists these as A, B, D, E (there's no C). Relabelled here A–D; the keyed answer is B and D in the original numbering."),
}
GROUP = {"people": "Domain question banks", "process": "Domain question banks", "business": "Domain question banks", "quality": "Topic question banks", "risk": "Topic question banks",
         "agile": "Agile question bank", "hard": "Hard question series"}
DOM_OF = {"people": "people", "process": "process", "business": "business", "quality": None, "risk": None, "agile": None, "hard": None}
FILES = {"people_p2": "People Domain-PMBOK 8-Part 02.xlsx", "people_p3": "People Domain-PMBOK 8-Part 03.xlsx", "people_p4": "People Domain-PMBOK 8-Part 04.xlsx",
 "mentor": "Mentor and Collaborate With Stakeholders.xlsx", "process_p1": "Process Domain-PMBOK 8-Part 01.xlsx", "process_p2": "Process Domain-PMBOK 8-Part 02.xlsx",
 "process_p3": "Process Domain-PMBOK 8-80 Part 03.xlsx", "quality": "Plan and Manage Quality of Product and Deliverables.xlsx", "business_p1": "Bussiness Domain-PMBOK 8-Part 01.xlsx",
 "business_p2": "Bussiness Domain-PMBOK 8-Part 02.xlsx", "risk": "Assess and Manage Risk with Answers and Explanation.xlsx", "agile_21-40": "100 Agile Questions with Answers 21-40.xlsx",
 "agile_41-60": "100 Agile Questions 41-60 with Answers.xlsx", "agile_61-80": "100 Agile Questions Series 61-80.xlsx", "agile_81-100": "100 Agile Questions -Qn 81-100.xlsx",
 "hard_1-50": "Hard Questions 1-50 Part 1 & 2.xlsx", "hard_51-70": "Hard Questions 51-70.xlsx", "hard_71-100": "Hard Questions Part 4 71-100 xlsx.xlsx", "hard_101-120": "Hard Questions 101-120 with Answers.xlsx"}

for fid, v in raw.items():
    kind = v["kind"]; sid = "d-" + fid
    allowed = DOMAIN_TASKS.get(kind)
    taskcount = {}
    for q in v["qs"]:
        q = dict(q); fx = FIX.get((fid, q["n"]))
        note = None
        if fx: note = fx.pop("note", None); q.update(fx)
        opts, letters = q["options"], q["letters"]
        ans = [ord(l) - 65 for l in letters]
        correct = " ".join(opts[i] for i in ans if i < len(opts))
        why = tidy_why(q["why"])
        why = re.sub(r"^\s*[A-E]\s*[\.:]\s*[^\n]*\n+", "", why) if why.startswith(tuple("ABCDE")) and len(ans) == 1 else why
        if kind == "quality": task = "PR7"
        elif kind == "risk": task = "BE5"
        else: task = classify(q["stem"], correct, why, allowed, default=None)
        it = dict(id=f"{fid}-{q['n']}", kind="question", title=f"Q{q['n']}", stem=q["stem"], options=opts,
                  answer=ans if len(ans) > 1 else ans[0], why=why or "Answer key only — this file has no written explanation.",
                  task=task, src=sid, source=v["name"], auto=True, added=TODAY)
        if len(ans) > 1: it["multi"] = len(ans)
        ap = approach(q["stem"] + " " + " ".join(opts), kind)
        if ap: it["approach"] = ap
        if note: it["flag"] = note
        if not task:
            del it["task"]; it["dom"] = DOM_OF[kind] or "general"
        ITEMS.append(it); taskcount[task or "unsorted"] = taskcount.get(task or "unsorted", 0) + 1
    top = sorted(taskcount.items(), key=lambda x: -x[1])[:3]
    nums = [q["n"] for q in v["qs"]]
    expl = "with answers and explanations" if not all(len(q["why"]) < 20 for q in v["qs"]) else "with an answer key (no written explanations)"
    SOURCES.append(dict(id=sid, name=FILES[fid], added=TODAY, kind="Question bank", group=GROUP[kind], origin="Google Drive · Study_group",
        url=f"https://drive.google.com/file/d/{v['drive']}/view",
        summary=f"{len(nums)} questions (Q{min(nums)}–Q{max(nums)}) {expl}. Most common tasks: " + ", ".join(f"{t} ({n})" for t, n in top if t != "unsorted") + "."))

# ---------------- personal notebook (Ace Crack Shift) ----------------
wb = openpyxl.load_workbook(D + "acecrack.xlsx", data_only=True)
S = "d-notebook"; SN = "Ace Crack Shift PmP - Visakh (your notebook)"
def nadd(**k):
    if not k.get("task"): k.pop("task", None); k["dom"] = k.get("dom") or "general"
    if not k.get("dom"): k.pop("dom", None)
    k.setdefault("added", TODAY); k.setdefault("src", S); k.setdefault("source", SN); ITEMS.append(k)
mind = [(str(r[1]).strip()) for r in wb["Mindset"].iter_rows(min_row=2, values_only=True) if r[1]]
MT = {1:None,2:"P3",3:"P3",4:"BE4",5:"BE3",6:None,7:"P1",8:None,9:"P3",10:None,11:"PR3",12:None,13:"P2",14:None,15:"PR3",16:"P8",17:"BE2",18:"PR10",19:"BE6",20:"P2"}
for i, m in enumerate(mind, 1):
    it = dict(id=f"nb-mind{i:02d}", kind="note", title=f"Mindset #{i}", body=m, priority="high", tag="Mindset")
    if MT.get(i): it["task"] = MT[i]
    else: it["dom"] = "general"
    nadd(**it)
def lessons(sheet, prefix, label, cols):
    ws = wb[sheet]; topic = None; n = 0
    for r in ws.iter_rows(min_row=1, values_only=True):
        r = list(r) + [None]*5
        if cols == "crack": t, qn, a, text = r[0], r[1], r[2], r[3]
        else: t, qn, a, text = None, r[0], r[1], r[2]
        if t: topic = str(t).strip()
        if not text or not qn or not str(qn).replace(".", "").strip().isdigit(): continue
        qn = int(float(qn)); n += 1
        text = str(text).strip()
        nadd(id=f"nb-{prefix}{qn:03d}", kind="note", title=f"{label} Q{qn} — answer {str(a or '').strip()}", body=text,
             task=classify(text), auto=True, tag=label)
    return n
nc = lessons("Crack", "crack", "Crack", "crack")
ns = lessons("Shift", "shift", "Shift", "shift")
# ACE log
ace = [r for r in wb["ACE"].iter_rows(min_row=2, values_only=True) if r[0] is not None and str(r[0]).replace(".", "").isdigit()]
right = sum(1 for r in ace if str(r[3]).strip().lower() == "right"); wrong = sum(1 for r in ace if str(r[3]).strip().lower() == "wrong")
nadd(id="nb-ace", kind="note", title=f"ACE 60-question video — your score {right}/{right + wrong}", dom="general", priority="high", tag="Score log",
     body=f"From your ACE sheet: {right} right, {wrong} wrong out of {right + wrong} logged answers.\n\nThe misses you annotated are listed as separate cards below, with what the question was really testing.")
for r in ace:
    qn, mine, corr, rw, focus, just = (list(r) + [None]*6)[:6]
    if str(rw).strip().lower() != "wrong": continue
    qn = int(float(qn)); body = f"You chose {str(mine or '?').strip()}, correct was {str(corr or '?').strip() if corr else '(not recorded)'}."
    if focus: body += f"\n\nWhat it tested: {str(focus).strip()}"
    if just: body += f"\nWhy: {str(just).strip()}"
    nadd(id=f"nb-ace{qn:02d}", kind="note", title=f"ACE Q{qn} — missed", body=body, tag="Missed", task=classify(f"{focus or ''} {just or ''}") if (focus or just) else None, dom=None if (focus or just) else "general")
# Mock sheet notes
for r in wb["Mock"].iter_rows(values_only=True):
    if r[0] and str(r[0]).replace(".", "").isdigit() and r[1]:
        t = str(r[1]).strip(); qn = int(float(r[0]))
        nadd(id=f"nb-mock{qn:02d}", kind="note", title=f"Mock 1 Q{qn} — your note", body=t, task=classify(t), auto=True, tag="Mock note")
# Notes sheet: group rows under headings
cur, buf, groups = None, [], []
for r in wb["Notes"].iter_rows(values_only=True):
    if r[0]:
        if cur: groups.append((cur, buf))
        cur, buf = str(r[0]).strip(), []
    if r[1]: buf.append(str(r[1]).strip())
if cur: groups.append((cur, buf))
for i, (h, b) in enumerate(groups):
    nadd(id=f"nb-term{i+1}", kind="term", title=h, body="\n\n".join(b), task="PR8")
SOURCES.append(dict(id=S, name="Ace Crack Shift PmP - Visakh (Google Sheet)", added=TODAY, kind="Your notebook", group="Your notes", origin="Google Drive · Study_group",
    url="https://docs.google.com/spreadsheets/d/16nINsegKIoZpS8WA5ZLsW_BjeCFeiULCbuwkq0CIHxI/edit",
    summary=f"Your own study log. {len(mind)} mindset rules, {nc} 'Crack' lessons and {ns} 'Shift' lessons (one card each), your ACE score log ({right}/{right+wrong}) with the annotated misses, mock notes, and your fast-tracking vs crashing notes."))

# ---------------- classroom slides ----------------
SL = "d-slides"
ITEMS.extend([
 dict(id="sl-est", kind="note", title="Estimating techniques — one line each", task="PR8", src=SL, source="classroom slides", added=TODAY,
      body="Analogous → use a similar past project\nParametric → rate × quantity\nBottom-up → estimate each task, then add up\nThree-point → optimistic, most likely, pessimistic\n\nFunction point analysis isn't itself a parametric model — it sizes the software first (e.g. 500 function points), and that size is then fed into a parametric formula such as hours per function point."),
 dict(id="sl-res", kind="note", title="Resource leveling vs smoothing", task="PR4", src=SL, source="classroom slides", added=TODAY, priority="high",
      body="Leveling → resources unavailable or over-allocated; dates may move and the critical path CAN change.\nSmoothing → uses only free/total float; the critical path does NOT change."),
 dict(id="sl-comp", kind="note", title="Schedule compression", task="PR8", src=SL, source="classroom slides", added=TODAY, priority="high",
      body="Schedule compression = shorten the schedule without changing scope.\nFast tracking → do activities in parallel (adds risk and rework).\nCrashing → add resources or overtime to finish earlier (adds cost)."),
])
SOURCES.append(dict(id=SL, name="classroom slides (Google Slides)", added=TODAY, kind="Slides", group="Class material", origin="Google Drive · Study_group",
    url="https://docs.google.com/presentation/d/1whqJoBOxAM1ZDnSfpApIFrizkysyFkAnz5NWNlUjLQ8/edit",
    summary="Days 1–6 of class. Almost every slide is an image, so only one text slide could be read: estimating techniques, leveling vs smoothing, and schedule compression — split into 3 cards. Open the deck for the rest."))
