# SHEET 2 ("Full length exam 2", Visakh) — rebuilt from the video transcript "Sheet 2 Qn #1 to Qn #30".
# The video often reads only the options it discusses; any option not read out is marked in the explanation.
Q = []
def add(n, q, o, a, e, m=""):
    Q.append(dict(n=n, q=q, o=o, a=a, e=e, m=m))

add(1, "A team on a complex technology project must change its product to stop it becoming obsolete after a competitor launches a new feature. Its current software is outdated, so the team must use new-to-market software. The team is eager to start, but the project manager realises nobody has experience with the new software. What should the project manager do?",
    ["Make plans to get the team trained on the new software",
     "Hire new team members who can use the software",
     "Ignore the technological advancements",
     "Discuss the new features with the competitor"],
    0, "The gap is skills, so plan training for the existing team. Hiring outsiders (B) assumes the solution lies outside the team, ignoring the change (C) does nothing, and D makes no sense.",
    "Solution lies within the team · Do nothing is wrong")

add(2, "A project is performing within its time, budget and scope, but the project manager learns the sponsor is unhappy with its progress. What should the project manager have done to avoid this?",
    ["Conducted frequent reviews and assessments to identify and address potential risks",
     "Aligned the project objectives with the sponsor's expectations and requirements",
     "Communicated regularly with the sponsor to provide updates and address any concerns",
     "Added more detail to the monthly status reports"],
    2, "The project itself is fine; the problem is the sponsor's unhappiness, which regular two-way communication would have caught early. Risk reviews (A) don't address it, and alignment (B) is done once at the start. (Option D wasn't read out in the video and was filled in.)",
    "Prevention · Ongoing engagement")

add(3, "The night before a stand-up, the project manager emails that people may join the meeting by phone. A team member with a long commute is upset because he has already driven through rush hour to attend in person. How could this situation have been avoided?",
    ["By using multiple communication channels",
     "By updating the information radiators",
     "By setting team values and ground rules in a team charter",
     "By encouraging knowledge sharing"],
    2, "Attack the root cause: agreed ground rules (for example, \"meeting format changes are announced by a set time\") belong in the team charter. More channels (A) only patch the symptom, and information radiators (B) and knowledge sharing (D) are irrelevant.",
    "Team charter / ground rules · Golden Circle (why/how over what)")

add(4, "Halfway through implementation, a co-sponsor who has contributed significant capital tells the project team about an additional feature for a deliverable. What should the project manager do?",
    ["Assess the impact of the new requirement and update the risk register",
     "Add the feature to the scope because the sponsor is funding the project",
     "Collect the sponsor's requirements and follow the integrated change control process",
     "Tell the sponsor the scope is frozen and no changes can be made"],
    2, "A new feature is a change, not a risk: capture the details, raise a change request and let the CCB decide. (The video reads out only A and C; B and D were filled in.)",
    "Change control · Change ≠ risk")

add(5, "A project manager is leading a team of software engineers building a new mobile app. The team consistently meets deadlines, but work quality is declining, and the project manager suspects a lack of training. How should the project manager address this?",
    ["Organise a team-building workshop to improve collaboration and morale",
     "Hire more experienced team members",
     "Conduct a skills gap analysis to identify specific training needs and provide targeted training",
     "Introduce a strict performance evaluation system"],
    2, "\"Suspects\" means you don't know yet. Analyse first (no idea → get an idea), then train to the gaps. A assumes a morale problem, B looks outside the team, and strictness (D) goes against PMI's approach.",
    "No idea → get an idea · Analysis over action · Golden Circle")

add(6, "An agile team has just finished in-person training on several critical, complex organisational processes. The next day, several team members say they are struggling to remember what they learned. Another session is available next week, but the team is already behind on critical tasks. What should the project manager do?",
    ["Ask team members to pair up and share what they learned",
     "Create an information radiator with the key takeaways from the training",
     "Have the team attend next week's training session",
     "Refer team members to the training review notes"],
    1, "An information radiator keeps verified key points in constant view, so people absorb them without taking time away from work. Peer sharing (A) risks passing on incomplete information, the team can't spare time for more training (C), and notes (D) are less effective for recall.",
    "Information radiators · Respect capacity")

add(7, "A project manager is replaced in the middle of a release. Team feedback to the new project manager hints at friction caused by the previous project manager's constant demands for rapid delivery. What should the new project manager do to quickly establish credibility with the team?",
    ["Do whatever the team needs, maintain an action log and provide feedback",
     "Help the team succeed with excellent service, on-time commitments and an adequate budget",
     "Assess the team's culture by observing and interacting with them",
     "Have the team explain what is needed to meet the delivery targets"],
    2, "Understand the people and their culture first: the friction came from how the previous PM worked. A is the \"good boy\" approach, B states generic PM duties that don't address the friction, and D keeps the focus on delivery pressure.",
    "Understand the why · Team culture")

add(8, "A day before a task is due to start, the technical lead proposes a new implementation approach that could cut a week from the schedule. However, if it doesn't work, the project will be delayed by three days. What should the project manager do next?",
    ["Request a change order to reduce the schedule by one week",
     "Tell the technical lead the proposal won't work",
     "Refer to the network diagram to determine the float for this task",
     "Tell the sponsor about the possible three-day delay"],
    2, "Check the float first. If the task has three or more days of float, the experiment carries no real schedule risk and no change request is needed. A jumps into action, B rejects innovation, and D troubles the sponsor with a maybe.",
    "Analysis over action · Float · Don't trouble the sponsor")

add(9, "An organisational transformation project has two workstreams running in parallel, one at headquarters and one at an overseas office. Before kickoff, the project manager is due to meet the overseas office leader. What should the meeting focus on?",
    ["Informing the overseas leader of the business's strategic value, the deliverables and their expected involvement",
     "Discussing the overseas office's procurement needs",
     "Helping the overseas leader communicate with corporate staff about the project",
     "Identifying unknown risks with the overseas leader"],
    0, "Before kickoff, set expectations: why the project matters, what it delivers and what is expected of the overseas team. Nothing suggests a communication problem (C), and procurement or unknowns (B, D) are premature. (B and D are approximate; the video skims them.)",
    "Set expectations early · Process skills")

add(10, "A project manager has ordered the same part from two vendors. Vendor A says it fulfilled a similar order two months ago at 2% under planned cost. Vendor B has delivered consistently but has announced a price increase. How should the project manager evaluate the situation?",
    ["Force vendor B to keep its current price under the contract",
     "Evaluate the cost-improvement indicators across the project",
     "Use vendor A's metrics to ask vendor B for better pricing, keeping both as a mitigation strategy",
     "Review both vendors' work performance information against their contracts to find the preferred supplier"],
    3, "Judge each vendor objectively against its own contract; cost alone shouldn't decide. Forcing (A) isn't a PMI approach, and C plays one vendor off against the other on metrics that may not be comparable, which is ethically doubtful.",
    "Objective vendor evaluation · No 'force/direct'")

add(11, "A project manager is leading a software project, and the team can't agree on which process to use. What should the project manager do?",
    ["Choose the process and tell the team",
     "Update the RACI matrix and assign the decision",
     "Assign a new team lead with experience solving similar problems",
     "Facilitate a meeting and encourage team members to come up with potential solutions"],
    3, "The PM isn't the subject matter expert: facilitate and let the team find the solution. A new lead (C) looks outside and is the PM shying away, and the RACI (B) doesn't settle the disagreement. (Option A wasn't read out in the video and was filled in.)",
    "Facilitate · Solution lies within the team")

add(12, "A sponsor requires monthly progress reports, and a contact person has been onboarded. Soon the contact person starts asking for weekly reports with extra detail, yet the sponsor complains about not receiving progress reports. What should the project manager do?",
    ["Compile and summarise the previous reports and send them directly to the sponsor",
     "Meet the contact person and the sponsor together to discuss the issue",
     "Explain the content and frequency of the progress reports",
     "Give the sponsor full access to the project dashboard"],
    1, "There is a gap somewhere between the contact person and the sponsor. Bring both together to find it (no idea → get an idea). A bypasses the contact person, explaining (C) doesn't fix it, and full access (D) may expose restricted information.",
    "No idea → get an idea · Facilitate")

add(13, "A five-year highway construction project is in its third year when the project manager receives a complaint from a neighbourhood activist group. What should the project manager have done to avoid this issue?",
    ["Escalated complaints to the local authorities",
     "Increased publicity about the project",
     "Identified the neighbourhood representatives in the communication management plan",
     "Identified the risk in the risk register"],
    2, "A highway affects its neighbours, who are stakeholders (often resistant ones). Identifying and engaging them early is the preventive response, whereas D only identifies a risk without addressing it. (A and B weren't read out in the video and were filled in.)",
    "Prevention · Stakeholder engagement")

add(14, "A new project manager joins an organisation that has never had a formal project management process. Some team members refuse to take part in basic tasks such as owning action items from meetings. What should the project manager do?",
    ["Set up private meetings with specific team members to discuss the benefits of project management",
     "Create an internal document outlining the benefits of project management for all team members",
     "Explore the benefits of project management with the organisation's executives",
     "Host a team meeting focused on collaborative problem-solving to develop an approach to project tasks"],
    3, "Get team buy-in by building the approach together. One-to-ones (A) don't scale or build buy-in, a document (B) won't change behaviour, and going to executives (C) escalates.",
    "Team buy-in · Collaborate · Don't escalate")

add(15, "A customer reviewed a product and asked for additional features that aren't in the requirements documentation. WIP limits have already been optimised, and teams are working on different components. How should the project manager start resolving the customer's request?",
    ["Build the product according to the previously agreed requirements",
     "Get details of the new items and submit them to the change control board",
     "Break down work on the additional features with the existing component teams",
     "Release increments of the new items for customer validation"],
    1, "New features outside the agreed requirements need to be evaluated through change control rather than accepted or refused outright. A ignores the request, and C and D start the work without approval (scope creep).",
    "Change control · No scope creep")

add(16, "A project manager is dealing with an impediment, a lengthy organisational process. The work is planned for six weeks but could be finished in three. What should the project manager do?",
    ["Consider making the work visible using Kanban",
     "Encourage the team to analyse the effect of the barrier",
     "Meet the sponsor to remove the setback",
     "Assign a team member to solve the problem"],
    0, "Visualising the flow with Kanban exposes waiting and keeps work moving, which shortens the timeline. It is an impediment, not a barrier (B). Don't trouble the sponsor (C), and D is the PM shying away.",
    "Kanban flow · Don't trouble the sponsor")

add(17, "While gathering requirements for the project scope, the project manager finds that some stakeholders disagree. What should the project manager do to define a clear scope?",
    ["Help the affected stakeholders reach a consensus",
     "Bring in an external consultant to decide",
     "Document both views and postpone the decision",
     "Involve only the disagreeing parties in finalising the scope"],
    0, "Facilitate a consensus among everyone affected. An outsider (B) assumes the solution is external, and D leaves out other parties such as the delivery team. (B and C are approximate; the video skims them.)",
    "Consensus · Solution lies within")

add(18, "Midway through a project, the project manager realises specific knowledge is needed to complete development. What should the project manager do first?",
    ["Reorganise the team to include people with the required skills",
     "Review the timeline and budget to include training for the required skills, or alternatives",
     "Organise adequate training for the team to close the knowledge gap",
     "Find a way to achieve the objective without the required skills"],
    1, "\"First\" doesn't mean the full solution. Before arranging training, check what it will cost and how long it will take, or consider alternatives. C jumps straight to action (who pays, and when?), A reshuffles the team, and D is unrealistic.",
    "Analysis over action · 'Do first' ≠ solution")

add(19, "A project manager is starting a new financial software project in a very competitive environment. Regulations are clear but requirements aren't, and the customer needs results as soon as possible. Which approach should the project manager take?",
    ["Repeating and refining project phases over multiple iterations",
     "Progressing through a linear sequence",
     "Embracing change and focusing on delivering value",
     "Delivering the project in multiple increments"],
    3, "\"As soon as possible\" or early time-to-market calls for incremental delivery or an MVP. Iteration (A) aims at refinement and perfection, linear (B) is slow, and C is a mindset rather than an approach.",
    "ASAP → incremental / MVP")

add(20, "A project manager has just been assigned to an IT project in its initiation phase. The team finds a compatibility issue between the technical infrastructure used by the vendor and by the organisation. What should the project manager do first?",
    ["Examine whether there is an alternative solution",
     "Escalate the issue to the technical infrastructure team",
     "Check the lessons learned database",
     "Consult the sponsor about the issue"],
    2, "Do your own homework first: the organisation's lessons learned may already hold a fix for this. Alternatives (A) are premature, and escalating (B, D) comes too early.",
    "OPAs / lessons learned first · Don't escalate")

add(21, "A project manager held an analysis session with relevant stakeholders to validate the project's alignment with organisational strategy and expected business value. Several stakeholders were missing, and their input wasn't included. What is the most likely result?",
    ["Formal approval of project change requests is delayed",
     "Stakeholders are dissatisfied with key project deliverables",
     "Conflicts arise in later phases of the project",
     "Input on benefits from key stakeholders is inconsistent"],
    3, "The only certain consequence is incomplete or inconsistent input on benefits. Delayed change requests, dissatisfaction and conflict (A–C) are possible but can't be assumed.",
    "Don't assume worst cases")

add(22, "During project execution, the project manager is told that critical resources will soon be removed from the project. What should the project manager do?",
    ["Schedule a meeting to keep the stakeholders informed",
     "Inform the stakeholders at the next scheduled review meeting",
     "Update the risk register",
     "Request resource levelling"],
    0, "It is simply information about a planned change, so pass it on promptly to the relevant people. The next review (B) could be months away, it isn't a risk (C), and resource levelling (D) assumes a problem that may not exist.",
    "Communicate promptly · Don't over-read the question")

add(23, "On a 14-sprint project, the product owner demands that a game-changing feature be included in the current release, but the team has scheduled it for the next release. What should the project manager do?",
    ["Organise a meeting with the development team to understand the magnitude of the work",
     "Facilitate a discussion with the product owner and the team to reprioritise",
     "Submit a change request",
     "Tell the product owner the feature will be added in the next release"],
    1, "The product owner owns priority, so align with them and the team first. Estimating the work (A) comes after, agile has no change request process (C), and D overrides the product owner.",
    "PO owns priority · No CCB in agile")

add(24, "A critical piece of project equipment is being made by an overseas vendor. A quality survey reveals non-compliance with some project specifications. What should the project manager do next?",
    ["Assign project staff to oversee the vendor's facility",
     "Review the production contract to see whether the referenced specifications were included in the contract addenda",
     "Hold a workshop with vendor representatives to give an overview of the specifications",
     "Hold regular meetings with the vendor to control the situation personally"],
    1, "Check the contract first: maybe the specifications were never included. Don't assume the vendor is at fault (A), and workshops or meetings (C, D) jump to action at extra cost.",
    "Analysis over action · Check the contract")

add(25, "A quarterly report identifies six contracts that don't align with company objectives. What should the project manager do?",
    ["Keep the six contracts even though they don't align",
     "Recommend terminating all six contracts that don't align with company objectives",
     "Ask the project sponsor to revise the contract requirements",
     "Ask the customer to revise the contract requirements"],
    1, "This is a least-worst choice. A recommendation is within the PM's remit; A does nothing, C troubles the sponsor with something that isn't their job, and the customer (D) has nothing to do with it.",
    "Least-worst answer · Recommend, don't decide")

add(26, "In a project closing review, the project manager notes that a software development task took longer than planned. What should the project manager do to support continuous project improvement?",
    ["Update the performance data in the lessons learned register",
     "Update the risk register",
     "Update the schedule baseline",
     "Update the communication management plan to review the details of the problem"],
    0, "At closure, record it as a lesson so future estimates improve. It isn't a risk (B), and baselines and plans (C, D) are irrelevant at this stage. (Option C wasn't read out in the video and was filled in.)",
    "Closure → lessons learned")

add(27, "Halfway through developing a potential product, the organisation acquires a company with a similar product, which may create an overlap in the product portfolio. What should the project manager do next?",
    ["Assess the project's feasibility and viability with the product owner",
     "Continue developing the product for the benefit of the organisation",
     "Discuss the potential impact of the acquisition with the team members",
     "Halt the project until a clear path emerges"],
    0, "Product direction is the product owner's decision, so assess with them. Ignoring it (B) may waste money, the team (C) can't judge portfolio impact, and halting (D) isn't the PM's call; stop only for safety, health or privacy.",
    "Product decisions → product owner · Never halt on your own")

add(28, "An experienced project manager is mentoring a new project manager on their first project. As the new PM learns the scope, they feel overwhelmed by the number of stakeholders. What should the experienced PM tell them to do next?",
    ["Perform a stakeholder analysis to determine each stakeholder's relative importance",
     "Categorise key stakeholders using a workbook register",
     "Update the communication management plan with stakeholder preferences",
     "Prioritise stakeholders based on the stakeholder register"],
    0, "Analysis (power/interest and so on) shows who matters most and takes away the overwhelm. D assumes the register already holds priorities; if it did, they wouldn't be overwhelmed. C doesn't address the concern.",
    "Stakeholder analysis · Prioritise")

add(29, "An oil refinery project is in the middle of execution. It has been delayed by an environmental regulation change, procurement delays and a change in government, but the deliverable is still urgently needed. What should the project manager do?",
    ["Terminate the project immediately",
     "Review the impact of the changes, comply with the new regulations and propose a realistic plan",
     "Arrange the necessary procurement and continue the project",
     "Stop the project"],
    1, "Assess the impact, stay compliant and replan; the show must go on. Terminating or stopping (A, D) isn't the PM's call, and C deals only with procurement.",
    "Analysis over action · Compliance · Don't halt")

add(30, "While reviewing the project in the middle of an iteration, the Scrum Master points out a major risk caused by a user story dependency. What should the project manager do next?",
    ["Update the product backlog",
     "Update the project charter",
     "Update the risk register",
     "Update the issue log"],
    2, "It is a risk, and a hybrid team can keep a risk register. Changing the backlog (A) needs the product owner and doesn't manage the risk, the charter (B) isn't updated for this, and it isn't an issue yet (D).",
    "Hybrid · Risk vs issue")

add(31, "A project manager was recently assigned to an investigation project. Because the project is complex, the project manager is unsure whether any regulations apply. How should the project manager check?",
    ["Consult a manager with a higher level of authority",
     "Contact the PMO, since they are in charge of determining regulations",
     "Schedule a meeting with key stakeholders, subject matter experts and the project team to understand better",
     "Assume no regulations apply until told otherwise"],
    2, "Whether a regulation applies is a matter of knowledge, not authority, so involve the SMEs and stakeholders. The PMO (B) isn't necessarily responsible for regulations. (Option D wasn't read out in the video and was filled in.)",
    "Regulatory → SMEs")

add(32, "Some team members are working the way they personally prefer instead of following the team's agreed practices, and it is causing friction. What should the project manager do?",
    ["Update the resource management plan",
     "Reassign the work to other team members",
     "Escalate the behaviour to higher authorities",
     "Talk to the team members one-to-one about the ground rules agreed in the team charter"],
    3, "Agreed ways of working are ground rules and team values in the team charter. Talk to the people first rather than escalating. (The transcript doesn't read this question out; the stem and options A–C were reconstructed from the explanation.)",
    "Team charter · Don't escalate")

add(33, "A new project manager is assigned to an ongoing project that is starting its second four-week iteration. Differences of opinion within the team are causing major setbacks. What should the project manager do to help the team overcome its differences and get back on track?",
    ["Promote conversation in the upcoming review meetings to help the team resolve its differences",
     "Schedule a team outing activity",
     "Allow the team to self-organise",
     "Escalate the issue to the team members' managers"],
    0, "Facilitate open conversation to resolve the differences (the \"how\"). A team outing (B) is a \"what\" that may not address the cause, C means the PM does nothing, and D escalates. \"Review\" here doesn't have to mean a sprint review.",
    "Facilitate · Golden Circle")

add(34, "A company is implementing agile. What role should the project manager play as a servant leader?",
    ["Strictly control how the team works",
     "Serve as a backup resource when the team struggles",
     "Make sure the team follows the process",
     "Support the team by removing obstacles and helping it work effectively"],
    3, "A servant leader isn't a controller, a backup pair of hands or a process police officer; they clear the way so the team can deliver. (The options are reconstructed from the explanation; only the gist was read out.)",
    "Servant leadership")

add(35, "A project manager is delivering a complex project for a client that has its own project management. The client's project manager is the sole decision-maker but has no delegated financial authority, so every financial decision needs approval from higher up. This extra step is significantly affecting resources, cost and on-time delivery. How can the project manager resolve this?",
    ["Raise the problem in the quarterly status report",
     "Add the problem to the lessons learned report",
     "Escalate the problem to the project steering committee",
     "Keep discussing the issue with the client's project manager"],
    2, "Neither PM has the authority to fix this, so it has to go up a level (to the steering committee). More talks between the two PMs (D) won't change anything, the quarterly report (A) is too slow, and lessons learned (B) don't solve the current problem.",
    "When to escalate: you're powerless")

add(36, "A project manager is having trouble with a team member's functional manager, who has given the team member another assignment and told them the project is low priority. What should the project manager do?",
    ["Escalate the issue to senior management",
     "Explain the project's importance to the team",
     "Refer the functional manager to the project charter",
     "Request additional resources for the project"],
    0, "In a matrix organisation, priority conflicts between managers are settled above them. Escalating here means asking senior leadership to set the priority. The team (B) can't change it, a charter (C) won't change the functional manager's mind, and D isn't realistic.",
    "Matrix org · When to escalate")

add(37, "A new project team is split between onsite and offshore. During initiation, the project manager notices rising conflict between the two groups. What should the project manager do?",
    ["Communicate the project scope to all team members",
     "Organise a face-to-face meeting during the project kickoff",
     "Record this conflict in the risk register",
     "Record this conflict in the issue log"],
    2, "This is a least-worst choice. The conflict is only emerging, so log it as a risk and plan responses (which may include clarifying scope or meeting in person). A assumes scope is the cause, B is past (kickoff is over) and costly, and it isn't yet an issue (D).",
    "Least-worst · Risk vs issue")

add(38, "A project manager must get the requirements approved before moving to delivery. During execution, the project manager realises the initial estimates were unrealistic and the project will take longer, so revised requirements need approval. What should the project manager do to keep the project on track while waiting for approval?",
    ["Reprioritise the project deliverables to allow phased delivery in increments",
     "Divide the team into separate units focusing on different components",
     "Survey the team to see whether anyone can work overtime",
     "Update the schedule baseline to reflect realistic estimates"],
    0, "Prioritise and deliver incrementally so value keeps flowing. Splitting into silos (B) hurts collaboration, overtime (C) isn't acceptable, and the baseline (D) can't be changed until the approval comes through.",
    "Incremental delivery · Baselines need approval")

add(39, "A firm facing a cost overrun needs liquidity to get through a financial crisis. A critical project under way is expected to bring a monetary return. Senior management wants to assess the project's alignment with organisational objectives and asks the project manager for a report. What should the project manager do?",
    ["Recommend pausing the project until the crisis passes",
     "Compare actual results with the plan by analysing the differences between actual performance and budgeted values",
     "Identify and analyse patterns, trends or changes in data over a period of time",
     "Assess the project's economic feasibility by comparing its costs with the benefits senior management expects"],
    1, "The PM knows the project, so report its performance against plan (EVM / variance analysis). Economic feasibility (D) is the product or business team's job, and C is vague. (Option A wasn't read out in the video and was filled in.)",
    "PM reports what PM knows · EVM")

add(40, "A project manager is working on a new project. The WBS and the activity sequence have been defined, but the team is having difficulty estimating activity durations. What should the project manager do?",
    ["Ask each team member to estimate the duration of each activity",
     "Consider the project's schedule constraints and estimate accordingly",
     "Review the performance records of similar past projects and use them as a reference",
     "Consult other project managers for a duration estimate for each activity"],
    2, "Use proven historical data (analogous estimating), especially on a new project. A is slow and unvalidated, constraints (B) are not estimates, and asking other PMs about every activity (D) is impractical.",
    "Analogous estimating · Historical data")

add(41, "A critical team member has lost interest in the project. How should the project manager address this?",
    ["Meet the team member to understand why they have lost interest",
     "Replace the team member with someone more motivated",
     "Escalate the matter to the team member's functional manager",
     "Remind the team member of their responsibilities"],
    0, "You don't know the reason, so talk to the person first (no idea → get an idea, then collaborate on a solution). (The transcript gives only the reasoning; the options were reconstructed.)",
    "No idea → get an idea")

add(42, "A project manager is concerned about delivering the planned business value because the product owner is disengaged. What should the project manager do to address this concern?",
    ["Update the communication management plan",
     "Update the stakeholder engagement plan",
     "Ask the sponsor to replace the product owner",
     "Take over the product owner's prioritisation decisions"],
    1, "The problem is engagement, and the stakeholder engagement plan is the specific tool for engaging a stakeholder (the product owner is one). It carries more weight than the broader communication plan. (Options C and D weren't read out and were filled in.)",
    "Stakeholder engagement plan · PO is a stakeholder")

add(43, "To shorten procurement time during a bidding process, a project manager gave the additional work to the current contractor. The other bidders are complaining about the decision. What should the project manager have done to prevent this?",
    ["Followed the company's bidding procedure",
     "Invited all bidders to a meeting to explain the decision",
     "Split the work among all the bidders",
     "Asked the sponsor to approve the decision"],
    0, "Following the organisation's defined procurement process means the decision can be defended. (The transcript only names A and B; the other options were filled in.)",
    "Prevention · Follow procurement process")

add(44, "During a daily meeting, a team member raises a concern about the time planned for a deliverable prototype because of its complexity. Which two actions should the project manager take to keep the project within the time frame? (Choose two.)",
    ["Analyse the impact of handling the prototype with a predictive approach",
     "Document the impact of an extended timeline in the issue log",
     "Use an agile approach by reviewing backlog priorities with stakeholders",
     "Change the time frame to add another iteration cycle",
     "Review the risk with stakeholders and explore simplifying the requirement"],
    [0, 4], "Hybrid thinking: a well-defined prototype can run predictively inside an agile project, and a concern is a risk, so review it and look at simplifying. It isn't an issue yet (B), backlog priorities (C) miss the point, and extra iterations (D) are for refining, not for time pressure.",
    "Hybrid · Concern = risk")

add(45, "Using the stakeholder engagement assessment matrix, how should the project manager classify stakeholders who are aware of the project but don't want it to succeed?",
    ["Unaware", "Neutral", "Resistant", "Supportive"],
    2, "Aware but not supportive means resistant. Neutral stakeholders are aware but neither for nor against, supportive ones want it to succeed, and leading ones are actively engaged. (The options are reconstructed from the class discussion.)",
    "Engagement levels: unaware, resistant, neutral, supportive, leading")

add(46, "A project manager is preparing an organisation-wide software system replacement that will significantly affect business operations. Training is crucial so everyone can use the new system, but training resources are limited. What is the most effective action to make sure everyone is trained?",
    ["Include a detailed training and coaching component as part of the project deliverables",
     "Determine the specific needs and requirements of the different user functions",
     "Recruit additional trainers",
     "Prioritise training on the features identified as most essential"],
    0, "Make training a formal deliverable so it gets resources and priority (the \"why/how\"). B and C are specific actions that follow from that, and D leaves people only partly trained.",
    "Value over delivery · Golden Circle")

add(47, "A project manager working on the project charter finds that some key stakeholders are moving to other departments and their replacements haven't been identified. What should the project manager do?",
    ["Put the project on hold",
     "Get support from the project sponsor to continue the project",
     "Perform an impact analysis of the possible delays",
     "Involve senior management to resolve the challenge"],
    3, "Assigning replacement stakeholders is beyond the PM's control, so involve senior management. Never put a project on hold yourself (A). It is too early in the charter stage for an impact analysis (C), and B is vague and troubles the sponsor.",
    "When to escalate · Never halt")

add(48, "Which two characteristics should a well-written user story have? (Choose two.)",
    ["Estimable: the team can size it",
     "Fixed in scope once written",
     "Written by the project manager",
     "Concise and detailed",
     "Valuable to the customer"],
    [0, 4], "Good user stories meet INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable. D contradicts itself (concise versus detailed). (The options were reconstructed from the class discussion; the video confirms only A and E as the key.)",
    "INVEST")

add(49, "A project manager accidentally sends an email to unintended recipients. What should the project manager do?",
    ["Ignore the mistake",
     "Acknowledge the mistake and apologise",
     "Ask the unintended recipients to delete the email",
     "Send a private apology message"],
    1, "Own it openly: acknowledge and apologise. Ignoring it (A) is arrogant, you can't make people unsee an email (C), and a private message (D) isn't enough.",
    "Accountability")

add(50, "A co-located project team has communication problems because members arrive and leave at different times of day. Several members missed a recent weekly meeting. What is the best way to address this?",
    ["Encourage team members to work the same hours",
     "Go over the meeting with the members who missed it",
     "Create information radiators for public display",
     "Schedule team meetings during overlapping core hours"],
    3, "Even in a co-located team, shifts differ, so find the overlap window. Forcing the same hours (A) isn't practical, repeating meetings for absentees (B) doesn't scale, and radiators (C) don't fix attendance.",
    "Overlapping hours · Don't be fooled by 'co-located'")

add(51, "A project manager has been assigned to a new multi-million-dollar project similar to one the company completed three years ago. What should the project manager do to create a reliable cost estimate?",
    ["Identify the critical parameters and generate an estimate based on variation of those parameters",
     "Take the original estimate and multiply it by a factor",
     "Use the actual costs from the previous project as a reference, compute an estimated cost for each task and roll them up",
     "Use a commodity exchange for material costs and current labour rates to compute a new estimate"],
    2, "'Reliable' points to a definitive estimate, which comes from bottom-up estimating: cost each task and roll up, using the earlier project's actuals as a reference. A uses only critical parameters (parametric), B is a rigid multiplier, and D ignores the similar past project.",
    "Reliable → definitive → bottom-up")

add(52, "During execution, a key stakeholder with approval authority is replaced. The new stakeholder says the deliverables are not aligned with the design and won't approve them. A few weeks later, the project manager learns the new stakeholder had not been informed of changes made during execution. What should the project manager have done to avoid this miscommunication?",
    ["Organised a meeting with the sponsor before execution began",
     "Updated the stakeholder register to include the new stakeholder",
     "Asked the previous stakeholder to hold a meeting with the new stakeholder before leaving",
     "Updated the project charter during execution to include all the changes"],
    3, "A preventive question: the gap was that changes made during execution weren't recorded where a newcomer would find them. Don't trouble the sponsor (A), the register (B) records who people are, not what changed, and C is the PM shying away (and the old stakeholder may already be gone). Watch for 'however' — it flips the story.",
    "Preventive question · PM shying away · Don't trouble the sponsor")

add(53, "The project scope statement has been approved by the sponsor. The team members would like to modify the WBS without changing the scope and send a request to the project manager. What should the project manager do?",
    ["Determine which changes to implement and inform the team",
     "Decline the request and escalate to the project sponsor",
     "Discuss it with the team members and make a decision by consensus",
     "Empower the team members to make the decision, then inform the sponsor"],
    3, "Servant leadership: the team wants to self-organise and the scope isn't affected, so empower them. A is dictatorial, B is rude and escalates, and C pulls the PM into a decision the team asked to own (and consensus is a gut-feel agile tool, not how you rework a WBS).",
    "Servant leader · Self-organising team")

add(54, "A new program manager checks a project's status. The forecast shows it slightly behind schedule; however, the project manager reported it as on track. Asked to explain, the project manager says the discrepancy is due to a new estimation technique. What should the project manager have done to avoid this?",
    ["Used the old forecasting technique",
     "Educated the program manager on the new forecasting technique",
     "Aligned the project artifacts with the new estimation technique and provided them to the program manager",
     "Ensured the program manager had the knowledge needed to understand estimation techniques"],
    2, "The problem was that the change wasn't reflected and clarified in the artifacts (like switching kilograms to pounds with only a footnote). A is an extreme reversal, and B and D assume the program manager lacks knowledge, which is not the issue.",
    "Empower to educate (but here: fix the artifacts)")

add(55, "Team members moved from a predictive team to a newly formed agile team are expressing dissatisfaction about additional training they must complete. How should the project manager address this?",
    ["Ignore the complaints",
     "Schedule a meeting to discuss their concerns and explain why the training is important",
     "Remove the training requirement",
     "Send a memo outlining the mandatory training and the consequences of non-compliance"],
    1, "You don't know why they are unhappy (no idea → get an idea), so talk to them and explain the importance (empower to educate). A and C are opposite extremes, and D is coercive and anti-PMI.",
    "No idea → get an idea · Analysis over action · Avoid extremes · Empower to educate")

add(56, "Development of the final project schedule is being delayed because the project manager can't negotiate an agreement with a vendor needed for successful delivery. What should the project manager do?",
    ["Circulate meeting minutes and discuss the agreed clauses with the project team and the customer",
     "Meet with the vendor to identify an appropriate path forward and, if that is not possible, identify another vendor",
     "Involve the project sponsor",
     "Communicate the project needs and influence the vendor to accept the terms"],
    1, "Talk to the vendor first (analysis over action), with switching vendors only as a fallback. Don't drag the customer into vendor problems (A), don't trouble the sponsor (C), and D is one-way forcing rather than understanding why the vendor is stuck.",
    "Analysis over action · Don't trouble the sponsor · Don't jump to replacing")

add(57, "The team must address unexpected issues that may affect schedule and budget, many needing immediate resolution before other dependent issues can be handled. The communication management plan says the client and key stakeholders only require monthly reports. How should the project manager communicate the impact of these issues?",
    ["Update the issue log to make sure the communication issues are captured internally",
     "Maintain the monthly client and stakeholder reports as set out in the communication management plan",
     "Increase communication with the client and stakeholders as necessary",
     "Revise the communication management plan and request approval of the revised plan"],
    2, "Urgent issues call for pushing information now, in whatever way works, rather than waiting for the monthly report (B, 'do nothing'). A only documents and hides it internally, and D is a slow 'later' step — fine after things stabilise, but not first.",
    "What first? · Push when urgent · Be adaptive")

add(58, "During a product demonstration, a stakeholder says the product does not meet expectations. Which artifact should the project manager use to assess the stakeholder's concern?",
    ["MVP description", "Definition of done", "Definition of ready", "Acceptance criteria"],
    3, "Acceptance criteria are the customer's specific conditions for each user story to be accepted. The definition of done is a general checklist, the definition of ready applies before work starts, and the MVP is only the first minimal release.",
    "Acceptance criteria vs DoD vs DoR")

add(59, "Regular check-ins with the delivery team reveal low morale and a lack of efficiency. What should the project manager do to address these concerns?",
    ["Perform a skill assessment",
     "Conduct team-building exercises",
     "Remove all project roadblocks",
     "Conduct a satisfaction evaluation"],
    3, "The cause is unknown, so gather data first (a survey or satisfaction evaluation). Skills, team building and roadblocks (A–C) are all 'what' solutions that assume a cause.",
    "No idea → get an idea · Golden Circle: why > how > what")

add(60, "A project manager works in a matrix organisation. After a reorganisation, project resources have been assigned to another project. What should the project manager do next?",
    ["Refuse to release the team members",
     "Review the communication management plan",
     "Review the resource management plan",
     "Review the resource needs with the functional manager"],
    3, "In a matrix the resources report to the functional manager, so work it out with them (the 'how'). A is rude and not within the PM's power, and B and C are plans that won't solve this specific problem.",
    "Matrix · Golden Circle: how over what")

add(61, "A key deliverable is discovered to be defective. What should the project manager do?",
    ["Conduct a quality investigation and initiate corrective action",
     "Update the issue log",
     "Hold a meeting to explain the reason for the quality issue to the client",
     "Send a letter of apology"],
    0, "Investigate first to find the root cause, then correct it. Logging (B) without a root cause is premature, and explaining to the client (C) or apologising (D) comes too early.",
    "No idea → get an idea")

add(62, "During the last five daily stand-ups on a hybrid project, one team member has been vague about what they accomplished and what they plan to do. What should the project manager do?",
    ["Meet with the team member to make sure they clearly understand what is expected of them",
     "Review the issue at the next retrospective meeting",
     "Raise task accountability with the team and stakeholders at the next iteration review",
     "Facilitate a meeting with the entire team and stakeholders to review the risk"],
    0, "Talk to them one-to-one now: it's private, supportive and timely. B and C wait for a ceremony and single the person out in public, and D drags everyone in over one person.",
    "Act now, one-to-one · Safe environment")

add(63, "A senior stakeholder asks that a new project use the same governance as a previous, very successful project. What should the project manager do?",
    ["Confer with the PMO to gain their insight",
     "Work with senior managers to adapt the existing governance",
     "Inform senior management that the same governance can be used on the new effort",
     "Meet with the product owner to decide which governance to use"],
    1, "Tailor: collaborate to adapt what exists, respecting both the stakeholder and the current framework. A and D push the job onto others (PM shying away), and C agrees without any analysis.",
    "Tailoring · Work with / collaborate · PM shying away")

add(64, "An agile team did not complete its tasks within the current iteration. The project sponsor gives the team a final date for task completion. How should the project manager proceed?",
    ["Request that a functional manager become team lead to make sure processes are followed",
     "Appoint a team leader",
     "Advise the project sponsor that the team is responsible for managing its work within the iteration",
     "Advise the team to comply with the new schedule provided by the sponsor"],
    2, "Self-organising teams plan their own work; the sponsor sets priorities, not task dates. Educate the sponsor politely. Agile teams have no team lead (A, B), and D undermines self-organisation.",
    "Empower to educate · Self-organising")

add(65, "In an ongoing project, performance is continuously evaluated to determine benefits. Which two actions should the project manager have taken at the beginning of the project? (Choose two.)",
    ["Ensure approval of the performance parameters with the stakeholders",
     "Hold regular meetings with all stakeholders",
     "Agree on the requirements for measurement tracking",
     "Review project administration on a regular basis",
     "Simulate and predict the performance parameters for key stakeholders"],
    [0, 2], "At the start, agree what will be measured and get it approved. B is extreme ('regular' meetings with 'all' stakeholders), D is ongoing and vague, and E is unclear and premature.",
    "Avoid extremes · Beginning = agree definitions")

add(66, "A project manager is working on a deployment project to replace equipment that will soon become obsolete. A schedule and cost review shows a five-month delay is likely. How should the project manager address the risk from the delay?",
    ["Analyse the business impact in order to reprioritise the deliverables",
     "Request to negotiate with the vendor for a longer support period",
     "Order new equipment immediately so there will be no support issue",
     "Acknowledge these constraints and take them into account when planning"],
    0, "'Likely' means a risk, so analyse it first. B and C jump to action (C is extreme too), and D is passive — and planning is already over in a deployment project.",
    "Risk → analyse · Avoid extremes")

add(67, "During a progress meeting, the team learns that an identified risk has materialised. The project manager decides to execute the risk response plan, but the contingency reserve does not cover the total budget for that plan. What should the project manager do?",
    ["Ask the sponsor to apply the management reserve",
     "Ask the sponsor for additional funding",
     "Issue a change request to modify the scope, cost and schedule baselines to support the new plan",
     "Use the contingency reserve and study how to reduce the project budget to cover the remaining work"],
    2, "The known risk has outgrown its reserve, so the baselines must change through a change request, which considers scope, cost and schedule together. Don't trouble the sponsor (A, B), and D reuses an already-exhausted reserve and cuts the budget for no reason.",
    "Execution change → change request · Don't trouble the sponsor")

add(68, "During project execution, the sponsor decides to replace a subject matter expert with another. What should the project manager do?",
    ["Insist on retaining the current subject matter expert",
     "Ensure there is sufficient knowledge transfer between the subject matter expert and the replacement",
     "Tell the new subject matter expert that the project knowledge base has all the information needed",
     "Meet with the sponsor to explain the conflict among the project team"],
    1, "A replacement is routine: manage the handover. A is adamant, C is a postman's job, and D invents a conflict that isn't in the question.",
    "Stay calm · Add value")

add(69, "After a few iterations, the project manager feels that although the team is completing work as planned, it is not comfortable with some of the agile processes. When should the project manager discuss this and make adjustments?",
    ["At the daily stand-up",
     "In a lessons learned session at the end of the project",
     "At the iteration retrospective",
     "In the planning meeting for the next iteration"],
    2, "The retrospective is the team's safe space to improve how it works. Stand-ups are 15-minute status checks, the end of the project is too late (and lessons learned is predictive language), and planning is for goals with the PO present.",
    "Retrospective = process improvement")

add(70, "A project manager takes over an ongoing project. A quality review finds that 40% of the deliverables have defects and need rework, with an expected worsening trend. What should be the project manager's first step?",
    ["Evaluate the cost of rework",
     "Review the quality management plan",
     "Perform a root cause analysis",
     "Inform the sponsor about the defects"],
    2, "First step, baby step: find out why before anything else. Cost (A) ignores risks of rework, and the quality plan (B) is only a high-level guide. (Option D wasn't read out and was filled in.)",
    "Baby step · Analysis over action")

add(71, "An agile team has members in several countries. Daily meetings are held in a common language over a conference call, and the project manager takes notes to track work in progress. Differences in pronunciation and vocabulary make it very hard for members to understand each other. What should the project manager do to improve efficiency?",
    ["Use the call to verbally summarise the work status as reported by members",
     "Use an electronic Kanban board",
     "Ask for a change in the project budget",
     "Ask team members to report daily on work completed, which will be sent to the team"],
    1, "A visual board sidesteps language barriers. A is still verbal, C is extreme, and D is heavy documentation rather than collaboration.",
    "Information radiators · Visual > verbal")

add(72, "During a stand-up, a developer says they are struggling with test automation because of lack of experience and worry this may affect the sprint goal. A quality assurance engineer with testing experience is busy preparing a presentation for new employees. What should the project manager do to help achieve the sprint goal?",
    ["Give the automation work to the engineer as soon as the presentation is finished",
     "Train the developers on quality assurance and automation work",
     "Ask the engineer to shift their work to support the developer as soon as possible",
     "Remove the current activity from the sprint"],
    2, "Collaboration within the team (T-shaped skills): the expert helps the developer now. A waits indefinitely, B assumes training is quick and easy, and D is an immature reaction.",
    "Self-organising · T-shaped skills · Focus on how")

add(73, "Some team members are not participating in team meetings. What should the project manager do?",
    ["Ask the team members directly why they are not participating",
     "Engage and guide the team to encourage all members to participate",
     "Ask each team member individually to participate in future meetings",
     "Allow the team members to find their own ways"],
    1, "Participation has to be encouraged, not demanded. A asks an emotional 'why' directly, C is a transactional ask that rarely works, and D abandons the team.",
    "Engage, encourage, facilitate")

add(74, "A project manager working on a banking modernisation project recently received approval of the project change management plan from the sponsor. The sponsor now asks the project manager to implement a new piece of technology in the solution. What should the project manager do?",
    ["Add the new technology to the risk register",
     "Submit a change request on behalf of the sponsor",
     "Implement the new technology as requested",
     "Ask the team to estimate the effort and add it to the backlog"],
    1, "Planning is done and we're in execution, so any addition goes through a change request — even if the sponsor (or God!) asks. It isn't a risk (A).",
    "Change → change request")

add(75, "A project manager has completed the analysis of a change: 50% of a deliverable needs rework, and it will incur additional cost to the customer. What should the project manager do when submitting the change request to the change control board?",
    ["Submit it, stating that the customer is comfortable absorbing the cost",
     "Submit it with a recommendation to reject the request",
     "Submit it, explaining the reason for the request and including a cost impact analysis",
     "Submit it with no additional comments"],
    2, "Be neutral and give the CCB the full picture so it can decide; don't steer the decision either way.",
    "Neutral change requests")

add(76, "Some people argue that a final sprint retrospective is unnecessary because there are no more sprints. What is a helpful outcome of holding it?",
    ["Information that could be useful for future projects",
     "A final velocity calculation for the sponsor",
     "Approval of the remaining backlog items",
     "Formal acceptance of the product by the customer"],
    0, "A final retrospective captures learning for future projects and teams.",
    "Retrospective → future learning")

add(77, "During a one-year project, a team delivered everything the product owner requested and met all sprint goals; schedule, scope and budget were on track. A few months after release, customer satisfaction surveys are surprisingly low. What should the project manager do to prevent this in future?",
    ["Hold a kickoff meeting at the beginning of the project",
     "Improve the application of test automation techniques",
     "Increase PMO involvement",
     "Conduct periodic reviews with customer involvement"],
    3, "Involve the real customer regularly so expectations are checked along the way — don't let job titles stop you. A and B don't address satisfaction, and C is the PM shying away.",
    "Least-worst · Don't worry about designations")

add(78, "An agile team is developing a product with strict budget constraints. The customer requests a new, independent feature. The project manager is concerned it will exceed the budget. What should the project manager do next?",
    ["Evaluate the new feature with the customer",
     "Reject adding the new feature",
     "Add the new feature to the product backlog",
     "Reprioritise the product backlog"],
    0, "Next step, baby step: evaluate it with the customer so they can make an informed decision (perhaps dropping something else). B is rude, C is the 'good boy' approach with no analysis, and D comes later.",
    "Baby step · Analysis over action · Not 'good boy'")

add(79, "A project in execution is handed to a new project manager because the previous one was reassigned. The project has issues with deliverable quality and schedule. What should the new project manager do first?",
    ["Review the WBS",
     "Review the quality metrics",
     "Review the stakeholder register",
     "Review the risk register"],
    2, "First get to know who's who and their expectations, which tells you whom to talk to about quality and schedule. Quality metrics (B) ignore the schedule, the WBS doesn't explain the issues, and the risk register looks forward.",
    "Baby step · New PM → stakeholders")

add(80, "A project manager is leading an implementation project with a global team in different locations and time zones and must decide on the most effective team engagement strategy. What should the project manager do first?",
    ["Develop a communication management plan",
     "Set up daily conference calls to track work",
     "Ask all team members to use an online task board",
     "Ask team members to align their work schedules"],
    0, "Set up how the team will communicate (the 'how'). B, C and D are specific 'what' items that would sit inside that plan, and C and D are simply passing on instructions.",
    "Golden Circle: how > what · Postman is not PM")

add(81, "A company hired a project manager to implement an adaptive project framework. The project has made some progress, but the team is frustrated because the client doesn't give feedback or help define acceptance criteria. What could have caused this?",
    ["The development team has no experience managing an adaptive project",
     "The client plans to implement the project and doesn't need to participate",
     "The client doesn't understand the importance of their involvement",
     "The development team hasn't produced a complete prototype"],
    0, "In adaptive work, the team should be drawing out client feedback and teaching the client why it matters; its inexperience explains the gap. B and C blame the client with statements the question doesn't support, and D is irrelevant.",
    "Team owns engagement · Don't assume")

add(82, "Part of the scope has been delivered. Unclear requirements in some of the remaining scope may affect the completion date, but the sponsor still wants to meet the original deadline. How should the project manager approach this?",
    ["Prioritise the most important features while clarifying the unclear requirements",
     "Initiate a change request for a scope change for the sponsor's approval",
     "Log the issue and escalate it to the steering committee for a decision",
     "Acquire additional resources to complete all scope on time"],
    0, "Deliver the highest-value work while getting clarity. B is irrelevant, C escalates and shies away, and D assumes budget nobody approved.",
    "Prioritise · Escalation is last resort")

add(83, "A team tells the project manager that all items are complete and it's ready for the next iteration. Reviewing the iteration board, the project manager sees incomplete items, and the iteration ends today. What should the project manager have done to make sure all work was done on time?",
    ["Validated the iteration backlog items using the definition of done",
     "Made the iteration cycle longer",
     "Asked team members to report progress during the daily stand-up",
     "Asked team members to demo their work as soon as it was ready"],
    0, "Check 'done' against the agreed definition of done. Never stretch time boxes (B), stand-ups aren't progress reports (C), and demos belong in the sprint review (D).",
    "Preventive · Definition of done")

add(84, "During repair work, the root cause of the damage turned out to be a failure during construction. The same contractor that did the construction is doing the repairs, so the CEO wants to negotiate a reduced price. What should the project manager do?",
    ["Negotiate with the contractor to cancel the repair work and pay compensation for the previous work",
     "Negotiate the repair work with the contractor based on a shared risk-reward relationship",
     "Proceed with the contractor without mentioning the issue, since the previous work is closed",
     "Proceed with the contractor and subtract the amount paid for supervision of the previous work"],
    1, "Use the earlier failure as leverage in a risk-reward negotiation. Cancelling (A) is extreme, C ignores the CEO's instruction, and D is an arbitrary 'what' with no negotiation.",
    "No cancelling · Golden Circle")

add(85, "After the transition and completion of a large equipment installation project, the customer asks to add operational costs to the project budget for team-building activities. The project finished within budget, the contingency reserve wasn't spent, and team building would help the operations team perform well. What should the project manager do?",
    ["Reject the request and close the project financials",
     "Perform the integrated change control process",
     "Approve the expenditure to ensure customer satisfaction",
     "Document the request in the lessons learned repository"],
    0, "The project is closed, and contingency reserve is earmarked for known risks only. Decline politely ('I'm afraid…'). There is no change control on a closed project (B), the PM can't approve spending (C), and the records are frozen (D).",
    "Closed is closed · Contingency = known risks")

add(86, "On an agile project, a team member has been taking smaller, easier user stories from the backlog rather than the highest-priority ones. How should this be addressed?",
    ["Remind the whole team that the highest-priority items must be taken from the backlog first",
     "Direct the team member to take specific, more challenging user stories in the next iteration",
     "Meet with the team member to understand the reason and tailor the workload approach if required",
     "Retrain the team member on the core technologies used to build the product to address the skill gap"],
    2, "Understand first, then adjust (servant leadership). A targets the whole team for one person's behaviour, B is directive, and D assumes a skill gap that isn't proven.",
    "Analysis over action · Servant leader · Don't direct")

add(87, "During the design phase, a project manager realises the project would benefit from adaptive tools, which have proven effective in past projects inside the organisation. What should the project manager do first?",
    ["Confirm the team's capabilities before introducing adaptive tools and artifacts to the project",
     "Contact the project sponsor and request new team members who are familiar with adaptive projects",
     "Freeze the design stage and look for an external tool to run iterative design at extra cost",
     "Update the project documents to include adaptive tools and artifacts and plan the first iterative session"],
    0, "What worked elsewhere in the organisation may not suit your team, so check with the team first. B replaces people and troubles the sponsor, C is extreme and costly, and D jumps to a specific 'what' (adaptive doesn't always mean iterations, and agile prefers collaboration to documentation).",
    "Baby step · Team first · No replacing")

add(88, "A project manager is assigned to a late, over-budget project that uses a predictive approach with agile iterations for the most critical part of the scope. The team is afraid of making mistakes and seeks individual recognition while lacking accountability. How should the project manager improve productivity?",
    ["Develop a performance management plan for each team member and share the results with the team",
     "Enable collaboration and create common goals",
     "Reinforce and communicate the next milestone, following individual performance and execution in detail",
     "Request approval to replace team members"],
    1, "Shared goals replace individual recognition with team accountability. A and C reinforce the individual focus, and D replaces people.",
    "Team accountability · No replacing")

add(89, "A project manager on a global project with team members in different countries plans virtual meetings and on-site visits once a month to manage communication. What should the project manager do next while working with the team?",
    ["Ask each site's IT manager to manage the technical components of the virtual meetings",
     "Ask team members to review and become familiar with the team's experience",
     "Propose and establish a team charter with rules and principles to be followed",
     "Request budget for weekly in-person meetings with the entire team to allow direct contact"],
    2, "A team charter sets ground rules for how a distributed team works and communicates. A is a narrow 'what', B is beside the point, and D is unrealistic.",
    "Team charter · Golden Circle")

add(90, "A development team member tells the project manager that the operating system will not be installed on time because of a late upgrade by the supplier. What should the project manager do first?",
    ["Determine the impact of the situation",
     "Modify the schedule to reflect the situation",
     "Inform the stakeholders about the problem",
     "Have the project team brainstorm a solution"],
    0, "Understand the impact before acting. B and C jump to action (C alarms a vague 'stakeholders'), and D hands the problem off instead of facilitating.",
    "Analysis over action · Baby step")

add(91, "A project manager realises some newly hired team members have not been as productive as hoped, which is putting the project at risk. What should the project manager do to resolve this?",
    ["Provide additional training to the new team members",
     "Conduct job shadowing within the project team",
     "Institute project milestone completion incentives",
     "Tell the team that productivity must improve"],
    1, "Job shadowing (or pair programming) is how self-organising, T-shaped teams bring newcomers up to speed, at no extra cost. A assumes training is the fix without a skill-gap analysis, cost or schedule impact; C adds pressure without knowing the cause; D is autocratic.",
    "Self-organising · T-shaped · Analysis over action")

add(92, "A project manager is working on a new healthcare management application. A team member will be leaving the organisation and a new member is taking over their tasks. The new member is concerned that several parts of the application can't be tested yet, despite sign-off by the outgoing member. How should the project manager address this?",
    ["Accept the sign-off from the outgoing team member and proceed with the project as planned",
     "Conduct a thorough review of the untested parts of the application before proceeding",
     "Inform the new team member that testing will happen in a later phase of the project",
     "Ensure the outgoing team member creates a knowledge transfer document for the new team member"],
    3, "The departure is known in advance, so arrange a proper knowledge transfer — it will cover status and what can be tested when. A trusts a hasty sign-off, B overreacts to a concern, and C dismisses it; B and C are opposite extremes.",
    "Avoid extremes · Knowledge transfer")

add(93, "During project implementation, a stakeholder questions the project's purpose and wants to pause the project to address a new process that may affect the final deliverable. What should the project manager do first?",
    ["Use a power/interest grid to determine the stakeholder's ability to influence the planning, execution or outcome of the project",
     "Confirm the next step with the project sponsor",
     "Defer any changes to a future project in order to meet the current deliverables",
     "Revisit the acceptance criteria with the stakeholder to make sure the quality level is appropriate"],
    0, "First find out who this stakeholder is and how much influence they have. Don't trouble the sponsor (B), C runs away from the problem, and D assumes legitimacy and brings in quality, which the question never mentions.",
    "Who are you? · Don't trouble the sponsor · Baby step")

add(94, "A new agile team is forming. The project manager notices the team is struggling in many areas: it can't meet iteration commitments and there is conflict between team members. What should the project manager do next?",
    ["Involve management to help resolve the conflict",
     "Inform management that the commitments will not be met",
     "Raise the issues at the retrospective and propose solutions",
     "Coach the team both as a whole and individually"],
    3, "Coach the team (new teams need it) right away. A escalates and only covers the conflict, B is a postman's job, and C waits for a ceremony and treats conflicts as 'issues'.",
    "Coach · Don't escalate · Conflicts aren't issues · Proactive")

add(95, "A project is halfway complete and, despite a good SPI, the customer has identified several quality issues. The project manager wants the team to work together to improve customer satisfaction and resolve the issues quickly, but some team members feel unable to engage the customer adequately. How can the project manager mentor the team for successful customer engagement?",
    ["Identify team diversity, assess members' personalities and provide feedback as needed",
     "Ensure all team members understand their project roles and responsibilities",
     "Assess the team's technical skills and provide additional product training",
     "Update the communications management plan and monitor all project communication"],
    0, "Only some members feel this way, and it's about personality, not skill: use the people who are good with customers up front and let others work behind the scenes. B is extreme ('all') and off-target, C assumes a skills gap, and D is extreme and unrelated. (The good SPI is a distraction.)",
    "Avoid extremes · Read 'some' and 'feel'")

add(96, "Project teams are having difficulty coordinating tasks because of constraints and dependencies. The PMO suggested a monthly project report for stakeholders; however, the customer is concerned about not knowing the progress and what is holding up the project. Which three solutions can the project manager use? (Choose three.)",
    ["Add a daily meeting to review project status and impediments",
     "Share the missing performance information in the monthly status meeting",
     "Add a daily or weekly status report that includes dependencies",
     "Adapt the project status report to include the missing information",
     "Ask vendors to provide a monthly status report for the customer"],
    [0, 2, 3], "The customer needs more frequent and more complete visibility. B keeps the monthly rhythm that is already failing, and E brings in vendors and shies away from the PM's own job. 'However' flips the story — slow down when you see it.",
    "Watch for 'however' · PM shying away")

add(97, "A team member with sufficient experience and knowledge tells the project manager about a conflict with another team member and asks for advice and help. What should the project manager do?",
    ["The project manager discusses the issue with the team member and they decide on a solution together",
     "The project manager chooses a solution for the team member",
     "The project manager directs the steps to be taken",
     "The project manager and the team member discuss the situation and the project manager leaves the decision to the team member"],
    0, "Servant leadership: facilitate so the solution comes from the team, together. B and C are directive, and D is laissez-faire (just leaving it to them).",
    "Facilitate, don't direct · Not laissez-faire")

add(98, "A construction company is running a new strategic project with a fixed budget. Costs are rising because more materials are being used than the original scope specified. New team members haven't been reporting the purchase of new materials because they are new to the company. What should the project manager have done to prevent this?",
    ["Registered the risk of a cost deviation in the risk matrix",
     "Allocated time to emphasise the importance of the change control process to the team",
     "Reviewed the variation in the project cost baseline since the beginning of the project",
     "Rejected the inclusion of new engineers in a strategic project for the company"],
    1, "The root cause is that new members didn't know changes go through change control (scope creep), so educate them — the PM's right and responsibility. A doesn't prevent it, C tracks only the cost symptom, and D rejects people.",
    "Preventive · Right and responsibility to educate")

add(99, "A conflict has arisen between the project team and the customer about the product. What should the project manager do?",
    ["Side with the customer and ask the team to rework the product",
     "Side with the team and ask the customer to accept the product",
     "Escalate the disagreement to the sponsor",
     "Understand the situation by speaking with the team members and the customer"],
    3, "Hear both sides before reaching a conclusion; the other options jump to action without analysis.",
    "Analysis over action")

add(100, "The project team realises the product will not support the growing number of users. What should the project manager do?",
    ["Assign a team member to run tests to make sure the product's performance is acceptable",
     "Hire external experts to assess the product architecture and come up with a resolution plan",
     "Use the next retrospective to evaluate the problem with the team and prioritise a solution on the product backlog",
     "Negotiate with stakeholders to slow down product development until a viable solution is available"],
    2, "This is the least-worst choice: trust the team and work it through the backlog. A puts it on one person, B goes outside the team without cause, and D is an extreme slowdown.",
    "Least-worst · Trust your team · No externals")

add(101, "During initial planning, the project manager was told a team member had been exclusively allocated to the project. Halfway through, the team member was assigned to another project. What should the project manager do?",
    ["Discuss the impact on project delivery with the functional manager and develop an appropriate course of action",
     "Register this as a risk in the risk register and implement an appropriate response",
     "Ensure team members are cross-trained on all project tasks to increase the potential value of the project outcome",
     "Escalate the issue to the sponsor"],
    0, "'Was informed' suggests a functional or weak matrix organisation: work it out with the functional manager. It has already happened, so it's an issue, not a risk (B); cross-training now is too late (C); and don't escalate to the sponsor (D).",
    "Matrix/functional · Risk vs issue · Don't trouble the sponsor")

add(102, "A hybrid delivery strategy with an iterative design process is used in product development, and the design and execution teams are different. The hybrid approach is new to the company, and some key stakeholders are concerned about project success. What should the project manager do?",
    ["Invite the execution team to design reviews to build design awareness and share knowledge",
     "Escalate the issue to the steering committee, requesting that the design team be responsible for the execution phase",
     "Tell the PMO that a hybrid approach is too risky and recommend returning to a predictive framework",
     "Improve the team's skills on iterative tools by providing training on an adaptive project management framework"],
    0, "Bringing downstream people into design reviews is a no-harm good practice. B escalates a mere concern, C goes backwards, and D assumes a skill gap and that training is the answer.",
    "Concern ≠ issue · Don't assume training")

add(103, "A project is facing a one-month delay and the project manager realises a change request is necessary. The change control board will review it at its next meeting in two weeks. However, if the change is delayed by two weeks, a supply chain disruption will cause a two-month delay. What should the project manager do?",
    ["Implement the change immediately to avoid the supply chain disruption",
     "Revise the change request to include the additional two-month delay from the upcoming supply chain disruption",
     "Meet with the sponsor and ask them to contact the CCB and request immediate approval",
     "Ask the CEO to approve and implement the change to avoid the disruption"],
    1, "Never bypass the CCB, not even for a CEO or sponsor. Be transparent and put the full impact in the change request; the CCB decides (project manager proposes, CCB disposes). The sponsor may even sit on the CCB.",
    "CCB is mandatory · Transparency · Don't trouble the sponsor")

add(104, "A company is switching from predictive to agile, and the team is struggling with changing customer requirements during the transition. What is the best corrective action?",
    ["Use the project retrospectives",
     "Provide the product owner with training on acceptance",
     "Develop guidelines for training and mentoring",
     "Break down complex stories into smaller ones"],
    3, "Smaller stories absorb change more easily. Retrospectives are reactive, and the training options miss the problem. ('Project retrospective' is a made-up hybrid term.)",
    "Least-worst · Small stories absorb change")

add(105, "In a multidisciplinary project, the project manager learns of many design conflicts among team members from different disciplines. What should the project manager do to ensure smooth delivery?",
    ["Identify the matter as a risk",
     "Ask the sponsor to decide",
     "Escalate to senior management",
     "Facilitate a discussion to reach the desired results"],
    3, "Differences of opinion within the team are for the PM to facilitate. Conflicts don't go in the risk register (A), and don't escalate or trouble the sponsor (B, C).",
    "Facilitate · Conflicts aren't risks")

add(106, "During the testing phase of a technical project, the project manager finds issues with the final product and learns that, during the sales process, marketing left important product features out of the scope to reduce cost for the client. What should the project manager do to resolve the issue?",
    ["Notify the sponsor about the issue",
     "Define a negotiation strategy with the client to deliver the product with the important features",
     "Continue with the project and register the issue in the issue log",
     "Review the lessons learned register"],
    1, "Own it and plan how to take it back to the client so the product ships with what it needs. A escalates, C is 'do nothing' plus a log entry anyone could make, and D won't resolve it. Don't hide behind 'marketing's or the PO's job'.",
    "Rise above the role · Don't escalate · Logging ≠ resolving")

add(107, "During an agile transformation, the PMO manager is resisting the change because they aren't well versed in agile. What should the project manager do?",
    ["Ask the director to intervene",
     "Ask the project team to support the transformation regardless of the PMO's negativity",
     "Implement a change management strategy for all staff to make sure there is a process that meets governance",
     "Implement an agile training program"],
    3, "The cause of the resistance is already known (lack of knowledge), so act on it: propose training (with its cost and schedule). A pushes your job onto others, B ignores the person, and C is a vague, sweeping 'all staff' option.",
    "When the cause is known, act · Avoid 'all'")

add(108, "A team member wants to resign because they can't tolerate the treatment from the technical leader. There were no quality issues with the team member's work. What should the project manager do?",
    ["Do not allow the team member to resign",
     "Discuss the situation with the team member to determine why the technical leader has been critical",
     "Talk to the technical leader to determine how the team member is performing poorly",
     "Speak with the team member and the technical leader to analyse the conflict and resolve it through mediation"],
    3, "Hear both sides and collaborate on a win-win. A is controlling, and B and C are one-sided.",
    "Collaborate / problem-solve · No bias")

add(109, "Team members tell the project manager about a challenge they are facing that will likely affect the project timeline. What should the project manager do next?",
    ["Determine whether the challenge affects the critical path",
     "Initiate a change request to extend the project timeline",
     "Work with the team members to understand and evaluate the challenge's impact on the overall project",
     "Escalate to the sponsor for a proper solution"],
    2, "'Likely' means a possibility, so work with the team to evaluate it. Critical-path status alone isn't enough (a delayed non-critical activity can become critical), B jumps to action, and D escalates.",
    "Work with the team · Analysis over action")

add(110, "A project manager takes over an ongoing project. Cost and schedule variances are heavily negative, several issues are unresolved, vendors haven't been paid for work done, and mitigating secondary risks is quickly using up the budget. Which two actions should have been taken to avoid this? (Choose two.)",
    ["Define clear assumptions in the project charter",
     "Add a contingency budget to the project charter",
     "Identify high-level risks and responses in the planning phase",
     "Identify project handoff procedures",
     "Ensure the project governance controls were approved and implemented"],
    [0, 2], "Assumptions not captured become risks; risks not captured become issues. Contingency reserve is for known risks in the risk register, not the charter (B); handoff (D) is to operations or the client, not between PMs; and E is vague and reactive.",
    "Preventive · Assumptions → risks → issues")

add(111, "During sprint planning, an agile team and product owner agreed the team could finish five user stories. However, during the sprint, the team worked on more than five stories and couldn't complete any. What should the agile leader do?",
    ["Clarify priorities with the agile team",
     "Create smaller stories in the future",
     "Review the definition of done with the team",
     "Extend the sprint to finish the stories"],
    0, "Taking on more than capacity is a prioritisation failure. Story size (B) isn't the problem, the definition of done (C) is about how well work is done, and time boxes are never extended. Ignore unusual job titles like 'agile leader'.",
    "Prioritise · Watch for 'however'")

add(112, "Because of economic pressures, a company announced imminent layoffs. A project is nearing delivery, the team is worried about losing their jobs, morale is very low, and deliveries are slipping. What should the project manager do to address team morale?",
    ["Hold a meeting with the team members who aren't delivering optimally and proactively discuss their concerns",
     "Schedule a one-to-one session with each team member to reassure them of their value to the company",
     "Set up a team meeting to address the upcoming changes and their potential impact on the project",
     "Meet with the PMO to discuss the delivery concerns"],
    1, "Morale needs private reassurance. A labels people as underperformers in a group, C explains changes but doesn't lift morale, and D is the PM shying away.",
    "Emotional intelligence · PM shying away")

add(113, "A stakeholder complains that one of the product's components is not easy to use. What should be the project manager's immediate next step?",
    ["Check whether the component meets the design and performance specifications",
     "Clarify the product acceptance criteria with the stakeholder",
     "Ask a user experience expert to explain to the stakeholder why the component was designed that way",
     "Raise a change request according to the stakeholder's requirement"],
    0, "Do your homework first to see if the complaint is valid. B disturbs the stakeholder before checking (and acceptance criteria aren't the issue), C lectures and shies away, and D jumps to action on a complaint.",
    "Baby step · Analysis over action")

add(114, "During planning, a project manager is having trouble identifying stakeholders, which will make user feedback difficult to get. What should the project manager do?",
    ["Review the stakeholder engagement plan",
     "Inform the project sponsor",
     "Review the project charter",
     "Review the scope document"],
    2, "The charter names key stakeholders and is a starting point for identification. The engagement plan comes after stakeholders are identified, don't trouble the sponsor, and the scope document doesn't list stakeholders.",
    "Charter → stakeholders · Don't trouble the sponsor")

add(115, "While closing a project, the client finds some defects in the deliverable. What should the project manager do next?",
    ["Review the output against the acceptance criteria",
     "Extend the project until all deliverables are accepted",
     "Persuade the client to accept the output as it is",
     "Pay the penalty for the defective items"],
    0, "Check against the signed-off acceptance criteria first — some defects may be within accepted limits. B can't be done without approval, C forces the client, and D assumes a penalty clause and is reactive.",
    "Analysis over action")

add(116, "A client contracted a company to manage a large agile project. The client is giving direct orders to subcontractors instead of the contractor's project manager, which has caused conflict within the team. What should the project manager do to prevent this from happening again?",
    ["Keep the team informed about the client's expectations",
     "Invite the client to the team planning meeting",
     "Tell the team to avoid conflicts with the client",
     "Ask the client not to give direct orders to the subcontractors"],
    3, "Address the root cause by politely educating the client on the protocol (for example, in a meeting). The client's expectations aren't the problem (A), B doesn't fix it, and conflict can't simply be avoided (C).",
    "Preventive · Educate the client")

add(117, "A key team member publicly says another team member has been speaking negatively about them, and threatens to quit if the project manager doesn't act immediately. What should the project manager do first?",
    ["Meet with the accused team member to understand their point of view",
     "Call a team meeting, because the project is in jeopardy without the key team member",
     "Schedule a meeting in the future to discuss the conflict",
     "Remove one of the two team members to resolve the conflict"],
    0, "You've heard only one side (no idea → get an idea). B involves everyone in a personal matter, C lets the conflict fester, and D is partial and extreme.",
    "No idea → get an idea · Hear both sides")

add(118, "In a recent sprint review, the client announced it needs two of the five committed modules implemented within a few weeks. What should the team do?",
    ["Brainstorm",
     "Use the nominal group technique",
     "Build a prototype",
     "Conduct a release planning meeting"],
    3, "Delivering modules across several sprints is a release-level matter, so plan the release. Brainstorming and the nominal group technique are generic decision tools (pick one and you'd have to justify not picking the other), and prototypes are more predictive.",
    "Release planning")

add(119, "After emailing a project status report, the project manager learns several recipients are no longer involved in the project. The distribution list came from the communication management plan. What should the project manager do first to verify the distribution list for future reports?",
    ["Review and update the stakeholder engagement plan",
     "Review and update the communication management plan",
     "Review the project management plan",
     "Review the resource management plan"],
    0, "Who should be engaged, and how, is set in the stakeholder engagement plan; the communication plan follows from it. C is too broad, and the resource plan is about capacity.",
    "Engagement > communication")

add(120, "A developer complains about time spent on daily stand-ups, updating stories, creating tasks and reviewing dependencies instead of coding, and other team members agree. What should the servant leader do next?",
    ["Ask for suggestions on how to manage their time more effectively",
     "Reduce interaction among team members to increase development time",
     "Explain the definition of an information radiator to the team",
     "Acknowledge the frustration and emphasise the benefit of each activity"],
    3, "Empathise (emotional intelligence, smoothing) and educate on why the ceremonies matter. A invites skipping ceremonies, B is anti-agile, and C is irrelevant.",
    "Emotional intelligence · Right to educate")

add(121, "A developer has completed the deliverables of a feature, and the product owner isn't sure how to assess their quality. Which technique should the product owner use?",
    ["Expert judgment", "Decision making", "Demonstration or review", "Checklist"],
    2, "In agile, quality is assessed through a demo or sprint review, which is interactive. A checklist would be the predictive way.",
    "Sprint review/demo")

add(122, "Some project materials were ordered from overseas. The supplier says they won't reach the site on time because of a customs clearance delay, which will affect the critical path. What should the project manager do first?",
    ["Ask the logistics team to arrange expedited clearance",
     "Check the risk register and implement the appropriate risk response",
     "Identify the root cause of the delay and add it to the bid documents",
     "Ensure the supplier covers any additional cost caused by the delay"],
    1, "Critical-path activities should have planned risk responses (for example, compressing downstream work), so use them now. The delay is certain, so expediting won't help (A); root cause can come later (C); and D assumes contract terms.",
    "Critical path ↔ risk management")

add(123, "A project manager hears that a new regulation has been adopted and the project is expected to comply. It was documented as a risk with low probability and moderate impact. What should the project manager do?",
    ["Update the risk register with the new rating and response",
     "Update the issue log and apply corrective action",
     "Revise the project management plan",
     "Initiate a change request for the updated regulation"],
    0, "It hasn't become an issue yet. Re-rate it first; the response may then call for a change request (D), but that's not the first step.",
    "Risk vs issue · Analysis over action")

add(124, "During a kickoff meeting with the sponsor and team members, it became clear that some participants didn't need to be there, and one required expert didn't know about the meeting. What should the project manager have done to prevent this?",
    ["Established a fixed communication platform and provided project updates to all stakeholders",
     "Managed stakeholder engagement by involving stakeholders in the appropriate phases of the project",
     "Developed the project charter, including the roles and responsibilities of all stakeholders",
     "Created a responsibility matrix to notify stakeholders of the meetings they must attend"],
    1, "Engaging the right stakeholders at the right time prevents this. A is a platform and is extreme ('all'), C is about roles not engagement, and a RACI assigns work, not meeting invitations.",
    "Preventive · Stakeholder engagement")

add(125, "A newly launched prototype is receiving many customer complaints. The team created an action plan; however, at the end of the quarter there is no significant reduction in complaints. What should the project manager do next?",
    ["Identify the key performers on the team and recognise them appropriately",
     "Identify team members who lack the required skills and train them",
     "Re-evaluate the project's key performance indicators",
     "Report the status to the executive team and seek help"],
    2, "Check whether the expectation is realistic against the KPIs — improvements take time. A is unrelated, B assumes skills are the cause, and D escalates.",
    "Don't assume training · Don't escalate")

add(126, "The project vision and goals are unclear, causing ambiguity and confusion in the team. The project manager wants a clear view of what is in scope versus what is only a wish list. Which document should the project manager refer to?",
    ["Project charter", "Risk register", "Team charter", "Issue log"],
    0, "The project charter sets out the high-level purpose, objectives and scope boundaries. (A business case would also address the 'why', if it were offered.)",
    "Charter = vision and high-level scope")

add(127, "A project manager doesn't attend daily stand-ups often. After attending one, the project manager notices it wasn't productive. What should the project manager do to improve the situation?",
    ["Analyse the dynamics of these meetings, remove impediments and provide feedback",
     "Ask the team to send meeting minutes to the project manager after each meeting",
     "Start attending daily meetings to promote better collaboration with the team",
     "Delegate responsibility to the product owner to facilitate future daily meetings"],
    0, "Find out what's making it unproductive and give constructive feedback without waiting to be asked. B avoids the problem, C is narrower (collaboration is just one part of it), and D shies away and misuses the PO.",
    "Give feedback proactively")

add(128, "A project manager leading a multinational programme with a distributed team finds team members disagree on how status should be reported (slides, spreadsheets, documents). How should the project manager resolve this?",
    ["Follow the format defined in the communication management plan",
     "Escalate the issue to the sponsor",
     "Ask team members to resolve the issue internally",
     "Create a new template for status reporting"],
    0, "The agreed plan already defines the reporting; stick to it. Don't trouble the sponsor (B), C shies away, and D jumps to action because some people complained.",
    "Follow the plan · Don't trouble the sponsor")

add(129, "On a long project with many changes, a team member tells the project manager that some users are uncomfortable with certain functions released in the previous iteration. Which action should the project manager take?",
    ["Make sure team assignments are clear",
     "Obtain stakeholder feedback and team insights",
     "Communicate the change to the team and external stakeholders",
     "Update the change log and issue log"],
    1, "It's second-hand information, so validate it with the users and the team. A is irrelevant, there is no 'change' to communicate (C), and there is nothing yet to log (D).",
    "Validate before acting")

add(130, "During a daily stand-up, some team members realise they haven't been prioritising requirements the same way, which could affect the iteration goal. What should the project manager do?",
    ["Schedule an iteration review session and update the backlog",
     "Bring the team and the product owner together to prioritise the value of the requirements",
     "Ask the project sponsor to set the priorities",
     "Define priorities based on the urgency of requirements and risk"],
    1, "The product owner owns priority and the team owns estimates; the PM facilitates. A misuses the review (a demo), C troubles the sponsor, and D has the PM setting priorities.",
    "Facilitate · PO owns priority")

add(131, "A large transformation project has moved its PMO to a virtual environment, and performance issues with the PMO team's daily tasks are now affecting the project. Which three actions should the project manager take? (Choose three.)",
    ["Build confidence among PMO team members by providing training on project management tools",
     "Hire a senior manager for the virtual teams to improve collaboration between departments",
     "Suggest that management dissolve the virtual team or move the PMO back to a co-located area",
     "Build a collaborative environment through regular connections among PMO team members",
     "Provide access to communication tools to help virtual teams connect better with stakeholders"],
    [0, 3, 4], "Support the virtual team with skills, connection and tools. B assumes the answer lies outside the team, and C is extreme and impractical.",
    "Solution within the team · Avoid extremes")

add(132, "During software development, the team realises several features fail quality requirements. One member blames unclear requirements, another blames negligent testing, and others blame poor coding. What should the project manager do?",
    ["Support the team in a retrospective to identify the root cause of the quality issues",
     "Remove the most frustrated person from the team",
     "Perform a quality review at each stage of the development life cycle to identify the reason for the quality issues",
     "Discuss the issue with the management team to identify possible solutions"],
    0, "The cause is unclear (no idea → get an idea), so find the root cause with the team. B is extreme, C adds process before you know the cause, and D escalates.",
    "No idea → get an idea · Analysis over action")

add(133, "In an environment with a lot of ambiguity and change, what should an agile project manager do to keep track of artifacts? (Choose two.)",
    ["Update artifacts frequently and quickly in a transparent way",
     "Define which technology to use in the project management plan",
     "Define which technology to use in the communication management plan",
     "Increase the use of social computing tools",
     "Use historical information from previous projects as a template"],
    [0, 2], "Transparency plus a tool that shows changes (for example, a shared live document) defined in the communication plan. B is heavyweight and predictive, D is vague, and E doesn't address change.",
    "Transparency · Hybrid thinking")

add(134, "After some meetings, the team facilitator realises team members are working together for the first time and struggling to communicate and collaborate. The facilitator wants to understand each person's behaviour and tailor the leadership style to the team's needs. Which tool or technique should the facilitator use?",
    ["Personality assessments",
     "Weekly teleconferences",
     "Cultural assessment",
     "Technical assessment"],
    0, "Personality assessments reveal individual behaviour (the forming stage needs direction tailored to each person). Weekly calls are a 'what', and cultural or technical assessments are too narrow.",
    "Tuckman: forming · Golden Circle")

add(135, "An agile project has three requirements with expected returns of Requirement 1 = 10,000, Requirement 2 = 8,000 and Requirement 3 = 25,000. It also has three risks: Risk 1 with an impact of 5,000 at 75% probability, Risk 2 with an expected value of 2,000, and Risk 3 with an impact of 20,000 at 45% probability. What should the priority order in the backlog be?",
    ["Requirement 3, Requirement 1, Requirement 2, Risk 3, Risk 1, Risk 2",
     "Requirement 3, Risk 3, Requirement 1, Requirement 2, Risk 1, Risk 2",
     "Risk 3, Requirement 3, Requirement 1, Risk 1, Requirement 2, Risk 2",
     "Requirement 3, Requirement 1, Risk 3, Requirement 2, Risk 1, Risk 2"],
    3, "Risks are prioritised by expected monetary value (probability × impact): Risk 1 = 3,750, Risk 2 = 2,000 and Risk 3 = 9,000. Sorted with the requirements: 25,000 (Requirement 3), 10,000 (Requirement 1), 9,000 (Risk 3), 8,000 (Requirement 2), 3,750 (Risk 1), 2,000 (Risk 2). Visakh says maths like this is unlikely in today's exam.",
    "EMV = probability × impact")
