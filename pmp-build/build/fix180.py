"""Hand-checked answers for the 28 picture/drag-and-drop pages of the Most Important 180."""
import random
CHART = {  # stem, image, options, answer, why
 13: ("You are managing a virtual team. Your team came up with the burn-down chart below. Select the point where the project is behind schedule.", "img180/c013.jpg", ["A", "B", "C", "D"], 1, "At B the work remaining (green line) is above the ideal work (red line), so the project is behind."),
 152: ("You are an Agile Coach on a hybrid project. By now at least 10 user stories should have reached Done on the Kanban board, but they haven't. In which stage on the board does the issue reside?", "img180/c152.jpg", ["A — Backlog", "B — To do", "C — In progress", "D — Testing"], 2, "Many stories are in progress at once instead of being finished. A WIP limit on 'In progress' would fix it."),
 166: ("You came up with the burn-down chart below with your stakeholders. Select the point where the project is ahead of schedule.", "img180/c166.jpg", ["A", "B", "C", "D"], 3, "At D the work remaining (green line) is below the ideal work (red line), so the project is ahead."),
 136: ("You are managing a virtual team. Your team developed the burn-up chart below. Select the point where the project is behind schedule.", "img180/c136.jpg", ["A", "B", "C", "D"], 0, "At A the work actually completed (blue line) is below the ideal completion (green line)."),
 177: ("You came up with the burn-up chart below with your stakeholders. Select the point where the project is ahead of schedule.", "img180/c177.jpg", ["A", "B", "C", "D"], 2, "At C work completed (blue line) is above the ideal (green dashed line)."),
}
MCQ = {
 48: ("XYZ Inc. has a strong predictive culture. As part of its change program, an experienced Agile Project Manager is hired to help the company adopt agile methodologies. What should the PM do to help? (Choose 2)",
      ["Analyze all planned projects to select the appropriate Agile model.", "Train project teams to be more self-reliant and cross-functional.", "Use the MoSCoW technique to write all project requirements.", "Explain to the team the advantages of incremental business value delivery.", "Show stakeholders how Agile can increase quality and decrease risk."], [3, 4], "Communicating and demonstrating the benefits of agile is the best way to drive adoption."),
 49: ("The Product Owner's schedule has become unworkable because of too many meetings. You've been asked to prioritise some meetings and reduce the frequency of others. Which meetings should be prioritised for successful product development? (Choose 2)",
      ["Sprint planning", "Daily standup", "Team blocker meeting", "Sprint review", "Sprint retrospective"], [0, 3], "Backlog/sprint planning and feedback (sprint review) matter most for the Product Owner."),
 53: ("An agile project is run without timeboxing. High-level goals group the tasks, but tasks can't be predictively scheduled. Which options show how work can be distributed for efficient execution? (Choose 2)",
      ["Put deadlines in place so the team finishes work within acceptable limits.", "Create a to-do task pool to restrict the number of tasks in progress.", "Determine the order of execution by pre-determining blockers.", "Help the team start tasks at the right time by tracking readiness statuses.", "Decompose work packages into more granular tasks."], [1, 3], "Without timeboxes, deadlines don't fit. B and D both address distributing the work."),
 58: ("An agile team was stuck on a problem for weeks. One member solved it, but after release the solution caused a function to fail. The quality lead demands an explanation. How should the PM react? (Choose 2)",
      ["Tell the director that mistakes are inevitable but will be corrected.", "Create a definition of ready with the team.", "Work with the team to examine the gaps in the definition of done.", "Ask the team member to explain their rationale and lessons learned.", "Warn the team member about taking risky initiatives."], [2, 3], "The team stays accountable: share the lessons and close the gap in the definition of done."),
 91: ("On a hybrid project combining software development and IT integration, the agile and predictive teams work in silos, causing misaligned deliverables. What would best help the teams sync their deliverables? (Choose 2)",
      ["Use IT's predictive schedule to limit the features the software team starts.", "Create a common Kanban board to queue and track both teams' deliverables.", "Break IT work packages into granular tasks aligned to software releases.", "Agree common milestones and an overall dependency network for both teams.", "Decompose the network diagram into granular tasks aligned to releases."], [1, 3], "A shared Kanban board gives common visibility; shared milestones and dependencies synchronise delivery."),
 94: ("The sponsor isn't convinced an agile track should be used on a new R&D project, because specific features must be ready for mass production by a fixed date. How can hybrid methods meet the sponsor's needs? (Choose 2)",
      ["Tell the sponsor the whole project will be agile.", "Tell the sponsor incremental development reduces the risk of quality delays.", "Tell the sponsor requirement priorities are confirmed at each iteration.", "Tell the sponsor the whole project will be predictive.", "Tell the sponsor the product roadmap will be self-sufficient."], [1, 2], "A and D aren't hybrid, and E won't convince anyone."),
 124: ("In a review, the sponsor asks how deliverables will be verified for accuracy and accepted. Which plans should the PM check? (Choose 2)",
      ["The requirements management plan", "The quality management plan", "Work performance reports", "The scope management plan", "The change management plan"], [1, 3], "Verification is in the quality management plan; acceptance is in the scope management plan."),
 126: ("After sign-off, the PM and team are still being asked to examine new requirements, make minor modifications and resolve technical issues. The PM wants the product to have operational support now. Which step should the PM take first?",
      ["Complete the hand-off of the project.", "Review the acceptance criteria and get acceptance.", "Formally disband the team and find a new project.", "Keep fulfilling the requests since the product is still being developed."], 0, "Closure and hand-off transfer the product and knowledge to operations."),
 137: ("An agile team was blocked for weeks. One member resolved it and the software shipped, but the solution then caused functionality to fail. The quality head wants an explanation. How should the PM react? (Choose 2)",
      ["Tell the director that mistakes are inevitable but will get corrected.", "Create a definition of ready with the team.", "Work with the team to examine the gaps in the definition of done.", "Ask the team member to explain their rationale and lessons learned.", "Warn the team member about taking risky initiatives."], [2, 3], "Share the lessons learned and update the definition of done to prevent a repeat."),
 143: ("Jason runs a hybrid VR project with an agile track and a predictive track. Halfway through, misaligned releases cause delays. He wants a combined network diagram to align both tracks. Which steps should he take? (Choose 2)",
      ["Develop a detailed WBS for the project.", "Combine the agile definition of done with the predictive exit criteria.", "Update the product backlog with a critical path.", "Combine the agile definition of ready with the predictive risk register.", "Combine the agile definition of ready with the predictive dependency milestones."], [1, 4], "A network diagram is about dependencies; DoR and DoD help surface them between tracks."),
 149: ("As Product Owner, you see the team's schedule has become unworkable because of too many meetings. Which meetings should they attend less often? (Choose 2)",
      ["End-user feedback sessions", "Daily stand-ups", "Product SME consultations", "Sprint retrospectives", "Team performance reviews"], [1, 4], "Administrative reviews are lower priority, and the PO isn't needed at every daily stand-up."),
 156: ("On a virtual project the customer requests a scope change. CPI is 0.6 and SPI is 1.5, and the sponsor fears going over budget. What should the PM do next? (Choose 3)",
      ["Work with the team to crash the project.", "Work with the team to apply resource leveling.", "Do an initial impact analysis.", "Based on the initial analysis, submit a change request.", "Do a detailed impact analysis to find the best way to resolve it."], [2, 3, 4], "Crashing adds cost when CPI is already poor, and SPI is fine. Analyse, raise the CR, then analyse in detail."),
 157: ("The PO and team added stories to the backlog; sprint 4 is running. At the sprint review stakeholders weren't happy, and a key stakeholder asks the PM about the team's progress. What should the PM do next? (Choose 2)",
      ["Review the stakeholder engagement plan.", "Review the communications management plan.", "Share the burndown chart information radiator.", "Talk to the PO about the number of stories left in the backlog.", "Share the velocity."], [2, 4], "Progress is shown through the burndown chart and velocity."),
}
MATCH = {
 18: ("A company is moving from predictive to hybrid. Match each term to its definition.", [("Scope in predictive", "Requirements are predefined"), ("Changes in predictive", "Changes follow the change control process"), ("Scope in agile", "Requirements are not necessarily predefined"), ("Changes in agile", "Embrace change")]),
 34: ("A company is moving from predictive to hybrid. Match each term to its description.", [("Risk in agile", "Risk is lower as stakeholders give feedback regularly"), ("Risk in predictive", "A change found late in the project can hurt it badly"), ("Stakeholder involvement in agile", "Stakeholders are involved throughout the project"), ("Stakeholder involvement in predictive", "Stakeholders are involved at major milestones; the PM keeps them informed")]),
 50: ("Two team members on a re-election campaign conflict over marketing strategy. Match each conflict technique to the scenario.", [("Compromise", "First half of the campaign follows one member's idea, second half the other's"), ("Avoid", "Both members are smart enough to make their own decisions"), ("Smooth", "Talk about the last campaign where both did a great job"), ("Problem solve", "Discuss the issue and reasons, then adopt the solution best for the campaign")]),
 66: ("A PMO director is choosing which life cycle suits each type of project. Match them.", [("Iterative life cycle", "Product must be perfect — repeated cycles until it is"), ("Predictive life cycle", "Scope, cost and schedule are set early in the life cycle"), ("Hybrid life cycle", "Internal project with changing scope but phased rollout"), ("Incremental life cycle", "A competitor is launching soon, so you launch as quickly as possible")]),
 82: ("The sponsor wants to know your estimation techniques. Match each technique to its description.", [("Bottom-up estimating", "Estimate work packages and roll up the WBS"), ("Parametric estimating", "Labor hours were directly proportional to design activity"), ("Analogous estimating", "Refer to similar past projects done by the organization"), ("Three-point estimating", "Little history, so you rely on a range of estimates")]),
 98: ("A construction scheduler is working out dependencies. Match each dependency type to the scenario.", [("Discretionary dependency", "If time permits, the customer would like a water fountain at the entrance"), ("Mandatory dependency", "By contract, the customer must sign off all building layout specs"), ("Internal dependency", "The QA team will review the design of the concrete used"), ("External dependency", "Electrical work by a third-party contractor due within 3 months")]),
 114: ("The sponsor wants all the different costs spent on quality. Match each cost of quality to the scenario.", [("Internal failure cost", "Team found issues that led to scrapping a whole module"), ("External failure cost", "Customer found issues, so the team redid the whole design"), ("Appraisal cost", "QA team does regular testing against quality requirements"), ("Prevention cost", "Team members requested training to build a better product")]),
 127: ("A new VP is setting strategy for projects, programs, portfolios and operations. Match each term to the scenario.", [("Program", "All the marketing projects will be managed together"), ("Operation", "A third-party call centre provides technical troubleshooting"), ("Project", "A new website for each product, live by Q3 next year"), ("Portfolio", "Government programs and their operational work managed as one unit")]),
 142: ("A contract says every change goes through the CCB, and you've had many change requests. Match each type to the scenario.", [("Corrective action", "The deliverable doesn't meet some documented requirements"), ("Defect repair", "The launched product is missing basic usability features"), ("Updates", "After a CR is approved, all impacted baselines are updated"), ("Preventive action", "Contractor writes a training document so operations don't face issues")]),
 153: ("An agile coach is helping categorise risks after a move to hybrid and a change of building. Match each risk category to the scenario.", [("External risk", "Some suppliers may stop working with you after the location change"), ("Technical risk", "The common-room printer may not print the correct layout"), ("Commercial risk", "A new value-add may violate the contract terms and conditions"), ("Management risk", "Leadership may struggle to manage day-to-day operations")]),
 155: ("A team moving from predictive has started Scrum. Match each event to its description.", [("Sprint review", "Team works with the PO to agree improvements and value"), ("Sprint retrospective", "Start-Stop-Continue"), ("Sprint planning", "Team commits to a sprint goal"), ("Daily scrum", "Yesterday? Today? Any risks or issues?")]),
}
def apply(qs):
    out = []
    for q in qs:
        n = q["n"]
        if n in CHART:
            s, img, o, a, w = CHART[n]; q = dict(id=q["id"], n=n, stem=s, fig=img, options=o, answer=a, why=w)
        elif n in MCQ:
            s, o, a, w = MCQ[n]; q = dict(id=q["id"], n=n, stem=s, options=o, answer=a if isinstance(a, int) else a, why=w)
            if isinstance(a, list): q["multi"] = len(a)
        elif n in MATCH:
            s, pairs = MATCH[n]; rng = random.Random(q["id"]); ch = [r for _, r in pairs]; rng.shuffle(ch)
            q = dict(id=q["id"], n=n, stem=s, match=[l for l, _ in pairs], choices=ch, answer=[ch.index(r) for _, r in pairs],
                     why="Correct pairs:\n" + "\n".join(f"{l} → {r}" for l, r in pairs))
        if n == 122:
            q = dict(id=q["id"], n=n, stem="The Project Manager is confused about how much contingency reserve to request from the finance department. In the weekly status meeting, the team identified these 4 risks with probability and impact:",
                     table=dict(head=["Risk", "Probability", "Cost impact"], rows=[["1", "10%", "$10,000"], ["2", "20%", "$20,000"], ["3", "30%", "$30,000"], ["4", "40%", "$40,000"]]),
                     ask="What do you think the Project Manager requested?",
                     options=["$30,000", "$100,000", "$40,000", "No need to request contingency reserve because the project is on track."], answer=0, why="Expected value of each risk = probability × impact:\nRisk 1: 10% × $10,000 = $1,000\nRisk 2: 20% × $20,000 = $4,000\nRisk 3: 30% × $30,000 = $9,000\nRisk 4: 40% × $40,000 = $16,000\nContingency reserve = $1,000 + $4,000 + $9,000 + $16,000 = $30,000")
        elif not q.get("match") and not q.get("fig"):
            q, note = tidy(q)
            if note: print("CHECK", n, note)
        out.append(q)
    return out

import re as _re
TABLE122 = "\n\nRisk | Probability | Cost impact\n1 | 10% | $10,000\n2 | 20% | $20,000\n3 | 30% | $30,000\n4 | 40% | $40,000\n\nWhat do you think the Project Manager requested?"
def tidy(q):
    """Move leading stem lines that OCR put into the options back into the stem; drop a trailing explanation option."""
    o = q.get("options") or []
    if not o or q.get("match") or q.get("fig"): return q, None
    ans = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
    k = next((i for i, x in enumerate(o[:3]) if "?" in x), None)
    note = None
    if k is not None and len(o) - (k + 1) >= 3:
        if any(a <= k for a in ans): return q, "answer inside moved lines"
        lead = [x for x in o[:k + 1]]
        lead[-1] = lead[-1][:lead[-1].rfind("?") + 1]
        q["stem"] = q["stem"].rstrip() + "\n\n" + "\n".join(lead)
        o = o[k + 1:]; ans = [a - (k + 1) for a in ans]
    want = len(ans)
    multi_q = _re.search(r"choose|select", q["stem"], _re.I)
    if len(o) == 5 and not multi_q and want == 1 and ans[0] != 4:
        extra = o.pop()
        q["why"] = (q.get("why", "") + ("\n\n" if q.get("why") else "") + extra).strip()
    q["stem"] = _re.sub(r"\?\s*\S{1,3}$", "?", q["stem"].rstrip())
    q["options"] = [_re.sub(r"^[^A-Za-z0-9$‘'\"(]+", "", x).lstrip("‘") for x in o]
    q["answer"] = ans if len(ans) > 1 else ans[0]
    return q, note
