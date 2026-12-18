# ACE — "Ace Your PMP Exam on the First Try! 60 Must-Know Questions" (Visakh), rebuilt from the video transcript.
# Each: q, o (options), a (index or list of indexes), e (explanation), m (mindset tags)
Q = []
def add(q, o, a, e, m=""):
    Q.append(dict(q=q, o=o, a=a, e=e, m=m))

add("A banking organisation is going through a major operational change. Resistance has arisen within the operations team, which was previously identified. The reduced team size and the rapid pace of change driven by agile planning have worried the operations manager, whose supervisor is now formally requesting a delay in implementing the change programme for the operations team. What should the project manager do next in response to this request?",
    ["Work with the programme sponsor to reprioritise the programme backlog sequence based on the operations team's concerns",
     "Ask the sponsor to escalate the strategic issue to the executive committee for a higher-level decision",
     "Perform a root cause analysis on the key factors causing resistance within the operations team",
     "Review the risk register and implement the risk response strategies for this case in the operations domain"],
    3, "\"Previously identified\" means this resistance is already in the risk register with a planned response. The next baby step is to look it up and carry out that response. Going to the sponsor (A, B) is premature, and a root cause analysis (C) was done when the risk was first logged; now is the time to act, not analyse.",
    "Baby steps · Don't trouble the sponsor · Previously identified = risk register")

add("A critical risk has materialised in an insurance-sector project. The risk management plan has been reviewed and the approved action items have been executed, so the risk is now contained. What should the project manager do next?",
    ["Update the lessons learned register",
     "Assess the impact on the project budget",
     "Identify additional risks related to the critical risk",
     "Conduct a thorough review of the risk management plan"],
    0, "The risk occurred, the planned response was carried out and it worked. What is left is to capture what was learned. Budget impact (B) and secondary risks (C) should have been covered when the response was planned, and nothing here calls for an overhaul of the whole risk management plan (D).",
    "Baby steps · Risk contained → lessons learned")

add("While reviewing the issue log on a construction project, the project manager notices that tasks assigned to four team members are behind schedule. What should the project manager do?",
    ["Notify the responsible team members that they must complete the overdue tasks quickly to avoid introducing extra project risk",
     "Escalate the issue to the project sponsor and ask how they would like it solved",
     "Tell the team members who are behind schedule to explain why their tasks were delayed and how they will get back on schedule",
     "Work with the relevant team members to review the delayed tasks and decide on strategies for resolution"],
    3, "A servant leader works with the team: facilitate, collaborate, solve together. A only notifies and gives orders (clerical and directive), B troubles the sponsor, and C demands explanations instead of helping.",
    "Servant leadership · Don't trouble the sponsor · No mere notification")

add("Stakeholder engagement on your ongoing project is minimal, and stakeholders have a limited understanding of the project's objectives. What should be your next step to improve their engagement and understanding?",
    ["In the RACI chart, make all stakeholders responsible for approving the deliverables",
     "Organise a high-level presentation to showcase the project's progress",
     "Develop a communication plan and engage stakeholders through regular meetings and updates to build a shared understanding of the project objectives",
     "Interview each stakeholder individually to identify their concerns and expectations"],
    2, "C addresses both pain points: ongoing engagement, tailored per stakeholder through the communication plan, and a shared understanding of the objectives. A is an extreme, sweeping step that doesn't fix engagement. B is a one-off event about progress, which nobody raised. D isn't practical when stakeholders can number in the hundreds.",
    "Baby steps · Avoid extreme answers · Stakeholder = anyone affected")

add("Your project has reached a successful conclusion. A team member from the finance support function says they feel unrewarded and unrecognised for their contribution. What should be your next step?",
    ["Advise the team member to discuss their concerns with their functional manager",
     "Acknowledge and understand the team member's emotional needs, then collaborate with the HR manager to update the performance plan accordingly",
     "Revise and document the personal development plan in response to the concern",
     "Engage with the sponsor to explore alternative ways to incentivise and recognise the team member for their contribution"],
    1, "Show emotional intelligence first, then do something concrete within your reach (work with HR). A is the PM shying away from responsibility. A personal development plan (C) is about future career moves, not recognition for this project. D troubles the sponsor over a matter the PM can handle.",
    "PM shying away · Emotional intelligence · Don't trouble the sponsor")

add("You are leading a cryptocurrency venture with a globally dispersed team across different time zones. You are preparing the resource management plan and considering the most effective team structure. What should you do?",
    ["Advocate for collaborative hubs strategically positioned in major time zones to improve coordination",
     "Use a proficiency-based grouping strategy and refine the resource management plan to match",
     "Cultivate a dynamic virtual work environment, tailoring the resource management plan to accommodate remote collaboration",
     "Engage with the functional manager to allocate team members judiciously, given the decentralised nature of cryptocurrency projects"],
    2, "The team is remote, so tailor the resource management plan for virtual collaboration. On the Golden Circle (Why → How → What), C answers the \"how\"; A, B and D are narrow \"what\" suggestions. Hubs (A) also add cost and still leave people spread out, and D doesn't address team structure.",
    "Simon Sinek Golden Circle (Why > How > What) · Tailoring")

add("You hear that a critical project milestone, previously considered a high-risk item, has been completed well ahead of the scheduled date. What should be your next step in response to this positive development?",
    ["Immediately inform the sponsor and stakeholders through a formal project status report",
     "Update the project's critical path to reflect the new milestone completion date",
     "Review the risk register and assess whether any risks related to the milestone are now mitigated or can be removed",
     "Close the milestone as completed and move on to the next project task"],
    2, "The milestone was a high-risk item, so the first step is to update the risk register: lower its priority, move it to the watch list or close it. A spams the sponsor outside the agreed communication cadence. Changing the schedule baseline (B) has to go through change control. D ignores the significance of the news.",
    "Baby steps · Don't trouble the sponsor · Baseline changes go via change control")

add("You manage a telecommunication network project and need a solution for a remote agile team spread across several countries. The team's workstations and information board must be visible at all times. Which is the best collaboration solution for a virtual setup with a long-lived video conferencing feature?",
    ["On-demand video conferencing",
     "Shared virtual workspaces",
     "Monitors displaying information radiators",
     "Fishbowl windows with live feeds that are always on"],
    3, "A fishbowl window is a long-lived video link that keeps the distributed team visible and reachable at all times, which is exactly the need. On-demand calls (A) aren't continuous, and B and C don't show the team's workstations.",
    "Fishbowl window · Match the keywords in the question")

add("You are in the middle of negotiating a contract with a vendor. Two key stakeholders on your team are in conflict over a proposed scope change: one advocates it, the other opposes it because of the potential impact on the team. What should be your next step to address the conflict?",
    ["Document the conflict in the project charter to ensure transparency",
     "Update the lessons learned register to prevent similar conflicts in the future",
     "Assign an issue owner to resolve the conflict and provide recommendations",
     "Facilitate a meeting between the conflicting stakeholders to discuss their concerns and find a resolution"],
    3, "Deal with the conflict now by facilitating a collaborate/problem-solve discussion. The charter (A) isn't a conflict log, lessons learned (B) comes after the conflict is resolved, and handing it to someone else (C) is the PM shying away.",
    "Collaborate / problem solve · PM shying away · Baby steps")

add("You have taken over a manufacturing project from a project leader who has left the organisation. In your first meetings, many team members express dissatisfaction with the ongoing product development and the situation appears chaotic. What should be your immediate course of action?",
    ["Observe the performance of the most dissatisfied team members",
     "Institute a clear recognition policy to boost team motivation and performance",
     "Develop a new stakeholder engagement plan",
     "Engage directly with the team to establish clear expectations and set ground rules"],
    3, "The concern comes only from the team and is about how the work is done, and the chaos shows the ground rules are missing. Work directly with the team on expectations and ground rules; this is what a team charter captures (ground rules, team values, way of working). Recognition (B) isn't the problem, and a whole new stakeholder engagement plan (C) is broader than needed.",
    "Team charter (ground rules · values · way of working)")

add("During a routine stakeholder meeting, the project sponsor asks the project manager how the project will ensure the accuracy and acceptance of its deliverables. Which project document or plan should the project manager consult to answer?",
    ["The validation approach in the requirements management plan",
     "The acceptance criteria specified in the quality management plan",
     "Work performance reports, for insight into the accuracy and acceptance process",
     "The directives in the scope management plan on deliverable acceptance",
     "The procedures in the change management plan"],
    1, "Acceptance criteria say what the customer expects the deliverable to be, and accuracy is a quality dimension, so the quality management plan is the place to look. The requirements management plan covers how requirements are gathered, work performance reports only track progress, the scope management plan doesn't cover accuracy or quality, and no change is involved here.",
    "Accuracy / acceptance → quality")

add("Team members on an apparel-industry project say they are overwhelmed with work and don't have time to update the lessons learned repository because of other project responsibilities. How should the project manager respond?",
    ["Require team members to submit lessons learned documentation after each phase of the apparel design process",
     "Make sure there is a dedicated agenda item for discussing lessons learned in project meetings",
     "File a change request with the PMO to change how often lessons learned are collected",
     "Hire a consultant to collect lessons learned and relieve the project team"],
    1, "The PM is accountable for lessons learned. Give it a short slot in existing meetings: the team talks and the PM documents it. A makes their workload worse, C (going to the PMO) is the PM shying away and doesn't solve the time problem, and an outside consultant (D) costs money and doesn't know the team's lessons.",
    "PM accountable for lessons learned · Solution lies within the team")

add("A complex banking project involves functional groups from several departments, a change control board (CCB) and a project sponsor. As the project nears completion, the project manager is preparing the closeout documents. Who should sign off on acceptance of the project deliverables?",
    ["The project sponsor",
     "The change control board",
     "The managers from the various banking departments",
     "All parties involved, including the sponsor, the CCB and the department managers"],
    0, "Sign-off on acceptance comes from whoever initiated and needs the project, here the sponsor. The CCB only approves or rejects changes, the functional managers work on the project, and getting everyone to sign (D) is an extreme, impractical choice.",
    "The initiator / sponsor signs off · Avoid extreme answers")

add("You manage a construction project to build a commercial office complex. The client asks for changes to the design of the lobby area that will affect the timeline and budget. What should be your next step?",
    ["Proceed with the lobby redesign in an agile way, adapting the schedule and budget as needed under a time-and-materials contract",
     "Submit a change request to assess the impact on scope, timeline and budget",
     "Deny the client's request because it was not part of the initial scope",
     "Begin the lobby redesign without any formal documentation"],
    0, "The instructor's key: A. The question tests whether you are willing to switch only the uncertain part of a predictive project to an agile approach while the rest continues as planned. B is also reasonable and would be the answer if A weren't offered. A PM never just denies a client's change (C), and D skips any control at all.",
    "Tailoring · Switch life cycle for the uncertain part only")

add("You lead a global team with members in several countries. Time-zone differences are making it hard to coordinate activities and communicate effectively. What should be your next step?",
    ["Hold an in-person meeting at a central location to ensure direct communication",
     "Review the team's organisation chart to better understand reporting relationships",
     "Implement a robust online collaboration platform and adapt communication strategies to suit the different time zones",
     "Reassign team members so they all work in the same time zone"],
    2, "C addresses the problem directly: it changes how the team communicates across time zones (a \"how\" answer). An in-person meeting (A) is costly and a one-off, the org chart (B) is irrelevant, and D is impractical and extreme.",
    "Simon Sinek Golden Circle · Virtual teams")

add("A team on a pharmaceutical project has resolved a regulatory compliance issue and the project is moving forward. The project manager has been warned that the same compliance issue will probably come up on similar projects in future. What should the project manager do first in response to the warning?",
    ["Make sure the issue log is updated and update the lessons learned",
     "Create a risk report and keep it current",
     "Notify the project sponsor about the warning",
     "Make sure the lessons learned register is updated"],
    0, "A covers both halves: record that the current issue is closed in the issue log, and capture the lesson for future projects. D covers only the second half. A risk report (B) summarises overall project risk and doesn't fit here, and C is a mere notification that troubles the sponsor.",
    "Baby steps · Issue log + lessons learned")

add("The Chai Bliss project is in its initiation phase. Because of budget constraints it is being terminated, and the project manager must start closing the project. What should be the project manager's first course of action?",
    ["Start the knowledge transfer process",
     "Look into the organisation's project closure protocol",
     "Assess the consequences of termination through a comprehensive risk analysis",
     "Close all procurement processes"],
    1, "An early termination isn't a routine closure, so first check how the organisation says to close a project. Any further steps, including a risk analysis or closing procurements (C, D), will be set out there. There is nothing to transfer yet (A), and the decision to terminate has already been made.",
    "Baby steps · Golden Circle (how before what) · Follow organisational process assets")

add("Samantha leads an agile development team on a smart-grid project. Critical changes were missed in a recent build because communication broke down between the product owner and the team: the product owner mentioned a change in a daily meeting, but no one documented it. What should Samantha do to prevent this from happening again?",
    ["Hold backlog refinement sessions more often and document changes systematically during retrospectives",
     "Facilitate an unscheduled sprint retrospective that leads to an urgent process change, recorded in the team charter",
     "Collaborate with the team and product owner on product backlog refinement before the next iteration",
     "Advise the team to be more vigilant in future interactions"],
    1, "The root cause is in how the team works: what the product owner says isn't being captured. A retrospective now, followed by a change to the team's working agreement in the team charter, fixes it for good. A and C help only for the moment, and D is an empty instruction.",
    "Facilitate · Team charter (way of working) · Root cause")

add("After the project has officially closed, Deepika (the project manager) and her team are still being asked to evaluate post-implementation performance, run user training, handle unresolved user feedback and document lessons learned. She wants operations to provide support from now on. What should she prioritise first?",
    ["Conclude the project handoff process",
     "Review and secure formal acceptance based on revised criteria",
     "Formally release the project team and look for new opportunities",
     "Address the ongoing requests based on the product's stage of development"],
    0, "Requests are still coming in because the handover to operations was never formally completed. Finish the handoff so that operations owns support from here. There are no \"revised criteria\" after closure (B), releasing the team runs away from the problem (C), and D keeps doing work outside the project.",
    "Transition / handover · Setting boundaries isn't shying away")

add("A new project manager takes over an ongoing project. The first meetings reveal frequent arguments and poor collaboration among team members. What should the new project manager do to improve team dynamics?",
    ["Replace team members with new ones",
     "Escalate the issue to senior management for immediate intervention",
     "Organise team-building activities to improve cohesion",
     "Establish a team charter and define ground rules to clarify roles and expectations"],
    3, "A team charter with ground rules deals directly with the arguing and poor collaboration. Replacing people (A) is extreme and acceptable only for ethics violations, escalating (B) troubles senior management, and team building (C) assumes the cause without knowing it.",
    "Team charter · Never replace team members · Don't escalate")

add("A project team collected sensitive client data early in a project to help develop the project management plan. While the team was working on the deliverables, the legal manager identified a potential statutory issue and alerted the team to a legal compliance concern. What should the project manager do next?",
    ["Update the project charter",
     "Update the issue log",
     "Update the business case",
     "Update the risk register"],
    1, "It has already been identified as a current problem, so it is an issue, not a risk (risks use words like may, might, likely). Record it in the issue log. The charter and business case are early authorisation documents.",
    "Issue vs risk")

add("An automotive project to improve vehicle safety features has been successfully completed. During the final review meeting and lessons learned documentation, with engineers, safety experts and other key stakeholders present, what should the project manager do next?",
    ["Run a quality assurance check to confirm all safety features meet industry standards and regulations",
     "Ask stakeholders to validate the completeness and accuracy of the project scope, focusing on the safety enhancements",
     "Upload the lessons learned register and final report to the organisation's central repository for future reference",
     "Confirm that the project timeline strictly followed the initial schedule"],
    2, "You are at closure, in the lessons learned and final review step, so archive the lessons learned and final report in the organisational repository. QA (A) and scope validation (B) belong earlier, and focusing only on the schedule (D) is arbitrary.",
    "Know where you are in the process · Closure")

add("In a pharmaceutical project's quarterly risk assessment meeting, the team identifies four risks: 15% likelihood with a $15,000 impact, 25% with $25,000, 35% with $35,000 and 45% with $45,000. What contingency reserve should the project manager expect?",
    ["$20,250", "$41,000", "$45,000", "$120,000"],
    1, "Expected monetary value = probability × impact, summed: 0.15×15k + 0.25×25k + 0.35×35k + 0.45×45k = 2.25k + 6.25k + 12.25k + 20.25k = $41k. Adding up the impacts ($120k) ignores the likelihoods; not every risk will happen. If a big one does, the PM can ask for management reserve. (In the video, only $41k and $120k are named; the other two options were filled in.)",
    "EMV · Contingency reserve = known risks")

add("Metal Magic, an iron and steel company, uses two suppliers: Alpha Engineering for the development phase and SteelCraft Solutions for operational support afterwards. SteelCraft contacts the project manager saying it needs additional project documents beyond the initial specifications to ensure a smooth handover. What should the project manager do next?",
    ["Ask SteelCraft Solutions for more information about the additional documents it has requested",
     "Follow the process as documented in the contract",
     "Share all the requested documents with SteelCraft Solutions",
     "Ask Alpha Engineering to create all the additional documents SteelCraft needs"],
    0, "You don't yet know what is being asked for, so find out first (\"no idea → get an idea\", analysis over action), then evaluate it. B rigidly refuses anything outside the contract and C hands over everything without checking; both are the \"good boy\" approach. D pushes your job onto another vendor (PM shying away) and could expose confidential material.",
    "No idea → get an idea · Analysis over action · Good-boy approach is wrong")

add("Four months into a critical project, you evaluate progress. The budget at completion is $120k and the project is planned to last 6 months. The project is only 20% complete and $40k has been spent. What is the project's status?",
    ["Ahead of schedule and under budget",
     "Behind schedule but under budget",
     "Ahead of schedule but over budget",
     "Behind schedule and over budget"],
    3, "EV = 20% × 120k = 24k. PV = 4/6 × 120k = 80k. AC = 40k. SPI = 24/80 = 0.3 and CPI = 24/40 = 0.6. Both are below 1, so the project is behind schedule and over budget.",
    "EVM: SPI = EV/PV · CPI = EV/AC")

add("Raj, project manager at a major Indian automotive company, uses the stakeholder engagement assessment matrix and finds that a key stakeholder is resistant to the project. He wants to bring this stakeholder's expectations into line with the project's objectives. What should he do?",
    ["Seek guidance from the company's executive leadership",
     "Formulate a strategic plan and strengthen the stakeholder engagement strategy",
     "Make sure the stakeholder register is updated",
     "Tell the influential stakeholder that all other stakeholders strongly support the project"],
    1, "The problem is engagement, so plan how to engage this stakeholder: understand the resistance and move them from resistant to supportive. Escalating (A) is premature, updating the register (C) changes nothing, and D would only antagonise them.",
    "Baby steps · Don't escalate · Stakeholder engagement")

add("On a key project in a highly regulated tech industry, the project sponsor (a top-level executive) suggests changes that seem to overlook legal requirements. What is the first step the project manager should take?",
    ["Immediately arrange a meeting with key stakeholders to assess the situation",
     "Submit a change request to the change control board",
     "Consult the organisation's legal adviser for guidance",
     "Review the organisation's repository of past project experience for precedents and guidance"],
    2, "Legal, regulatory, statutory and compliance matters need an expert; the PM isn't one, so consulting legal here isn't shying away. The changes only \"seem\" to overlook the law, so confirm first. If legal confirms the problem, a change request (B) can follow. A meeting (A) jumps to action without analysis, and past projects (D) won't settle a new legal question.",
    "Legal / regulatory / compliance → consult the expert · Analysis over action")

add("Rajan is managing BB Enterprises' expansion into an uncharted market, and the organisation has no prior experience in this domain. He needs to gather project requirements efficiently. What should his immediate actions be? (Choose two.)",
    ["Conduct an in-depth analysis of the product to derive the essential requirements",
     "Create a comprehensive requirements traceability matrix",
     "Get insights from experts who know the dynamics of the new market",
     "Revise the requirements documents with current knowledge and refine them as more details emerge",
     "Benchmark against the leading products in the market"],
    [2, 4], "With no in-house knowledge, use expert judgment and benchmarking (or tear-down analysis), both early scope-gathering tools. There is nothing yet to analyse in depth (A), trace (B) or write down (D).",
    "Expert judgment · Benchmarking / tear-down for early scope")

add("Raj manages a construction project with a mix of local and remote team members. To resolve conflicting scheduling priorities, he hosts a video call. Which conflict resolution technique should he use?",
    ["Force: impose his decision on the stakeholders",
     "Smooth: try to ease tensions among the stakeholders",
     "Avoid: stay out of the conflict and hope it goes away",
     "Collaborate: bring everyone together to discuss and solve the problem"],
    3, "Collaborate / problem solve is the preferred technique because it resolves the underlying problem. Forcing is directive, smoothing only pacifies without solving, and avoiding runs from the problem.",
    "Conflict management: collaborate / problem solve")

add("The leadership team at InnovateTech expresses interest in taking a crucial internal resource from your ongoing innovation project for a new venture. Your project plays a vital role in the organisation's strategic goals. How should you respond?",
    ["Ask the leadership team to provide a suitable replacement for the internal resource",
     "Use your legitimate authority to diplomatically refuse to release the resource",
     "Escalate the matter to your project sponsor and ask them to intervene at a higher level",
     "Tell your team and reassign the resource's responsibilities to other capable team members"],
    2, "This decision sits at senior-leadership level, beyond what the PM controls. It is the rare case where escalating to the sponsor is right: the sponsor speaks for the project at that level. A crucial resource can't simply be swapped (A), the PM has no authority to refuse (B), and loading their work onto others (D) ignores capacity.",
    "Rare valid escalation · Sponsor speaks for the project")

add("As a programme manager overseeing a complex portfolio, you find that a particular stakeholder is dissatisfied because the project deliverables fall short of their expectations. What should you do first to win their approval?",
    ["Do a thorough review of the project charter with detailed discussions with the stakeholder",
     "Explain the quality management plan so the stakeholder understands the project's quality benchmarks",
     "Do a risk analysis on the stakeholder's new requirements, including potential risks and mitigations",
     "Review the deliverables against the defined scope and in light of the stakeholder's evolving needs and expectations"],
    3, "Go back to the agreed scope baseline with the stakeholder and find out exactly where they feel it falls short (no idea → get an idea). The charter (A) is too high-level, nothing points to quality (B), and treating an expressed concern as new requirements needing risk analysis (C) jumps ahead.",
    "Baby steps · No idea → get an idea · Analysis over action")

add("Rahul, a member of a high-performing agile team, introduced many innovative features into the product backlog. They were implemented, tested and completed successfully. However, on completion, the head of strategy overseeing the portfolio rejects all the new features. What is the most likely reason?",
    ["The team might claim intellectual property rights over the features",
     "The head of strategy is reluctant to fund the team's unforeseen effort",
     "The product owner failed to align the head of strategy with the new ideas",
     "The testing team neglected standard quality control processes"],
    2, "The product owner is the link between the team and the business. The features were built and accepted by the team, so the gap is between the product owner and the head of strategy. Nothing in the question supports A, B or D.",
    "Product owner owns alignment with stakeholders")

add("A project is in its sixth month of an 8-month schedule, with a budget at completion of ₹200k. The work completed corresponds to only five months' worth of effort, and actual cost so far is ₹100k. What are the schedule variance and cost variance?",
    ["SV = +₹25k, CV = −₹25k",
     "SV = +₹25k, CV = +₹25k",
     "SV = −₹25k, CV = +₹25k",
     "SV = −₹25k, CV = −₹25k"],
    2, "PV = 200k/8 × 6 = 150k. EV = 200k/8 × 5 = 125k. SV = EV − PV = −25k (behind schedule). CV = EV − AC = 125k − 100k = +25k (under budget).",
    "EVM: SV = EV − PV · CV = EV − AC")

add("On an agile software team, after weeks of struggling with a problem, team member Tom solves it and the software is released. After release, it turns out Tom's solution is the main cause of a functionality failure, and the QA lead asks for an explanation. Which actions should the project manager take? (Choose two.)",
    ["Tell the QA lead that mistakes are inevitable but will be fixed quickly",
     "Work with the team to establish a clear definition of ready",
     "Work with the team to examine any gaps in the definition of done",
     "Ask Tom to explain the reasoning behind his solution and reflect on the lessons",
     "Warn Tom against risky initiatives in future"],
    [2, 3], "Something was released that wasn't really done, so check the definition of done for gaps, and understand Tom's reasoning without blame so the team learns from it. The definition of ready (B) applies before work starts. A is dismissive, and E discourages a self-organising team from experimenting.",
    "Definition of done vs ready · Blameless learning · Servant leadership")

add("During a project review, the client asks project manager Rajkumar to add a feature to the project scope. Which document should he consult to find out who has the authority to approve this request?",
    ["Change document", "Change log", "Change management plan", "RACI matrix"],
    2, "Adding scope is a change request. The change management plan defines who approves which kinds of change. The change log only records what was submitted and decided, and the RACI matrix covers team responsibilities for WBS work, not change approvals.",
    "Change management plan = who approves")

add("As an agile project manager, Peter wants to check whether the team has a strong blend of collaborative and cross-functional skills (T-shaped profiles). Which metrics could he measure to determine this? (Choose two.)",
    ["Increased engagement with external stakeholders",
     "Decreased team cohesion",
     "Fewer task reassignments",
     "Fewer identified bugs",
     "Fewer sprint planning sessions"],
    [2, 3], "With T-shaped people, team members take on work outside their core skill knowing colleagues can help, so fewer tasks get handed back and reassigned. Work is also cross-checked, so fewer bugs get through. T-shaped skills increase cohesion rather than reduce it, and have nothing to do with external stakeholders or how many planning sessions there are.",
    "T-shaped skills")

add("You are the agile project manager overseeing software integration for a ship. Testing confirms that software delivered in the previous phase has critical issues that need immediate attention. What should be your next course of action?",
    ["Tell the product owner about the issues at the next daily stand-up and update the acceptance criteria with the Scrum Master",
     "Organise a retrospective with the team to understand why the problems weren't found earlier",
     "Pause the ongoing work and meet the product owner (and the relevant team members) to revise and reprioritise the product backlog",
     "Meet the Scrum Master to assess whether the product vision is still valid"],
    2, "Critical issues needing immediate attention are the rare case where you interrupt the sprint. The product owner decides priority, so reprioritise the backlog with them now. Waiting until tomorrow's stand-up (A) is too slow, and acceptance criteria belong to the product owner. A retrospective focused on why it wasn't caught (B) is about blame, not solving the problem. The Scrum Master (D) doesn't own the product vision.",
    "Product owner prioritises · Rare: interrupting a sprint")

add("The Harvest Festival project has been successfully delivered, and project manager Mickey is now proceeding with formal closure. What is the next step?",
    ["Reallocate resources to the upcoming farm project",
     "Update the crop rotation plan for the next farming season",
     "Revise the farm's financial documents for tax purposes",
     "Obtain final approval (sign-off) for the project from the farm"],
    3, "\"Successfully delivered\" is the team's own view. Formal closure needs the customer's acceptance and sign-off. Reassigning resources is the functional or portfolio managers' job, and B and C are outside the project.",
    "Closure = formal acceptance / sign-off")

add("A vaccine development project has two teams using different methods, one agile and one predictive. Delays are building up because the two teams' deliverable releases don't line up; neither team pays attention to what the other is doing. The project manager wants a unified timeline that keeps both teams in sync. Which steps should he take? (Choose two.)",
    ["Set up a comprehensive project roadmap with key milestones for both teams",
     "Combine the agile team's definition of done with the predictive team's acceptance criteria",
     "Update the product backlog with critical milestones to create a unified timeline",
     "Combine the agile team's definition of ready with the predictive team's risk assessment",
     "Combine the agile team's definition of ready with the predictive team's dependency milestones"],
    [1, 4], "Link the teams at both ends of the work: when it finishes (definition of done with acceptance criteria) and when it can start (definition of ready with dependency milestones). Then each team has to watch the other. A roadmap (A) lists milestones side by side without connecting them, milestones don't belong in a product backlog (C), and risk assessment (D) is unrelated.",
    "Hybrid: tie DoD↔acceptance criteria and DoR↔dependency milestones")

add("In a mining project, the new mine supervisor hasn't been taking part in team meetings, even though project regulations require the new supervisor to engage proactively. What should the project manager do next?",
    ["Present a detailed breakdown of the project timeline and the tasks assigned to the new supervisor",
     "Review the stakeholder engagement plan for the new supervisor, assess his current level of involvement and devise a strategy to increase it",
     "Pair the new supervisor with a seasoned miner so he can learn his responsibilities",
     "Ask the functional manager to brief the new supervisor and make sure he attends key project meetings"],
    1, "First understand where he is now (for example, resistant) and plan how to move him towards supportive; that is a \"how\" answer. A and C assume the problem is a lack of knowledge. D is the PM shying away, and making attendance compulsory doesn't produce real engagement.",
    "Stakeholder engagement plan · PM shying away · Golden Circle")

add("A rail coach factory project is in its manufacturing phase. A third-party supplier says it can't deliver essential components because of a technical fault on its production line, so the project is being terminated and the project manager must start the closure phase. What should he do first?",
    ["Review the organisation's project closure protocols",
     "Use the established communication management plan to keep all stakeholders informed",
     "Close all procurement processes",
     "Do a comprehensive risk assessment of the consequences of terminating the project"],
    0, "An early termination isn't routine, so check how closure is done first (the \"how\"). Communication, procurement closure and any other steps follow from the protocol. B says \"all\" stakeholders (extreme), and D is pointless because the decision has already been made higher up.",
    "Baby steps · Golden Circle · Follow closure procedures")

add("The project you manage for a brewing company is in the final stages of closure. At the launch celebration, the client asks your team to work on a couple of new beer recipes, saying it would take less than a week. What should you do?",
    ["Accept the client's request and guide the team accordingly",
     "Politely decline the request and proceed with project closure as planned",
     "Validate the scope of the new recipes and plan the brewing work accordingly",
     "Take no action and disregard the client's request"],
    1, "New work at closure is a scope change: decline politely (\"I'm afraid we can't take this on now\") and point the client to a change request. Saying yes because it's the client (A, C) is the \"good boy\" approach and bypasses change control. D ignores the client without giving a reason.",
    "Good-boy approach is wrong · Process watchdog · Change control")

add("At a launch event, the client congratulates the team on its outstanding work and gives them a valuable gift as a gesture of appreciation. How should the team respond?",
    ["Decline the gift, citing professional ethics and company policy",
     "Accept the gift graciously as a token of the client's appreciation",
     "Politely decline the gift, explaining that the project manager might reprimand them or they could be fired",
     "Ask their supervisor or senior management what to do"],
    0, "Under PMI's code of ethics, valuable gifts from clients aren't accepted: decline politely on ethical grounds. C gives the wrong reason (fear rather than ethics), and D isn't needed because a PMP should already know the answer.",
    "PMI Code of Ethics")

add("In a nuclear power project, the project manager receives a warning that a technical issue the team faced earlier may recur. The issue itself has since been resolved and the project is progressing. What should he prioritise as his first response to the warning?",
    ["Make sure the risk register is updated promptly",
     "Make sure both the issue log and the lessons learned register are fully updated",
     "Make sure the lessons learned register is thoroughly updated",
     "Inform the project's key stakeholders about the warning"],
    1, "Close the resolved issue in the issue log and capture the lesson so it doesn't happen again. C covers only half, A misses closing the issue, and D is notification for its own sake.",
    "Issue log + lessons learned")

add("In a software project, the product owner finds that his product management team's calendar has become unmanageable because of too many meetings, so he decides to prioritise which meetings the team attends. Which meetings should the product management team attend less often? (Choose two.)",
    ["Customer feedback sessions",
     "Daily scrum meetings",
     "Consultations with product and marketing subject matter experts",
     "Sprint retrospectives held by the Scrum teams",
     "Performance evaluations of product team members"],
    [1, 3], "The daily scrum and the sprint retrospective are for the development team. The product management team must stay close to customers, subject matter experts and their own people's reviews.",
    "Scrum events: who needs to attend")

add("The finance director of an FMCG company is dissatisfied that his department is not being considered for an upcoming financial analysis project. He is a highly influential stakeholder whose support is crucial to most projects in the organisation. How should the project manager address this?",
    ["Arrange a meeting with him to discuss the financial management plan",
     "Show him the organisation chart to demonstrate the project structure",
     "Hold a discussion with him to review the requirements management plan",
     "Meet him to discuss his concerns and review the project scope statement"],
    3, "Talk to him and walk through the agreed scope (the scope statement, WBS or scope baseline). That shows what is in and out of the project and why, so you can address his concern openly. Nothing here is about cost (A). An org chart (B) explains nothing, and the requirements management plan (C) only covers how requirements are gathered.",
    "Dissatisfied → talk and clarify · Scope baseline")

add("Two weeks before a cryptocurrency project starts, a key resource tells the project manager they are concerned about how complex the project deliverables are. The project manager wants to make sure the deliverables are realistic and in line with the organisation's governance structure. What should he do?",
    ["Arrange a meeting with the project's primary investor to address the concern and possibly revise the roadmap",
     "Make sure the concern is recorded in the project's issue log for future review and resolution",
     "Do a comprehensive risk assessment to identify potential threats and plan mitigations",
     "Start a feasibility study to evaluate the project's viability, then thoroughly review the findings"],
    3, "Concerns about whether the deliverables are realistic call for a feasibility or viability check, so you can confirm whether the concern is valid before acting. Going straight to the investor (A) troubles the sponsor without analysis. There is no issue yet because the project hasn't started (B), and the PM's job isn't just recording things. Risk (C) is narrower than feasibility.",
    "Analysis over action · Don't trouble the sponsor · PM is not a postman")

add("An experienced pilot on a routine training flight notices abnormal readings on the cockpit instruments. Which option correctly identifies the risk trigger and the issue?",
    ["At 32,000 ft the engine vibration alarm went off (trigger); at 35,000 ft the engine failed (issue)",
     "At 35,000 ft the engine failed (trigger); at 32,000 ft the alarm went off, indicating an issue",
     "At 35,000 ft the autopilot disengaged unexpectedly (trigger); at 32,000 ft the oil pressure warning light came on (issue)",
     "At 35,000 ft fuel consumption rose unexpectedly (trigger); at 32,000 ft the fuel gauge showed low fuel (issue)"],
    0, "A trigger is the early warning sign (an alarm or warning light). If it is ignored, the risk turns into an issue (the failure). Only A has the warning first and the failure afterwards; the other options swap the two.",
    "Trigger → (ignored) → issue")

add("In an AI project, the client has asked for a scope change. The project has a CPI of 0.8 and an SPI of 1.2, and the sponsor is worried the project may go over budget. What should the project manager do next? (Choose three.)",
    ["Work with the team to explore options for crashing",
     "Work with the team to explore options for fast tracking",
     "Do an initial analysis of the scope change's potential impact on cost and schedule",
     "Based on that initial analysis, submit a change request to formally document the scope change",
     "Do a comprehensive impact analysis to decide the best way to handle the scope change"],
    [2, 3, 4], "The schedule is fine (SPI 1.2), so schedule compression isn't needed; crashing adds cost and fast tracking adds risk. For any scope change the sequence is: initial impact analysis, then a change request, then a detailed impact analysis.",
    "Change request sequence · Crashing (cost ↑) vs fast tracking (risk ↑)")

add("In a project at a tech company, the product owner has worked with the development team to add new functionality. In the seventh sprint, stakeholders express dissatisfaction during the sprint review, and a key stakeholder asks the project manager for insight into the team's progress. What should the project manager prioritise next? (Choose two.)",
    ["Assess how effective the stakeholder engagement approach is",
     "Review the communication tactics being used",
     "Communicate the team's progress using tools such as project dashboards and the burndown chart",
     "Work with the product owner to evaluate the pending tasks in the product backlog",
     "Give stakeholders updates on the team's velocity to show its productivity"],
    [2, 4], "The concern is progress, so show it with information radiators (dashboards, burndown charts) and velocity. Engagement and communication are working, since the stakeholders are voicing their views. The number of pending product backlog items isn't a measure of progress, because the product owner can add or remove items at any time.",
    "Agile progress metrics: burndown, velocity")

add("A Scrum Master leads a team on a military project. The team works on several missions at once using both Scrum and predictive methods. The Scrum team members are struggling to keep up their current velocity because of the workload, and stakeholders expressed discontent at the sprint review. What should the Scrum Master do next?",
    ["Move to Kanban so that limits on work in progress (WIP) can be put in place",
     "Shift to a Scrumban methodology",
     "Discuss the workload concerns with the product owner",
     "Consider moving to a hybrid project approach to manage the work better"],
    0, "Too much work in progress means a lot gets started and little gets finished. Kanban's WIP limits make the team finish items before starting new ones, which stabilises velocity. B points the same way but doesn't say how it helps. Workload isn't the product owner's concern (C), and \"hybrid\" (D) is vague and doesn't address the problem.",
    "Baby steps · Kanban WIP limits")

add("An agile coach on a space technology project is helping the organisation move from traditional to agile approaches. Team members have different levels of knowledge of various agile methods but no shared understanding of any one of them. What should the agile coach do next?",
    ["Organise a workshop on the Kanban method",
     "Provide training on a specific agile methodology chosen by the team",
     "Run training sessions focused on the fundamental principles of agile",
     "Since self-organising teams are an agile principle, let the team decide together on a specific agile methodology"],
    2, "Build a common foundation first: shared agile principles, so the team can then choose a method sensibly. There is no reason to single out Kanban (A), and a team without a shared understanding isn't ready to pick a method (B, D). Self-organisation is about how the team does its work, not about choosing the framework while it is still immature.",
    "Servant leadership · Common understanding first")

add("A project manager at a robotic floor-cleaner company faces a critical issue: a vital component in one of the robotic systems suddenly malfunctions. This was previously identified as a risk, and the team has already prepared and executed a response plan for it. What should the project manager do next?",
    ["Update the risk register to document the response and its outcome",
     "Arrange a meeting for a comprehensive review of the risk management strategy",
     "Perform a risk audit",
     "Do a technical analysis to evaluate how well the implemented risk response worked"],
    3, "The response has already been carried out, so the next baby step is to check whether it worked. Nothing points to a problem with the whole strategy (B), and a risk audit (C) reviews the overall risk picture rather than this one response.",
    "Baby steps · Evaluate response effectiveness")

add("A project manager overseeing construction of a high-rise faces an unforeseen challenge: an earthquake causes significant damage to the building's foundation. The team had identified natural disasters as a general risk, but this technical damage wasn't anticipated. It compromises structural integrity and is delaying construction. What should the project manager do next?",
    ["Update the risk register to include the unforeseen damage to the foundation",
     "Document the structural damage and its impact on construction progress in the issue log",
     "Review the risk management plan to evaluate how well it handles unforeseen technical damage",
     "Tell the risk owner about the damage and its implications for the timeline"],
    1, "It has already happened, so it is an issue: record it in the issue log and work on resolving it. It isn't a risk any more (A, D), and reviewing the risk management plan (C) doesn't deal with the damage.",
    "Issue vs risk · Unforeseen = issue log")

add("A project manager is overseeing construction of a series of bakery-style houses, each with the same design and dimensions. However, the sponsor insists on installing advanced security systems in each house, something the project manager has never done before. What should he do next?",
    ["Continuously review the lessons learned register",
     "Build the houses concurrently and update the lessons learned register as he goes",
     "Build the houses one after another and hold a retrospective after each house is completed",
     "Use an incremental life cycle for the houses and schedule retrospectives every two weeks"],
    2, "The feature is new, so build one house, learn from it, and improve on the next. A mistake made in parallel (B) would need rework on every house. Lessons learned (A) won't cover something never done before. An incremental life cycle (D) suits speed or early time-to-market, which isn't the need here, and \"every two weeks\" is arbitrary.",
    "Learn per unit · Incremental = speed / early time-to-market")

add("A Scrum Master's team is in the middle of a sprint when the product owner asks them to add new features to the current sprint. The team is frustrated because it is close to finishing the sprint with only a few user stories left. What should the Scrum Master do next?",
    ["Advocate postponing the new features until the next sprint; if the product owner says they are urgent, recommend stopping the current sprint and returning to planning",
     "Encourage the team to stay flexible and adapt to changing requirements, in line with agile principles",
     "Raise the product owner's frequent changes that disrupt the team's workflow with project stakeholders",
     "Work with the product owner to change the length of the current sprint to fit the new features"],
    0, "Protect the sprint goal and try to defer the change, while respecting that the product owner owns priority. Only a truly urgent need justifies the rare step of stopping the sprint. B misreads agility, C escalates without trying anything first, and a sprint's length is never changed partway through (D).",
    "Protect the sprint · PO owns priority · Don't escalate")

add("An agile coach faces resistance as his team pushes back against moving from conventional predictive techniques to agile practices, and the change is causing turmoil in the team. What should he do next?",
    ["Carry out the agile transition immediately, as it is a pivotal move for the company",
     "Organise structured training for team members on a particular agile practice",
     "Stay with the tried-and-true predictive approach, valuing the team's support",
     "Seek guidance from a mentor leader to navigate and reinforce the initiative"],
    3, "Getting advice from someone who has led this kind of change is a sensible \"how\" step. A transformation can't simply be switched on (A). Training on one particular practice (B) doesn't overcome resistance. Going back to predictive (C) abandons the mission instead of facing the problem.",
    "Golden Circle · Overcome resistance · Least-worst elimination")

add("A project manager's organisation is moving to a hybrid model. During the first sprint review, it becomes clear that a disagreement between two team members has caused some development tasks to be missed. What should the project manager do next?",
    ["Take no immediate action, since this is the team's first hybrid venture and they will adjust gradually",
     "Revert to the traditional model until enough training has been given to prevent similar disagreements",
     "Address the conflict in the sprint retrospective to find its underlying causes and work out solutions together",
     "Submit a formal change request to the change control board to fix the oversight"],
    2, "Deal with the conflict, find its root cause and solve it with the team; the retrospective is the right forum. Doing nothing (A) and going back to the old model (B) avoid the problem, and the CCB (D) isn't for interpersonal conflicts.",
    "Address conflict · Retrospective · Collaborate")

add("A project manager overseeing a high-profile palace construction project is struggling to balance structured construction processes with the unpredictable nature of government approvals. Given her experience and the need for well-defined ground rules, which approach should she adopt?",
    ["Use a predictive approach for construction and an agile approach for managing government approvals",
     "Use agile for both construction and government approvals",
     "Use agile for construction and predictive for managing government approvals",
     "Use predictive for both construction and government approvals"],
    0, "A hybrid fits here: predictive for the well-understood, structured construction work and agile for the uncertain, changing approvals.",
    "Hybrid: predictive for stable work, agile for uncertainty")

add("Ed works in an organisation moving from plan-driven to agile methods, and he has no prior agile experience. The organisation has chosen a hybrid approach to ease the transition. What else could be done to help Ed's transition go smoothly?",
    ["Have Ed handle only plan-driven projects while an external agile coach is brought in",
     "Contract an external agile coach to give Ed specialised support during the transition",
     "Appoint Ed as Scrum Master and expect the team to adapt on its own, since agile teams are self-organising",
     "Give Ed comprehensive training in agile methods"],
    3, "Build Ed's own capability with general, comprehensive agile training. A keeps him away from agile altogether and is directive. B looks outside first (the solution usually lies within the organisation) and adds an unplanned cost. C misuses \"self-organising\" and leaves Ed unsupported.",
    "Solution lies within · Training · Don't misuse 'self-organising'")
