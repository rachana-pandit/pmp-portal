# SHEET 4 ("Full length exam 4", Visakh) — rebuilt from the video transcripts.
Q = []
def add(n, q, o, a, e, m=""):
    Q.append(dict(n=n, q=q, o=o, a=a, e=e, m=m))

add(1, "During final inspection of the deliverables, the quality team sees a deviation on a component. However, the customer hasn't specified anything about it. What should the project manager do?",
    ["Raise the matter with a technical subject matter expert",
     "Seek help from the quality assurance team",
     "Approve the deliverable, since it doesn't deviate from any customer specification",
     "Reject the deliverable, citing deviation from the project specification"],
    1, "QA looks at the bigger, systemic picture (why the views differ), whereas an SME fixes only this point. Quality also includes non-functional requirements from regulations and standards, so the customer's view alone isn't enough (C), and D is extreme.",
    "QA vs QC · Functional + non-functional")

add(2, "During execution, an issue arises that needs extra budget and time. The team hadn't identified it as a risk during planning, but the sponsor points out it was obvious because it happened in past projects. What should the project manager have done to avoid this oversight?",
    ["Reviewed the risk management plan",
     "Added more contingency reserve",
     "Reviewed the lessons learned register",
     "Held more risk workshops"],
    2, "A preventive question: past projects' lessons learned would have flagged it.",
    "Preventive · Lessons learned")

add(3, "A project manager in a global organisation decides to use a low-cost social media platform to share information, knowledge and experience. Which three challenges should the project manager be prepared for? (Choose three.)",
    ["Lack of physical interaction", "Time differences", "Competing priorities", "Lack of funding", "Cultural differences"],
    [0, 1, 4], "Global, virtual teams bring distance, time zones and culture. Competing priorities and funding exist in any project, so they aren't specific challenges here. The 'low-cost platform' detail is noise.",
    "Global teams")

add(4, "Strategy A has three scenarios: 25% probability of $160, 50% of $120 and 25% of −$20. Strategy B has an expected monetary value of $75. Which strategy should be chosen, and what is its EMV?",
    ["Strategy B, $75", "Strategy A, $120", "Strategy A, $95", "Strategy B, $95"],
    2, "Decision-tree EMV: 0.25×160 + 0.5×120 + 0.25×(−20) = 40 + 60 − 5 = $95, which beats $75. (Visakh says maths questions like this are now rare.)",
    "EMV / decision tree")

add(5, "On a hybrid project with a fixed-time, fixed-price agreement, the adaptive team won't submit timesheets, saying they deliver work every two weeks. However, the project manager needs timesheets for the cost assessment. What should the project manager do?",
    ["Ask the PMO to make sure team members submit their timesheets",
     "Send each team member a weekly reminder to submit their timesheet",
     "Discuss timesheets with the team during daily stand-ups and team meetings",
     "Change the timesheet submission date"],
    2, "They don't see the need, so explain it collaboratively in team forums (and ideally add it to the team charter). A is the PM shying away, and B and D don't fix their unwillingness.",
    "PM shying away · Watch for 'however'")

add(6, "The product team and the legal (compliance) team disagree about a requirement because of a legal restriction. What should the project manager do?",
    ["Adapt the project to comply with the restriction",
     "Check lessons learned",
     "Use negotiation techniques to reach an agreement that benefits both parties",
     "Respect the product team's prioritisation"],
    0, "Legal, regulatory and compliance requirements always win over product preferences; without them the product can't launch. Collaboration (C) would suit a conflict between equals.",
    "Legal beats product")

add(7, "A multinational is implementing an innovative production technology at one of its plants after it showed positive returns at another site. What should the project manager consider key to successful implementation at the new site?",
    ["Assess the business case to make sure ROI meets or exceeds the first site's performance indicators",
     "Consult the technology manager to make sure the technology fits the new site",
     "Hold an information-sharing workshop to present the new technology and its benefits to the new site's stakeholders",
     "Develop the project charter for the new site using lessons learned from the first site"],
    2, "Win over the local stakeholders, who resist change (EEFs differ by site). Beating the first site's ROI isn't required (A), B shies away, and D is narrow.",
    "Stakeholder buy-in · EEFs differ")

add(8, "A recently launched accounts receivable system received a fine from a regulator because it didn't comply with local regulations. What should the project manager have done to avoid this?",
    ["Defined risk control management",
     "Defined a quality control process that included the regulatory requirements",
     "Conducted an audit",
     "Updated the issue log"],
    1, "Quality includes non-functional requirements from regulations; they should have been built into quality control during planning.",
    "Preventive · Quality includes regulation")

add(9, "After the company was acquired, the project manager's new supervisor has an aggressive working style and keeps making critical comments about the ongoing project without really understanding it. The PM is uncomfortable. What should the project manager do next?",
    ["Hold a meeting to explain the key points and status of the project",
     "Apply the new supervisor's recommendations to the project",
     "Evaluate the impact of the organisational change on the project",
     "Tell the team they need to be ready to embrace the change"],
    2, "Step back and look at the bigger picture: the acquisition has changed how the project is seen. A has probably already happened and won't change the pattern, B is the 'good boy' approach, and D is unrelated. A 'next step' doesn't have to solve the whole problem.",
    "Next step ≠ full solution")

add(10, "In the first planning meeting of a new project, stakeholders ask about the project's value and how it relates to organisational goals. What should the project manager do?",
    ["Refer to the scope management plan",
     "Refer to the project charter",
     "Invite the sponsor to explain",
     "Ask the PMO to provide the necessary documentation"],
    1, "The business case would answer 'why', but it isn't offered; the charter also carries the purpose and value. Don't trouble the sponsor (C), and D shies away.",
    "Business case → charter · Don't trouble the sponsor")

add(11, "A project manager is surprised by early resistance from key stakeholders to a remote home-office implementation; they strongly disagree and will need more persuasion than expected. Which two tools should the project manager use? (Choose two.)",
    ["Stakeholder engagement assessment matrix",
     "Responsibility assignment matrix",
     "Stakeholder analysis",
     "Stakeholder mapping (power/interest grid)"],
    [0, 3], "'Resistant' comes from the engagement assessment matrix; 'more persuasion' comes from power/interest mapping. A RACI shows who does what.",
    "Engagement matrix · Power/interest grid")

add(12, "In an agile project's last iteration, the team realises at the stand-up that it won't finish all planned activities. It has a contingency plan. What should the project manager do?",
    ["Inform the stakeholders",
     "Review the contingency plan with the product owner for approval",
     "Ask the project sponsor to approve the plan",
     "Execute the contingency plan immediately"],
    1, "The contingency may add cost or time, so the product owner decides. Don't bypass the PO to the sponsor, and don't act unilaterally.",
    "PO decides · Don't bypass")

add(13, "During a critical iterative phase, a previously identified risk becomes an issue and halts progress. After logging it in the issue log, what should the project manager do next?",
    ["Increase communication and involve stakeholders in the resolution whenever necessary",
     "Change the communication management plan and assign ownership to a team member",
     "Raise the issue with the team at the next retrospective",
     "Add the issue to the product backlog to bring it into focus in the current sprint"],
    0, "After logging, engage the right people to resolve it. B delegates and shies away, C waits too long, and D dumps issues into the backlog and disrupts the sprint without the PO.",
    "Next step · Engage the right people")

add(14, "A key stakeholder showed interest at the start of a complex agile project but became less involved because of other responsibilities. A few sprints later, they rejected a feature deliverable, and the team is reworking it. What should the project manager have done?",
    ["Documented the project vision and objectives",
     "Analysed changes in the stakeholder's attributes",
     "Involved the key stakeholders in the decision-making process",
     "Customised stakeholder communication to their needs"],
    2, "With great power comes great responsibility: someone who can reject work must be involved when expectations are set. Their attributes didn't change (B), and it's about involvement, not communication style (D).",
    "Preventive · Involve the powerful")

add(15, "A company's leadership has decided to invest in a new product using an agile approach. The commercial and product teams have just started planning. Which three things does the project manager need to deliver the product? (Choose three.)",
    ["Product vision", "Product roadmap", "A high-level product backlog", "Key performance indicators", "Schedule performance index"],
    [0, 1, 2], "Vision, roadmap and backlog define what to deliver. KPIs come later, once these exist, and SPI belongs to earned value in predictive projects.",
    "Agile planning artifacts")

add(16, "An early-stage start-up has been acquired by a major company. The project manager is asked to review the project's roadmap. What should the project manager do?",
    ["Determine the definition of value with the stakeholders and reprioritise the project backlog accordingly",
     "Reprioritise the product backlog to favour features that maximise ROI",
     "Reprioritise the roadmap, focusing on long-term benefits and reducing technical debt",
     "Launch a customer survey to evaluate key project features before reprioritising"],
    0, "After an acquisition, re-check what value means to the new owners and reprioritise to suit (ignore the made-up terms). ROI (B) and customer surveys (D) add dimensions the question doesn't raise, and technical debt (C) is irrelevant.",
    "Value after change · Don't add new dimensions")

add(17, "An unforeseen issue (an unknown risk) arises on a project. Where should the funds to address it come from?",
    ["Contingency reserve", "Management reserve", "Cost baseline", "Sponsor's discretionary budget"],
    1, "Unknown risks are funded from the management reserve; the contingency reserve is for identified risks.",
    "Unknown → management reserve")

add(18, "A project manager must reach a milestone before extreme weather begins. Which technique should the project manager use?",
    ["Resource levelling", "Fast tracking", "Resource smoothing", "Crashing"],
    1, "Fast tracking (doing work in parallel) is a calculated risk that is almost always possible. Crashing adds cost and suffers diminishing returns ('nine mothers can't deliver a baby in one month').",
    "Fast tracking vs crashing")

add(19, "Because of organisational changes, a key stakeholder is replaced by a new employee. The next status review meeting isn't until next month. What should the project manager do?",
    ["Schedule a separate meeting with the new stakeholder to brief them on project status",
     "Prepare and send a project status report to the new stakeholder for review",
     "Ask the sponsor to brief the new stakeholder",
     "Wait for the next communication window"],
    0, "A key stakeholder shouldn't wait a month. A two-way meeting beats a one-way report (B), don't trouble the sponsor (C), and waiting is reactive (D).",
    "Interactive > push · Proactive")

add(20, "A project's original budget (BAC) was $100,000; the estimate at completion is now $120,000. What does this say about the cost performance index (CPI)?",
    ["CPI = 1.2", "CPI ≈ 0.83 (less than 1)", "CPI = 1.0", "CPI = 0.2"],
    1, "EAC = BAC ÷ CPI, so CPI = 100 ÷ 120 ≈ 0.83. Spending more than planned always means CPI is below 1. (CPI = EV ÷ AC is the other formula.)",
    "EAC = BAC / CPI")

add(21, "While reviewing project documentation, the project manager finds modifications were made without proper approval. What should the project manager do?",
    ["Escalate to the PMO",
     "Review the change management plan",
     "Review the requirements management plan",
     "Escalate to the sponsor"],
    1, "Find where the change process broke down before acting. Escalate only when helpless, and the requirements plan is unrelated.",
    "Analysis first · Escalate when helpless")

add(22, "A project manager takes over a recently approved project. What plays a key role in determining the communication methods?",
    ["Stakeholder requirements",
     "Frequency of distribution",
     "The sender-receiver model",
     "Meeting management methods"],
    0, "Stakeholders' needs drive the methods (meetings, reports, frequency). B is just one requirement, and D covers only meetings.",
    "Stakeholder needs drive communication")

add(23, "What differentiates a manager from a leader?",
    ["Managers ask how and when; leaders ask what and why",
     "Managers focus on long-term goals",
     "Managers challenge the status quo; leaders accept it",
     "Managers build trust; leaders rely on control"],
    0, "Leaders focus on why (and the long term), challenge the status quo and build trust; managers focus on control and execution. B, C and D are reversed.",
    "Leadership vs management")

add(24, "A project manager is developing a business case to secure funding and resources. What is needed to make sure the project gets the right priority?",
    ["Develop the most efficient delivery plan",
     "Develop a clear, detailed project schedule",
     "Align the project with the company's goals and objectives",
     "Align the project with the company's roadmap"],
    3, "Goals are the destination; the roadmap shows the sequence and timing, which determines where the project fits and its priority. A and B are about execution.",
    "Roadmap → priority")

add(25, "A multi-year agile project: the end user asks for a pilot in the first quarter. When are the best times to hold a formal readiness review? (Choose two.)",
    ["Every month", "Every quarter", "At major handoff points", "At the beginning of the pilot", "At the end of the pilot"],
    [2, 3], "Readiness is checked before starting something and at handoffs (like a definition of ready), not on fixed calendar intervals. At the end you check done, not ready.",
    "Definition of ready")

add(26, "A project manager on a complex project with many stakeholders who have conflicting priorities wants to reduce conflict. What should the project manager do?",
    ["Document and get sign-off on all deliverables in the project",
     "Take the lead in all aspects of negotiation",
     "Negotiate all aspects with help from the PMO",
     "Negotiate all aspects using agile for easier delivery"],
    0, "A least-worst choice: documented sign-off forces disagreements to surface early and gets everyone on the same page. B is vague, C brings in the PMO for no reason, and D assumes agile.",
    "Least-worst · Surface conflict early")

add(27, "People are not following the project's compliance process. What should the project manager do first?",
    ["Log the non-compliance and monitor progress",
     "Initiate an audit process",
     "Escalate to senior management",
     "Understand the reason for the non-compliance"],
    3, "No idea why, so get an idea. An audit only shows who isn't complying, not why, and logging and waiting is reactive.",
    "No idea → get an idea")

add(28, "In an incremental delivery project, the team decided it needs a subject matter expert from another department, asked the SME directly to join and help with a task, and then informed the project lead. What should the project lead do?",
    ["Check with the SME's functional manager about their availability and bandwidth",
     "Ask the team to get approval before involving anyone",
     "Escalate the issue of the team bypassing the project lead",
     "Facilitate coordination of the needed resource based on the team's working agreement"],
    3, "A self-organising team has already arranged this, so the servant leader facilitates. A, B and C reassert control the team didn't need.",
    "Self-organising → facilitate")

add(29, "Which characteristic matters for a high-functioning measurement system?",
    ["Accuracy", "Non-precision", "Non-repeatability", "Duration"],
    0, "Good measurement needs accuracy (and precision and repeatability), so B and C are the opposite.",
    "Quality measurement")

add(30, "In a five-year programme, many team members have joined and left a sub-project, causing conflicts. Which technique should the project manager use to resolve conflicts long-term?",
    ["Forcing", "Smoothing", "Compromise", "Problem solving (collaboration)"],
    3, "Only collaboration/problem solving gives a lasting resolution. Smoothing just pacifies, compromise leaves both sides unhappy, and forcing breeds resentment.",
    "Conflict management")

add(31, "During a retrospective, team members are disengaged, saying they keep repeating the same ideas. How should the project manager handle this?",
    ["Cancel retrospectives for a few sprints",
     "Ask each team member to restate their earlier feedback",
     "Encourage team members to give better feedback, since they already know the questions",
     "Encourage the team to suggest process improvements and support changes based on the feedback received"],
    3, "Move from repeating feedback to acting on it: ask how to improve the process and then support the changes. B makes the repetition worse, and C ignores the boredom.",
    "Act on feedback")

add(32, "Team members are disengaged: they arrive late, miss deliveries and skip meetings. What should the project manager do?",
    ["Investigate the reason for the team members' disengaged behaviour",
     "Ask members to change how they work to match the newest trends",
     "Encourage the team to double their efforts",
     "Ask the team members to abandon the process"],
    0, "No idea → get an idea, and ask 'why' first (Golden Circle). B, C and D are 'what' instructions.",
    "No idea → get an idea · Why first")

add(33, "After an issue occurs, a team member becomes defensive and blames others for it. What should the project manager have done to prevent this behaviour?",
    ["Established ground rules in the team charter",
     "Reviewed the issue log with the team",
     "Created a RACI matrix to clarify accountability",
     "Escalated the behaviour to the functional manager"],
    0, "A preventive question: blaming is a behaviour issue, which ground rules (in the team charter) address. A RACI defines responsibilities, but someone who wants to blame will still blame.",
    "Preventive · Ground rules")

add(34, "At a daily meeting, the team raises an impediment: a business SME keeps changing the definition of done, and the team fears this signals distrust. What should the project manager do?",
    ["Remind the team to focus on their work",
     "Ask the product owner to support the team and speak with the SME",
     "Remind the SME to keep the definition of done that was originally agreed",
     "Remind the team that continuous feedback is important for success"],
    3, "The least-worst option: reassure the team that, in agile, feedback and change are welcome (and talk to the SME yourself). A is rude, B shies away to the PO, and C is a postman message that blocks change.",
    "Least-worst · Agile welcomes feedback")

add(35, "A project has just finished its build phase. In business acceptance testing, the client says deliverable quality is unacceptable. Investigation shows the main cause is a lack of engagement and collaboration among the Scrum team members. How could this have been avoided?",
    ["Providing detailed instructions on how and when the work should be done",
     "Requiring detailed documentation and sign-off between project phases",
     "Implementing detailed tracking of progress, productivity and cost",
     "Providing a clear vision and empowering the team, making them accountable"],
    3, "Shared vision and collective accountability drive engagement. Instructions, documentation and tracking don't build collaboration, and they're un-agile.",
    "Preventive · Empower and hold accountable")

add(36, "During execution, a resource manager says one of the experts on your project needs to be motivated to perform well. What is the recommended action?",
    ["Remind the functional manager that this is their duty",
     "Remind the team member about penalties",
     "Remind the team member about financial incentives",
     "Remind the team member of their important role and how it will be rewarded"],
    3, "Recognising their importance and how it will be rewarded is a motivator (beyond hygiene factors). A shies away, and fear (B) and money alone (C) don't motivate well.",
    "Herzberg: motivators")

add(37, "The sponsor warns the project manager that some stakeholders in a very hierarchical organisation need special attention. Which tool should the project manager use?",
    ["RACI chart", "Power/interest grid", "Issue log", "Communication matrix"],
    1, "The power/interest grid shows who needs close management (high power, high interest).",
    "Power/interest grid")

add(38, "The project manager should take on a leadership role and drive the team to deliver. Which three qualities should the project manager have? (Choose three.)",
    ["Leading", "Ethical", "Adaptive", "Authoritative", "Empowering"],
    [0, 1, 2], "Lead, be ethical, and adapt your style to the situation. Empowering isn't always right (a sinking ship needs direction), so being adaptive covers it.",
    "Adaptive leadership")

add(39, "The PMO recommends an agile approach for a vendor-delivered project. Which two aspects should the project manager look at to build trust that the vendor can deliver? (Choose two.)",
    ["Processes and tools to ensure the vendor follows the methodology",
     "Technical excellence to make sure deliverables are completed as soon as possible",
     "Perseverance to make sure the vendor overcomes the challenges of frequent scope change",
     "Planning skills to make sure the vendor meets the cost and milestones agreed in the contract"],
    [1, 2], "These map to the Agile Manifesto: working software delivered early and often, and responding to change. A and D are the other side of the manifesto (processes and tools, following a plan, contracts).",
    "Agile Manifesto")

add(40, "In the middle of execution, the main sponsor leaves and a new sponsor requests major revisions to the deliverables. What should the project manager do?",
    ["Implement the revisions immediately",
     "Ignore the request until the original sponsor's plan is complete",
     "Evaluate the changes and take them through the change control process",
     "Ask the team to absorb the changes"],
    2, "Sponsor, CEO or 'God': every change is evaluated and approved through change control.",
    "Change control always")

add(41, "Teams A and B work on two agile projects for the same customer using the same unit-of-work measure and two-week iterations. In the first two sprints, Team A completed 150 units and Team B 200, both as planned. The customer reported 5 errors per unit of work for Team A and 10 for Team B. What can be concluded?",
    ["Team B is performing better because it completed more units",
     "Both teams are performing equally",
     "Team A is performing better because it has fewer errors per unit of work",
     "The teams can't be compared"],
    2, "Both met their plans (capacity differs), and on the same error scale Team A has fewer errors per unit.",
    "Compare on the same scale")

add(42, "A project manager learns the product may not fit the needs of a new market. What should the project manager do next?",
    ["Survey the market for possible impacts on the project",
     "Stop the project",
     "Ask the sales team to change the target market",
     "Submit a change request to redesign the product"],
    0, "Validate first. Don't worry about whether market research is 'the PM's job'; focus on the process.",
    "Validate first · Ignore role confusion")

add(43, "In the last iteration planning of an agile project, the team discovers that mandatory regulations weren't included in the MVP. What should the project manager do?",
    ["Ask the team to add the regulatory requirement to the sprint",
     "Ask the product owner to review the priority of the regulatory requirement",
     "Release the MVP and address the regulation later",
     "Ask the sponsor for approval to extend the project"],
    1, "Anything about product content goes through the PO, who decides priority (it may even have a grace period). Don't bypass the PO to the sponsor (D), and the Scrum Master can't add backlog items (A).",
    "PO owns the backlog")

add(44, "On a long-term project, a new law requires all engineers to be registered, based on work experience and professional development in the last three years. Budget constraints have limited professional development during that time. How should the project manager handle this?",
    ["Send a request to the change control board to assess the situation",
     "Review the team's skills matrix and update the resource management plan",
     "Send all of the engineers for professional development",
     "Ask the engineers to register on their own"],
    1, "Analyse who actually meets the criteria first (experience can compensate for missing training). C is sweeping ('all') and jumps to action, and A brings in the CCB needlessly.",
    "Analysis over action · Avoid 'all'")

add(45, "After an audit, management approved the recommendation to terminate a project that is 40% spent. What should the project manager do next?",
    ["Compute the expected monetary value and document it in lessons learned",
     "Engage an independent consultant to justify continuing the project",
     "Initiate the project close-out process and document lessons learned for future efforts",
     "Prepare a financial report of actual versus sunk costs"],
    2, "The decision is made, so close the project properly. EMV is meaningless now, and don't fight the decision or bring in outsiders.",
    "Termination → close-out")

add(46, "An organisation is about to run its first agile project. Which three organisational characteristics will help set the project up for success? (Choose three.)",
    ["A safe work environment",
     "Key performance indicators",
     "Willingness to experiment",
     "Focus on speed to market",
     "A detailed change control board"],
    [0, 2, 3], "Safety is a hygiene factor any project needs; moving from predictive to agile needs willingness to experiment, and speed to market is agile's reason to exist.",
    "Agile readiness · Hygiene factors")

add(47, "A critical software project has run for six sprints. At a demo two days before the final sprint, a new stakeholder says the product won't meet market expectations. What should the project manager do next?",
    ["Discuss the matter with the sponsor and new stakeholder and ask them to fix the expectation issue",
     "Review the project's scope and plan with the new stakeholder",
     "Review the list of required tasks with the development team and the new stakeholder",
     "Follow the change management plan and revise the scope and plan as the stakeholder requests"],
    1, "Sit down with the new stakeholder and walk through what was planned and agreed. A escalates and shies away, C disturbs the team (protect them), and change management (D) is predictive.",
    "Protect the team · Understand the stakeholder")

add(48, "A project is developing a product where time to market is critical. The client submits a change request to add the latest technology, which would enhance features; the benefits outweigh the cost and effort. What should the project manager do next?",
    ["Adopt an incremental delivery approach and release the essential features to market first to counter the competition",
     "Reject the change request to protect the schedule",
     "Perform integrated change control and review the project constraints to manage the enhanced scope",
     "Add the technology to the current release"],
    0, "Time to market is critical, which points to incremental delivery: release the essentials, then add the enhancement in later releases. C is slow and predictive. The mix of 'time to market' and 'change request' signals a hybrid project.",
    "Time to market → incremental")

add(49, "The execution phase overlaps a national holiday where most team members live. The phase is critical, so everyone must work through the holiday, which hurts morale. What should the project manager have done to avoid this?",
    ["Moved the phase to after the holiday",
     "Better developed the resource management plan",
     "Prepared the stakeholder engagement plan",
     "Offered overtime pay"],
    1, "The ideal answer (team charter or ground rules) isn't listed; the closest is setting resource expectations, such as availability on holidays, in the resource plan. 'Prepared' (C) implies no engagement plan existed, and engagement is broader than this.",
    "Preventive · Closest available option")

add(50, "A pilot project is ready to close. The team wants to capture the challenges it overcame and opportunities for future work. Where should it record this?",
    ["Organisational process asset updates",
     "Project management plan",
     "Issue log",
     "Lessons learned register"],
    3, "The lessons learned register is the specific place (it later becomes part of the OPAs).",
    "Lessons learned")

add(51, "A project team has completed identification of project and product requirements. Which of the following did it use?",
    ["Network diagram, benchmarking and trend analysis",
     "Work breakdown structure, trend analysis, and observation and conversation",
     "Brainstorming, affinity diagram and mind mapping",
     "Benchmarking, focus groups and Monte Carlo simulation"],
    2, "Eliminate what comes after requirements: network diagrams and WBSs are downstream, and benchmarking follows scope. Brainstorming, affinity diagrams and mind mapping are early requirements and scope techniques.",
    "Eliminate downstream tools")

add(52, "A project manager wants feedback that can be statistically analysed. What should they use?",
    ["Video testimonials", "A video conference", "A questionnaire", "One-to-one interviews"],
    2, "Questionnaires (like a poll) produce data for statistical analysis; testimonials and conversations are qualitative.",
    "Questionnaires = quantitative")

add(53, "What type of risk arises if the definition of done is missing?",
    ["Management risk", "Business risk", "External risk", "Technical risk"],
    3, "The definition of done is the team's technical checklist (testing, deployment checks); acceptance criteria are the business-level view.",
    "DoD = technical")

add(54, "Team members feel the project's targets are unrealistic. How can the project manager help them see their progress?",
    ["Lower the targets",
     "Have them rate their confidence periodically (at the start, middle and end) to self-assess progress",
     "Escalate to the sponsor",
     "Add more resources"],
    1, "Periodic self-assessment (like rating your PMP confidence on day one and later) makes progress visible and builds belief.",
    "Intermittent check-ins")

add(55, "What is the bare minimum a risk register must contain?",
    ["Identified risks with their categories",
     "Risk probability only",
     "Identified risks with their owners and responses",
     "Risk categories and the risk breakdown structure"],
    2, "Without owners and responses, a list of risks isn't actionable; categories are optional.",
    "Risk register essentials")

add(56, "Two team members disagree about a project task. Which conflict resolution technique produces a win-win outcome?",
    ["Collaborate / problem solve", "Compromise / reconcile", "Smooth / accommodate", "Force / direct"],
    0, "Collaboration and problem solving is the only win-win technique.",
    "Conflict techniques")

add(57, "To resolve a conflict, the project manager asks every team member involved to make a sacrifice. Which technique is this?",
    ["Compromise / reconcile", "Smooth / accommodate", "Collaborate / problem solve", "Withdraw / avoid"],
    0, "Giving something up to get something is compromise (lose-lose, partly satisfied). Smoothing only plays the problem down.",
    "Conflict techniques")

add(58, "A new team member is demotivated and always arrives late. What should the project manager do?",
    ["Ask HR to deal with the team member's attendance",
     "Ask a senior team member to talk to them, share personal experience and find the reason for the performance issue",
     "In the daily meeting, ask everyone to arrive on time and plan an after-hours event to celebrate progress",
     "Talk with the team member one-to-one, emphasising teamwork and the value of each member's contribution"],
    3, "Four mindsets in one question: no idea → get an idea, analysis over action, PM shying away (A, B), and avoid extremes (C targets everyone for one person's issue).",
    "One-to-one · PM shying away · Avoid extremes")

add(59, "A project manager complains that three engineers from different cultural backgrounds leave meetings twice a day, assuming they are gossiping and smoking for 15 minutes. The engineering manager replies that it's their prayer time. What should the project manager do first to correct the assumption?",
    ["Apologise",
     "Develop a plan to improve work ethic",
     "Set up a meeting to raise cultural awareness",
     "Watch them to make an informed observation"],
    0, "The PM was wrong and said so publicly, so apologise first (ethics). Cultural awareness comes later; the facts are already known, so there's nothing to observe. The first step doesn't have to solve the whole problem.",
    "First step · Own mistakes · Unconscious bias")

add(60, "A complex project started eight months ago. The team is quality-driven, hard-working, motivated and successful. Which management and leadership approach should the project manager use?",
    ["Empower them to improve results",
     "Support them with periodic iterations and feedback",
     "Help with conflict resolution",
     "Give feedback only when they ask for it"],
    0, "A performing (Tuckman) self-organising team needs empowerment, not extra mechanisms. There's no conflict (C), and good leaders don't wait to be asked for feedback (D).",
    "Tuckman: performing → empower")

add(61, "During development, the project manager notices results are not as good as expected. Which tool shows which elements are impacting the key metrics?",
    ["Pareto chart", "Run chart", "Risk register", "Project charter"],
    0, "A fishbone (Ishikawa) diagram would also fit, but it isn't offered. A Pareto chart shows the vital few causes behind the key metrics (80/20).",
    "Pareto · 80/20")

add(62, "A project manager is helping the organisation move from predictive to agile. A team member asks when high-level requirements definition and solution design should be done in agile. How should the project manager respond?",
    ["These activities must start as soon as the team is assembled, preferably in Sprint 1",
     "The team should plan some of these activities as part of Sprint 0, before development starts",
     "The team should avoid waste, so these activities must be done as part of development",
     "The team follows the last responsible moment and should defer these activities as long as possible"],
    1, "Each sprint must produce a shippable increment, so high-level planning happens before Sprint 1 (Sprint 0, sometimes called a kickoff phase). Planning isn't waste (C). The question tests process knowledge, so ignore who is asking.",
    "Sprint 0 · Process questions")

add(63, "On an agile project in execution, after a couple of sprints, the project manager realises the team's estimates are unrealistic. What should the project manager do to remove this impediment?",
    ["Ask the team to address it at the next retrospective to avoid affecting the current sprint",
     "Get the sponsor's approval to add a contingency buffer to the sprint and change the end date",
     "Ask the team to address it at the next stand-up and meet the current sprint commitment",
     "Organise a backlog refinement session to better understand the scope and review the estimates"],
    3, "The problem is already known (no need for a retrospective), so act: refine the backlog and re-estimate. B troubles the sponsor and adds money, and C misuses the stand-up and is directive.",
    "Analysis done → act · Refinement")

add(64, "A project has a very aggressive schedule and needs expensive, fragile components prone to rework and rejection. When developing vendor selection criteria, what should the project manager consider?",
    ["The lowest price, regardless of the vendor's warehouse location",
     "An acceptable price if the vendor is close to the project site",
     "The sponsor's recommendation",
     "Team members' recommendations based on past experience"],
    1, "Fragile parts, likely rework and a tight schedule all favour a nearby vendor at an acceptable price. D ignores everything the question tells you.",
    "Use every premise")

add(65, "Which leadership style focuses on creating harmony, connection and a sense of belonging in the team?",
    ["Pacesetting", "Coaching", "Participative", "Affiliative"],
    3, "Affiliative leaders build harmony and belonging (beyond participative). Pacesetting sets the pace, and coaching guides each step.",
    "Leadership styles")

add(66, "A team needs someone to help facilitate meetings, follow up on action items, introduce new members and mediate conflict. Which kind of team member is most suitable?",
    ["Achievement-oriented", "Affiliation-oriented", "Power-oriented", "Delivery-oriented"],
    1, "These are people-and-harmony tasks, which suit an affiliation-oriented person. (Visakh says questions like this are rare, and you won't fail because of them.)",
    "Motivation types")

add(67, "In which phase of a change is the most resistance from end users expected?",
    ["Preparing the change", "Planning the change", "Managing (deploying) the change", "Reinforcing and sustaining the change"],
    2, "Resistance peaks when the change is actually rolled out (like protests peaking when a ban takes effect).",
    "Change phases")

add(68, "A project manager is running a transformation. According to Kotter's change model, which three steps should be taken? (Choose three.)",
    ["Develop a vision and strategy",
     "Ensure frequent deliveries in short intervals",
     "Communicate the vision frequently and consistently",
     "Assign a change manager",
     "Accomplish short-term wins"],
    [0, 2, 4], "Kotter's eight steps include creating urgency, forming a vision and strategy, communicating it, and generating short-term wins to keep people motivated. Frequent deliveries are an agile practice, not a Kotter step.",
    "Kotter's 8 steps")

add(69, "A project manager is selected for a project in its initial phase and must align stakeholders' expectations with the project's benefits, processes and business strategy. Which document should be used?",
    ["Business case", "Benefits management plan", "Project charter", "Project management plan"],
    2, "The charter links 'why' (business case, benefits plan) with 'what' (the project). The business case and benefits plan cover only the why, and the PM plan only the how. The benefits management plan covers non-monetary benefits and is a frequent exam term.",
    "Charter = why + what")

add(70, "A 'Scrum project manager' is contracted to build a traffic application for a municipality. The municipality rejects the traffic-measurement part because it doesn't comply with long-standing national regulations. What should the project manager have done?",
    ["Asked the product owner to handle regulatory compliance",
     "Assigned an experienced team member to validate regulatory compliance",
     "Made the Scrum Master fully responsible",
     "Discussed the importance of regulatory compliance with the sponsor"],
    1, "A preventive, no-blame fix: put compliance expertise on it. A and C push responsibility onto others, and D just chats with a busy sponsor. Made-up titles like 'Scrum project manager' don't matter.",
    "Preventive · Ignore made-up titles")

add(71, "During a sprint demo of a new system replacing a manual process, a business stakeholder says they won't gain any value from it. What should the project manager do next?",
    ["Discuss with the product manager and identify new user stories to address the concern",
     "Call a steering committee meeting to determine critical success factors",
     "Create a benefits management plan and review it with the stakeholders",
     "Review the performance metrics with the stakeholder to show that the system meets the agreed metrics"],
    3, "Let data speak and educate the stakeholder: show that the agreed metrics are being met. Don't rebuild because of one opinion (A), don't escalate (B), and creating a benefits plan now (C) is late and covers only the why.",
    "Right to educate · Data speaks")

add(72, "In a hybrid project's stand-up, a team member says that, based on a previous project, an upcoming deliverable may need to comply with government regulations. What should the project manager do next?",
    ["Escalate the issue to the PMO so they can decide whether compliance is required",
     "Stop the project until compliance is confirmed",
     "Review lessons learned from the previous project to determine whether compliance is required",
     "Remove the task from the critical path and assign the resource to another requirement"],
    2, "'May' is a possibility, not an issue, so analyse first, and the previous project is the clue. B is extreme (stopping is only for serious safety or privacy problems), and D runs away from the problem.",
    "May = risk · Analysis over action")

add(73, "A powerful stakeholder has altered the project's deliverables and outcomes mid-execution, destabilising the business environment. How should the project manager make sure benefits are delivered?",
    ["Make sure the team agrees to the plan and give the stakeholder constant updates",
     "Combine agile and predictive approaches and manage changes to overall scope",
     "Make sure deliverables and objectives stay tailored to the initial requirements",
     "Engage the stakeholder according to their impact and make sure their requirements are captured through the change management process"],
    3, "This connects the power/interest grid with change management: engage by influence, and route their changes properly.",
    "Power/interest + change control")

add(74, "A client requests a major scope change because of a change in the market environment, which will add significantly to project cost. The change is approved through change control. What should the project manager do to keep the project on track?",
    ["Re-evaluate the scope baseline and its impact on project objectives",
     "Use the management reserve to account for the schedule uncertainty",
     "Monitor risks to make sure the risk management process is effective",
     "Re-evaluate the cost management plan to address the impact of the change"],
    1, "The impact analysis was done before approval, so don't redo it (A, D). A market shift is an unknown risk, which the management reserve covers. C is generic advice.",
    "Approved CR → execute · Unknown → management reserve")

add(75, "Because of a business downturn, the customer can make only partial payments instead of the agreed monthly amount. What should the project manager do?",
    ["Discuss with management and pause the project because of the customer's budget constraint",
     "Deliver the features with the highest business value within the available budget",
     "Deliver features that have small, independent components within the available budget",
     "Continue as planned and deliver only when full payment is made"],
    1, "A flexible win-win: deliver what the customer values most for the money available (like re-defining an MVP). Pausing is lose-lose and extreme, 'small' isn't the same as valuable, and D risks never being paid.",
    "Win-win · Business value")

add(76, "A company is running a large transformation project. During execution, a new technology emerges that wasn't foreseen in the risk management plan. What should the project manager do?",
    ["Escalate this to the IT department",
     "Revise the procurement management plan and identify impacted contracts for upcoming purchases",
     "Revise the risk management plan and apply the risk planning process",
     "Escalate the issue to the steering committee"],
    2, "Something unforeseen that may happen later is a risk, so capture and plan it in the risk register. It isn't necessarily IT (A), there's no mention of contracts (B), and don't trouble the steering committee for this (D).",
    "Unknown → risk register")

add(77, "A team finished a sprint delivering two features but had several issues and conflicts, and members are now demotivated. What can the project manager do to increase motivation and engagement?",
    ["Set up one-to-one meetings with each team member",
     "Review sprint progress with the team",
     "Review the sprint planning procedure with the team",
     "Discuss what happened at the retrospective"],
    3, "The retrospective is the place to discuss what went wrong and how future sprints can be better. One-to-ones don't scale for a team issue, and this isn't about progress or planning.",
    "Retrospective")

add(78, "Because of a budget issue, the team used low-cost equipment with higher testing uncertainty. However, the test results are unstable and creating discrepancies. A team member proposes higher-resolution equipment with lower uncertainty to improve quality. How should the project manager respond?",
    ["Reject the proposal because of the budget",
     "Accept the proposal because high-resolution equipment produces precise results",
     "Evaluate the proposal to determine whether the equipment produces precise results with lower uncertainty",
     "Accept the proposal because budget is not an issue"],
    2, "Analyse before acting: check whether the new equipment actually fixes the uncertainty. Rejecting (A) and accepting (B, D) both jump to action, and the question never says the equipment is expensive or that budget is fine.",
    "Analysis over action · Avoid extremes")

add(79, "A project manager leads a team spread across countries. What should the project manager do to effectively mitigate any potential conflict?",
    ["Collaborate with the team to resolve conflicts",
     "Appoint a senior member of one country's team to act as arbitrator",
     "Make all conflict resolution decisions and then inform the team",
     "Handle all conflicts only in written form"],
    0, "When nothing special is stated, collaborate. B shies away, and C and D are directive and impersonal.",
    "Collaborate")

add(80, "An aggressive, low-influence stakeholder disrupts the kickoff by complaining about procedural violations in a past project. The project manager's research shows the violations had no significant impact. What should the project manager do?",
    ["Withdraw / avoid",
     "Smooth / accommodate",
     "Force / direct",
     "Compromise / reconcile"],
    0, "Low influence plus an insignificant issue means it's safe to withdraw/avoid (pacify and move on). Smoothing is for a high-influence stakeholder, forcing for a low-influence but significant conflict, and compromise for a high-influence, significant conflict.",
    "Conflict × power/interest")

add(81, "What is the appropriate action to keep stakeholder responsibilities short and focused, to ensure completion and maintain engagement?",
    ["Assign a new responsibility only after the previous deadline has been met",
     "Assign as many new ones as you think the stakeholder is capable of",
     "Ask the stakeholder how many they can manage",
     "Assign everything up front with deadlines"],
    0, "This is Kanban thinking: one at a time, a new one only when the last is done. Many at once causes confusion, and C overcomplicates a simple approach.",
    "Kanban · One at a time")

add(82, "A project manager is on a complex project with many stakeholders and conflicting priorities. Senior management asks the project manager to avoid noise, and resources are hard to find. What should the project manager do to ensure smooth progress?",
    ["Apply reciprocity: do something nice for stakeholders so they do something nice in return",
     "Be consistent with words and actions to avoid conflicts with stakeholders",
     "Use compliments to obtain resources and cooperate toward mutual goals",
     "Allocate the scarce resources efficiently to meet the needs of the project"],
    3, "The real pain point is scarce resources, so allocate them efficiently (program-level scheduling). A, B and C are personal behaviours that don't address the resource constraint. The stakeholder detail is just the premise.",
    "Read the real pain point · Resource allocation")

add(83, "A project manager leads two teams that typically work on three or four concurrent short projects. The teams are motivated and follow Six Sigma practices. Which type of waste is most likely?",
    ["Defects", "Over-production", "Waiting", "Task (context) switching"],
    3, "Concurrent projects force people to switch context repeatedly, losing momentum each time — that's the waste. (Don't get hooked on the Six Sigma waste categories.)",
    "Context switching")

add(84, "The first version delivered to the quality control team performs poorly, and testers can't complete all the planned test cases. Which tool helps monitor performance?",
    ["Run chart", "Data flow diagram", "Flowchart", "Non-control chart"],
    0, "A run chart tracks performance over time. A flowchart isn't statistical, a data flow diagram is just a diagram, and 'non-control chart' is a made-up term. (A control chart would also fit if it were offered.)",
    "Run chart")

add(85, "A project manager makes decisions every day, regardless of their importance. What should the project manager do to keep decisions unbiased and rational?",
    ["Use data without checking its accuracy",
     "Understand that they cannot achieve everything, to avoid over-optimism",
     "Make decisions quickly",
     "Make decisions only when results are certain"],
    1, "Guarding against over-optimism keeps decisions unbiased. Unchecked data (A) is reckless, speed (C) isn't the point, and you can't always wait for certainty (D).",
    "Avoid over-optimism")

add(86, "A project manager is assigned to a project and the first task is to create the WBS. What is the starting point for creating the WBS?",
    ["Project charter",
     "Requirements traceability matrix",
     "Scope baseline",
     "WBS dictionary"],
    0, "The charter is the starting point. The scope baseline only exists once the WBS is done, and the WBS dictionary is an output of creating the WBS.",
    "Charter → WBS")

add(87, "Which leadership style provides long-term direction and engages the team to deliver it?",
    ["Servant leadership — support the team and let them decide",
     "Laissez-faire — leave it entirely to the team",
     "Visionary — provide long-term direction and engage the team to deliver it",
     "Directive — tell the team what to do"],
    2, "Painting the big picture and engaging the team to deliver it is visionary leadership. Servant leadership just supports the team's own decisions.",
    "Visionary leadership")

add(88, "A team member repeatedly makes the same mistake. What should the project manager do?",
    ["Discuss the issue with the team member, look for a solution together and support them",
     "Escalate the behaviour to the functional manager",
     "Suggest the solution and reinforce that it must be implemented",
     "Be authoritative and warn them"],
    0, "Servant leadership: discuss, find a solution and support (manage the 'donkey' you hired). B escalates, and C and D are directive.",
    "Servant leadership")

add(89, "Which of the following is NOT needed for a team to work toward a successful project outcome?",
    ["Interpersonal interaction (relational capital)",
     "Working practices and routines",
     "Knowledge diversity",
     "Personal convenience"],
    3, "Interaction, shared working practices and knowledge diversity all help, especially on virtual teams; personal convenience is personal and not required.",
    "Team success factors (except)")

add(90, "Which of the following will NOT help a virtual team?",
    ["Goal setting", "Task structuring", "A reward system", "Inefficient collaboration"],
    3, "Goal setting, task structuring and rewards all help; inefficient collaboration never helps a virtual team.",
    "Virtual teams (except)")
