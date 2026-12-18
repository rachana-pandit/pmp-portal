import json, re, sys
import openpyxl

UP = "/mnt/user-data/uploads/"
F1 = UP + "e726b15c-Mock_Test_01-PMBOK_08-Part_01.xlsx"
F3 = UP + "23d8e6b7-Mock_Test_01-PMBOK_08-Part_03.xlsx"
TODAY = "2026-12-06"
items, sources = [], []

def add(**k):
    k.setdefault("added", TODAY)
    items.append(k)

# ---------- Mock tests ----------
TASK = {1:"BE5",2:"BE5",3:"BE4",4:"PR7",5:"P7",6:"BE7",7:"BE7",8:"BE8",9:"PR9",10:"PR6",
        11:"PR4",12:"PR9",13:"PR6",14:"PR1",15:"PR3",16:"P7",17:"P4",18:"PR1",19:"PR10",20:"PR10",
        41:"P5",42:"BE3",43:"P3",44:"BE2",45:"BE5",46:"BE2",47:"PR1",48:"P1",49:"P8",50:"P1",
        51:"BE5",52:"P8",53:"PR7",54:"P7",55:"P7",56:"PR4",57:"PR1",58:"PR2",59:"BE8",60:"PR6"}
APPROACH = {9:"Agile",12:"Agile",20:"Agile",43:"Agile",57:"Agile",10:"Predictive",18:"Predictive",42:"Predictive"}
TOPIC = {1:"Resilience",2:"Union safety concerns",3:"IT security concern",4:"Audits and checklists",5:"Knowledge transfer in a merger",
 6:"Merging two cultures",7:"Outcomes vs company values",8:"Foreign investment interest",9:"Reading a burndown chart",10:"Cost variance",
 11:"Competing for resources",12:"SPI with story points",13:"Currency risk",14:"Choosing a delivery approach",15:"Value over output",
 16:"Capturing tacit knowledge",17:"RACI — where's the customer?",18:"Integrating the plans",19:"Closing with a disputed feature",20:"Is the phase done?",
 41:"Aligning executive expectations",42:"Unforeseen factors after baseline",43:"Sprint falling behind",44:"Sustainability as a constraint",
 45:"Complex, uncertain requirements",46:"Many compliance categories",47:"Over-sized risk plan",48:"Selling renewable resources",
 49:"Multicultural communication",50:"Staying on brand vision",51:"Risk knowledge classes",52:"Raw data vs reports",53:"Finding the cause of defects",
 54:"Senior + junior knowledge",55:"New team, old app",56:"Shrinking an effort estimate",57:"Arguing for adaptive",58:"Client rejects a passed module",
 59:"Tariffs: risk to issue",60:"Capex vs opex dispute"}
FLAG = {13:"Heads-up: the answer key says D (absorb it all in contingency). Many PMP trainers would pick A (hedging with finance experts) as the more PMI-aligned response — check this one with your instructor."}

SPECIAL = {
 9: dict(stem="The team tracks story points on a burndown chart over the past year.\n\nChart data (story points remaining):\nExpected: falls steadily from 33 in January to 3 in November and 0 in December.\nActual: Jan 33 · Feb 25 · Mar 26 · Apr 18 · May 17 · Jun 15 · Jul 14 · Aug 10 · Sep 6 · Oct 3 · Nov 3 · Dec 5\n\nIn which month did the team complete fewer story points than expected?",
         options=["January","March","November","December"], answer=3),
 17: dict(stem="A team is preparing a RACI matrix. The project manager tells them to add the customer as a stakeholder.\n\nRACI matrix:\nCreate charter — One: A · Two: I · Three: C\nCollect requirements — One: I · Two: C · Three: R\nSubmit change request — One: A · Two: R · Three: C\nDevelop test plan — One: C · Two: R · Three: I\n\nWhich person aligns with the role of the customer?",
         options=["One","Two","Three"], answer=2,
         why="Three is the customer: consulted on the charter, responsible for supplying requirements, consulted on change requests that affect business needs, and informed about the test plan.\n\nOne behaves like the sponsor (accountable for the charter and for approving change requests). Two behaves like the SMEs (responsible for drafting change requests and the test plan, consulted on requirements)."),
 51: dict(stem="Which box represents an unknown-unknown risk classification?",
         options=["Knowledge exists in the community but not with the entity working on the endeavor",
                  "There is knowledge to identify probability and impact",
                  "Knowledge does not exist within the sphere of influence",
                  "Managed as part of scope — not a risk"], answer=2,
         why="Unknown-unknown (emergent risk): the knowledge doesn't exist within the sphere of influence, so it can't be identified in advance — build resilience and reserves for it.\n\nThe others: unknown-known = hidden fact (someone else knows it); known-unknown = classic risk (you can estimate probability and impact); known-known = facts and requirements, managed through scope, not a risk."),
}

def parse(f, src_id, src_name):
    ws = openpyxl.load_workbook(f, data_only=True)["Questions+ Answer&Explanation"]
    case, case_title, n_q = None, None, 0
    for r in ws.iter_rows(min_row=3, values_only=True):
        n, q, a = (list(r) + [None]*3)[:3]
        if not q: continue
        if n is None:
            case = q.strip(); case_title = case.split("\n")[0]; continue
        n = int(n); n_q += 1
        a = (a or "").strip()
        if n in SPECIAL:
            sp = SPECIAL[n]; stem, opts, ans = sp["stem"], sp["options"], sp["answer"]
            why = sp.get("why") or re.sub(r"^Solution:[^\n]*\n*", "", a).strip()
        else:
            q = re.sub(r"\n{3,}", "\n\n", q.strip())
            m = re.search(r"\n\s*A\.", q)
            stem = q[:m.start()].strip()
            opts = [o.strip() for o in re.split(r"\n\s*[A-E]\.", "\n" + q[m.start():].strip())[1:]]
            letters = re.match(r"Solution:\s*([A-E](?:\s*,\s*[A-E])*)", a).group(1)
            ls = [x.strip() for x in letters.split(",")]
            ans = [ord(x) - 65 for x in ls] if len(ls) > 1 else ord(ls[0]) - 65
            why = re.sub(r"^Solution:[^\n]*\n*", "", a)
            if isinstance(ans, list):  # multi: drop the restated option lines
                why = re.sub(r"^(?:[A-E]\.[^\n]*\n+)+", "", why.strip())
            why = why.strip()
        why = re.sub(r"\n{3,}", "\n\n", why).replace("\n\nThe other options are incorrect.\n\n", "\n\nWhy not the others:\n")
        stem = stem.replace("(Refer to the case study)", "").replace("(Refer to the chart)", "").strip()
        it = dict(id=f"q{n:02d}", kind="question", title=f"Q{n} · {TOPIC[n]}", stem=stem, options=opts,
                  answer=ans, why=why, task=TASK[n], src=src_id, source=src_name)
        if n in APPROACH: it["approach"] = APPROACH[n]
        if n in FLAG: it["flag"] = FLAG[n]
        if isinstance(ans, list): it["multi"] = len(ans)
        if case and n <= 20 and ((n <= 4 and "Case Study 1" in case_title) or (5 <= n <= 8 and "Case Study 2" in case_title)):
            it["case"] = case; it["caseTitle"] = case_title.replace("Case Study", "Case study")
        add(**it)
    return n_q

n1 = parse(F1, "mock1a", "Mock Test 01 — Part 01")
n3 = parse(F3, "mock1c", "Mock Test 01 — Part 03")
sources.append(dict(id="mock1a", name="Mock_Test_01-PMBOK_08-Part_01.xlsx", added=TODAY, kind="Mock test", group="Mock tests", origin="Uploaded in chat",
    summary=f"{n1} questions (Q1–Q20) with answers and explanations, including 2 case studies (Highway overhaul, Software acquisition), a burndown chart and a RACI matrix — all now playable here."))
sources.append(dict(id="mock1c", name="Mock_Test_01-PMBOK_08-Part_03.xlsx", added=TODAY, kind="Mock test", group="Mock tests", origin="Uploaded in chat",
    summary=f"{n3} questions (Q41–Q60) with answers and explanations; heavy on stakeholder alignment, knowledge transfer, sustainability and compliance."))

# ---------- EVM doc ----------
E = "evm"; EN = "Earned Value Management (Jassi)"
evm = [
 ("PV — Planned value", "PV = planned % complete × BAC", "Budgeted cost of the work scheduled to date — the plan.\n\nExample: BAC 200,000; plan says 25% done by month 6 → PV = 50,000.\n\nExam angle: PV is the baseline reference for SV and SPI.", "PR8"),
 ("EV — Earned value", "EV = actual % complete × BAC", "Budgeted value of the work actually completed.\n\nExample: 20% done → EV = 0.20 × 200,000 = 40,000.\n\nExam angle: EV is always based on BAC, never on money spent.", "PR6"),
 ("AC — Actual cost", "AC = money actually spent to date", "Example: spent 46,000 so far.\n\nExam angle: use the actual cost from the books, not the budget.", "PR6"),
 ("CV — Cost variance", "CV = EV − AC", "Negative = over budget; positive = under budget.\n\nExample: 40,000 − 46,000 = −6,000 (over budget).\n\nExam angle: read the sign first.", "PR6"),
 ("SV — Schedule variance", "SV = EV − PV", "Negative = behind schedule; positive = ahead.\n\nExample: 40,000 − 50,000 = −10,000 (behind).", "PR8"),
 ("CPI — Cost performance index", "CPI = EV ÷ AC", "Below 1 = each unit spent earns less than 1 unit of value.\n\nExample: 40,000 ÷ 46,000 = 0.87.\n\nExam angle: CPI < 1 means over budget; it drives the EAC forecast.", "PR6"),
 ("SPI — Schedule performance index", "SPI = EV ÷ PV", "Below 1 = behind schedule.\n\nExample: 40,000 ÷ 50,000 = 0.80 (only 80% of planned progress).", "PR8"),
 ("EAC — typical (trend continues)", "EAC = BAC ÷ CPI", "Forecast total cost if current cost efficiency continues.\n\nExample: 200,000 ÷ 0.87 = 230,000.\n\nExam angle: the default EAC when nothing says the variance was a one-off.", "PR6"),
 ("EAC — atypical (one-off variance)", "EAC = AC + (BAC − EV)", "Past variance was a one-time event; remaining work goes to budget.\n\nExample: 46,000 + 160,000 = 206,000.", "PR6"),
 ("EAC — composite (cost + schedule)", "EAC = AC + (BAC − EV) ÷ (CPI × SPI)", "Both cost and schedule trends affect the remaining work.\n\nExample: 46,000 + 160,000 ÷ (0.87 × 0.80) = 275,900.", "PR6"),
 ("ETC — Estimate to complete", "ETC = EAC − AC", "Cost still needed to finish.\n\nExample: 230,000 − 46,000 = 184,000.\nSame via trend: (BAC − EV) ÷ CPI = 160,000 ÷ 0.87 = 184,000.", "PR6"),
 ("VAC — Variance at completion", "VAC = BAC − EAC", "Projected variance at the end. Negative = overrun.\n\nExample: 200,000 − 230,000 = −30,000.", "PR6"),
 ("TCPI — To-complete performance index", "TCPI = (BAC − EV) ÷ (BAC − AC)\nTCPI (to EAC) = (BAC − EV) ÷ (EAC − AC)", "Efficiency needed on remaining work to finish at BAC. Compare with CPI.\n\nExample: 160,000 ÷ 154,000 = 1.04 (must improve from 0.87 to 1.04).\nTo EAC: 160,000 ÷ 184,000 = 0.87.\n\nExam angle: TCPI above 1 = harder than the current pace.", "PR6"),
]
for i, (t, f, b, k) in enumerate(evm):
    add(id=f"evm{i+1:02d}", kind="formula", title=t, formula=f, body=b, task=k, src=E, source=EN, priority="high" if i in (3,4,5,6,7) else None)
cards = [
 ("BAC 200,000 · PV 50,000 · EV 40,000 · AC 46,000.\nWhat are CV and SV — and what do they tell you?", "CV = 40,000 − 46,000 = −6,000 → over budget.\nSV = 40,000 − 50,000 = −10,000 → behind schedule."),
 ("Same project (CPI 0.87). Nothing says the overrun was a one-off. What's the EAC, ETC and VAC?", "EAC = 200,000 ÷ 0.87 ≈ 230,000\nETC = 230,000 − 46,000 = 184,000\nVAC = 200,000 − 230,000 = −30,000 (overrun)"),
 ("Same project, but the overrun came from a one-time supplier penalty. Which EAC formula, and what result?", "Atypical: EAC = AC + (BAC − EV) = 46,000 + 160,000 = 206,000."),
 ("TCPI to finish on BAC comes out at 1.04 while CPI is 0.87. What does that mean?", "The team must get about 20% more efficient on remaining work to land on budget — harder than the current pace. Usually a signal to forecast a new EAC."),
]
for i, (fr, bk) in enumerate(cards):
    add(id=f"evmc{i+1}", kind="card", title=f"EVM drill {i+1}", front=fr, back=bk, task="PR6", src=E, source=EN)
sources.append(dict(id=E, name="Earned_Value_Management_A4_Jassi_Complete.docx", added=TODAY, kind="Formula sheet", group="Formulas & notes", origin="Uploaded in chat",
    summary="13 EVM formulas with meanings, worked examples on one running case (BAC 200,000) and exam angles. Split into formula cards, plus 4 calculation drills built from the same numbers."))

# ---------- Mindset ----------
M = "mind"; MN = "18 PM Mindset Principles"
mind = [
 ("Discuss, investigate, analyze, ask — before deciding on a solution.", "general", None),
 ("Never settle for delays or extra costs. However, extra costs precede delays.", "general", None),
 ("Be a servant leader: encourage, care, nurture, listen, and never create friction in the team.", "P3", None),
 ("Value is gold.", "PR3", None),
 ("Root cause analysis and an MVP or demo are your weapons.", "BE6", None),
 ("Any change goes through a change request process (predictive). There is no change request process in agile.", "BE3", "Nuance: in agile, changes still have a path — new or changed work goes to the product backlog and the product owner reprioritizes it. There's just no CCB."),
 ("Your team members are the experts, not you. Make every decision with them.", "P3", None),
 ("The PM makes the decisions and handles the issues — no running to sponsors, management or HR. Go to the sponsor only as a last resort, e.g. when money is running out.", "BE4", None),
 ("Everyone directly or indirectly involved is a stakeholder and must be added to the stakeholder register, with how they impact the project.", "P4", None),
 ("Whether the project is completed or terminated, the closing phase must occur (predictive).", "PR10", None),
 ("In a predictive project your plan is your map. Constantly refer back to it.", "PR1", None),
 ("Predictive keywords: change control board (CCB), change control process.", "BE3", None),
 ("Agile keywords: sprint, iteration, scrum, daily standup, backlog, Kanban, product increment, product owner/manager.", "general", None),
 ("When you or your team have no clue what's going on, get a subject matter expert (SME) — or check past projects in the lessons learned register.", "BE5", None),
 ("When moving from predictive to agile, introduce agile concepts slowly (pilot project, inception deck).", "BE7", None),
 ("Agile teams are self-organizing — they're in charge, but the PM can still step in to manage and resolve conflicts.", "P2", None),
 ("An agile project always needs consistent feedback from the customer.", "P6", None),
 ("Never immediately reject a request or an opportunity — especially from a client.", "P6", None),
]
for i, (b, t, nu) in enumerate(mind):
    it = dict(id=f"mind{i+1:02d}", kind="note", title=f"Mindset #{i+1}", body=b + (f"\n\n{nu}" if nu else ""), src=M, source=MN, priority="high")
    if t == "general": it["dom"] = "general"
    else: it["task"] = t
    add(**it)
sources.append(dict(id=M, name="18_PM_Mindset_Principles.pdf", added=TODAY, kind="Mindset notes", group="Your notes", origin="Uploaded in chat",
    summary="Scanned one-page sheet, read from the image. Each of the 18 principles is now its own card on the task it governs; #6 has a short nuance added about how agile handles change."))

# ---------- Hoover Dam ----------
H = "hoover"; HN = "Hoover Dam case study (Kwak et al., 2014)"
hoover = [
 ("Hoover Dam at a glance", "general", "Built 1931–36 by the Six Companies joint venture for the Bureau of Reclamation. Handed over about 2 years early and roughly $15M under budget, while the contractor still made a profit of around $13M. The paper reads it as an early model for managing a megaproject."),
 ("Clear purpose before money", "P1", "Flood control was a need everyone understood. The project spent years on feasibility work, site selection among 8 candidates, and agreements on how water and power would be shared — all before construction. A clear mission and scope helped every party push through obstacles later."),
 ("Joint venture as a procurement answer", "PR5", "No single firm could post the bid bond or the $5M performance bond, so former competitors pooled resources as Six Companies, Inc. Each partner brought a specialty (tunnels, concrete, rail). Exam link: teaming agreements and joint ventures as procurement strategies."),
 ("Unbalanced bid / front-end loading", "PR6", "Six Companies priced early items (rock excavation) high and later items (concrete) low to bring cash in up front and offset the bonds. Exam link: cash flow, funding limits and reading a contractor's pricing strategy."),
 ("Schedule acceleration", "PR8", "Frank Crowe used critical path thinking: tunnel work split into stages, all four diversion tunnels worked at once, three 8-hour shifts under electric light, cableways to deliver concrete. Diversion and foundation work finished about a year early."),
 ("Contract incentives that work", "PR5", "Each sub-phase had a deadline with a $3,000-a-day penalty (e.g. diverting the river). That clause drove the push to beat the spring floods. Exam link: incentive and penalty clauses tied to objectives."),
 ("Design review board and change control", "BE3", "Congress set up a board of consulting engineers that approved the final design and any design changes during construction. The paper credits this structured change management with cutting rework and delay."),
 ("Governance and chain of command", "BE1", "The owner had a champion (the Reclamation commissioner) and a resident construction engineer on site. The contractor added a 4-person executive committee above the superintendent. Clear authority on both sides helped decisions move fast."),
 ("Safety failure — the big lesson", "BE2", "The worst failure: workers died of carbon monoxide in unventilated tunnels, and medical stations came only after deaths. The paper calls health risk a major oversight. Exam link: compliance, safety and ethics are never traded for schedule."),
 ("Leadership style and labour relations", "P3", "Crowe pushed output and refused to negotiate with unions; more than 1,200 workers walked off and were replaced. It worked in the Depression but would fail today. Contrast it with servant leadership on the exam."),
 ("Stakeholder relationships", "P4", "Trust and close coordination between the Bureau's engineer and the contractor, plus executive-level contacts, solved technical and contractual problems. Kaiser's political contacts also got fines reduced — favouritism that would not survive scrutiny today."),
 ("External environment changes", "BE8", "When the administration changed in 1933, the project lost its immunity from state taxes and Nevada collected about $182,000. Exam link: political and regulatory changes outside the project still hit its budget — scan and respond."),
 ("Public–private partnership", "BE1", "Construction costs were to be repaid over 50 years from electricity sales, bringing private buyers and cities in as partners. It's an early example of a PPP model that later projects copied."),
]
for i, (t, k, b) in enumerate(hoover):
    it = dict(id=f"hd{i+1:02d}", kind="note", title=t, body=b, src=H, source=HN)
    if k == "general": it["dom"] = "general"
    else: it["task"] = k
    add(**it)
hcards = [
 ("Hoover Dam: why did 6 rival firms form a joint venture?", "The bid bond and $5M performance bond were too large for any single company, and no one firm had all the expertise. Pooling made them competitive on price and capability."),
 ("What is an unbalanced (front-loaded) bid?", "Pricing early work items high and later ones low so the contractor gets more cash in the first payments — Six Companies used it to offset its bonds."),
 ("Name the Hoover Dam's biggest project-management failure.", "Worker health and safety: deaths from carbon monoxide in unventilated tunnels, with medical support added only after the deaths."),
 ("Which contract feature pushed the team to divert the river early?", "A $3,000-per-day late penalty on sub-phase deadlines such as the river diversion."),
]
for i, (fr, bk) in enumerate(hcards):
    add(id=f"hdc{i+1}", kind="card", title=f"Hoover Dam recall {i+1}", front=fr, back=bk, task=["PR5","PR6","BE2","PR5"][i], src=H, source=HN)
sources.append(dict(id=H, name="Hoover_Dam_Project_Management_Case_Study.pdf", added=TODAY, kind="Case study", group="Class material", origin="Uploaded in chat",
    summary="9-page journal paper. Summarised in my own words into 13 lesson cards mapped to tasks (procurement, finance, schedule, governance, safety, leadership) plus 4 recall flashcards."))

# ---------- Starter extras still useful ----------
S = "starter"; SN = "Claude starter set"
add(id="s-pert", kind="formula", title="Three-point (PERT) estimate", formula="Beta: E = (O + 4M + P) ÷ 6\nTriangular: E = (O + M + P) ÷ 3\nSD ≈ (P − O) ÷ 6", body="O = optimistic, M = most likely, P = pessimistic.", task="PR8", src=S, source=SN)
add(id="s-comm", kind="formula", title="Communication channels", formula="Channels = n(n − 1) ÷ 2", body="n = number of people, including you. Going from 5 to 8 people: 10 → 28 channels.", task="P8", src=S, source=SN)
add(id="s-exam", kind="note", title="Exam format (July 2026 outline)", body="• 180 questions, 170 scored, 10 unscored pretest\n• 240 minutes, two 10-minute breaks\n• About 40% predictive, 60% agile/hybrid, across all domains\n• New types: case/scenario and graphic-based questions, plus multiple-response, matching, point-and-click, pull-down\n• Weights: People 33%, Process 41%, Business Environment 26%", dom="general", priority="high", src=S, source=SN)
add(id="s-c1", kind="card", title="Risk vs issue", front="What's the difference between a risk and an issue?", back="A risk is uncertain and may happen in future (risk register). An issue has already happened and needs action now (issue log).", task="BE5", src=S, source=SN)
sources.append(dict(id=S, name="Claude starter set", added="2026-12-05", kind="Starter", group="Formulas & notes", origin="Added by Claude",
    summary="Exam-format note, PERT and communication-channel formulas, and a risk-vs-issue card. The earlier starter EVM cards were replaced by your own EVM sheet."))

sys.path.insert(0, "/home/claude/build")
import gen_drive, gen_repo
items += gen_drive.ITEMS + gen_repo.ITEMS
sources += gen_drive.SOURCES + gen_repo.SOURCES
ids = [i["id"] for i in items]; assert len(ids) == len(set(ids)), "duplicate ids"
for it in items:
    for k in [k for k, v in it.items() if v is None]: del it[k]
json.dump({"updated": TODAY, "sources": sources, "items": items}, open(sys.argv[1], "w"), ensure_ascii=False, indent=0)
print(len(items), "items;", sum(1 for i in items if i["kind"] == "question"), "questions")
