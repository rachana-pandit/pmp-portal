# CRACK — "Crack the PMP Exam: In-Depth Question Explanations" Sheet 1, 60 Qns (Visakh), rebuilt from the video transcript.
Q = []
def add(q, o, a, e, m=""):
    Q.append(dict(q=q, o=o, a=a, e=e, m=m))

add("Before a release, two team members disagree about how to proceed. The team needs to work together to complete the product release. What should the project manager do first to defuse the situation?",
    ["Hire an agile coach to instruct the team members on managing their conflict without harming the product",
     "Observe the team members' interactions and talk with them about their complaints before applying a conflict resolution technique",
     "Set up a meeting with both team members and HR to remind them how important the next delivery is",
     "Tell the team members they are wasting time on the conflict instead of delivering product functionality"],
    1, "First understand why the conflict exists (analysis over action), then choose a technique. A looks for an outside fix and hands the problem off. C drags in HR and only issues a reminder. D is dismissive; managing conflict is part of the PM's job.",
    "Baby steps · Analysis over action · Golden Circle (why)")

add("A team is working on an innovation project using an incremental approach. After every status meeting, some key stakeholders complain that they weren't briefed so they could prepare. What should the project manager do to prevent this happening again?",
    ["Send updated information to key stakeholders one day before the meeting",
     "Set the meeting agenda with the key stakeholders and share it in advance",
     "Meet each key stakeholder separately before every status meeting",
     "Ask the sponsor to align key stakeholders with the project's current meeting cadence"],
    1, "An agenda agreed with the stakeholders and sent out in advance is exactly what lets people prepare. \"One day before\" (A) is arbitrary, separate meetings with everyone (C) are impractical, and D troubles the sponsor.",
    "Prevention · Golden Circle (how) · Don't trouble the sponsor")

add("An innovative project uses AI to identify chemical compounds for new products. The AI processing phase can take anywhere from three days to two weeks and its outcomes are unpredictable. The project must deliver at least one product specification within a fixed two-month timeframe and a budget that cannot be increased. What should the project manager do to make the best use of the fixed budget and deliver the highest possible business value?",
    ["Limit specification iterations to 50% of the overall project duration",
     "Limit AI processing to 25% of the overall project budget",
     "Plan an iteration directly after AI processing to analyse and prioritise the development goals",
     "Plan the specification work as a predictive task with a fixed duration to guarantee value"],
    2, "When outcomes are unpredictable, inspect and adapt: after each AI run, analyse the results and prioritise so the most valuable work is done first. The 50% and 25% limits (A, B) are arbitrary, and predictive planning (D) doesn't suit work this uncertain.",
    "Prioritise for value · Uncertainty → iterate")

add("As a project nears completion, the product owner and the project sponsor end up in litigation over who owns the benefits from the deliverables. What should the project manager have done to prevent this conflict?",
    ["Identified the project sponsor as a stakeholder at the start of the project",
     "Developed and approved the business case jointly with the product owner and the sponsor",
     "Logged any potential issues in the issue log and monitored them frequently",
     "Created a detailed WBS and set up systematic tracking"],
    1, "Benefit ownership is settled in the business case. Building it with both parties at the start would have brought the disagreement out early. A involves only one side, and an issue log or WBS (C, D) doesn't address who owns the benefits.",
    "Prevention · Business case / benefits")

add("A company that has traditionally used predictive approaches has been trying agile on parts of a project. Pleased with the results, the sponsor now asks for the entire project to be converted to agile. What should the project manager do?",
    ["Propose that the change to agile apply to new projects",
     "Submit a change request to the change control board",
     "Consult the product owner, who may have reasons to keep using a predictive approach",
     "Convert the project deliverables to user stories and inform the team"],
    1, "The project is currently predictive, so a change this big to its life cycle goes through change control. A sidesteps the sponsor's request, the product owner (C) doesn't decide the delivery approach, and D is something the PM can't do alone and then simply announce.",
    "Predictive → changes go through the CCB")

add("To respond to a competitive threat, a company must launch a product globally. Using an agile approach, the team chose region X as the baseline for the first iteration. The product meets region X's standards and requirements but doesn't comply with the standards of two other regions. What should the project manager do next?",
    ["Make sure the product meets region X's standards and plan future iterations to address non-compliance in the other regions",
     "Record this as a non-compliance in the quality management plan and correct it in the next iteration",
     "Replan all iterations to meet all three regions' standards within the scope of work",
     "Contact customers in each region to reach agreement on the existing design"],
    0, "This is how incremental work is meant to go: get region X right, then handle the other regions in later iterations. B treats it as a general non-compliance and just waits. C is an extreme overhaul, and contacting every customer (D) is unnecessary and may cause alarm.",
    "Incremental delivery · Avoid extreme answers")

add("A functional manager involved in a project complains about the latest quality metrics reports for all previous iterations. The team doesn't think the complaint is valid. What should the project manager do first?",
    ["Change the reports to accommodate the functional manager's complaint",
     "Speak with the functional manager to understand the specific concern",
     "Review the RACI matrix to see who is responsible for quality metrics",
     "Perform a quality audit to validate the quality metrics applied"],
    1, "A complaint needs to be understood before anyone acts on it (no idea → get an idea). Changing the reports (A), looking for whose job it is (C) or auditing (D) all jump into action first.",
    "Analysis over action · No idea → get an idea")

add("A project manager is planning the next release for a software development team. The team has completed two releases so far, and the product backlog for the next release is confirmed. Which tool should the project manager use to plan how long the next release will take?",
    ["Product roadmap", "Resource calendar", "Work breakdown structure", "Burndown chart"],
    2, "This tests hybrid thinking: to set a release duration, break the confirmed backlog into a high-level WBS, which feeds a schedule. A roadmap is too high-level, a resource calendar only shows availability (a constraint), and a burndown chart tracks progress during execution.",
    "Hybrid planning · WBS → schedule")

add("There are concerns that a product scheduled for release may not meet the agreed end-user requirements. How should the project manager avoid this situation in future?",
    ["Discuss the benefits with the client",
     "Make sure there is a product backlog",
     "Provide examples of similar projects",
     "Hold a session to review the deliverable in detail"],
    3, "Review the deliverable in detail with the right stakeholders before release, so any mismatch with requirements comes out early. Benefits (A) are not the same as requirements, and simply having a backlog (B) or giving examples (C) doesn't catch the gap.",
    "Prevention · Review / validate early")

add("Which of these is a best practice for making virtual team meetings effective?",
    ["Recording meetings for participants who couldn't attend",
     "Working with virtual team members to decide which communication methods suit them best, given their location and involvement in the project",
     "Prioritising agenda items that need more discussion",
     "Assigning a timekeeper and note-taker, rotating each meeting"],
    1, "Working with the team to tailor communication is the \"how\" answer. A, C and D are specific \"what\" tips, and C and D apply to face-to-face meetings just as much.",
    "Golden Circle · Work with the team · Tailor communication")

add("On a geographically distributed project, problems between the co-located and virtual team members are reducing productivity. What should the project manager do?",
    ["Force all team members to work from the same location",
     "Bring in special expertise to advise the team members",
     "Develop protocols for resolving conflicts between team members",
     "Set up face-to-face meetings with project members"],
    2, "Agree ground rules for handling conflict (in the team charter). Forcing everyone together (A) and regular face-to-face meetings (D) aren't practical for a distributed team, and outside experts (B) take the problem away from the PM.",
    "Ground rules / team charter")

add("A team that recently adopted agile and follows Scrum has a conflict between the lead developer and a QA team member over their approaches, and it is affecting the sprint goals. What should the project manager do to resolve it?",
    ["Meet each team member separately and suggest they sort it out between themselves",
     "Analyse the situation and help the team members understand the conflict's impact",
     "Help the team members collaborate and solve their problem together",
     "Discuss the situation in the retrospective and create an action item"],
    2, "Collaborate / problem solve resolves the conflict. B only explains the impact without solving anything, A hands the problem back to them, and waiting for the retrospective (D) could take weeks.",
    "Collaborate / problem solve · Don't wait and watch")

add("At the start of a project, a stakeholder is concerned that the initiative may not deliver value to the organisation. What should the project manager do to improve the chances of project success?",
    ["Review the business case and benefits management plan",
     "Keep stakeholders continually informed of project status",
     "Schedule training for everyone on using the new product",
     "Perform an audit to make sure benefits are realised"],
    0, "Value is defined in the business case and benefits management plan, so review them to check the concern. Status updates (B) don't address value, training everyone (C) is extreme and irrelevant, and an audit (D) only makes sense after delivery.",
    "Analysis over action · Business case & benefits")

add("A company that has used predictive methods for a very long time is now trying to introduce a few iterative initiatives into its project framework. A project manager is appointed to lead the first project in this hybrid environment and needs to build awareness of the hybrid approach. What should the project manager do?",
    ["Meet the project team to define roles and responsibilities",
     "Build the project schedule with iterations and communicate it to stakeholders",
     "Invite key stakeholders to the daily stand-up and project review meetings",
     "Recommend iterative methodology training for senior managers"],
    3, "Awareness comes from training, and mindset change works best from the top down; leaders then pass it on. Defining roles (A), building a schedule on your own (B) or inviting people to stand-ups (C) doesn't build understanding of the approach. Recommending training is within a PM's remit: the PM proposes and management decides.",
    "Top-down change · Training builds awareness")

add("A country has revised its labour law with specific requirements on worker health and safety. The company's health and safety procedures haven't been updated yet, but management has briefed the project managers on the new requirements. What should the project manager do first?",
    ["Review the possible impact of the updated regulations on the project",
     "Update the project risk register for the emerging risk",
     "Ask the HR department to update the procedures",
     "Ask the corporate office for advice on the best course of action"],
    0, "First find out what the change means for your project (review / analyse). It may not even create a risk (B). Going to HR or head office first (C, D) is the PM shying away; they may come later, but not as the first step.",
    "Baby steps · Analysis over action · PM shying away")

add("A software project has been delivered and put into production. However, users keep contacting the project team members to ask how to use it and to report problems, even though the project has been administratively closed. What should the project manager have done to prevent this?",
    ["Included an activity in the project scope to support the tool after the production release",
     "Formally communicated the project's conclusion to the rest of the organisation, as set out in the communication management plan",
     "Made sure the final product was transitioned to a different group or organisation to support it during its life cycle",
     "Told the team to stop answering users' questions and encouraged users to read the documentation"],
    2, "The missing step is a formal handover to operations (business as usual or a product life-cycle team), with sign-off. That is setting a boundary, not shying away. Announcing that the project has ended (B) doesn't give users anyone to go to, A extends the project, and D runs from the problem.",
    "Transition / handover to operations")

add("On an agile project, a team member is working on an overdue user story, and the delay is causing the team to miss its sprint goal for a specific feature. The project manager doesn't know the reasons for the delay. What should the project manager do first?",
    ["Discuss the delay with the team member",
     "Request additional resources from the sponsor",
     "Exclude the functionality from the final product",
     "Replace the team member with a new developer"],
    0, "You don't know why it is late, so ask (no idea → get an idea). More resources (B) assumes the cause, dropping the feature (C) runs from the problem, and replacing the person (D) is extreme.",
    "No idea → get an idea · Analysis over action · Baby steps")

add("A project manager has created the stakeholder list and is deciding how to distribute information effectively. What should the project manager do next?",
    ["Meet all stakeholders face to face every week",
     "Send updates to all stakeholders, including the customer",
     "Perform a stakeholder analysis and prepare a communications management plan",
     "Review historical data sent to other customers and follow the same practice"],
    2, "Analyse who needs what, when and how, and record it in the communications management plan: the right information to the right people at the right time. Weekly face-to-face meetings with everyone (A) and sending everything to everyone (B) are extreme, and another customer's practice (D) may not suit these stakeholders.",
    "Stakeholder analysis → communications plan · Golden Circle")

add("An agile team is building a website for a client. The client tells the product owner that the company has decided to release the website a month ahead of schedule to take advantage of a business opportunity. What should the project manager have the team do?",
    ["Commit additional resources to meet the new date",
     "Meet as a group to assess what can be completed by the new timeline",
     "Tell the client it isn't possible to release the website this early",
     "Hold a retrospective to understand how they could have worked faster"],
    1, "Work out with the team what is realistic by the new date. Adding people doesn't automatically speed things up (A), refusing without checking (C) is premature, and a retrospective about working faster (D) misses the point.",
    "Collaborate with the team · Don't assume resources solve time")

add("A project team has just reached a milestone successfully, and the project manager notices the team performed extremely well. How should the project manager communicate with the team about their performance?",
    ["Say nothing, since the team is expected to deliver milestones successfully",
     "Wait until the end of the project and tell the team what went well and what went poorly",
     "Give the team feedback on their good performance at the next project meeting",
     "Disregard what has been done and ask the team to focus on what is left"],
    2, "Recognise good work promptly and publicly. Silence (A) and coldly moving on (D) lack emotional intelligence, and waiting until the end (B) lets the recognition lose its effect.",
    "Recognition · Emotional intelligence")

add("A project manager is delivering a phase of an IT project in a location prone to security issues. A team member at the remote site reports that the local regulatory agency hasn't received a permit fee. The project manager is certain it was paid. The team member points out that a critical-path test is scheduled at that location the same day. What should the project manager do?",
    ["Ask the team member to get payment evidence from the PMO, deliver the hard-copy receipt to the agency and wait for feedback",
     "Request a meeting with the agency officer to present the payment evidence and check the consequences of a late payment, so the test can go ahead as planned",
     "Instruct the team to go ahead with the test, since the penalty for non-compliance costs little and the test process can't be changed",
     "Instruct the team member to go ahead with the test so the critical path doesn't slip, since the fee was almost certainly paid"],
    1, "Talk directly to the agency with the evidence and confirm where things stand, so you stay compliant without losing time. A hands the job to others and waits indefinitely. C and D ignore compliance, which is unethical however small the fine.",
    "Two-way communication · Compliance is non-negotiable")

add("A customer is upset because a critical issue with a project deliverable hasn't been resolved, even after several weeks of troubleshooting by the agile team. In daily meetings, the team says the problem is technical and they lack the knowledge to fix it. Which two actions should the project manager take? (Choose two.)",
    ["Escalate to a functional manager to bring a technical expert onto the team",
     "Explain the situation to the customer and include an action plan",
     "Keep the team working on the sprint backlog to reach the next release milestone",
     "Update the issue and risk logs with the action plan to resolve the issue",
     "Set a new release date for this deliverable with the product owner"],
    [0, 1], "The team has said it lacks the expertise, so get it through the functional manager; in this case escalating is the right call. After weeks, the customer also needs an honest explanation and a plan. C ignores the critical issue, D is long overdue, and E sidesteps the problem.",
    "Valid escalation for missing expertise · Transparency with the customer")

add("Organisations face challenges in their operations because of external factors, so companies have developed formal documents to guide how they operate. How should a project manager make team members and stakeholders aware of what is unique about the organisation's standards?",
    ["Treat the external factors as an input to the project management plan and include them in the kickoff meeting briefing",
     "Assume the team members already understand the external factors",
     "Expect everyone involved to understand the external factors and research them themselves",
     "Rely on the organisation's official communication channels to inform team members and stakeholders"],
    0, "Enterprise environmental factors and organisational process assets feed into the project management plan, and the kickoff meeting is where the PM briefs everyone on them. B and C assume knowledge people may not have, and D leaves the PM's job to someone else.",
    "EEFs / OPAs · Kickoff · PM shying away")

add("During a team meeting, the team has identified a list of risks that may occur during the project. The sponsor wants to meet the project manager to evaluate how important each risk is. What type of analysis will help the project manager prepare for that meeting?",
    ["Qualitative risk analysis", "Quantitative risk analysis", "Expert judgment", "Root cause analysis"],
    0, "Evaluating how important each risk is means prioritising it: probability × impact, which is qualitative risk analysis. The flow is identify, then qualitative, then quantitative if needed, then plan responses. Expert judgment is an identification technique. (The video names only qualitative analysis and expert judgment; the other two options were filled in.)",
    "Risk prioritisation = qualitative")

add("During a Scrum board review on a hybrid project, a team member suggests adding a task that is outside the baseline scope. The task could reduce risk to the project. What should the project manager do?",
    ["Assess the feasibility and impact of including the task, and add it in future sprints if appropriate",
     "Instruct the product owner to assess the task's benefit towards meeting the initial requirements",
     "Direct the team towards critical-path activities and put the task in the backlog column for later review",
     "Document the task in the project documentation, noting that it may reduce risk"],
    0, "Anything outside the baseline needs its feasibility and impact assessed, which is essentially change control, before it is added. \"Instruct\" and \"direct\" (B, C) are the wrong tone, and simply documenting it (D) is doing nothing.",
    "Change control in hybrid · Analysis over action")

add("The project charter has been approved and the project manager is overseeing execution. During development, unforeseen political risks arise, creating an urgent need to speed up the project. The sponsor asks for a report on any anticipated delays. What should the project manager prepare?",
    ["Trend analysis", "Milestone list", "Root cause analysis", "Risk register"],
    0, "Trend analysis (or variance analysis, SPI/CPI) projects where the project is heading and shows anticipated delays. A milestone list is static, and root cause analysis is for a problem that has already happened. (The video discusses trend analysis, the milestone list and root cause analysis; the fourth option was filled in.)",
    "Forecasting = trend / variance analysis")

add("At the start of a project, the team chose an agile approach and captures requirements as user stories. As part of the organisation's control framework, the internal compliance department will ask for a copy of the approved requirements. What should be done to meet this compliance request?",
    ["Review the project approach with compliance, making sure they understand how it will meet the control objective",
     "Print and assemble all user stories into one package at the end of the project and have the product owner approve them",
     "Assign the compliance requirement as a task to the product owner on the project's Kanban board",
     "Review the project approach with compliance, explaining that the control objective isn't needed because the project is agile"],
    0, "Talk with compliance and show how the agile approach meets the control objective (individuals and interactions over documentation). B is heavily predictive, C hands the job off, and D wrongly suggests agile projects are exempt from compliance.",
    "Collaborate · Agile still meets compliance")

add("A complex, multi-year, multi-million-dollar product development project that needs unique knowledge is 70% complete. The contract may be terminated because the customer considers the deliverables and execution unacceptable. Despite the strained relationship, the vendor is ready to rework at no penalty. What should the project manager do?",
    ["Ask the customer to allow rework, since the vendor has unique knowledge of the product",
     "Agree a new definition of done with the customer and make the vendor bear the cost of the rework",
     "Facilitate negotiation of the acceptance criteria between the customer and the vendor",
     "Direct the vendor to rework the deliverables because they didn't meet the requirements"],
    2, "Bring both parties together and facilitate agreement on what \"acceptable\" means, without favouring either side. A assumes facts not given, B exploits the vendor's goodwill (unethical), and D is directive and assigns blame.",
    "Facilitate · Negotiation · Fairness to both parties")

add("At what point in an agile project should the project manager engage stakeholders?",
    ["At the start of each iteration", "Only during sprint reviews", "At project initiation and closure", "Throughout the project life cycle"],
    3, "Stakeholder engagement is continuous, not limited to particular events. (The video gives only the answer; the other three options were filled in.)",
    "Continuous engagement")

add("Shortly after a sprint begins, the project manager receives an email from a key stakeholder who is unfamiliar with agile. The stakeholder has a serious complaint about the work that has just started and insists that one deliverable be changed. What should the project manager do?",
    ["Raise the request at the daily stand-up and ask for the team's opinion",
     "Change the backlog to accommodate the change and tell the team to start the requested deliverable as soon as possible",
     "Schedule a meeting with the stakeholder and the product owner to discuss the request",
     "Cancel the current sprint and hold a retrospective, inviting the stakeholder to discuss the request"],
    2, "Requirements and priorities belong to the product owner, so connect the stakeholder with the product owner and facilitate the discussion. The stand-up (A) is only for the team's daily work, changing the backlog straight away (B) is the \"good boy\" rush to action, and cancelling the sprint (D) is extreme.",
    "Product owner owns the backlog · Good-boy approach is wrong · Avoid extremes")

add("A project is 70% complete, and the team has carefully followed the project management plan and the scope in the charter. In a product review, a stakeholder complains that additional features should be included. They weren't part of the original scope but have become a pressing concern for this stakeholder. What should the project manager do next?",
    ["Analyse the changes with the team and take them through the formal change control process",
     "Tell the stakeholder the changes will be applied later as product fixes",
     "Update the project management plan with the requested changes and inform the relevant stakeholders",
     "Submit a change request to the change control board and tell the sponsor about the changes"],
    0, "Analyse first, then follow change control. B makes promises without understanding the request, C just complies (\"good boy\"), and D skips the analysis and needlessly involves the sponsor.",
    "Analysis over action · Change control · Good-boy approach is wrong")

add("A company has started running agile projects. The project sponsor is frustrated and doesn't understand the new way of gathering requirements, which seems incomplete and too fast. What should the project manager do?",
    ["Help the sponsor understand the different tools and techniques available and why this one was chosen",
     "Update the stakeholder register to identify the sponsor as a potential impediment",
     "Tell the team the sponsor is unhappy and switch from iterative to predictive planning",
     "Pause the project to complete the backlog with the sponsor"],
    0, "Part of the PM's job is to coach and educate everyone, including sponsors, on why an approach was chosen. Labelling the sponsor an impediment (B) is wrong, and switching approach (C) or pausing (D) are extreme reactions.",
    "PM as coach / educator · Avoid extremes")

add("A major change in government policy may delay a project's completion date. The project is 90% complete. What should the project manager do next?",
    ["Suspend the project until the policy issue is resolved",
     "Engage the change control board to assess the possible impact on the project",
     "Carry on with the project since it is nearly complete",
     "Set a new completion date and inform stakeholders"],
    1, "First assess the impact through change control. Suspending (A) is extreme, ignoring it (C) is risky even at 90%, and a new date (D) needs CCB approval. The policy has already changed, so it is something to assess now, not a future risk to log.",
    "Baby steps · Change control")

add("A project manager has a newly formed team that includes junior members who haven't worked on agile projects before. The product owner wants to be sure the team performs as expected in the sprint. What should the project manager do next?",
    ["Set aside time to mentor team members on the agile process",
     "Stress the importance of prioritising the sprint backlog",
     "Improve productivity using Scrum techniques",
     "Communicate project information and updates effectively"],
    0, "The gap is the juniors' lack of agile experience, so coach and mentor them. B, C and D don't address that.",
    "PM as coach / mentor")

add("A junior project manager asks a senior project manager whether they can start the final close-out of their project. Before giving advice, what does the senior project manager need to know?",
    ["Whether the acceptance criteria for all deliverables have been met and the customer has accepted the product",
     "Whether the deliverables were completed within budget and delivered to the customer on time",
     "Whether the customer has paid all expenses associated with product development",
     "Whether product improvements were made and quality assurance activities carried out"],
    0, "Closure depends on the customer's formal acceptance against the acceptance criteria. Being on time and on budget (B) or having been paid (C) isn't enough without acceptance.",
    "Closure = acceptance criteria + customer sign-off")

add("Because of budget constraints, the programme manager asks project managers to make the best use of available resources and to prioritise resources over schedule milestones. After reviewing the resource histogram, a project manager finds that 80% of the project's resources will be used in the last month. What should the project manager do?",
    ["Ask for activities to be fast-tracked to make better use of the available resources",
     "Let some of the current resources be available to other projects",
     "Suggest the programme manager carry out integrated resource levelling across the projects",
     "Continue executing the project according to the original plan"],
    2, "Resource peaks across shared resources are handled with resource levelling, coordinated at programme level. Fast tracking (A) compresses the schedule rather than smoothing resource use, B isn't the PM's decision and isn't based on data, and D does nothing.",
    "Resource levelling · Programme-level coordination")

add("At a steering committee meeting, a senior executive says that although the key cost measures are on track, the project may not be delivering the work that was originally scheduled. Which measure should the project manager show?",
    ["Earned value", "Cost variance", "Schedule variance", "Planned value"],
    2, "Cost is on track; the concern is whether work is being done on schedule, which schedule variance (EV − PV) shows. Cost variance repeats what is already known. (The video discusses earned value, cost variance and schedule variance; the fourth option was filled in.)",
    "Watch 'although / however' · SV = EV − PV")

add("A project manager notices that a team member is often absent from project work because they have been doing tasks assigned by their functional manager. What should the project manager do to resolve this?",
    ["Discuss the resource allocation with the team member's functional manager",
     "Remove the team member from the project because of their continued absence",
     "Record the absences in the team member's performance appraisal",
     "Ask another team member for input on the issue"],
    0, "In a matrix organisation, resolve the conflict with the functional manager. Removing the person (B) is extreme, threatening their appraisal (C) goes against servant leadership, and involving other team members (D) breaks confidentiality.",
    "Matrix org · Never remove team members · Confidentiality")

add("A project manager is told that the first of several major deliveries from another country will be delayed. These deliveries are on the critical path, and the delay will cause a missed milestone. What should the project manager do first?",
    ["Update the lessons learned register and the project management plan",
     "Revise the project schedule and notify the team and stakeholders of the delay",
     "Record the delay in the issue log and develop an immediate action plan (workaround)",
     "Identify the party responsible for the delay and back-charge them for their share"],
    2, "The delay is confirmed, so it is an issue: log it and act now with a workaround. Lessons learned (A) can wait, changing the schedule (B) goes through change control, and back-charging (D) is extreme and may not be allowed under the contract.",
    "Issue log + workaround")

add("A project manager has just been assigned to an existing multinational project and isn't familiar with the key stakeholders. What should the project manager do?",
    ["Request a meeting with the resource manager",
     "Review the stakeholder register",
     "Ask the sponsor for their opinion or expert judgment",
     "Identify the communication tool and update the plan"],
    1, "The stakeholder register is where you find out who the stakeholders are (no idea → get an idea). Don't trouble the sponsor with this (C), and A and D don't answer the question.",
    "No idea → get an idea · Don't trouble the sponsor")

add("An agile project is midway through its 10 iterations. In the last iteration, the team had to work overtime to meet the goal. At the retrospective, the team agreed this was because they lacked the experience to do the assigned tasks the first time. What should the project manager do?",
    ["Ask the sponsor for additional team training",
     "Ask the sponsor to approve a change request for more time in future iterations",
     "Ask the team to reassess their effort estimates in iteration planning",
     "Ask the product owner to reprioritise the product backlog"],
    2, "The real problem is underestimated effort, so the team should re-estimate in iteration planning. A and B trouble the sponsor, and backlog priority (D) isn't the issue.",
    "Estimation · Don't trouble the sponsor")

add("To work at its best, a project team needs a project charter that states the vision or purpose of the project and a clear set of working agreements. To achieve this, which question should the charter answer?",
    ["Why is this project being done?",
     "Why did the organisation prioritise this project?",
     "What are the key risks and their mitigations?",
     "Who will be doing the work?"],
    0, "Vision or purpose is the \"why\" of the project. Prioritisation (B) only matters when choosing between projects, and risks (C) and who does the work (D) don't express the vision.",
    "Charter = why")

add("An agile project is in the first of 10 iterations. After the iteration review, the team receives stakeholder feedback that doesn't align with the project objectives. What should the project manager do?",
    ["Ask the team to meet the stakeholder to understand their requirements",
     "Ask the product owner to review the product backlog and its priorities",
     "Ask stakeholders to prioritise their needs",
     "Ask the sponsor to define the stakeholders' priorities"],
    1, "The product owner owns objectives and priorities in Scrum, so take the feedback to them. Sending the team directly (A) bypasses the product owner, and C and D go to the wrong people.",
    "Product owner owns priorities")

add("An agile team created a risk register, identifying all initial risks through stakeholder interviews, workshops and information from the project charter. What should the project manager do to manage the risk register and its risks for the rest of the project?",
    ["Assess and prioritise risks in each sprint retrospective",
     "Add risks as an agenda item in the daily stand-up",
     "Update the risk register and review the risks with the team regularly",
     "Eliminate all project risks using iterative risk management"],
    2, "Risk management continues throughout: keep the register updated and review it regularly. The retrospective (A) and stand-up (B) have their own purposes, and not every risk can be eliminated (D).",
    "Risk is ongoing · Protect each ceremony's purpose")

add("A team has adopted agile practices to develop an application. A senior team member attends team meetings, even the daily stand-up, only occasionally, and asks other team members to give status updates on their behalf. What should the project manager do?",
    ["Request that the senior team member be removed because of participation issues",
     "Remind the senior team member to follow the team's working agreement",
     "Escalate the senior team member's participation to upper management",
     "Ask the other team members to cover the senior team member's tasks"],
    1, "The working agreement (ground rules / team charter) sets expectations for everyone, so hold them to it. Removing (A) or escalating (C) is extreme without trying anything first, and loading their work onto others (D) is unfair and ignores capacity.",
    "Working agreement / ground rules · Don't escalate · Don't overload others")

add("An inexperienced project manager needs HR support. The HR manager hired interns and sent them for training. However, the training didn't deliver the competency-based outcomes, and the HR manager won't pay for more training because the training budget has been exceeded. What should the project manager do?",
    ["Prepare clear training requirements for full-time staff and interns",
     "Identify the competency gaps and work with the HR manager on options",
     "Communicate training and hiring requirements to the HR manager",
     "Analyse the risk, update the risk register and inform the HR manager"],
    1, "Pin down exactly which skills are missing, then solve it together with HR. A wrongly includes full-time staff, C jumps to hiring, and D is just record-keeping and passing messages on.",
    "Competency gap · Collaborate · PM is not a postman")

add("An agile project to implement a new automation process in a factory is under way, and the project manager needs a vendor to help with installation. What should the project manager do before the vendor starts working with the team?",
    ["Delegate all key decisions to the vendor team so the project manager takes no risk",
     "Hold an orientation so both parties share the same understanding of project goals and requirements",
     "Submit the communication matrix so all team members and vendors are known",
     "Remind the team that the vendor works for them and the team makes the final decisions"],
    1, "Align the vendor and the team on goals and requirements from the start. Procurement transfers some risk but not responsibility (A), a communication matrix (C) is just passing paperwork along, and D creates a divide between team and vendor.",
    "Facilitate alignment · PM is not a postman")

add("A project manager is in the initiation phase of a new project and is preparing to develop a team charter. The team includes members from different departments, and collaboration is vital to success. What should the project manager do to create an effective team charter?",
    ["Create the team charter independently",
     "Hold a kickoff meeting with the team to define the team's purpose, roles, responsibilities and objectives together",
     "Delegate drafting the charter to a senior team member with project management experience",
     "Share a generic team charter template and invite the team to modify it as needed"],
    1, "A team charter only works if the team creates it together. Writing it alone (A) is autocratic, delegating it (C) is the PM shying away, and a generic template (D) is a box-ticking exercise.",
    "Team charter is co-created")

add("An agile project is in the first of 12 two-week iterations. At the first iteration review, a stakeholder asks for monthly reports from now on. What should the project manager do?",
    ["Tell the team to create monthly iteration reports",
     "Create monthly reports and send them to the stakeholder",
     "Coach and mentor the stakeholder on agile methodology",
     "Ask the stakeholder to attend monthly iteration reviews"],
    2, "Explain the agile way: the stakeholder gets transparency by taking part in each iteration review rather than through reports. A and B simply comply (\"good boy\"), and monthly reports don't match two-week iterations. There is no such thing as a \"monthly\" iteration review (D).",
    "PM as coach · Collaboration over documentation · Good-boy approach is wrong")

add("A company is expanding, and the project manager is deciding whether to hire new resources or outsource them from an approved vendor team. What should the project manager focus on for this decision?",
    ["The organisation's procurement strategy and standards",
     "The cost of hiring new resources versus outsourcing them",
     "The organisation's resource strength compared with the vendor's",
     "The cost of internal resources versus the cost of vendor resources"],
    1, "This is a make-or-buy decision, and the most direct comparison is the cost of hiring new staff against outsourcing. Headcount (C) is irrelevant, and D compares against internal resources that don't exist yet.",
    "Make-or-buy analysis")

add("A team member raises a concern that some deliverables may not comply with certain regulations. What should the project manager do?",
    ["Set up a meeting with key stakeholders and subject matter experts to clarify how the regulations may affect the deliverables",
     "Request an official letter from the client confirming whether the regulations apply",
     "Ask the PMO whether the deliverables are subject to the regulations and, if so, how to stay compliant",
     "Contact the team member's manager to decide which tasks are needed to stay compliant"],
    0, "For regulatory matters, bring in the experts and clarify first. That is analysis over action, and it is the one area where the PM rightly relies on others. A formal letter (B) is heavy-handed, and the PMO (C) and the team member's manager (D) are the wrong people.",
    "Regulatory → SMEs · Analysis over action")

add("In the final stage of a project, a key stakeholder asks the project manager to brief the executive board on ROI and any new commercial value identified during the project. What should the project manager present?",
    ["A cost-benefit analysis",
     "The benefits achieved",
     "The cost management plan",
     "The financial success factors"],
    1, "\"Benefits achieved\" covers ROI and value however they are measured (NPV, IRR, payback, benefit-cost ratio). Cost-benefit analysis (A) is only one measure, the cost management plan (C) is about controlling cost, and financial success factors (D) are about whether the project met its cost targets, not the value it created.",
    "Benefits realisation · Avoid narrow 'what' answers")

add("A Scrum team has noticed work spilling over for several sprints. The root cause is code review tasks: the team depends on an external expert for them, which creates a bottleneck. What should the project manager do first?",
    ["Assess the bottleneck, highlight it and increase the sprint length",
     "Assess the team's capability and identify the internal training needed to remove the bottleneck",
     "Arrange a backup expert to avoid spill-over",
     "Work with the team to start reviewing code and stop expert reviews"],
    1, "Build the skill inside the team so it no longer depends on outsiders. Sprint length stays fixed (A), another external expert (C) keeps the dependency, and the PM doing developers' work (D) isn't servant leadership.",
    "Solution lies within the team · Fixed sprint length")

add("A team member is unhappy with their workload and feels unsupported. The project manager wants to meet them and use a compromise / reconcile approach. What should the project manager do first?",
    ["Explain the project's constraints and priorities to the team member",
     "Listen to the team member's concerns and try to understand their perspective",
     "Suggest a revised workload that is more manageable",
     "Offer to provide additional support to the team member"],
    1, "Listen and empathise first (emotional intelligence). Explaining constraints (A) or proposing a plan straight away (C) is directive, and taking on their work (D) misreads servant leadership.",
    "Emotional intelligence · Listen first")

add("A newly appointed product owner isn't sure how to prioritise product specifications and mentions this to the project manager. What should the project manager do to help?",
    ["Prioritise the product backlog for the product owner",
     "Coach the product owner on how to prioritise product specifications",
     "Request that the product owner be trained in agile methods",
     "Ask the project team to prioritise the product backlog"],
    1, "Coach the product owner on the specific gap. Prioritisation belongs to the product owner, not the PM (A) or the team (D), and general agile training (C) is broader than needed.",
    "PM as coach · PO owns prioritisation")

add("A project was carried out to set up a new business function in the company. Several months after completion, the project manager is still handling business operations while working on another project. What should the project manager have done at the start of the project to prevent this?",
    ["Made sure revising the organisation structure was a deliverable",
     "Included the transition plan as a deliverable in the project closing process",
     "Clarified the RACI chart with the sponsor at the project's start",
     "Made sure the recruitment process was in the project management plan"],
    1, "Plan the handover to operations, with sign-off, as part of closure. That sets the boundary for the PM. The RACI (C) covers only project work, and A and D are irrelevant.",
    "Prevention · Transition / handover")

add("In a retrospective, team members complain that open issues not fixed during the iteration are affecting their velocity. What should the project manager do to improve productivity?",
    ["Make sure team members use the daily stand-up to raise impediments",
     "Record the issues in the issue log and wait to resolve them later",
     "Extend the daily stand-up so issues can be discussed in more detail",
     "Escalate the issues to the sponsor so they are resolved immediately"],
    0, "Impediments should be raised at the daily stand-up so they are dealt with promptly. Waiting (B) doesn't solve anything, the stand-up stays time-boxed (C), and escalating to the sponsor (D) is extreme.",
    "Stand-up surfaces impediments · Don't escalate")

add("During project execution, the audit team finds that critical regulatory requirements are not being met. What should the project manager have done first to avoid this?",
    ["Updated the issue log with the regulatory requirements",
     "Assessed the internal and external regulatory requirements",
     "Had the audit team review the project management plan",
     "Included a member of the audit team on the project"],
    1, "Identify and assess the regulatory requirements at the start. A is reactive, and C and D bring in auditors rather than doing the assessment.",
    "Prevention · Assess compliance requirements early")

add("A project manager takes over a project from a predecessor who left the company and who had a very authoritarian style, making all decisions himself. The new project manager notices that a senior supervisor's morale is low. What should the new project manager do?",
    ["Increase the supervisor's level of authority",
     "Identify the cause of the morale issue",
     "Modify the supervisor's role in the project",
     "Speak with the supervisor and update the project issue log"],
    1, "Find out why morale is low before acting. A and C assume the cause, and personal concerns don't belong in the issue log (D).",
    "Baby steps · No idea → get an idea")

add("The product owner asks the project manager and the agile team to demonstrate completed functionality to key stakeholders. The project is in its early days, with only three iterations done, and this is the stakeholders' first exposure to an agile project. What should the project manager do?",
    ["Remind the product owner that communicating with and managing stakeholder groups is their job",
     "Set expectations with the stakeholders about the agile approach and the small amount of functionality they will see",
     "Demonstrate the completed functionality together with the user requirements and solution prototypes",
     "Protect the team from distractions by giving stakeholders a link to the user acceptance environment"],
    1, "Stakeholders new to agile may expect a finished product, so explain incremental delivery before the demo. A pushes the job back onto the product owner (PM shying away), and C and D don't address the expectation gap.",
    "Set expectations · PM as coach")
