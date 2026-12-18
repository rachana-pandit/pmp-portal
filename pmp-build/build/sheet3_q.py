# SHEET 3 ("Full length exam 3", Visakh) — rebuilt from the video transcripts.
# The video often reads only the options it discusses; any option not read out is flagged in contra.py.
Q = []
def add(n, q, o, a, e, m=""):
    Q.append(dict(n=n, q=q, o=o, a=a, e=e, m=m))

add(1, "A company started a project to build a hydroelectric power plant. Analysis of regulatory, safety and security issues showed many compliance requirements that are hard to implement. Some stakeholders argue that the compliance requirements differ in importance and aren't well justified. What should the project manager do?",
    ["Increase stakeholder awareness about the compliance requirements",
     "Review the stakeholder engagement plan",
     "Escalate the compliance concerns and differing stakeholder opinions to the sponsor",
     "Optimise the alignment between stakeholder expectations and project objectives"],
    0, "The pain point is stakeholders' differing understanding of compliance, so educate them so everyone is on the same page. B doesn't address it, C escalates something within the PM's control, and D is off-topic.",
    "Educate · Escalate only when helpless")

add(2, "A project manager is assigned a project with a virtual, multicultural team from various countries and must prepare a kickoff meeting. What should the project manager do to prepare?",
    ["Set rules and regulations that must be followed during the project",
     "Ask the sponsor for different resources",
     "Consider the various time zones, communication capabilities and possible constraints",
     "Make the sponsor's language the official project communication language"],
    2, "A distributed, multicultural team needs time zones and communication constraints considered. A is irrelevant and dictatorial ('must'), B troubles the sponsor, and D ignores the team.",
    "Avoid 'must' · Don't trouble the sponsor")

add(3, "An agile project manager in country A works with a development team and analyst in country B and a QA team in country C. During the second sprint, some test cases failed: the business analyst had changed acceptance criteria and told only their local team. What should be implemented going forward to prevent this?",
    ["Password protection on user stories",
     "Signed change control documentation",
     "Automatic change notifications from the user story tool",
     "Backlog grooming (refinement) sessions"],
    3, "Refinement brings the whole team and the product owner together to keep the backlog clear and current, so changes are shared with everyone. B is a predictive control, C relies on a tool without fixing the collaboration gap, and A is irrelevant.",
    "Preventive · Agile = collaboration over process")

add(4, "Two project managers both identify the same subject matter expert as critical to their projects. Project A is predictive and Project B is agile. How should the SME be assigned?",
    ["To Project A, because its planning assumed the SME would be available",
     "To Project B, because success in an agile project depends on technical excellence",
     "To the project with the highest score in the programme, to improve the likelihood of success",
     "Split the SME's time equally between the two projects"],
    2, "Be neutral and decide on value (for example, NPV or IRR scores). The predictive/agile labels are a distraction.",
    "Value-based decision · Ignore distractions")

add(5, "During a daily stand-up, a team member says a user story planned for the sprint has become invalid because of a recently announced policy change. What should the project manager do?",
    ["Close the user story related to the policy change and explain that it is no longer valid",
     "Remove the user story from the current sprint and schedule it for the next sprint",
     "Tell stakeholders that user stories committed to a sprint can't be modified",
     "Expedite the completion of the current sprint"],
    0, "Trust the team member: an invalid story is closed with a reason. Carrying it into the next sprint (B) makes no sense, C is rigid, and sprint length is fixed (D).",
    "Trust the team · Fixed time boxes")

add(6, "A project will run in a high-inflation environment. Which type of contract should be used?",
    ["Cost plus incentive fee", "Firm fixed price", "Fixed price with economic price adjustment", "Time and materials"],
    2, "An economic price adjustment clause covers inflation and swings in raw material or currency prices; the other contracts don't address inflation directly.",
    "FP-EPA for inflation")

add(7, "During a design workshop, engineers ask the project manager about the safety and environmental prerequisites for the new robots' operating procedures. What should the project manager do?",
    ["Hire a specialised engineer",
     "Provide the team with the organisational process assets",
     "Look into the lessons learned register",
     "Refer the team to the project charter"],
    1, "Company-wide standards and procedures live in the OPAs. Lessons learned are project-specific experiences, and don't look outside for solutions the company already has (A).",
    "OPA = company standards · Solution within")

add(8, "The lead sales manager and team can't submit a status report on time, and the report doesn't meet expectations. What should the project manager do first?",
    ["Evaluate the team's understanding of the action plan by requesting their feedback",
     "Confirm the plan is documented and shared with the team and stakeholders",
     "Increase the frequency of status reporting",
     "Give the team more time to complete the report"],
    0, "Find the root cause first by asking the team. B, C and D assume causes and jump to fixes.",
    "No idea → get an idea")

add(9, "A new project manager is assigned to a project in execution that has just completed the first phase's deliverables. In a workshop on phase two's scope, a couple of stakeholders complain they weren't told about the benefits already delivered. What should the project manager do?",
    ["Escalate the complaint to the sponsor",
     "Discuss it with the change manager and update the communication management plan",
     "Record the complaint in the issue log",
     "Update the risk management plan"],
    2, "It has already happened, so it's an issue: log it as the first step (the question isn't asking for the full solution). It isn't a risk (D), and don't escalate (A).",
    "Risk vs issue · First step")

add(10, "An organisation requires project managers to carry out two audits: one of their own project and one of another project. After a recent review, team members complain it isn't fair to be audited by someone outside the project. What should the project manager do to avoid this in future?",
    ["Complete audits less frequently",
     "Use casual meetings instead of audits",
     "Include the company's audit policy in the project scope management plan",
     "Ask the organisation to remind all staff that audits are a requirement"],
    2, "Put the audit work into the plan so concerns come up and get settled during planning. Frequency (A) isn't the problem, B undermines the audit, and D is the PM shying away.",
    "Preventive · PM shying away")

add(11, "A project is in planning and needs a lot of time and effort for data collection and analysis. The sponsor asks the project manager to skip a planned focus group and brainstorming session to speed things up. What should the project manager do next?",
    ["Report the issue to the project steering committee",
     "Acknowledge the sponsor's request and keep the sessions anyway",
     "Tell the sponsor that skipping the sessions will jeopardise the project",
     "Meet with the sponsor to understand the reason for the time constraint"],
    3, "You don't know why the sponsor wants this (no idea → get an idea), so listen first. A escalates, B is the 'good boy' approach, and C lectures without understanding.",
    "No idea → get an idea")

add(12, "A remote team plans to take three days off for a national holiday. The project manager asks them to work through the holiday to meet the iteration deliverable. What should the project manager have done to avoid this conflict?",
    ["Defined and communicated the team values",
     "Clarified the project milestones",
     "Set ground rules",
     "Escalated to the functional manager"],
    0, "The root cause is mismatched expectations about how the team works (for example, holidays and weekends), which is a matter of team values. Ground rules and milestones cascade from those values.",
    "Team charter: values → ground rules")

add(13, "Halfway through a year-long project, a hardware supplier notifies the project manager of a price increase due to exchange-rate fluctuations. The project manager is unsure of their negotiating authority. Which document should the project manager refer to?",
    ["Risk register", "Procurement management plan", "Project charter", "Communication strategy"],
    1, "The procurement management plan (and the contract type it sets) defines how to handle price changes and who may negotiate. The charter is high level, and the risk register is for anticipated risks.",
    "No idea → get an idea · Procurement plan")

add(14, "In the early stages of team formation, a project manager can't focus on their main tasks because team members constantly ask for help resolving conflicts about how to interpret the client's requirements. What should the project manager do?",
    ["Empower the team to resolve the conflicts among themselves",
     "Spend time resolving these conflicts with the team",
     "Use a conflict resolution committee to help resolve these conflicts",
     "Escalate the conflicts to the sponsor"],
    0, "Teach them to fish: empowering the team fixes the root cause permanently. B is a daily fix, C is too formal for small disagreements, and D escalates.",
    "Empower · Root cause")

add(15, "A project manager observes that team members are not collaborating or being proactive. What should the project manager have done at the beginning of the project to achieve a better environment?",
    ["Conducted an assessment of team dynamics",
     "Assigned all tasks at the beginning of the project",
     "Held additional meetings",
     "Set up an incentive programme"],
    0, "A preventive question: assessing team dynamics early would have revealed this behaviour. Assigning tasks or adding meetings doesn't guarantee proactivity.",
    "Preventive · Assess the team")

add(16, "A project manager is assigned a complex project with significant legal, regulatory and contractual requirements. However, these requirements are not yet defined and finalised. What should the project manager do?",
    ["Focus on project deliverables instead, since fulfilling these requirements isn't the project manager's responsibility",
     "Contact the product owner and highlight the project risk from delays in meeting these requirements",
     "Contact the product owner and the legal department to review the project status and progress in defining these requirements",
     "Delay finalising the requirements until the end of the project"],
    2, "Legal, regulatory, compliance, statutory and standards issues need the in-house experts, alongside the PO. A disowns the problem, B treats an issue as a risk and leaves out the experts, and D does nothing.",
    "Five external keywords → experts · Watch for 'however'")

add(17, "In an innovative project, the sponsor wants a creative, large data-processing platform. However, its functionality can't be described clearly in the requirements, and every output showing progress will be demonstrated to management to secure continued investment. Which approach should be used?",
    ["Predictive", "Iterative with a fixed scope baseline", "Agile", "Hybrid"],
    2, "Unclear requirements plus incremental demos of value point clearly to agile. Hybrid is for when you're torn between predictive and agile, which isn't the case here; a high-level vision exists in every project.",
    "Life-cycle selection")

add(18, "One delivery team member complains about their workload and number of priorities. Another says they can't do their own work because of the first member's lack of progress. Both are demotivated. What should the project manager do to improve team performance?",
    ["Find common ground between the two so they know they have areas of agreement",
     "Recognise that emotions are part of the issue and address them first",
     "Use conflict resolution techniques to avoid the situation getting out of control",
     "Use stakeholder engagement tools and escalate the situation"],
    1, "Both are genuine and emotional; lead with emotional intelligence first. A is impractical, it isn't a fight getting out of control (C), and D escalates.",
    "Emotional intelligence · Golden Circle")

add(19, "A project manager is running an internal project for the organisation's PMO. The original sponsor, a PMO leader, has been replaced, and the new leader doesn't see much value in the project. What should the project manager do?",
    ["Set up a second kickoff meeting with the new PMO leader and the project team",
     "Use previous data to get sponsorship from the new PMO leader, since the project was effective",
     "Use the benefits tracked throughout the project to prove its value",
     "Continue the project, since it's already approved and in progress, and inform the new leader"],
    2, "Show the value with benefits tracked continuously up to now. B uses a static snapshot from the past, A is a 'what' that doesn't guarantee buy-in, and D ignores the sponsor.",
    "Benefits tracking · Golden Circle")

add(20, "A specialised team member has just learned they must leave for several weeks, with about two working days before they go, and won't be reachable through any channel. A key deadline is approaching. What should the project manager do?",
    ["Ask the team member to work with their peers on knowledge sharing",
     "Ask the team members to hold a special team meeting",
     "Ask the team member to identify their specialised tasks",
     "Ask the team member to complete as much work as they can now"],
    1, "A team meeting lets the self-organising, T-shaped team work out together who will cover what. A stops at knowledge sharing, C involves only the leaver, and D is unrealistic pressure.",
    "Self-organising · General > specific")

add(21, "A product backlog has 1,500 story points. The team's velocity is 50 points per one-week sprint. How long will it take to complete the backlog?",
    ["15 weeks", "30 weeks", "50 weeks", "75 weeks"],
    1, "1,500 ÷ 50 = 30 sprints, and at one week per sprint that's 30 weeks.",
    "Velocity maths")

add(22, "A senior team member was very influential and played a crucial role in past projects but no longer has a crucial role in the new project, and is demotivated. What should the project manager do?",
    ["Arrange a team meeting to increase motivation",
     "Provide incentives to increase motivation",
     "Ask the functional manager to speak with the team member",
     "Arrange a one-to-one meeting with the team member"],
    3, "It's one person's emotional issue, so connect one-to-one. A team meeting may embarrass them, money won't restore their sense of importance, and C is the PM shying away.",
    "One-to-one · Emotional connect · PM shying away")

add(23, "A customer asks to replace a planned piece of hardware with one that has more features and a lower price. What should the project manager do?",
    ["Evaluate the new features to make sure they align with the customer's business needs",
     "Buy the hardware, since it will reduce project cost",
     "Confirm with the project team that the new features are available in the hardware",
     "Seek approval from the procurement manager"],
    0, "Every change is evaluated for impact and then goes to the CCB, whoever asks. Cost isn't the only factor (B), C is irrelevant, and D assumes the wrong approver.",
    "Change: evaluate → CCB")

add(24, "A pilot agile project is delivering increments as planned. However, top management is concerned because it doesn't see the value the project adds. How should the project manager communicate the value?",
    ["Make top management a permanent part of the sprint review",
     "Send top management weekly status reports",
     "Invite top management to a retrospective session to discuss the concern",
     "Customise progress reports to address top management's requirements"],
    2, "Inviting them collaborates and lets you learn what they need (no idea → get an idea). A is impractical, B is an arbitrary, report-heavy 'what', and D assumes you already know their requirements.",
    "Collaborate · No idea → get an idea")

add(25, "At the start of an agile project, the project manager is developing the project charter, but the team can't agree on team values. Which value should the project manager highlight?",
    ["Definition of done", "Respecting the time box", "Project ceremonies", "Sustainable pace"],
    3, "Team values are about how the team works, such as how hard and how long; sustainable pace is that value. The others are practices, not values.",
    "Team values · Ignore who writes the charter")

add(26, "During sign-off of a strategic project that ran over budget, the project manager couldn't justify the extra spending in terms of business value realised. What should the project manager have done to avoid this?",
    ["Presented an evaluation of the potential benefits in the initial business case as enough to justify the additional expense",
     "Measured and tracked the benefits identified in the business case throughout the project life cycle",
     "Asked the sponsor to approve the additional costs at the end of the project",
     "Reduced scope to stay within budget"],
    1, "Continuous benefits tracking justifies spending as it happens. A relies on a static, initial estimate that doesn't explain the overspend.",
    "Preventive · Benefits tracking")

add(27, "A project is under way with team members in two countries. One side says the other is too slow and often takes scheduled days off; the other side values work-life balance. What should the project manager do?",
    ["Review the team charter with the team members",
     "Review the communication management plan and update it if needed",
     "Organise cultural training",
     "Investigate the root cause"],
    0, "This is a clash of working styles and expectations, which the team charter's ground rules and values settle; reviewing it gets everyone back on the same page. Communication isn't the issue (B), and conflicts like this are managed rather than root-caused (D).",
    "Team charter · Conflicts aren't root-caused")

add(28, "An agile team is receiving many unplanned enhancement requests during an iteration, which is slowing its work. How should the project manager or Scrum Master resolve this impediment?",
    ["Ask the team to spend additional effort",
     "Ask the product owner to include the enhancements in the current iteration",
     "Ask the team to reprioritise",
     "Ask the product owner to add the requests to the product backlog"],
    3, "Shield the team: new requests go to the backlog for the PO to prioritise. A overloads the team, B accepts the disruption, and prioritising is the PO's job, not the team's (C).",
    "Protect the sprint · PO prioritises")

add(29, "Where can a servant leadership mindset be applied?",
    ["To any project situation",
     "Only in agile projects",
     "Only in hybrid projects",
     "Only in projects with financial impact"],
    0, "Servant leadership is a mindset (empower, support, care for the team) that works in any project, even a predictive dam build, and even at home. 'More suited to agile' doesn't mean 'only agile'.",
    "Servant leadership everywhere")

add(30, "A risk identified at the start of a project had a response plan. Unforeseen circumstances have raised the risk level, and the project manager has a new, more efficient response that differs from the original plan. What should the project manager do?",
    ["Continue with the original response plan",
     "Update the risk management plan and implement the new response",
     "Escalate the risk to the sponsor",
     "Implement a contingency response and inform stakeholders afterwards"],
    1, "The original response no longer fits, so document the new response, then implement it. D acts first and informs later, using a 'contingency response' that no longer applies.",
    "Update, then act")

add(31, "What is the contingency reserve used for?",
    ["Covering inflation on every work package",
     "Covering unknown risks",
     "Responding to the identified (known) risks in the risk register",
     "Paying for approved scope changes"],
    2, "Contingency reserve is earmarked for identified risks (R1, R2…). Unknown unknowns are covered by the management reserve.",
    "Contingency = known risks")

add(32, "A new agile team has members in three countries across five time zones. What should the project manager do first to ensure effective communication?",
    ["Schedule a virtual meeting and introduce the team members",
     "Establish guidelines for team communication",
     "Set up recurring meetings until all team members are familiar with each other",
     "Co-locate team members for a short time to improve communication"],
    1, "Guidelines (the 'how') cover everything else — the introductions, recurring meetings and co-location in A, C and D are all 'whats' that would fall under them.",
    "Golden Circle: how > what")

add(33, "The communication plan says the project manager communicates with a key stakeholder only by phone. Three weeks into execution, the stakeholder starts making more and more redundant, ad hoc requests. How should the project manager address this?",
    ["Continue with the phone calls",
     "Meet with the stakeholder to discuss their communication needs and expectations",
     "Email the stakeholder requesting a change in communication approach",
     "Escalate to the sponsor"],
    1, "You don't know why the requests spiked (no idea → get an idea), so talk to them interactively ('meet' doesn't have to be in person). Email to a phone person won't work (C).",
    "No idea → get an idea")

add(34, "The sponsor asks the project manager to change the product's theme colour to blue. What should the project manager do?",
    ["Follow the change control process",
     "Make the change, since the sponsor requested it",
     "Ask the team to change the colour in the next iteration",
     "Ask the procurement department to change the theme colour to align with the sponsor's request"],
    0, "Every change, however small and whoever asks (sponsor, CEO, 'God'), goes through change control and impact analysis. Being a software project doesn't make it agile; many have a CAB or CCB.",
    "Change control always")

add(35, "In an agile team, there is trust among members, but most decisions are made by a few experienced members. What should the project manager do to build a high-performing team?",
    ["Discourage the vocal team members",
     "Involve management",
     "Coach the team so all members offer ideas and decisions are made by team consensus",
     "Raise the issue in the retrospective and formalise team agreements"],
    2, "Coach the team toward consensus techniques (fist of five, polling) so every voice counts. A silences people, B escalates, and D blows a behaviour issue up into a formal 'issue'.",
    "Coach · Consensus")

add(36, "Why are subject matter experts invited to risk identification?",
    ["To use their specialised expertise to identify new risks and help address high risks",
     "To approve the risk register",
     "To own all risk responses",
     "To replace the project team in risk analysis"],
    0, "SMEs bring specialised experience that helps identify risks and handle high-risk items.",
    "SMEs in risk identification")

add(37, "In a hybrid project, the customer doesn't understand why they need to be involved throughout, and rework is beyond acceptable levels as a result. What should the project manager do?",
    ["Instruct the customer to attend all meetings",
     "Escalate to the sponsor",
     "Educate the customer on the importance of their continuous involvement",
     "Reduce the scope to limit rework"],
    2, "PMs and Scrum Masters can educate anyone, including customers. Avoid words like instruct, direct, order and escalate.",
    "Right to educate · Avoid 'instruct'")

add(38, "On a large team, members aren't interacting, which is hurting performance and quality. What should the project manager do to grow the team dynamics?",
    ["Hold meetings to understand the issue",
     "Notify supervisors about the lack of cooperation",
     "Add the lack of team communication as a risk",
     "Refer to lessons learned to see how it was handled before"],
    0, "Find out why first (no idea → get an idea). B is a postman's escalation, interpersonal problems don't go in the risk register (C), and D may not fit this context.",
    "No idea → get an idea")

add(39, "A project manager realises the team needs training on a specific technology the project requires. What should the project manager do to mitigate this risk?",
    ["Assess the team's knowledge of the technology and look for recommended training options",
     "Contract an expert provider to do the work that uses that technology",
     "Create an item in the risk log and notify the sponsor",
     "Fix any training gaps as they arise during the project"],
    0, "Assess the gap, then choose the right training. B is vague on cost and time, C logs a known problem and troubles the sponsor, and D is reactive.",
    "Assess before training")

add(40, "While planning a global solution, a team member raises a concern in a daily meeting and proposes replacing the current technology with one better aligned with the country's data privacy policies. What should the project manager do next?",
    ["Ask the architecture owner to assess the proposal and evaluate its readiness",
     "Review the organisational process assets and share the latest policies with the team",
     "Check with the customer",
     "Get support from the IT department on the feasibility of the new technology"],
    1, "A concern isn't a fact. Check the company's own policies (OPA) first; they may already cover the country's data privacy rules. A and D jump into evaluating a replacement before knowing one is needed.",
    "Concern ≠ fact · OPA first")

add(41, "A project manager leads a hybrid project with a self-organising team that can't identify the scope for the next increment. How should the project manager, as a servant leader, help?",
    ["Facilitate the choice by enabling the team to explore different options so their merits become clear",
     "Decide the scope for the team",
     "Collaborate with a subject matter expert to determine the best technical approach for the next increment",
     "Escalate to the product owner"],
    0, "Self-organising teams need facilitation, not direction. C goes outside the team and addresses technical approach, not scope.",
    "Facilitate · Solution within the team")

add(42, "A team member in an agile team resigns. What should the project manager do?",
    ["Ask the remaining team members to take over the work",
     "Hire a replacement immediately",
     "Accelerate knowledge sharing within the cross-functional team",
     "Discuss the situation with the product owner, including velocity impact and whether more resources are needed"],
    3, "Velocity and workload are affected; decide together with the PO. Knowledge sharing alone (C) loads the remaining members with extra work, which is not servant leadership.",
    "Servant leader protects workload")

add(43, "A project manager in a matrix organisation is managing a software project due to finish in a month. Errors in the code are steadily increasing; the development lead says this is normal, but the project manager is concerned. What should the project manager do?",
    ["Escalate to the functional manager",
     "Direct the team to continue development to avoid missing the deadline, noting that the risk has been mitigated",
     "Examine the quality metrics to determine whether the project complies with documented quality requirements",
     "Add more testers"],
    2, "Validate against the quality metrics, which may show that rising errors are expected at this stage. B uses 'direct', ignores the data and assumes a mitigated risk.",
    "Validate with data · Avoid 'direct'")

add(44, "A third-party provider is implementing a custom solution. The project manager must make sure the local team can support the solution. What should the project manager ensure?",
    ["Support requirements are recorded in lessons learned",
     "The local team accepts and signs the transition plan before the project closes",
     "Technical documents are complete and stored in a shared repository",
     "The provider offers a warranty"],
    1, "A transition plan includes readiness checks (training, capability) that the receiving team signs off. Lessons learned are reactive, and documents in a repository don't guarantee capability.",
    "Transition sign-off")

add(45, "An ongoing project has a high degree of change. To evaluate how the security team will influence project performance, what should the project manager create?",
    ["A stakeholder engagement assessment matrix",
     "A RACI chart",
     "A risk register entry",
     "A communication plan"],
    0, "The engagement assessment matrix shows whether stakeholders are unaware, resistant, neutral, supportive or leading.",
    "Engagement assessment matrix")

add(46, "After nine months, a project releases a new product to its customer. The client says many features are missing. What should the project manager do?",
    ["Evaluate the missing features with the client and plan to include them in the next nine months",
     "Move to an agile life cycle with shorter iterations so the team can evaluate value with stakeholders",
     "Start the project over",
     "Request more funding"],
    1, "Shorter iterations with frequent customer feedback fix the cause (the 'how'). A assumes another nine-month cycle.",
    "Golden Circle: how > what")

add(47, "A team has completed all the must-have and should-have features for the MVP. What should the project manager do?",
    ["Update the project management plan",
     "Submit a change request",
     "Complete the sprint review and release the MVP with the completed features",
     "Estimate the remaining features"],
    2, "Must-haves plus should-haves are enough for an MVP, so release it. A and B are predictive steps; the sprint and MVP context is agile.",
    "MVP")

add(48, "While building the team, the project manager finds some members are focused on personal development and others on technical skills. What should the project manager do?",
    ["Work with the functional managers",
     "Analyse each member's skills against project requirements to find gaps, then develop an action plan",
     "Demo to the customer",
     "Let the team self-organise"],
    1, "Map skills to requirements, then plan. A shies away from responsibility.",
    "Gap analysis · PM shying away")

add(49, "During week two of a two-week sprint, a team member has an emergency. What should the project manager do?",
    ["Ask the product manager to reduce the scope",
     "Ask the team to reprioritise the delivery scope",
     "Reassign work and give team members additional responsibility",
     "Add a new team member to the project team"],
    1, "Team first: let the team (with the PO) decide how to adjust. A, C and D decide for the team.",
    "Team first · Facilitate")

add(50, "A project is behind schedule. The project manager intends to finish as planned without additional cost. Which technique should be used?",
    ["Crashing", "Fast tracking", "Resource levelling", "Scope reduction"],
    1, "Fast tracking overlaps activities without adding cost; crashing adds resources and cost.",
    "Fast tracking vs crashing")

add(51, "A project to give customers real-time shipment tracking has ongoing disputes about how user stories contribute to project success: some members prioritise speed, others accuracy. What should the project manager do?",
    ["Ask the product manager to meet with the team",
     "Meet with the business sponsor to get clarification",
     "Revisit the project charter",
     "Verify that the user stories align with overall business objectives and project goals"],
    3, "A story contributes to success when it delivers value, so check it against business objectives. Don't keep editing the charter, don't trouble the sponsor, and don't step out of the loop.",
    "Value · Business objectives")

add(52, "A project manager built an agile plan to deliver quickly. However, the project is complex and requirements are unclear, so the schedule is at risk. What should the project manager do to get back on track?",
    ["Re-baseline the schedule",
     "Review the product backlog with the team",
     "Increase the number of stand-up meetings",
     "Adjust the plan to use a more iterative life cycle"],
    1, "In agile you work the backlog with the team. Re-baselining is predictive, more stand-ups won't fix the schedule, and iterative cycles are for refinement (R&D), not speed.",
    "Agile tools")

add(53, "An agile team is planning a two-week iteration. In the last few iterations, the product owner made changes and reprioritised features mid-iteration, affecting deliverables. What should the project manager do first?",
    ["Escalate to the sponsor",
     "Tell the team to ignore the change requests",
     "Explain to the product owner the implications of making changes during an iteration",
     "Ask the product owner to make changes as needed, since agile is about responding to change"],
    2, "Educate the PO: mid-iteration changes disrupt the team. Agile welcomes change between iterations, not during one.",
    "Right to educate · Protect the iteration")

add(54, "A team completed all deliverables to the sponsor's requirements. The project manager wants to evaluate whether the project delivered value to the sponsor. What should the project manager evaluate?",
    ["The alignment of all completed deliverables with the initial requirements",
     "Whether the project maximised income",
     "The extent to which the delivered value matches the sponsor's expectations",
     "The project's overall adherence to scope, time and budget constraints"],
    0, "Value closes the loop back to the initial requirements. Meeting scope, time and budget is the PM's basic job, not value (D); income isn't every project's aim (B); and 'expectations' are subjective and not PMP language (C).",
    "Deliverables ≠ value · Prefer PMP terms")

add(55, "An agile team has 1,040 story points remaining, delivers 65 points per two-week sprint, and works four weeks per month. Roughly how long will it take?",
    ["4 months", "6 months", "8 months", "16 months"],
    2, "1,040 ÷ 65 = 16 sprints, × 2 weeks = 32 weeks, which is about 8 months.",
    "Velocity maths")

add(56, "A team member unfamiliar with the subject matter is struggling with a complex deliverable. What should the project manager do to make sure they can take on similar challenges in future?",
    ["Arrange training for the team member on the subject matter",
     "Reassign the deliverable to someone else",
     "Hire an expert",
     "Extend the deadline"],
    0, "For future capability, build the skill through training.",
    "Develop people")

add(57, "A large project has been progressing steadily. However, the team recently struggled to complete some complex stories and maintain velocity. What should the project manager do to improve team performance?",
    ["Focus on servant leadership",
     "Perform a root cause analysis",
     "Seek insight from a mentor",
     "Improve team communication"],
    3, "A least-worst choice: the question asks for an improvement, and the problem is general. Servant leadership is a given, mentors are outsiders, and RCA would be 'first', not the improvement.",
    "Least-worst · 'First' vs 'solution' questions")

add(58, "A new product was accepted by the customer. Two weeks later, the customer complains that its functionality is incomplete. What should the project manager have done?",
    ["Requested an inspection of the product",
     "Validated the scope with the customer",
     "Escalated to the sponsor",
     "Reviewed the validate scope process"],
    1, "Validate scope means the customer formally checks the deliverable against the requirements before sign-off. Inspection is internal, and D would apply only if validation had been done badly.",
    "Validate scope")

add(59, "A team's performance has declined over the last three iterations, and members raised concerns in the retrospective. What should the project manager do?",
    ["Identify potential failure points based on the iteration outcomes",
     "Motivate the team to perform better",
     "Focus on remediation, not merely on correcting the symptoms",
     "Compare team performance with other teams"],
    2, "Fix the underlying cause, not just the symptom (A treats this instance only). B is vague, and never compare teams (D).",
    "Root cause over symptoms")

add(60, "A supplier and client have agreed about 80% of the scope. The client has a fixed budget and completion date and wants the best possible business value by growing scope on a best-effort basis. What should the project manager do?",
    ["Create the contract on the agreed scope and plan an addendum for scope changes",
     "Ensure a change control process is documented in the contract",
     "Propose a dynamic scope contract with a fixed number of iterations",
     "Increase the number of resources"],
    2, "Fixed time and cost with flexible remaining scope suits a dynamic scope contract with fixed iterations. Addenda and change control make the flexible 20% cumbersome, and the budget is fixed (D).",
    "Agile contracts")

add(61, "A project manager takes over a project after the previous PM resigned. Reviewing documents, they find major deviations in the procurement process the previous PM used to engage some service providers. What should the project manager do next?",
    ["Call the previous project manager",
     "Contact the service providers to discuss the deviations and demand they resolve the issue",
     "Report the service providers and the previous project manager to the ethics committee",
     "Flag the abnormal procurement process as a critical issue for senior management's attention"],
    3, "A rare case for escalation: a serious procurement irregularity beyond the new PM's control. The previous PM has left (A), don't 'demand' or air internal problems to outsiders (B), and ethics reporting needs proof (C).",
    "When to escalate: helpless")

add(62, "The sponsor calls a crisis meeting: the client has formally requested a drastic schedule compression to meet a legal deadline. What should the project manager do?",
    ["Start fast-tracking the schedule",
     "Implement the required changes to the project schedule",
     "Start crashing the schedule",
     "Prepare a change impact assessment for review and submit it to the CCB"],
    3, "Every change goes through impact analysis and the CCB. Picking crashing or fast-tracking yourself pre-empts the decision, and B is the 'good boy' approach.",
    "Change → impact → CCB · Analysis over action")

add(63, "During implementation of a major public infrastructure project, a serious quality issue is found that is likely to cause substantial delay. What should the project manager do?",
    ["Ignore the issue",
     "Delay the project until the quality issue is completely resolved",
     "Implement a strategy to address the issue without notifying stakeholders",
     "Meet with the project team and stakeholders to discuss the issue and possible solutions"],
    3, "Collaborate openly on resolution. Don't ignore, halt or hide it.",
    "Collaborate · Transparency")

add(64, "In a kickoff meeting, the sponsor says a key stakeholder won't have time for the project in the near future and would like to assign another stakeholder instead. What should the project manager do?",
    ["Request that the replacement have decision-making authority",
     "Set up a meeting with the replacement sponsor as soon as possible to discuss the agenda",
     "Request the sponsor's full attention",
     "Negotiate meeting times with the sponsor to catch up and facilitate decision-making"],
    3, "A least-worst, no-harm choice. B pressures busy people ('as soon as possible') and wrongly calls the stakeholder a 'replacement sponsor'; A and C aren't supported by the question.",
    "Least-worst")

add(65, "A new project manager replaces one who was transferred to another project. The team says the project is behind schedule because of delays in document approval from the customer. What should the project manager do first?",
    ["Meet with the customer to discuss the delay and negotiate new deadlines",
     "Talk to the previous project manager to understand the situation better",
     "Reach out to the customer to expedite document approvals",
     "Assess the impact of the delays on the project schedule and budget"],
    1, "Validate what the team says before acting; the previous PM is still reachable. Don't take unverified problems to the customer (A, C), and D assumes the delay is real (and adds budget).",
    "Validate first · Don't spill problems to outsiders")

add(66, "In an agile environment, some new team members struggle to understand how older team members achieved certain results. What should the project manager do?",
    ["Organise a stakeholder meeting",
     "Make sure team members focus on their tasks",
     "Assess the need for knowledge transfer",
     "Encourage and facilitate peer mentoring"],
    3, "Peer mentoring connects new and experienced members. The need is already clear (C), A is too broad, and B dismisses the problem.",
    "Peer mentoring")

add(67, "A new project manager takes over a project that is within budget and schedule. However, a key supplier says it won't be able to deliver critical materials as scheduled. What should the project manager do first?",
    ["Submit a change request to the change control board",
     "Review performance against the project baseline",
     "Take legal action against the defaulting supplier",
     "Document it and update the risk register"],
    1, "'Critical' material isn't necessarily on the critical path. Check the schedule and float first; the delay may be absorbed. The other options jump to action.",
    "Critical ≠ critical path · Review first")

add(68, "A stakeholder keeps bypassing the project manager and the team and goes directly to the sponsor with requests. What should the project manager do?",
    ["Escalate the behaviour to senior management",
     "Inform the whole team about the stakeholder's behaviour",
     "Ask the sponsor to stop responding to the stakeholder",
     "Meet with the stakeholder to understand their needs"],
    3, "Talk to that stakeholder privately (the polite version of 'what's the problem?'). Don't escalate or involve everyone.",
    "Understand needs · One-to-one")

add(69, "On a large team, members aren't interacting, which is hurting performance and quality. The project manager invited them to an after-work event to lift morale, but few attended. What should the project manager do?",
    ["Send a team survey to collect ideas",
     "Keep inviting members to after-work events",
     "Give occasional incentives to high performers",
     "Discuss concerns with each team member and establish a plan to improve team skills and help members grow"],
    3, "Talk to people to get at the root cause. Surveys are cold, repeating a failed tactic won't help, and this isn't about performance pay. 'Each' doesn't have to mean one-to-one.",
    "Discuss · Least-worst")

add(70, "To improve project performance and outcomes, a project manager is planning specific development activities for team members. What should the project manager do first?",
    ["Appraise team members' individual performance",
     "Question the team members",
     "Evaluate project performance",
     "Analyse the team members' capabilities"],
    0, "Appraisal (formal or informal) is the broad current-state check that tells you what development is needed. Project performance has already been evaluated (C), and capability is only one dimension (D).",
    "Assess before acting")

add(71, "While preparing a proposal, a new project manager finds the RFP references a government regulation, but some of its compliance details aren't available yet. Senior management says they will be ready at the right stage and tells the PM to continue. What should the project manager do?",
    ["Explain the consequences of non-compliance to senior management",
     "Document the interaction with senior management as an assumption in the risk register",
     "Verify the government regulation requirements and establish a compliance strategy",
     "Continue working on the proposal and update it as more compliance guidelines become available"],
    1, "Record it as an assumption (a RAID log can hold assumptions alongside risks) and keep validating it. D continues without recording anything, there is nothing yet to verify (C), and A lectures needlessly.",
    "Assumptions are logged and validated")

add(72, "The business manager and product owner want a more flexible way to add changes to the product backlog, worried about losing time to market against competitors. What should the project manager do?",
    ["Coach the product owner to prioritise backlog items according to business goals",
     "Review the assumption log and project management plan for changes",
     "Establish a change control board",
     "Allow key stakeholders to make changes to deliver the product faster"],
    0, "Good prioritisation enables an MVP and incremental delivery, which speeds time to market; coaching the PO is fine. A CCB kills flexibility, and D is vague.",
    "Coach · Prioritise for speed")

add(73, "An organisation is open to any project management approach, and the project manager realises agile would work better for the project. What should the project manager do?",
    ["Continue with a predictive approach",
     "Ask the PMO to decide",
     "Train the team on agile practices",
     "Hire an agile coach to run the project"],
    2, "Prepare the team for the approach that fits.",
    "Enable the team")

add(74, "A new project has just begun with team members in two countries, each working an eight-hour shift. Because of a seven-hour time difference, one site finishes its day as the other begins. What should the project manager do to promote communication?",
    ["Praise team members who work extra hours",
     "Host an online meeting during the overlapping hours",
     "Ask team members to follow the communication management plan",
     "Encourage team members to take work home"],
    1, "The project has just started (no plan or charter yet), and the question is specific about shifts, so facilitate meetings in the overlap window. C hands the problem off, and A and D encourage overwork.",
    "Facilitate · Read every detail")

add(75, "A project in implementation has a new project manager. Team members have no previous experience with the project's technology; however, they are experienced functional managers from various fields. What should the project manager do first?",
    ["Appraise individual team members' skills and assign new roles",
     "Ask the sponsor to replace the team members",
     "Identify the risks associated with the team's inexperience",
     "Proactively develop the team's skills and competencies"],
    0, "Treat the diverse background as a strength: assess skills, then map people to roles. Never replace people or trouble the sponsor (B), there's no clear risk (C), and D develops skills before assessing them.",
    "Appraise first · No replacing")

add(76, "A distributed team has just finished an iteration ahead of schedule. During the retrospective, a new member interrupts and asks everyone to repeat their role and what they worked on in the previous iteration. What should the project manager do?",
    ["Refer the new team member to the project management plan",
     "Tell the team member this would be best handled in another session",
     "Ask each team member to explain their role",
     "Ask the new member's functional manager to review the onboarding process"],
    1, "The retrospective isn't the place for this; politely redirect them. Agile doesn't run on a PM plan (A), C derails the session, and D shies away.",
    "Protect the ceremony's purpose")

add(77, "A project needs a local government permit. Getting it will cost about $40,000 and delay the project by 21 days. Working without it would incur a fine of about $1,900 per day. What should the project manager do?",
    ["Apply for the permit and accept the cost and delay",
     "Ignore the permit requirement",
     "Try to negotiate a pardon with the local government",
     "Allocate the fine amount as an additional project expense"],
    0, "Ethics and legal compliance come first, whatever the arithmetic. Budgeting for fines (D) normalises wrongdoing, B does nothing, and C isn't realistic.",
    "Ethics > cost")

add(78, "A proposed change would increase customer satisfaction but requires more resources. What should the project manager do?",
    ["Implement the change because it increases satisfaction",
     "Reject the change",
     "Document the proposed change and analyse its additional impact on time, cost and resources",
     "Ask the key stakeholder to decide"],
    2, "Every change is documented and its impact quantified ('more resources' — how many?) before it goes for approval.",
    "Change → impact analysis")

add(79, "A project manager on a temporary assignment leads a business project. In a daily meeting, it emerges that the PM's former department hasn't completed a task, which is delaying the current iteration. What should the project manager do?",
    ["Escalate to the product owner",
     "Create an entry on the impediment board and assign it",
     "Invite the project team to a swarming session to define a solution",
     "Leverage their network in the former department"],
    3, "Use your relationships to get the blocker cleared. Don't escalate to the wrong person (A), logging doesn't solve it (B), and the team can't fix another department's task (C).",
    "Use your influence")

add(80, "During planning, temporary resources helped the project manager estimate task durations. What should the project manager do before finalising the schedule?",
    ["Review the estimates with the actual team",
     "Check similar projects for task durations",
     "Add a risk for estimate accuracy",
     "Ask the sponsor to approve the estimates"],
    0, "Get buy-in from the people who will do the work; their commitment matters in both predictive and agile work.",
    "Team buy-in")

add(81, "At the first meeting of a road construction project, the project manager reminded the team to follow all rules. Later, some team members come late to meetings and ignore the ground rules. What should the project manager do?",
    ["Address the issue with the specific team members",
     "Remove the team members who don't follow the rules",
     "Promote only the team members who follow the rules",
     "Allow the team to investigate"],
    0, "Address it directly with the people involved. Removing people is out of the PMI dictionary.",
    "Address directly · No removing")

add(82, "While validating deliverables, the project manager finds a team member has been using an older version of the scope definition document, causing substantial errors. What should the project manager do?",
    ["Ask the team member to redo the work",
     "Update the project document register",
     "Establish a change control process for document versions",
     "Share the updated scope definition document with the team"],
    2, "Fix the root cause with version control for documents. D fixes it once only, and a 'project document register' is a made-up term.",
    "Fix permanently · Version control")

add(83, "At the end of one sprint, the team finds issues with work it had marked complete. What should have prevented this?",
    ["A definition of done",
     "Value stream mapping",
     "Working agreements",
     "A plan-driven approach"],
    0, "A rigorously applied definition of done is the checklist that confirms work is truly complete. Value stream mapping analyses the end-to-end flow, and working agreements are ground rules.",
    "Definition of done")

add(84, "A team on a hybrid new-product project learns, after the fourth sprint, that the exchange rate for imported goods will rise significantly. What should the project manager do to make sure the product launches on time?",
    ["Work with stakeholders to develop incremental budgeting approaches",
     "Request a budget increase from the sponsor",
     "Replace imported goods with local alternatives",
     "Review the backlog to see the impact of a budget increase"],
    0, "Budgeting per increment protects the launch timeline and handles the cost rise; D looks only at the budget and ignores on-time launch.",
    "Incremental budgeting")

add(85, "A project manager has concerns about some issues in the team's way of working. Where is the right place to raise them?",
    ["The retrospective", "The daily stand-up", "The sprint review", "A one-off email to the sponsor"],
    0, "The retrospective is the forum for raising and resolving concerns about how the team works.",
    "Retrospective")

add(86, "A global, cross-functional team has been put together for a multinational initiative. What should the project manager do to ensure full team participation?",
    ["Coordinate time zone information and agree on meeting times",
     "Hold all meetings in the head-office time zone",
     "Record all meetings",
     "Provide guidance on common tools and practices"],
    0, "The pain point is participation across time zones. They already share tools as one company (D), and that wouldn't ensure participation.",
    "Time zones")

add(87, "During testing, the team finds some requirements weren't met. Adding the work now may cause large time and cost overruns. What should the project manager do first?",
    ["Add the work immediately",
     "Perform an impact analysis",
     "Inform the customer",
     "Submit a change request"],
    1, "Quantify the impact first, then submit a change request to the CCB. If it's approved, communicate the change and re-baseline if needed.",
    "Impact → CR → CCB → communicate → re-baseline")

add(88, "A company is starting a project in a remote place with extreme weather, using a predictive approach whose phases contain several iterations. What should the project manager do when extreme weather hits?",
    ["Pause the project",
     "Consult the initial plans for emergencies, then update and follow the corrective procedure",
     "Advise management to reconsider the investment",
     "Stop the project"],
    1, "Use the emergency plans already prepared. Stopping, pausing or reconsidering all run away from the problem; stopping takes no maturity.",
    "Don't stop or pause")

add(89, "A team member falsely reported the completion of a story. What should the project manager do first?",
    ["Report it to HR",
     "Speak to the team member who falsely reported the completion of the story",
     "Tell the whole team at the stand-up",
     "Remove the team member"],
    1, "Praise in public, correct in private, and always hear their side first (it may be a mistake or fear).",
    "One-to-one · Hear both sides")

add(90, "In a software project, a stakeholder wants to add a major requirement they believe has great benefit. However, it doesn't align with the project objectives documented by the business owner. What should the project manager do next?",
    ["Make sure the stakeholder understands the purpose of the project",
     "Tell the stakeholder to follow the written business requirements",
     "Include the requirement and inform the business owner",
     "Fast-track the project"],
    0, "Educate the stakeholder on the project's purpose. B is curt, C ignores alignment and troubles the business owner, and D is irrelevant.",
    "Educate · Alignment with objectives")

add(91, "A project manager led a project to implement an in-house process improvement software system. However, adoption across the organisation was under 50% because of misalignment with core processes. Which three things should the project manager have done to realise the expected benefits? (Choose three.)",
    ["Conducted a full needs assessment in the design phase",
     "Launched a pilot in a core business unit and collected feedback",
     "Ensured wider stakeholder engagement to gain greater buy-in",
     "Instructed the marketing team to collect feedback from customers",
     "Developed a clear change management plan that included training"],
    [0, 1, 2], "Need, a pilot to test the waters, and broad buy-in drive adoption. It's an internal system, so marketing and customers are irrelevant (D), and training (E) doesn't create willingness to adopt.",
    "Preventive · Adoption = willingness")

add(92, "A project is over budget and still has many backlog items, but the team has released updated deliverables after every sprint and users are already getting value. What should the project manager do?",
    ["Measure user satisfaction and present the results to the steering committee",
     "Remove deliverables from the backlog that aren't part of the project charter",
     "Request additional budget based on an updated estimate of the remaining backlog",
     "Set the expectation that committed work must be finished on time"],
    0, "Show the value being delivered (a successful MVP) to balance the poor cost and schedule metrics. The charter is too high level to prune a backlog (B), and C addresses only the budget.",
    "Show value")

add(93, "A project manager is working on an MVP for a household product. Before the next iteration planning meeting, the customer says a competitor plans to release a similar product next quarter. How should the project manager address this?",
    ["Register the issue and include it in the next status report",
     "Increase the team's capacity",
     "Meet with the customer to discuss reducing the backlog to speed up delivery",
     "Collaborate with the project team to redefine the MVP"],
    3, "The competitive threat changes what 'minimum viable' means, so rework the MVP with the team. A is reactive, more people isn't always the answer, and simply cutting the backlog (without prioritising) may not match the competitor.",
    "Redefine the MVP")

add(94, "What is the most effective way to promote collaboration in a distributed team?",
    ["Send regular emails",
     "Call team members individually every week",
     "Promote regular meetings using video conferencing",
     "Ask each team member to complete a daily task log"],
    2, "Two-way, face-to-face (virtual) interaction beats email, isolated weekly calls and logs.",
    "Interactive > push")

add(95, "A project manager taking over a construction project finds that health and safety requirements aren't properly addressed and is seriously concerned. Why is this so concerning?",
    ["There may be injuries on site",
     "The project manager must comply with regulatory requirements",
     "It breaks the organisational process assets",
     "It will affect the project metrics"],
    1, "Regulatory, legal, compliance, statutory and standards requirements must be met in any industry. OPAs are internal, not regulation.",
    "Five external keywords")

add(96, "In a governance meeting, a project manager is verbally told about an upcoming external audit of selected projects to maintain the organisation's quality certification. What should the project manager do first to prepare?",
    ["Update all relevant documentation with the current project status",
     "Put the project on hold",
     "Meet with the auditors to understand the scope and requirements of the audit",
     "Meet with the team and tell them the scope and requirements of the audit"],
    2, "You were only told verbally, so you don't yet know what the audit will cover. Find out first rather than preparing everything (A) or briefing the team on what you don't know (D).",
    "Analysis over action · No idea → get an idea")

add(97, "The project manager learns that a regulatory body requires a prototype for inspection before the product can launch, but the prototype isn't in the MVP definition. What should the project manager do?",
    ["Speak with the product owner to prioritise compliance-related activities high enough in the backlog",
     "Proceed with the MVP as defined",
     "Ask the regulator for an exemption",
     "Create a new MVP that contains the prototype scope and prioritise it with the team"],
    0, "Regulation beats product preferences, but the PO owns the MVP and backlog, so work through them. D takes the PO's authority.",
    "Legal/regulatory wins · PO owns the backlog")

add(98, "On a high-visibility innovation project, a requirement change needs a new role filled by someone familiar with a new technology. A current team member who is certified in that technology expresses interest. What should the project manager do?",
    ["Reassign the team member to the new role to support their growth and acquire a resource to replace their old role",
     "Ask the team member to continue their current job and also take on the new assignment",
     "Escalate the request to the sponsor to decide whether the team member can be assigned",
     "Hire a new team member and ask the existing member to train them"],
    0, "Servant leaders support career growth; someone has to be hired either way, so backfill the old role. B overloads them, the sponsor isn't the right person (C), and D is demotivating.",
    "Servant leadership · Support growth")

add(99, "A project manager sees conflicts between team members every sprint. After investigating, they find the team needs training in agile techniques. What should the project manager do first?",
    ["Develop a training plan for the team",
     "Schedule training sessions for the team",
     "Conduct a training needs assessment for the team",
     "Ask HR to arrange agile certification"],
    2, "'Agile techniques' is broad (Scrum, Kanban and so on), so identify exactly what's needed first (TNI/TNA), then plan, then schedule.",
    "Needs assessment → plan → schedule")

add(100, "A project manager at a manufacturing company is told a machine failed to meet the standard specification, causing a malfunction and a safety concern. What should the project manager do first?",
    ["Review the initial testing procedure and how it was carried out",
     "Stop production",
     "Evaluate the machine's technical documentation",
     "Replace the machine"],
    0, "The failure surfaced in testing, so analyse how the testing was done first.",
    "Analysis over action")

add(101, "The team has critical skill needs. What should the project manager do?",
    ["Hire external experts",
     "Escalate to the functional manager",
     "Identify the skill gap and propose a strategy to address it",
     "Send everyone to training"],
    2, "Evaluate the gap first (training needs analysis), then propose how to close it.",
    "Gap assessment")

add(102, "A project's duration is set at three months because of regulatory compliance and dependency on senior staff. Which two project objectives should be defined well enough to include in the project management plan? (Choose two.)",
    ["Improve the process and reduce rework by keeping senior staff turnover to a minimum",
     "Develop detailed process maps to align operational activities with the new software system",
     "Enhance the development process by redesigning templates for design documentation",
     "Reduce the company's environmental footprint with detailed recycling guidelines for all employees",
     "Identify training needs and create a development plan to complete delivery in three months"],
    [0, 2], "A tackles the senior-staff dependency, and C (process improvement) supports compliance. B and D are irrelevant (D is also 'all employees'), and E clings to the three months, which is a result of the constraints, not a goal.",
    "Address the stated constraints")

add(103, "Team members can't deliver their assigned tasks because of conflicting operational priorities from their functional work. What should the project manager do?",
    ["Set up a meeting to discuss the situation",
     "Record it as a risk",
     "Escalate to senior management",
     "Log it as a new issue"],
    0, "Talk it out first (no idea → get an idea).",
    "No idea → get an idea")

add(104, "In planning an upgrade project, the project manager benchmarked recent projects using the same technology and found that outages lasted longer than planned in most cases because of frequent maintenance. What should the project manager do next?",
    ["Benchmark projects using other technologies to establish a more objective baseline",
     "Ignore the outliers",
     "Create a risk item in the risk register and set thresholds based on the benchmark",
     "Extend the schedule for all outages"],
    2, "Record the planned outage duration as an assumption or risk with a tolerance threshold and a response if it's exceeded. Switching technology (A) is an overreaction.",
    "Thresholds · Assumptions → risks")

add(105, "A project manager receives a complaint that the team didn't respond properly to a client's request. However, the team has been receiving multiple ad hoc scope requests. What should the project manager do?",
    ["Ask the team to respond to all client requests",
     "Escalate to the sponsor",
     "Review the scope with the client so additional requests are documented and processed through change requests",
     "Require the project manager to be included in all future communications between the team and the client"],
    2, "Educate the client that out-of-scope requests go through change control. Copying the PM (D) doesn't stop scope creep.",
    "Change control · Educate the client")

add(106, "In a project where requirements are constantly evolving, what should the project manager do to achieve success?",
    ["Provide regular updates and request deliverable-based approval from the product owner",
     "Work with the team to make sure they are on track and delivering on schedule",
     "Maintain a comfortable working atmosphere",
     "Build team cohesion"],
    0, "Evolving requirements call for agile feedback loops: frequent reviews and approvals keep you aligned. Tracking against a plan (B) is predictive.",
    "Agile feedback loop")

add(107, "A project manager detects a misunderstanding about one critical deliverable. Who should the project manager speak to first?",
    ["The team members, to clarify the deliverable",
     "The customer",
     "The product owner",
     "The sponsor"],
    0, "Deliverables are the team's actual work, so the team knows them best. The PO sets expectations but may not know the deliverable's detail.",
    "Team first")

add(108, "A project manager oversees several interconnected projects, some of which depend on deliverables from others. To avoid bottlenecks when consolidating the project plans, what should the project manager do?",
    ["Merge all schedules into one",
     "Identify all project interdependencies",
     "Assign one PM to all projects",
     "Prioritise the largest project"],
    1, "Map the interdependencies first.",
    "Dependencies")

add(109, "A project manager is assigned to a hybrid project. The organisation uses a risk register, but the development team sees it as a predictive concept and prefers Scrum. What should the project manager do?",
    ["Manage and own the risk register alone, since it is an organisational requirement",
     "Assign responsibility for updating the risk register to the development team lead",
     "Ask the developers to use the risk register because it is an organisational requirement",
     "Add impediments as a new category and coach the developers on the role of the risk register"],
    3, "Bridge the two worlds: impediments are a stepping stone to risks, and coaching brings the team along while meeting the organisation's requirement. A goes it alone, B shies away, and C is directive.",
    "Least-worst · Coach · Hybrid")

add(110, "A project is delivering incremental business value. Its success criterion is a 20% increase in the customer's market share. When should the project be considered successful against this criterion?",
    ["When sprint reviews show each iteration delivers a 20% increase in market share",
     "After project documentation is complete and the team has moved to other projects",
     "At the conclusion of project execution",
     "When 75% of the project is complete and an earned value diagram shows value is on track"],
    2, "The success criterion is an end result measured at the end (for example, in the closure report). 20% per iteration would compound (A), and EVM shows progress, not success (D).",
    "Success criteria = end result")

add(111, "At the end of a large project, stakeholders realise the benefits achieved differ from those expected. Which item, poorly defined at the start, could have caused this?",
    ["Project scope", "Business case", "Acceptance criteria", "Benefit metrics"],
    3, "Benefit metrics define how expected benefits are measured. The business case contains them, but the specific item is the metrics.",
    "Benefit metrics")

add(112, "A project is close to completion, and the customer wants to celebrate by sharing a business case about the benefits created. What should the project manager add to the benefits report?",
    ["The risks closed", "Return on investment", "The change requests processed", "Improved project schedule"],
    1, "Benefits are measured in financial terms such as ROI, payback, NPV and IRR.",
    "Benefits ↔ ROI")

add(113, "A project manager taking over a project finds deliverable quality has been inconsistent because the team isn't following development standards. What should the project manager do to ensure high quality?",
    ["Add more testers",
     "Introduce sampling as a cost-effective, time-efficient way to ensure quality",
     "Implement a continuous improvement process to ensure consistent outcomes",
     "Replace the team lead"],
    2, "Consistency needs ongoing reinforcement. Sampling (B) checks outputs but doesn't fix the team's adherence.",
    "Continuous improvement")

add(114, "During a stand-up, some team members strongly disagree about how tasks are distributed. They feel tired and frustrated, and it has been a frequent complaint. What should the project manager do?",
    ["Escalate to the functional managers",
     "Redistribute the tasks evenly",
     "Negotiate with the team to find a new way to distribute each iteration's work",
     "Interview the members to find out how they feel about the situation"],
    3, "The words are 'feel' and 'frustrated', so lead with emotional intelligence before fixing the mechanics (C).",
    "Emotional intelligence")

add(115, "During a key phase of execution where everyone is dedicated to success, a functional manager suddenly takes away a key team member for an emergency without telling the project manager. What should the project manager do?",
    ["Check the resource calendar and find another team member",
     "Communicate with the functional manager and request the key member's return",
     "Report the situation to the sponsor",
     "Review the impact on the project schedule"],
    1, "The question already says everyone is essential at this stage, so talk to the functional manager first. Finding a replacement or escalating comes only if that fails.",
    "Talk first · Don't over-analyse when facts are given")

add(116, "A company engaged an international virtual team because of a lack of local skills. What should the project manager do to keep this virtual team engaged?",
    ["Invite the entire virtual team to the kickoff meeting to ensure a common understanding",
     "Adopt a communication management plan used successfully with virtual teams before",
     "Plan regular meetings with the virtual team at their home office",
     "Consistently monitor the virtual team's performance against expectations"],
    3, "Engagement is ongoing (are they properly occupied and delivering?), so monitor continuously (the 'how'). A, B and C are specific 'whats'; communication isn't the same as engagement.",
    "Engagement ≠ communication · Golden Circle")

add(117, "A project manager is told about a new process that might help if incorporated into the project. What should the project manager do?",
    ["Implement it immediately",
     "Ignore it",
     "Determine the benefit of the change",
     "Escalate to the PMO"],
    2, "Evaluate before acting.",
    "Analysis over action")

add(118, "At the kickoff, the project manager announces a hybrid approach. Many team members, used to predictive projects, raise concerns. What should the project manager do?",
    ["Switch to a predictive approach",
     "Replace those team members",
     "Educate the team on agile and the benefits of agile principles",
     "Escalate to the sponsor"],
    2, "PMs have the right and responsibility to educate anyone on the chosen approach.",
    "Right to educate")

add(119, "At an agile team meeting, a new team member interrupts another member's status update to give their own update. What should the project manager do?",
    ["Ignore it",
     "Talk to the new team member privately after the meeting",
     "Interrupt the new team member",
     "Discuss the team's meeting protocol with the whole team"],
    3, "For a first occurrence, restate the ground rules to everyone without singling anyone out; talk privately if it continues. Interrupting repeats the same mistake.",
    "Ground rules first, private talk if it repeats")

add(120, "A project manager has just been given a team and wants to assign tasks quickly so work can begin. Which approach should the project manager use?",
    ["Assign by seniority",
     "Let team members pick tasks",
     "Assign tasks based on each member's background, experience and capabilities",
     "Assign the most complex tasks to the most experienced members"],
    2, "Match tasks to capabilities. Experience doesn't always map to complexity.",
    "Delegation by capability")
