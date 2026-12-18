"""'Recent commonly questioned topics' quiz, built by hand from the pasted list."""
import json
S = []  # (stem, options, answer(s), why, flag)
def q(stem, opts, ans, why="", flag=None): S.append(dict(stem=stem, options=opts, answer=ans, why=why, flag=flag))
def r(stem, reveal): S.append(dict(stem=stem, options=[], reveal=reveal))

q("As a project manager, in which phase should your team invest the most time to develop cohesion and achieve high-performance integration?",
  ["Storming", "Norming", "Performing", "Forming"], 3, "The doc's answer is Forming.")
q("An Agile team frequently encounters conflicts, and some team members threaten to resign whenever disagreements arise. What type of behavior does this represent?",
  ["Beginning", "Intensification", "Avoidance", "Escalation"], 1, "The doc's answer is Intensification.")
q("A project manager is assigned to deliver a development project with subcontracted resources from a sister company. What should the project manager do to ensure a smooth inclusion of the new subcontracted resources?",
  ["Organize a team-bonding exercise with the subcontractors.", "Facilitate a working session to review the ground rules.", "Share the project team ground rules with the subcontractors.", "Schedule a formal meeting to cover the mission and vision."], 1)
q("A recently concluded quality audit failed and came back with multiple action items. A newly appointed project manager is reviewing the project status with the team. New stakeholders have been identified, and new audit resources may have to be added to the project. What should the project manager do next?",
  ["Perform stakeholder engagement.", "Perform integrated change control.", "Update the quality management plan.", "Update the risk management plan."], 1)
q("A project has a 60% chance of a US$100,000 profit and a 40% chance of a US$100,000 loss. What is the expected monetary value for this project?",
  ["US$20,000 loss", "US$100,000 profit", "US$40,000 loss", "US$20,000 profit"], 3, "EMV = (0.6 × 100,000) + (0.4 × −100,000) = 60,000 − 40,000 = US$20,000 profit.")
q("A project consists of geographically distributed teams who work on a follow-the-sun approach. They are not able to participate in the daily standup because of this. As a project manager, what should you do now?",
  ["Let the team attend as per their availability", "Escalate to the project sponsor to change the team to the same location", "Instruct the team that they must join the standup", "Suggest the team connect frequently in smaller groups as and when required"], 3,
  "Follow-the-sun means work happens in normal hours wherever each team is, so one shared standup doesn't fit — smaller, frequent syncs do.")
q("A team member frequently complains about workload, affecting team morale. As a project manager, you recognize this and decide to organize a meeting to discuss workload distribution. What emotional intelligence skill does this demonstrate?",
  ["Self-awareness", "Self-management", "Social awareness", "Relationship management"], 2,
  "Recognising and responding to the emotional impact of a team member's complaints is social awareness. Managing the situation afterwards would be relationship management.")
q("A team member in an advertising project often criticizes others' ideas without offering constructive feedback. This behavior is causing tension within the team. How should you address this issue?",
  ["Ignore it and let them manage at their levels", "Address the team member privately to coach them on how to offer constructive feedback", "Call out the behavior in front of the team so everyone understands the expected behaviors", "Encourage the team to give up on that member so the rest can interact healthily"], 1,
  "A private conversation addresses the issue without escalating tension; coaching team members on EI is a key PM role.")
q("A project leader in an advertising firm often feels overwhelmed by tight deadlines, leading to frustration with team members. They decide to practice stress management techniques to improve their interactions. Which emotional intelligence skill is this?",
  ["Self-awareness", "Self-management", "Social awareness", "Relationship management"], 1, "Regulating your own emotional responses to pressure is self-management.")
q("A team leader in a pharmaceutical project frequently interrupts team members during meetings, often dismissing their ideas. Recently, they received feedback from peers about their behavior. This indicates a lack of which emotional intelligence skill?",
  ["Self-awareness", "Self-management", "Social awareness", "Relationship management"], 0, "Not realising the impact of their own behaviour is a lack of self-awareness — the step before self-management.")
q("There are 10 stakeholders in a project and 2 of them are leaving. The PMO decides to merge this team with another team that has 15 stakeholders. How many communication links will there be?",
  ["123", "253", "150", "300"], 1, "10 − 2 + 15 = 23 people. Channels = n(n − 1) ÷ 2 = 23 × 22 ÷ 2 = 253.", "The doc lists the options but no answer — this one is worked out with the standard formula.")
q("A key project stakeholder showed interest at the beginning of a complex agile project but became less involved as sprints progressed. A few sprints later, they rejected a feature deliverable, and the team is reworking it. What should the project manager have done to avoid this?",
  ["Documented the project vision and objectives.", "Analyzed the changes in stakeholder attributes.", "Involved the key stakeholders in the decision-making process.", "Customized stakeholder communications based on the stakeholders' needs."], 2,
  "Involving key stakeholders in decisions keeps their needs understood and avoids late rejections.")
q("Your hardware vendor says a snowstorm will stop your equipment arriving on time. Your planned risk response is to lease the equipment from a local company until yours arrives. Which risk response strategy is this?",
  ["Transfer", "Acceptance", "Avoid", "Mitigate"], 3, "The doc's answer: mitigation — leasing reduces the impact of the delay.")
q("A project team is choosing between two risk responses. One has two criteria and costs $5,000; the other has four criteria and costs $2,000. What action is the team LEAST likely to take in selecting the best response?",
  ["Running a Monte Carlo simulation", "Performing an alternatives analysis", "Conducting a cost-benefit analysis", "Using multicriteria decision analysis"], 0,
  "Alternatives analysis, cost-benefit and multicriteria analysis are normal for Plan Risk Responses. Monte Carlo needs many iterations over probability distributions — it doesn't suit choosing between two fixed options.")
q("A project in a remote rural area is nearing the end of construction. The project manager wants to share the good news with stakeholders. How should they communicate with the local community?",
  ["Email", "Meetings", "Newspapers", "Social media"], 1, "Face-to-face meetings give the most direct, personal engagement with a local community.")
q("A project is in execution. BAC = 1 million, EV = 0.7 million, AC = 0.75 million, CPI = 0.93. Which statement is correct?",
  ["The project can be easily completed within the planned estimates", "It is difficult to complete the project within the planned estimates", "The project can be completed exactly as per the plan", "The project can't be completed"], 1,
  "CPI below 1 means over budget, so finishing within the estimate will be difficult — not impossible.")
q("After the charter is approved, the PM needs detailed requirements, constraints and assumptions from stakeholders, but not all of them are available for a meeting soon. What should the project manager do?",
  ["Conduct a meeting to build the project management plan with the stakeholders who are available.", "Email, call, or meet with each stakeholder separately to obtain their input.", "Escalate to the project sponsor that not all stakeholders are available for a meeting.", "Meet with the project management team to build the project management plan before consulting stakeholders."], 1,
  "Reaching each stakeholder separately gets everyone's input while working around availability.")
q("During execution, an experienced team member says they cannot take part in all scheduled project activities because of a conflicting operational schedule. What should the project manager do?",
  ["Encourage the team member to prioritize scheduled project activities.", "Replace the team member with another available resource on the team.", "Discuss the situation with the team member's functional manager to see if the schedule can be adjusted.", "Check with the PMO on the available resources to complete the activities."], 2,
  "The functional manager decides how the resource is used, so that's who the PM works with.")
q("A project team is preparing a status report for stakeholders and has gathered a large amount of data. What should the project manager do next?",
  ["Ensure the team follows standard operating procedures (SOP) for creating a stakeholder report.", "Instruct the team to make only a graphical representation of all the data.", "Instruct the team to conduct a meeting with the stakeholders before finalizing the report.", "Instruct the team to analyze and interpret the data before including it in the report."], 0,
  "The doc's reasoning: the other options all 'instruct' the team, which doesn't fit servant leadership.", "Debatable — D (analyse and interpret the data) is a common answer elsewhere. The doc picks A because of the word 'instruct'.")
q("A steering committee member complains the weekly report is too long, with unnecessary detail, so they can't find the main message. What should the project manager do to avoid similar complaints?",
  ["Send a shorter daily report to this steering committee member.", "Demonstrate the weekly reports in a presentation.", "Verify the information needed for steering committee members.", "Present the status at a weekly meeting with the steering committee."], 2)
q("Last year a company paid US$60,000 to a subcontractor. The PM estimates doing it in-house: optimistic 4 months, most likely 5, pessimistic 6, with two engineers (US$700/month each), one PM (US$1,600/month) and US$2,000/month extra expenses. Using PERT, how much will the company save?",
  ["US$35,000", "US$20,000", "US$40,000", "US$30,000"], 0, "PERT = (4 + 4×5 + 6) ÷ 6 = 5 months. Monthly cost = 1,400 + 1,600 + 2,000 = 5,000 → 25,000. Saving = 60,000 − 25,000 = 35,000.")
q("A vendor can't deliver a key component because of flooding. You've tried alternate vendors without luck, and the sponsor accepts only a few percent cost variation. What do you do next?",
  ["Raise an issue in the issue log and work on issue resolution", "Raise a risk in the risk register and work on risk mitigation", "Talk to procurement and proceed with cancelling the vendor", "Assess the options with vendors, negotiate, and agree a way to deliver as soon as possible with very limited cost variation"], 3)
q("CPI and SPI are both currently 0.95. What can you say about the project?",
  ["The PM will be able to complete on time", "No, the PM will not be able to complete", "The PM will be able to complete before time", "The PM will be able to complete, but with difficulty"], 3)
q("Carter must gather data from a very large number of stakeholders to prepare the stakeholder register, so he posts questionnaires on web-based software. Which data-gathering technique is this?",
  ["Questionnaires and surveys", "Brainstorming", "Brainwriting", "Expert judgment"], 0, "", "The doc gives no answer for this one — it's the option that describes exactly what Carter did.")
q("A local council changes a legal requirement in the middle of project execution. You're a PM with legal and compliance experience. What do you do?",
  ["Ask the government authorities why this change is coming so late", "Ask your team members to analyze the impact of this change", "Tell your legal department about the change and analyze the impact", "Discuss with the legal counsel what can be done to implement this change in the project"], 3)
q("The team lead has left and management wants to promote engineer A. The PM believes engineer B fits better and has argued this, but management's decision stands. What should the project manager do?",
  ["Promote engineer B instead since the PM has the authority.", "Help engineer A become familiar with the new role and ensure engineer B stays motivated.", "Coach engineer B to be ready if and when engineer A fails.", "Request approval that engineer B will be promoted if engineer A fails."], 1,
  "Respect the decision, support the new lead, and keep engineer B engaged.")
q("There is a deviation in SPI on your agile project and your efforts to recover haven't worked. Where did the project manager fail?",
  ["Did not track sprint goals", "Did not perform a servant leadership role", "Failed to poker the stories properly", "Did not collaborate with the team from the start to the end of the sprint, and didn't track schedule variance from the beginning"], 3)
q("A power plant is being built near a nature reserve. An environmental activist group questions the need for it. The customer tells the PM to disregard the group. What should the project manager do next?",
  ["Ask the customer to contact the activist group with the project status and completion date.", "Add the activist group to the list of stakeholders and analyze the impact they may have on project delivery.", "Obey the customer since they fund the project.", "Ask the team to disregard all communication from the activist group."], 1,
  "Anyone affected is a stakeholder; ignoring them risks delays or legal issues.")
q("To raise profit margin, the PM and SMEs chose the oldest model of a machine. Customs then blocked its import. What should the project manager have done?",
  ["Ensured the SMEs correctly defined the scope and machine model.", "Ensured the sponsor funded the latest version.", "Ensured regulatory compliance was considered in the quality management plan.", "Ensured the technical team selected the latest model."], 2)
q("During execution, the construction team finds the new equipment could be powered from Point B instead of Point A, saving money. What should the project manager do next?",
  ["Perform a cost-benefit analysis to evaluate using the Point B option.", "Add the issue to the change log and request additional budget through the CCB.", "Seek a decision from the construction team after explaining the budget and schedule constraints.", "Use the Point B option because it saves cost and time."], 0, "Analyse before acting.")
q("An experienced high-performing developer constantly creates conflicts, and others refuse to work with them. What should the project manager do?",
  ["Ask the developer to be respectful and work as a team.", "Meet with the team members and the developer individually to understand the situation and build an action plan.", "Send the team's feedback to HR to resolve the conflict.", "Arrange mandatory team-building training."], 1, "Understand first, then act. Options pointing to ground rules or the team charter are also often right.")
q("The project manager is creating a work breakdown structure (WBS) with the team. How should the WBS be organized?",
  ["Customer oriented", "Team oriented", "Cost oriented", "Deliverable oriented"], 3, "PMI defines the WBS as a deliverable-oriented decomposition of the work.")
q("While tracking project benefits, a PM finds some KPIs aren't defined yet. What should the project manager do?",
  ["Forward the issue to the benefit owner and ask them to build the KPIs.", "Coordinate with the benefit owner to track and collect the missing data and build the KPIs.", "Work with business analysts to build the KPIs.", "Ask the program manager to build the KPIs."], 1, "Work together with the person who owns the benefit.")
q("A team member emailed the sponsor about a procurement risk; the sponsor forwarded it to the PM, who decides to take preventive action. Which document should the PM review with the team?",
  ["Quality management plan", "Communications management plan", "Risk management plan", "Procurement management plan"], 2, "The risk management plan sets how risks — procurement ones included — are identified and responded to.")
q("A project will deliver complex equipment. One part comes from a long research process; once that's done, the other part must be delivered incrementally to the customer. Which approach should the PM choose?",
  ["Adaptive", "Hybrid", "Predictive", "Agile"], 0, "The doc's answer is Adaptive.", "Check this one: a sequential research phase followed by incremental delivery is usually keyed as Hybrid (B).")
q("An agile project is paid in cryptocurrency at a fixed price. Both parties will adjust scope to the crypto value after every iteration and stop when the agreed price is reached. Which approach fits?",
  ["A flow-based approach starting with the smallest stories.", "An iterative approach starting with the highest value epic.", "A predictive approach with short phases.", "An incremental approach with an MVP."], 1, "Deliver the highest value first, so whatever is delivered before the money runs out is worth the most.")
q("Your agile team members, spread across the country, start work at different times. This causes conflict and a lag in completing work. What do you do to bring the team to consensus?",
  ["Make the team adhere to the team charter they created under your supervision", "Remove the team member causing trouble", "Make the late starters join a bit earlier", "Encourage each member to own their tasks, complete their work and update the scrum board so you can see their deliverables"], 3)
q("Mid-sprint on a complex project, a stakeholder tells the project manager about a new requirement and proposes a meeting to inform the team. What should the project manager do?",
  ["Call a meeting with the stakeholder and a team member", "Ask the stakeholder to explain the requirement to the team in the war room", "Call a meeting with the stakeholder and all team members", "Add it to the product backlog to be treated in the next iteration"], 3)
q("The customer needs a website in 3 weeks but the estimate is 5. You propose fast tracking and crashing; the sponsor refuses, and conflict breaks out between the Scrum Master and Product Owner. What or who is the problem?",
  ["The Scrum Master", "You, the PM, lack knowledge", "The Product Owner", "The PM isn't showing proper leadership in bringing the Scrum Master and Product Owner to consensus"], 3)
q("A customer's design change was approved by the CCB, and the PM then discovers it will cause a three-month delay. What should the project manager have done?",
  ["Increased the authorized budget and requested additional resources", "Redefined the project scope to include the new design", "Fast tracked and crashed the schedule", "Thoroughly assessed the request in accordance with the risk management plan"], 3)
q("A company will train all staff through a website holding all the content, exams, templates and other organizational assets. Which communication method is this?",
  ["Pull", "Push", "Interactive", "Interpersonal"], 0, "People go and get the material themselves — pull communication.")
q("You're in sprint 22 of a 5-year agile project. A key member with strong technical knowledge and senior support resigns, blaming you. You need his knowledge to move forward. What do you do first?",
  ["Ask him to leave immediately", "Shorten his notice and have him assist the team until he leaves", "Follow the organization's exit process", "Follow the process and make sure he documents his knowledge and shares it in the folder per org process"], 3)
q("A team member invites several colleagues to an event through work calendars. Another member who wasn't invited is noticeably distracted in standups. What should the project manager do?",
  ["Ask the host to mark the event private.", "Set up a meeting with the distracted team member to discuss any issues.", "Ask the host to use private communication methods.", "Add a social events section to the charter."], 1)
q("The PM has discussed noncompliance concerns with the sponsor and understands this could become an audit situation. What should the project manager do?",
  ["Do nothing and continue, assuming there will be an audit.", "Disengage the noncompliant department.", "Disclose the source of the problem to the auditors and let them decide.", "Gain leadership approval for the noncompliance."], 2)
q("Your agile team is performing very well, but the sponsor says it won't meet deadlines because difficult user stories are coming. What should the PM show the sponsor?",
  ["The sprint burndown chart", "Team velocity", "A burnup chart", "Address the sponsor's concern with the PO first; ask what they need to be reassured and share that artifact"], 3)
q("A business transformation project has delivered one of four phases. To enhance team performance and empower members, which two actions should the PM take? (Choose two.)",
  ["Encourage team members to cross-check decisions with the PM.", "Vet all decisions before execution.", "Allow team members to make limited decisions.", "Organize and assign team members to tasks where they have strengths.", "Support team members to make decisions in their areas of strength."], [3, 4],
  "Playing to strengths and empowering decisions in those areas raises ownership and performance.")
q("In a hybrid project, the contract sets deliverables per quarter. The customer wants to move the second milestone into the first quarter; the PM says that's not feasible unless its requirements change. Which two actions should the PM take? (Choose two.)",
  ["Convince the customer to leave the milestone in place.", "Ask the customer for their priorities for the second milestone's requirements.", "Tell the customer that moving it has a very high cost impact.", "Escalate to upper management with a plan.", "Discuss with the development team which second-milestone requirements can be done in the first quarter."], [1, 4])
q("A customer experience project has many unresolved customer queries every day and the service team is overwhelmed. Which two actions should the PM take? (Choose two.)",
  ["Contact customers in batches to say the issues are being worked on.", "Confirm the issues truly exist with a survey and other analyses.", "Deploy solutions that track, prioritize and resolve queries as soon as possible.", "Ask senior management to replace the customer service manager.", "Have the team prioritize this week's queries."], [1, 2],
  "Confirm the real issue with data, and put a system in place to track and resolve queries.")
q("A global team's deliverables all fail to meet requirements. What should the project manager do first?",
  ["Warn the team on a call that disciplinary action will follow more noncompliant deliverables.", "Discuss the process used to create the deliverables with the team to see if there was a misunderstanding.", "Tell the sponsor the schedule is slipping because of rework.", "Tell the team noncompliant deliverables must be reworked immediately."], 1, "Find the root cause first.")
q("By the end of the first sprint, a project lead notices one team member isn't performing well. Which form of communication should the lead use?",
  ["Informal written, such as a friendly reminder", "Formal verbal, such as a talk after the retrospective", "Formal written, such as an email copied to their manager", "Informal verbal, such as a conversation"], 3, "Direct and private, so the person can explain without feeling singled out. Go formal only if it persists.")
q("An agile team member got certified on a new tool but complains the rest of the team doesn't use it because they lack knowledge. How should the servant leader use emotional intelligence here?",
  ["Request budget to reward them so others get certified.", "Promote them to product owner.", "Ask them to use their new knowledge to train the team.", "Give an incentive to members who start using the tool."], 2)
q("A new team member replaces someone who left an agile project, and needs to contribute effectively quickly. What should the PM do?",
  ["Give them the same tasks as the previous member.", "Schedule knowledge transfer sessions and assign less complex tasks.", "Send technical documentation and schedule training next iteration.", "Have them complete all mandatory company training."], 1)
q("An agile PM notices one team member is building extensive knowledge in a specific area that others are likely to need in the future. What should the PM do?",
  ["Ask them to become an SME.", "Ask them to run a training session for the team.", "Ask them to produce a lessons learned document and share it.", "Ask them to record highlights the team may want."], 2, "Key words 'in the future': document it now and use it when needed.")
q("At the end of a project, the PM is asked to rate team members' performance. What should the PM mainly refer to?",
  ["Input from project stakeholders", "Feedback from the project sponsor", "Agreed-upon key performance indicators (KPIs)", "Competencies of team members"], 2)
q("A key stakeholder escalates all issues and requirements straight to the sponsor, and the team gets no direct communication from them. Which two actions should the PM take to improve the relationship? (Choose two.)",
  ["Train the team on emotional intelligence and status reporting", "Promote an adaptive, transparent environment where the team can easily talk with stakeholders", "Share detailed weekly status reports", "Submit performance reports and task assignments", "Schedule regular meetings with the key stakeholder for updates and feedback"], [1, 4])
q("A primary stakeholder can't attend status meetings, so the PM updates them informally. The PM is resigning and won't meet the new PM. How do they make sure updates continue?",
  ["Give the team guidance on this stakeholder's needs", "Update the stakeholder engagement plan with this stakeholder's specific communication needs", "Put instructions about the stakeholder in project documents", "Update the communications management plan with stakeholder engagement information"], 1,
  "The key phrase is 'specific communication needs for the stakeholder' — that belongs in the stakeholder engagement plan.")
q("On a fast-moving project, a hard-working remote team member confides to an on-site colleague that they don't feel rewarded or recognized. What should the project manager do?",
  ["Relocate them to another project via their functional manager.", "Send them their engagement contract.", "Inform HR and keep it quiet.", "Engage the remote team member, empathize, and let them know their contribution is appreciated."], 3)
q("Leadership wants more agile practices in a set of predictive construction projects, and the sponsor wants them adopted. Before mandating agile methods, what should the PM do first?",
  ["Provide agile training to the project team.", "Shift all projects to agile on a strict timeline.", "Pause projects to align to an agile cadence.", "Assess the organizational culture and readiness for the transformation."], 3)
q("A company is integrating its existing systems, and there are known issues in production. What should the project manager do?",
  ["Identify and remove impediments and mitigate the risks.", "Ensure the product owner reviews requirements with the team.", "Include acceptance criteria in the definition of done.", "Review quality control processes and procedures."], 0)
q("A customer returned components, complaining of poor quality. The PM is certain quality was maintained. How should the PM reassure the customer?",
  ["Show the tolerance and control limits.", "Show sample results from the current batch.", "Show a sample history of quality.", "Show the quality control measurements."], 3)
q("In the review of iteration five of six, a customer adds a new regulatory feature that exceeds the capacity of the remaining iteration. What should the project lead do?",
  ["Register an issue and escalate to the sponsor.", "Invite stakeholders to discuss a new prioritization.", "Estimate the impact and consult with the product owner.", "Increase team capacity to finish on time."], 2)
q("Delays forced overtime and caused misunderstandings in the team. The sponsor has allocated a monetary award. How should the PM use it?",
  ["Meet with the team members and ask them how to spend it.", "Arrange a luncheon with team-building sessions.", "Draft a points system to split the money.", "Give it to team leaders to spend as they see fit."], 0)
q("A new product launch is at an early stage with evolving requirements. Because of competition, the customer wants to launch with flexible scope. The team plans to start from a similar project's forecast. Which approach suits this?",
  ["Execute it as a Scrum project.", "Use the same approach as the reference project.", "Execute it with stage gates.", "Execute it as a predictive project."], 0)

r("WSJF: A product team is considering three features:\nFeature A — cost of delay $10,000/month, duration 2 months\nFeature B — cost of delay $5,000/month, duration 1 month\nFeature C — cost of delay $2,000/month, duration 3 months\nWhich feature should be prioritized based on WSJF (Weighted Shortest Job First)?",
  "WSJF = cost of delay ÷ duration → A = 5,000, B = 5,000, C ≈ 667.\nA and B tie; the doc picks Feature B, the shorter job.")
r("Prioritise by business value and effort:\nTask 1 — value 8, 2 weeks\nTask 2 — value 8, 4 weeks\nTask 3 — value 2, 10 weeks\nTask 4 — value 4, 2 weeks",
  "Pick the highest value ÷ effort: Task 1 (8 ÷ 2 = 4).")
r("Drag and drop: match Scrum master / Product owner / Development team to 'Servant leader' and 'Continuously analyses the business environment'.",
  "Scrum master → servant leader\nProduct owner → continuously analyses the business environment")
r("Map these stakeholders on a power/influence grid:\n1. Managing director tracking the product's market edge\n2. Finance director who approves the budget but skips reviews\n3. Sales rep who gave negative feedback on a feature\n4. HR intern happy with the interface",
  "High power, high influence → managing director\nHigh power, low influence → finance director\nLow power, high influence → sales representative\nLow power, low influence → HR intern")
r("Match each activity to its approach: estimate 'tire compound mixing' duration for the schedule · assign story points to backlog items · get team members' support to estimate · make each phase end when an iteration ends.",
  "Estimate duration for the schedule → traditional (predictive)\nStory points in the backlog → agile\nTeam support to estimate → all methodologies\nPhases ending with iterations → hybrid")
r("The client says the project needs to be stopped and the PM calls for immediate action. Which tool does the PM use? (Options in the doc were incomplete: cost-benefit analysis, metric-driven decision making, …)",
  "The doc's answer: metric-driven decision making — not cost-benefit analysis, because cost isn't the only reason to stop a project.")
r("A Scrum team is analysing its burndown chart on day 4 of a 15-day sprint (chart not available here). What should the team do next?\nA. Ask the PO to cut low-priority stories\nB. Continue — progress shows buffers\nC. Pull in additional stories\nD. Continue as planned and keep monitoring",
  "The doc's answer: D — continue with the sprint as planned and keep monitoring.")
r("A burnup chart for a 7-day sprint shows the scope line jumping up around day 3 (chart not available here). What should the project lead raise with the PO and team?\nA. The PO shouldn't change sprint commitments\nB. The team is accepting too much work after the sprint started\nC. The team isn't meeting the PO's expectations\nD. They should have stopped on day 4 and started a new sprint",
  "The doc's answer: B — scope was added after the sprint started.")

out = []
for i, x in enumerate(S, 1):
    x = {k: v for k, v in x.items() if v not in (None, "")}
    x["id"] = f"rc-{i}"; x["n"] = i
    if isinstance(x.get("answer"), list): x["multi"] = len(x["answer"])
    if not x.get("reveal") and not x.get("why"): x["why"] = "Answer as given in the doc."
    out.append(x)
json.dump(out, open("/home/claude/build/recent.json", "w"), ensure_ascii=False)
print(len(out), "items;", sum(1 for x in out if x.get("reveal")), "reveal")
