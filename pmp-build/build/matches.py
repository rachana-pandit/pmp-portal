"""Clean matching data (OCR fixed by hand) for Mocks 1–5 Q59/60 and Recent topics."""
MOCK = {
 ("vmock1", 59): ("Match each risk response to its description.", [("Don't believe a system would fail, so no response is needed", "Accept"), ("Purchase a service contract for a project component", "Transfer"), ("Train team members on the correct usage of a software", "Mitigate")]),
 ("vmock1", 60): ("MBTI: match each description to its preference.", [("Like to be in a fast-paced environment", "Extraversion"), ("Focus on the reality of how things are", "Sensing"), ("Could be described as reserved, private", "Introversion")]),
 ("vmock2", 59): ("Match each description to the term.", [("Limits the work in progress", "Kanban"), ("Will be decomposed into the WBS", "Scope statement"), ("Organized by the product owner", "Product backlog")]),
 ("vmock2", 60): ("Match each motivation theory to its description.", [("Herzberg's theory of motivation", "Hygiene factors"), ("Theory X", "Micromanager"), ("Theory Y", "Employees like working")]),
 ("vmock3", 59): ("Match each situation to its Tuckman stage.", [("Members come to an agreement", "Norming"), ("The team is released", "Adjourning"), ("The team is learning each other's names", "Forming"), ("One member doesn't agree with another member's advice", "Storming")]),
 ("vmock3", 60): ("Match each risk response to its description.", [("Have the program management team work on fixing the component", "Escalate"), ("Remove a work package from the WBS", "Avoid"), ("Inform other project managers of a new method to create a function", "Share")]),
 ("vmock4", 59): ("Match each scope situation to the project management approach.", [("Some of the scope is known", "Hybrid"), ("Scope is well defined", "Predictive"), ("Scope is unknown", "Agile")]),
 ("vmock4", 60): ("MBTI: match each description to its preference.", [("Value harmony, forgiveness", "Feeling"), ("Value justice, fairness", "Thinking"), ("Enjoy ideas and concepts for their own sake", "Intuition")]),
 ("vmock5", 59): ("Match each description to the agile role.", [("Self-directed and self-managing", "Agile project team"), ("Creates and maintains the product backlog", "Product owner"), ("Servant leader", "Agile project manager")]),
 ("vmock5", 60): ("Put these agile meetings in the order they happen during a sprint.", [("Sprint planning meeting", "1st"), ("Sprint review", "2nd"), ("Sprint retrospective", "3rd")]),
}
RECENT_MATCH = {
 "Drag and drop: match Scrum master": ("Match each responsibility to the Scrum role. (One role is left over.)", [("Servant leader", "Scrum master"), ("Continuously analyses the business environment", "Product owner")], ["Development team"]),
 "Map these stakeholders": ("Place each stakeholder on the power/influence grid.\n1. Managing director tracking the product's market edge\n2. Finance director who approves the budget but skips reviews\n3. Sales rep who gave negative feedback on a feature\n4. HR intern happy with the interface",
     [("Managing director", "High power, high influence"), ("Finance director", "High power, low influence"), ("Sales representative", "Low power, high influence"), ("HR intern", "Low power, low influence")], []),
 "Match each activity to its approach": ("Match each activity to the approach it belongs to.", [("Estimate 'tire compound mixing' duration and add it to the schedule", "Traditional (predictive)"), ("Assign story points to the stories in the backlog", "Agile"), ("Get team members' support to estimate duration or complexity", "All methodologies"), ("Make each project phase end when an iteration ends", "Hybrid")], []),
}
RECENT_MCQ = {
"WSJF: A product team": (["Feature A", "Feature B", "Feature C"], 1, "WSJF = cost of delay ÷ duration → A = 5,000, B = 5,000, C ≈ 667. A and B tie; the doc picks Feature B, the shorter job."),
 "Prioritise by business value": (["Task 1", "Task 2", "Task 3", "Task 4"], 0, "Highest value ÷ effort: Task 1 (8 ÷ 2 = 4)."),
 "A Scrum team is analysing its burndown": (["Ask the product owner if some low-priority stories could be cut from the sprint", "Continue with the sprint as the progress shows buffers for potential interruptions", "Ask the team to select additional stories as they have extra capacity", "Continue with the sprint work as planned and keep monitoring"], 3, "The doc's answer is D. The chart itself isn't in the doc."),
 "A burnup chart for a 7-day sprint": (["The product owner should not ask the team to change their sprint commitments.", "The team is accepting too much work in the sprint after it has started.", "The team is not meeting the expectations of the product owner.", "The team should have stopped on day 4 and started a new sprint."], 1, "The scope line jumps around day 3, so work was added after the sprint started."),
}
import random
def make_match(q, stem, pairs, extra=()):
    rng = random.Random(q["id"])
    choices = [r for _, r in pairs] + list(extra); rng.shuffle(choices)
    return dict(id=q["id"], n=q["n"], stem=stem, match=[l for l, _ in pairs], choices=choices,
                answer=[choices.index(r) for _, r in pairs], why="Correct pairs:\n" + "\n".join(f"{l} → {r}" for l, r in pairs))
def apply(quizzes):
    n = 0
    for z in quizzes:
        for i, q in enumerate(z["questions"]):
            if (z["id"], q["n"]) in MOCK and q.get("reveal"):
                s, p = MOCK[(z["id"], q["n"])]; z["questions"][i] = make_match(q, s, p); n += 1
            if z["id"] == "recent" and q.get("reveal"):
                for k, (s, p, ex) in RECENT_MATCH.items():
                    if q["stem"].startswith(k): z["questions"][i] = make_match(q, s, p, ex); n += 1
                for k, (opts, a, why) in RECENT_MCQ.items():
                    if q["stem"].startswith(k):
                        stem = q["stem"].split("\nA. ")[0].replace(" (chart not available here)", "")
                        z["questions"][i] = dict(id=q["id"], n=q["n"], stem=stem, options=opts, answer=a, why=why); n += 1
    return n
