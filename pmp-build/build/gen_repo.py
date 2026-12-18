import json, re, sys
sys.path.insert(0, "/home/claude/build")
from gen_drive import classify
TODAY = "2026-12-06"
R = "repo"; RN = "Visakh's PMP Contents & Recordings Repository"
d = json.load(open("/home/claude/build/repo_paras.json"))
P = d["paras"]
ITEMS, SOURCES = [], []
CONCEPT = set(range(13, 33)) | {69, 70, 71} | set(range(93, 96)) | set(range(98, 102)) | set(range(117, 121)) | set(range(126, 129)) | set(range(133, 140)) | {0}
ANS = re.compile(r"Correct Answer|^Solution\s*:|correct answer is|^Ans\s*:|^Answer\s*:|^Option [A-E] is|^A- Adaptive|^The risk is a type|^B\. Email, call|^B\. Add the activist|^B\. Meet with the team members and developer|^D\. US\$20,000 profit The|^Answer\s*:\s*1 iteration", re.I | re.M)
EXPL = re.compile(r"^(\(Pessimistic|= |5 months|So\.|There is nothing called|Explanation|In summary|According|Given that|In general|pmi say|Keyword|Other team|The PM|This phrase|Organizing|When team|By involving|The other|As a project manager, it is|The project manager should|In this scenario|In a remote|A PM should|As the|Go by Sun|The risk is|Option|Reason|1\. Deploy|2\. Confirm|The team member himself|Correct Match|A\. Provide training|B\. Promote|C\. Share|D\. Submit|E\. Schedule)", re.I)
blocks, cur, answered = [], [], False
UNITS = []
for i, p in enumerate(P):
    for ln in p.split("\n"):
        UNITS.append((i, ln))
seen_front = set()
for i, p in UNITS:
    if i in CONCEPT:
        if cur: blocks.append(cur); cur, answered = [], False
        continue
    p = p.strip()
    if not p or re.fullmatch(r"\|?\s*", p): continue
    starts_q = len(p) > 55 and not ANS.search(p[:40]) and not EXPL.match(p) and not re.match(r"^[A-E1-5][\.\)]\s", p)
    if answered and starts_q:
        blocks.append(cur); cur, answered = [], False
    cur.append(p)
    if ANS.search(p): answered = True
if cur: blocks.append(cur)

def clean(t):
    t = re.sub(r"\[(https?://[^\]]+)\]\((https?://[^)]+)\)", r"\2", t)
    t = t.replace(" | ", "\n").replace("|", "").strip()
    return re.sub(r"\n{3,}", "\n\n", t)

n = 0
for b in blocks:
    txt = "\n\n".join(clean(x) for x in b)
    if not ANS.search(txt) or len(txt) < 80: continue
    # split front/back at first answer marker paragraph
    STRONG = re.compile(r"Correct Answer|^Solution\s*:|correct answer is|^Ans\s*:|^Answer\s*:|^Option [A-E] is|^The risk is|^A- Adaptive|^D\. US\$20,000 profit The", re.I)
    ks = [i for i, x in enumerate(b) if STRONG.search(x)]
    k = ks[0] if ks else [i for i, x in enumerate(b) if ANS.search(x)][-1]
    front = "\n".join(clean(x) for x in b[:k])
    back = "\n".join(clean(x) for x in b[k:])
    if len(front) < 40 or front[:60] in seen_front: continue
    seen_front.add(front[:60])
    n += 1
    if "There are 10 Stakeholders" in front:
        a, _, rest = front.partition("A key project stakeholder")
        ITEMS.append(dict(id="rp-comm", kind="card", title="Communication channels after a team merge", task="P8", src=R, source=RN, added=TODAY,
            front=clean(a) + "\n(The doc gives no answer key.)", back="People after the change: 10 − 2 + 15 = 23.\nChannels = n(n − 1) ÷ 2 = 23 × 22 ÷ 2 = 253."))
        front = "A key project stakeholder" + rest
    fl = "picture" if re.search(r"shown below|chart for|image|grid\)|drag", front, re.I) else None
    it = dict(id=f"rp-q{n:02d}", kind="card", title=f"Discussed question {n}", front=front, back=back, task=classify(front, back), auto=True,
              src=R, source=RN, added=TODAY)
    if fl: it["flag"] = "This one relied on a chart or drag-and-drop image in the doc that can't be shown here — open the doc to see it."
    ITEMS.append(it)

C = lambda **k: ITEMS.append(dict(src=R, source=RN, added=TODAY, **k))
C(id="rp-bdd", kind="term", title="BDD vs TDD vs CI/CD", task="PR7",
  body="BDD (behaviour-driven development): user-centric. Developers, testers and business people describe how the system should behave in plain-language scenarios, which then drive automated tests.\n\nTDD (test-driven development): developer-centric. Write a small failing test first, then the code to pass it — keeps code correct and safe to change.\n\nCI/CD: automated pipeline that integrates code changes often and ships them quickly, with continuous testing and build/deploy automation — fewer integration problems, faster feedback.")
C(id="rp-wsjf", kind="formula", title="WSJF — Weighted Shortest Job First", task="PR3", priority="high",
  formula="WSJF = Cost of delay ÷ Job duration (size)\nCost of delay = business value + time criticality + risk reduction / opportunity enablement",
  body="Do the highest WSJF first.\n\nExample from the doc: A = 10,000/month ÷ 2 = 5,000 · B = 5,000/month ÷ 1 = 5,000 · C = 2,000/month ÷ 3 ≈ 667. A and B tie on score; the doc picks B as the shorter job.\n\nSame idea without money: pick the task with the highest business value ÷ effort (8 units / 2 weeks beats 8 / 4).")
C(id="rp-ei", kind="term", title="Emotional intelligence — the four quadrants", task="P3", priority="high",
  body="Self-awareness → recognising your own emotions and their impact (e.g. a leader who doesn't realise they keep interrupting).\nSelf-management → regulating your own reactions (e.g. using stress techniques under deadline pressure).\nSocial awareness → reading others' emotions (e.g. noticing a team member's workload complaints are hurting morale).\nRelationship management → acting on that to manage interactions, coach and resolve conflict — usually the step after awareness.")
C(id="rp-lead", kind="term", title="Leadership styles", task="P3",
  body="Laissez-faire → hands-off; team sets its own goals.\nTransactional → goals, feedback and rewards for results.\nServant → puts the team first: growth, autonomy, removing obstacles (the style agile favours).\nTransformational → inspires, encourages innovation, individual consideration.\nCharismatic → high energy and conviction.\nInteractional → a mix of transactional, transformational and charismatic.")
C(id="rp-behav", kind="term", title="Schedule behaviours that waste float", task="PR8",
  body="Student syndrome → starting at the last possible moment.\nParkinson's law → work expands to fill the time allowed.\nSandbagging → holding finished work until the due date.\nDropped baton → time gained early is lost because the next activity's resources aren't ready.\nSelf-protection → not reporting early finishes for fear of tighter estimates next time.")
C(id="rp-riskp", kind="term", title="Risk parameters beyond probability and impact", task="BE5",
  body="Strategic impact (effect beyond the project) · Manageability · Detectability · Urgency (time window to respond) · Proximity (how soon it could hit) · Dormancy (time between occurring and being noticed) · Controllability · Connectivity (links to other risks) · Propinquity (how important stakeholders perceive it to be).")
C(id="rp-tcpi", kind="formula", title="TCPI worked example from the doc", task="PR6",
  formula="TCPI = (BAC − EV) ÷ (EAC − AC)",
  body="BAC 4,500,000 · 45% complete → EV 2,025,000 · AC 2,073,654\nCPI = 2,025,000 ÷ 2,073,654 ≈ 0.98 → EAC = BAC ÷ CPI ≈ 4,608,120\nTCPI (to EAC) = 2,475,000 ÷ 2,534,466 ≈ 0.98 — the same as CPI, as expected when the target is the trend-based EAC.")
C(id="rp-idiq", kind="term", title="IDIQ contracts", task="PR5",
  body="Indefinite Delivery Indefinite Quantity: an indefinite quantity of goods or services over a fixed period, ordered as needed. Useful when the exact amount of work isn't known up front. Named in PMBOK 7 (not in PMBOK 6).")
C(id="rp-bsc", kind="term", title="Balanced scorecard and KPIs", task="BE1",
  body="Kaplan and Norton (1992) added three views to financial results: customer, internal business processes, and learning & growth. Each view carries a handful of KPIs. A project usually feeds just one of these areas of organisational performance.")
C(id="rp-roles", kind="card", title="Scrum roles drag-and-drop", task="P3", front="Match: Scrum master / Product owner → 'Servant leader' and 'Continuously analyses the business environment'.",
  back="Scrum master → servant leader.\nProduct owner → continuously analyses the business environment (owns and orders the backlog for value).")
C(id="rp-links", kind="link", title="Recordings, playlists and folders", dom="general", priority="high",
  body="Videos and folders listed at the top of the repository doc. Open in YouTube or Drive.",
  links=[
   {"label": "How to apply for PMP — application process", "url": "https://youtu.be/s3BHwpyY3L4"},
   {"label": "Playlist to watch before the mock quizzes", "url": "https://youtube.com/playlist?list=PLG3Q1VZCNak0NwnLXwFdVKdfzGXygJo9c"},
   {"label": "Complete playlist", "url": "https://www.youtube.com/playlist?list=PLG3Q1VZCNak0rnwlmfYRyioq-MpsSgquN"},
   {"label": "ACE — 60 must-know questions (watch first)", "url": "https://youtu.be/6OTxjjhxqKE"},
   {"label": "Crack — Sheet 1, 60 questions explained", "url": "https://youtu.be/wDK3-P1oYLs"},
   {"label": "Sheet 2 · Q1–30", "url": "https://youtu.be/X4MMWXhMgf8"}, {"label": "Sheet 2 · Q31–50", "url": "https://youtu.be/vVC6yzsJQy8"},
   {"label": "Sheet 2 · Q51–85", "url": "https://youtu.be/MUuLktKLeRU"}, {"label": "Sheet 2 · Q86–135", "url": "https://youtu.be/3y5zSn_sTj4"},
   {"label": "Sheet 3 · Q1–10", "url": "https://youtu.be/9xbuUC45CYw"}, {"label": "Sheet 3 · Q11–50", "url": "https://youtu.be/95H4iqAusbA"},
   {"label": "Sheet 3 · Q51–90", "url": "https://youtu.be/7vri8xadx6A"}, {"label": "Sheet 3 · Q91–120", "url": "https://youtu.be/M1lDuw_O17c"},
   {"label": "Sheet 4 · Q1–30", "url": "https://youtu.be/8JrjhZtafPg"}, {"label": "Sheet 4 · Q31–55", "url": "https://youtu.be/PWAMifcdmLY"},
   {"label": "Sheet 4 · Q56–61", "url": "https://youtu.be/Xxse7YbAT-k"}, {"label": "Sheet 4 · Q62–75", "url": "https://youtu.be/QTcbUfwk3cM"},
   {"label": "Sheet 4 · Q76–90", "url": "https://youtu.be/fsyLZPxBkUA"},
   {"label": "Most Important Quiz 180 · Q1–33 + Mock 2 Q1–37", "url": "https://youtu.be/XTuUvs7q0m0"},
   {"label": "Most Important Quiz 180 · Q93 down to 34", "url": "https://youtu.be/vXTEwKdjDHo"},
   {"label": "Most Important Quiz 180 · Q51–90 + Mock 5 Q1–20", "url": "https://youtu.be/0-Qm69mTFmo"},
   {"label": "Most Important Quiz 180 · Q21–35", "url": "https://youtu.be/gJHXSFuuvqc"},
   {"label": "Most Important Quiz 180 · Q180 down to 159", "url": "https://youtu.be/i-nTGKbjL80"},
   {"label": "Most Important Quiz 180 · Q158–139", "url": "https://youtu.be/rRakplKDxBg"},
   {"label": "Most Important Quiz 180 · Q138–122", "url": "https://youtu.be/NbBG0503VmQ"},
   {"label": "Most Important Quiz 180 · Q121–101", "url": "https://youtu.be/wJvX5C48Vek"},
   {"label": "Most Important Quiz 180 · Q53–84", "url": "https://youtu.be/97JVo9vqJs8"},
   {"label": "Most Important Quiz 180 · Q85–110 and Q1–28", "url": "https://youtu.be/aPx55Oi9LJE"},
   {"label": "Mock 1 · Q1–16", "url": "https://youtu.be/-fsPpkTGf_s"}, {"label": "Mock 1 · Q17–60", "url": "https://youtu.be/itueZ3t38Rw"},
   {"label": "Mock 2 · Q1–20", "url": "https://youtu.be/mJPJV26ABeU"}, {"label": "Mock 2 · Q20–60", "url": "https://youtu.be/Ph_gLcKPZRY"},
   {"label": "Mock 3 · Q1–50", "url": "https://youtu.be/RdsSNFWALvw"},
   {"label": "Mock 4 · Q1–40", "url": "https://youtu.be/ke145zt3NxY"}, {"label": "Mock 4 · Q60 down to 41", "url": "https://youtu.be/sP1h-95GYeA"},
   {"label": "Mock 5 · up to Q12", "url": "https://youtu.be/kqiFYjMUnQ4"}, {"label": "Mock 5 · Q13–30", "url": "https://youtu.be/q4GCvpC9EcE"},
   {"label": "Mock 5 · Q31–54", "url": "https://youtu.be/p43ej1Ku8PI"}, {"label": "Mock 5 · Q21–60", "url": "https://youtu.be/10ammkdOHCM"},
   {"label": "Mock 6 · Q1–17", "url": "https://youtu.be/ua_MGSetev0"}, {"label": "Mock 6 · Q18–30", "url": "https://youtu.be/oWJnKkq_XpY"},
   {"label": "Mock 6 · Q31–60", "url": "https://youtu.be/y-uB9vC-68w"},
   {"label": "All presentations (Drive folder)", "url": "https://drive.google.com/drive/folders/1PvjW8lYyLNPrnMQx8juzXXz7Qf1jreoK"},
   {"label": "All mock quizzes (Drive folder)", "url": "https://drive.google.com/drive/folders/13QBYtFE6UiFGCgBDK3a-FSoLiuWW0oAh"},
   {"label": "PMI article: technical debt and refactoring", "url": "https://www.pmi.org/disciplined-agile/agile/technicaldebt"},
   {"label": "PMI article: emotional intelligence", "url": "https://www.pmi.org/learning/library/emotional-intelligence-develop-abilities-skills-6628"},
  ])
SOURCES.append(dict(id=R, name="Visakh's PMP Contents & Recordings Repository (Google Doc)", added=TODAY, kind="Resource doc", group="Class material",
  origin="Uploaded + Google Docs", url="https://docs.google.com/document/d/1XJv2O1qqh9Soq25jkR2fiBt_lIKf3L8B0NtHTG4TRnI/edit",
  summary=f"One links card with every recording and folder (by sheet and mock quiz), {n} 'recently asked' questions as flashcards with the doc's answers, and 10 concept cards rewritten short (WSJF, EI quadrants, leadership styles, BDD/TDD, risk parameters, schedule behaviours, IDIQ, balanced scorecard, TCPI)."))
if __name__ == "__main__":
    for it in ITEMS[:n]: print(it["id"], it["task"], "|", it["front"][:90].replace("\n", " "), "||", it["back"][:70].replace("\n", " "))
    print(n, "cards")
