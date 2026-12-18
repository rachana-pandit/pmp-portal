SECTIONS = [
 dict(h="BDD, TDD and CI/CD", kind="p", body="""Behavior-driven development (BDD)
Focus: collaboration between developers, testers and business stakeholders to define and understand the desired behavior of a system, centred on high-level behavior specifications.
Testing: scenarios and specifications written in plain language drive the creation of automated tests, so the software meets the expected behavior.

Test-driven development (TDD)
Focus: writing tests before writing code. Developers write small, focused tests to guide development.
Benefits: code that is functional and maintainable, with a safety net for future changes.

CI/CD (continuous integration / continuous delivery)
Automates building, testing and deploying code to production — a pipeline for rapid feedback and delivery.

Key points to remember
• BDD — user-centric: how the system should behave from the user's perspective; plain-language scenarios, often with tools like Cucumber; promotes collaboration between developers, testers and business stakeholders.
• TDD — developer-centric: tests for individual code units written before the code; ensures correctness at a granular level; uses language-specific testing frameworks.
• CI/CD — automated process for integrating code changes frequently and delivering them quickly; includes continuous testing, build automation and deployment pipelines; reduces integration issues and gives fast feedback."""),
 dict(h="WSJF — Weighted Shortest Job First", kind="p", body="""WSJF = Cost of delay ÷ Job duration. Do the highest score first.

Cost of delay is the sum of:
• User-business value — how valuable the job is to the business or user
• Time criticality — how the job's value changes over time
• Risk reduction and/or opportunity enablement — how the job lowers risk or creates new opportunities

Sample question: Feature A — cost of delay $10,000/month, 2 months; Feature B — $5,000/month, 1 month; Feature C — $2,000/month, 3 months.
A = 10,000 ÷ 2 = 5,000 · B = 5,000 ÷ 1 = 5,000 · C = 2,000 ÷ 3 = 666.67
The doc's answer: Feature B (highest WSJF, shortest time investment)."""),
 dict(h="Prioritising by business value and effort", kind="table", head=["Task", "Business value (units)", "Effort (weeks)"],
      rows=[["Task 1", "8", "2"], ["Task 2", "8", "4"], ["Task 3", "2", "10"], ["Task 4", "4", "2"]]),
 dict(h="", kind="p", body="Pick the task with the highest ratio of business value to effort. Here that is Task 1 (8 ÷ 2 = 4)."),
 dict(h="Emotional intelligence — four skills", kind="p", body="""• Self-awareness — recognising your own emotions and their impact on others (e.g. a leader who keeps interrupting and dismissing ideas lacks it).
• Self-management — regulating your own responses (e.g. practising stress management under tight deadlines).
• Social awareness — understanding others' emotions (e.g. noticing a team member's workload complaints are hurting morale and calling a meeting).
• Relationship management — managing interactions, coaching and resolving conflict; usually the next step after awareness (e.g. coaching a member privately on constructive feedback)."""),
 dict(h="Power/influence grid vs power/interest grid", kind="p", body="""Both grids show how stakeholders relate to the project:
• Power/influence grid — groups stakeholders by their power and their active involvement (influence).
• Power/interest grid — groups stakeholders by their power and their level of concern (interest).

Example from the doc (power/influence):
• High power, high influence — Managing director tracking the product's market edge
• High power, low influence — Finance director who approves the budget but skips reviews
• Low power, high influence — Sales representative whose feature feedback carries weight
• Low power, low influence — HR intern"""),
 dict(h="Scrum roles (drag-and-drop example)", kind="p", body="""Left: Scrum master · Product owner · Development team
Right: Continuously analyses the business environment · Servant leader
Scrum master → Servant leader
Product owner → Continuously analyses the business environment"""),
 dict(h="Leadership styles (PMBOK Guide 6th edition)", kind="p", body="""• Laissez-faire — leaders let the team make their own decisions and set their own goals; a hands-off style.
• Transactional — focus on goals, feedback and accomplishment to determine rewards.
• Servant — commitment to serve and put others first: their growth, learning, development, autonomy and well-being; relationships, community and collaboration.
• Transformational — empower followers through idealised attributes and behaviours, inspirational motivation, encouragement of innovation and creativity, and individual consideration.
• Charismatic — inspire with high energy, enthusiasm, self-confidence and strong convictions.
• Interactional — a combination of transactional, transformational and charismatic.
The Agile Practice Guide highlights servant leadership in particular for agile."""),
 dict(h="Team behaviours that waste schedule time", kind="p", body="""• Student syndrome — postponing work to the last possible start time.
• Dropped baton — an activity finishes early but the next activity's resources aren't ready, so the time gained is lost.
• Sandbagging — holding completed work until the true due date.
• Parkinson's law — work finished early keeps being 'improved' until the deadline, expanding to fill the time allowed.
• Self-protection — not reporting early completion for fear management will tighten future standards."""),
 dict(h="Risk parameters", kind="p", body="""Main parameters
1. Probability — likelihood the risk occurs
2. Impact — potential effect on the project, positive or negative
3. Strategic impact — effect on the organization beyond the project
4. Manageability — ability of the risk owner (and stakeholders) to tackle it
5. Detectability — ability to recognise the risk when it occurs
6. Urgency — the window of time available to respond effectively

Other parameters
7. Proximity — the window in which the risk could affect project objectives
8. Dormancy — the time between the risk occurring and its impact being noticed
9. Controllability — the owner's ability to influence the impact and outcome
10. Connectivity — how this risk links to other project, program and portfolio risks
11. Propinquity — how important stakeholders perceive the risk to be (subjective)

Example (project: sustain a global health index; risk: Covid-19)
• Urgency — highest for China when the virus was first identified in 2019; lower for countries far away that saw it as a regional disease.
• Proximity — highest for China in December 2019, with only days to act.
• Dormancy — after the pandemic was declared in March 2020, some countries delayed lockdowns though the risk had already occurred; the impact was catastrophic."""),
 dict(h="To-complete performance index (TCPI)", kind="p", body="TCPI is the cost performance the remaining work must hit to land on a chosen financial target. It is the work still to do (BAC − EV) divided by the money still available to do it. There are two versions, depending on which target still holds:"),
 dict(h="", kind="table", head=["Target", "Formula", "When to use it"],
      rows=[["To achieve the original budget", "(BAC − EV) ÷ (BAC − AC)", "The overrun or underrun has not changed the project schedule and/or budget — the original BAC still stands."],
            ["To achieve the Estimate at Completion", "(BAC − EV) ÷ (EAC − AC)", "The budget has changed and the original BAC no longer applies, or extra funds for the overrun were requested and approved by the sponsor, so EAC is now the real target."]]),
 dict(h="", kind="table", head=["TCPI value", "What it means"],
      rows=[["Negative", "Spent more than budget"], ["< 1", "Below budget — remaining work can be easier than planned"], ["= 1", "On budget"], ["> 1", "Over budget — remaining work must be tighter than planned"]]),
 dict(h="Worked example", kind="p", body="""TCPI = (BAC − EV) ÷ (EAC − AC)
BAC = 4,500,000 · 45% complete → EV = 2,025,000 · AC = 2,073,654
CPI = EV ÷ AC = 0.9765 → EAC = BAC ÷ CPI = 4,608,120
TCPI = (4,500,000 − 2,025,000) ÷ (4,608,120 − 2,073,654) = 0.9765 ≈ 0.98"""),
 dict(h="Indefinite Delivery Indefinite Quantity (IDIQ) contracts", kind="p", body="""Introduced in PMI standards in PMBOK 7 (not in PMBOK 6). An IDIQ contract provides an indefinite quantity of services for a fixed time. It's used when the buyer can't determine, above a specified minimum, the exact quantities of supplies or services needed during the contract period. IDIQs streamline contracting and speed up delivery.
Example: car breakdown cover — unlimited callouts for a year for a fixed yearly fee."""),
 dict(h="Balanced scorecard (BSC) and KPIs", kind="p", body="""Balanced scorecards were introduced by David P. Norton and Robert S. Kaplan in 1992 to correct the purely financial view of organisational performance, which lags behind other measures (ROI can't be measured until after a project finishes).
They added three areas to financial performance: Customer, Internal business processes, and Learning and growth. Doing well in these should lead to good financial results, and measuring them lets executives correct problems early instead of reacting later.
A BSC measures the whole organisation, not just projects; a project usually counts toward one of the four areas. The organisation's BSC influences the design of a project scorecard, but a project scorecard can't simply copy the BSC format.
KPIs: each of the four areas typically uses 5 or 6 metrics, called key performance indicators. Which metrics are chosen depends on the area, the organisation, and the tools in place to capture them."""),
 dict(h="Other notes from the doc", kind="p", body="""• Follow-the-sun: work is done during normal hours wherever each team is, so no location gets preferential support. Distributed teams that can't share one standup should sync frequently in smaller groups.
• Monte Carlo isn't suited to choosing between two fixed risk responses — it needs many iterations over probability distributions. Alternatives analysis, cost-benefit analysis and multicriteria decision analysis are the usual Plan Risk Responses techniques.
• To stop a project, the doc's answer is metric-driven decision making — not cost-benefit analysis, because cost isn't the only concern.
• Collocation is the best way to enable face-to-face communication.
• WBS: PMI defines it as a deliverable-oriented hierarchical decomposition of the work.
• In general, for conflict questions, also look for options pointing to ground rules or the team charter."""),
 dict(h="Articles to read", kind="links", rows=[
   {"label": "PMI — technical debt and refactoring", "url": "https://www.pmi.org/disciplined-agile/agile/technicaldebt"},
   {"label": "PMI — emotional intelligence", "url": "https://www.pmi.org/learning/library/emotional-intelligence-develop-abilities-skills-6628"},
   {"label": "Getting the most out of a burn-down chart (Medium)", "url": "https://oldane-graham.medium.com/how-to-get-this-most-out-of-a-burn-down-chart-7927599ff458"},
   {"label": "PMI — applying the WBS across the project life cycle", "url": "https://www.pmi.org/learning/library/applying-work-breakdown-structure-project-lifecycle-6979"}]),
]
