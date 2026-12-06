CEN4010 — Assignment 2: Solution Architecture and Design
EV Policies
Author: Nas Reid (nreid2016@fau.edu)

GitHub repository: Pending publication. The verified local repository is `/Users/nas/CEN4010 - Principles of Software Engineering/EVPolicies_FinalProject`.

Running prototype: No public deployment is currently claimed. Run `python3 app.py` from the repository root for the verified local demonstration. Run `python3 -m unittest discover -s tests -v` for validation.

1. Executive Summary

FAU students who use electric bicycles, electric scooters, electric unicycles, and similar devices need a clearer way to find permitted storage guidance and report theft, damage, unsafe charging concerns, blocked access, and unavailable storage. Assignment 1 identified the problem from a student-news report about outdoor-storage concerns and from the way responsibility is split among Housing and Residential Education, Parking and Transportation, Facilities, Campus Police, Accessibility, and Campus Safety.

EV Policies is a bounded, reviewable workflow for this problem. A student would receive source-linked policy guidance or submit a structured report with a device type, location, concern, description, and optional evidence. An AI service would propose a category, extract details, identify missing information, and draft a staff summary. The proposal would stay visibly marked as a candidate until an authorized human reviews it. The reviewer could correct the category, request information, select a destination, escalate an urgent concern, or close the report with an explanation.

The architecture selected for the prototype is a human-in-the-loop workflow architecture supported by a policy/source registry, a report and evidence store, and an audit log. This choice fits the problem because the important work is not only generating text. It is moving a report through intake, candidate processing, review, routing, status changes, and a documented outcome while keeping consequential decisions with authorized people.

This report extends Assignment 1 by defining component responsibilities, interfaces, information structures, processing rules, control points, exception handling, and implementation order.

Change from Assignment 1

The problem and scope remain the same. The main change is that Assignment 2 separates the workflow into explicit components and defines the human-review gate as a required control before an official route or consequential action. This changes the architecture by making candidate AI output, reviewer decisions, status, source references, and audit history separate pieces of information instead of one combined response.

2. Problem Scenario

Operating context

FAU students use personal electric mobility devices between residence halls, classes, parking areas, and nearby locations. These devices are valuable personal property and may contain lithium-ion batteries. Campus rules and safety concerns affect where devices may be ridden, stored, or charged. A student may need to interact with different offices depending on whether the issue concerns housing, a parking location, a damaged rack, a blocked accessible path, a theft, or a charging concern.

Current workflow and problem trigger

The current workflow is fragmented from the student’s point of view. A student searches for rules, chooses a storage location without always knowing whether it is approved or covered, and later decides which office to contact when something goes wrong. The problem trigger may be a theft, physical or water damage, unsafe charging concern, blocked access, improper parking, or a storage location that is full or unavailable. The student may submit incomplete information and may not know which office owns the next action.

The proposed workflow begins with either a policy-guidance request or a report. The system records the student’s information, preserves attached evidence, and shows source references for guidance. AI prepares a candidate classification and summary. A human reviewer checks the candidate, corrects it when needed, chooses the appropriate queue, and records the next action. Urgent or ambiguous concerns receive an escalation flag and official contact guidance instead of an automated decision.

Stakeholders and authority

Student device owner — provides device details, location, description, and optional evidence; may report and manage their own property but does not decide policy or safety status.

Housing and Residential Education — owns residence-hall storage rules and housing-related review; retains authority over housing policy and exceptions.

Parking and Transportation — owns transportation rules, parking locations, and related guidance; retains authority over parking and transportation controls.

Facilities — reviews damaged infrastructure, blocked paths, racks, and site conditions; retains authority over physical-site response and repair.

Campus Police — receives theft or safety reports and determines law-enforcement response; retains authority over investigation and enforcement.

Accessibility staff or users — identify blocked accessible routes and access impacts; retain authority over accessibility review and accommodations.

Campus Safety — reviews charging or fire-safety concerns and determines the appropriate safety response.

2.1 Proof of Demand

The available initial evidence is a 2025 UPress report describing FAU students’ concerns about being required to store electric devices outside, including theft risk, water damage, limited storage, and damaged chargers. This supports investigating the problem, but it is not a formal interview or institutional measurement. I have not claimed that the article represents every student or proves the size of the problem.

The next discovery step is a permission-based conversation with one or two FAU students who own these devices and, if possible, a representative from housing, parking, facilities, or campus safety. Questions would focus on the actual reporting path, missing information, ownership of the next action, and the difference between routine reports and urgent safety concerns. Private statements, names, device identifiers, and images would not be placed in a public repository without permission.

3. Scenario Reference Diagram

[Diagram: Scenario Reference Workflow]

A student or policy question starts the workflow. The system uses official policy and location sources for guidance or accepts a report containing a device, location, concern, description, and optional evidence. The report is preserved before AI processing. AI proposes a category, extracts details, identifies missing information, and drafts a summary. A human reviewer verifies or corrects the candidate and chooses a queue or escalation path. The outcome is a status update with an owner, timestamp, explanation, and audit history.

The control boundary is intentional: AI proposes; authorized people decide. The workflow does not automatically contact police, certify a battery as safe, identify a suspect, approve a policy exception, or promise that storage capacity is available.

4. Requirement Analysis

4.1 Functional Requirements and Validation Questions

FR-01 — The system shall let a student select a device type, enter a campus or residence-hall location, describe the concern, and submit a report.
Validation: Can a student create a complete sample report for an e-bike, e-scooter, or electric unicycle?
Expected evidence: A report record contains device type, location, concern, description, submission time, and report ID.

FR-02 — The system shall support categories for theft or loss, physical damage, water exposure, unsafe charging concern, blocked access, improper parking, and unavailable storage.
Validation: Does each sample concern produce a category that a reviewer can understand and correct?
Expected evidence: The category is stored with the report and remains editable by the reviewer.

FR-03 — The system shall allow identifying information such as make, model, color, serial number, distinguishing marks, purchase record, and photo when available.
Validation: Does the system identify missing details without requiring the student to invent information?
Expected evidence: Missing fields are shown as incomplete, and the user can mark a field unknown.

FR-04 — The system shall provide official storage, parking, and charging guidance with a source link and an effective-date or verification note when available.
Validation: Can a user trace displayed guidance to an official campus source?
Expected evidence: The source URL and verification state are visible; unverified guidance is labeled as needing review.

FR-05 — The system shall use AI only to propose a report category, extract location and device details, identify missing information, and draft a staff summary.
Validation: Does AI output remain a candidate until a human reviews it?
Expected evidence: The interface labels candidate output and shows its review status.

FR-06 — The system shall let an authorized reviewer accept, correct, reject, or defer an AI classification and record the reviewer and time.
Validation: Can a reviewer correct a misclassified report while preserving the original candidate?
Expected evidence: The audit history contains the candidate, correction, reviewer, and timestamp.

FR-07 — The system shall route a reviewed report to a suggested destination such as Housing, Facilities, Parking and Transportation, Campus Police, or Campus Safety.
Validation: Given each sample concern, does the reviewed report reach the appropriate queue?
Expected evidence: A routing test shows the destination, reason, and human approval state.

FR-08 — The system shall flag emergency language, possible fire or smoke, immediate access obstruction, or possible crime for urgent human handling without making a legal or safety determination.
Validation: Does a sample report mentioning smoke or a blocked accessible exit receive an urgent human-review flag?
Expected evidence: The urgent flag and official emergency or safety contact guidance appear; no AI conclusion is presented.

FR-09 — The system shall provide statuses for submitted, needs information, under review, routed, awaiting response, resolved, and closed.
Validation: Can the student or authorized staff member determine what happened to the report?
Expected evidence: Each transition has an actor, timestamp, and explanation.

FR-10 — The system shall preserve source references, attached evidence, reviewer corrections, routing decisions, and final outcome.
Validation: Can an authorized reviewer reconstruct why a report was routed or closed?
Expected evidence: History shows evidence, decision, reviewer, time, and outcome.

FR-11 — The system shall block prohibited actions: identifying a suspect, declaring that a crime occurred, certifying a battery as safe, approving a policy exception, or automatically contacting police.
Validation: Can negative tests demonstrate that prohibited actions are not produced or executed?
Expected evidence: The system displays a human-review or official-contact path instead.

FR-12 — The system shall provide a staff summary containing device, location, concern, evidence, missing details, proposed destination, review status, and next action.
Validation: Can a reviewer determine what happened, where, what is missing, who should review, and what happens next?
Expected evidence: A reviewer can use the summary to take the next administrative step without relying on hidden AI output.

5. Non-Functional Requirements

NFR-01 — Privacy: Prototype data shall be sample, public, or explicitly authorized. No private contact information, real serial number, or photo shall be placed in a public repository without permission.

NFR-02 — Access control: Students shall view only their own reports. Staff shall view only reports allowed by role and routing responsibility. Unauthorized attempts shall be denied and logged.

NFR-03 — Security: Uploaded photos and device identifiers shall be protected in transit and at rest in any prototype environment. Authentication and retention rules must be documented before real use.

NFR-04 — Traceability: Every AI suggestion, correction, routing action, status change, and closure shall record source evidence, actor, timestamp, and prior/new state where applicable.

NFR-05 — Human authority: Official routing and consequential decisions shall require human review. Crime, emergency, accessibility, policy-exception, and battery-safety decisions shall go to authorized personnel.

NFR-06 — AI transparency: AI classifications and summaries shall be visibly labeled as candidate output and shall identify the information used to produce them.

NFR-07 — Usability: In a guided test, a student should be able to submit a basic report in five minutes or less, and a trained reviewer should be able to correct and route it in three minutes or less.

NFR-08 — Response time: For a sample report with one photo and a short description, candidate processing should appear within ten seconds under normal prototype conditions. A delay must show progress rather than imply completion.

NFR-09 — Reliability: If AI processing or upload fails, the system shall preserve the report, show an error or needs-information status, and provide a manual-review path.

NFR-10 — Accessibility: The form and status view shall support keyboard navigation, readable contrast, text alternatives for images, and clear error labels.

NFR-11 — Data minimization: The system shall request only information needed for routing, safety review, ownership, or recovery and shall allow unknown values.

NFR-12 — Maintainability: Campus rules, routing mappings, approved AI capabilities, prompts, and validation tests shall be versioned and reviewable.

NFR-13 — Official guidance availability: If an official source cannot be reached or its date is unknown, the interface shall label the guidance as needing verification and provide a human contact path.

NFR-14 — Separation of responsibilities: Crime, emergency, accessibility, and battery-safety reports shall remain distinguishable from routine parking or storage complaints.

6. Solution Architecture Diagram

[Diagram: Solution Architecture]

Primary architecture: human-in-the-loop workflow architecture. Supporting patterns: a source registry for official guidance, a report/evidence repository, and an append-only audit history. The architecture is not a fully autonomous agent system because the problem requires retained human authority and traceable decisions.

The main components are Student Guidance and Intake, Policy and Location Registry, Report and Evidence Store, AI Assistance Service, Review and Routing Workspace, Status and Notification Service, Audit Log, and Urgent Escalation Control. External dependencies are official FAU policy pages and human-owned queues or contact channels. Arrows show information movement; control points show where the system must stop and wait for an authorized person.

7. Solution Design

Architecture responsibilities and interfaces

Student Guidance and Intake collects a student’s device type, location, concern, description, optional details, photo, and acknowledgment. It returns source-linked guidance or a saved report with an ID and submitted status. It does not make crime or safety decisions.

Policy and Location Registry stores official source links, topics, locations, verification status, effective dates, and last review dates. It returns guidance with its source and verification label. It does not claim that a location has space unless current capacity is verified.

Report and Evidence Store preserves the original report, attachments, unknown values, sources, and status. AI suggestions and human corrections are saved separately so the original submission is not overwritten.

AI Assistance Service receives only the information needed for its approved tasks. It returns a candidate category, extracted details, missing information, urgency indicators, and a draft summary. Each candidate records its input, model or prompt version, and timestamp. It cannot contact police, approve exceptions, certify safety, or close reports.

Review and Routing Workspace shows the original report, source references, and AI candidate together. An authorized reviewer can accept, correct, reject, or defer the candidate, request more information, choose a destination, and record the reason. An official route is not committed until review is complete.

Status and Notification Service tracks submitted, needs information, under review, routed, awaiting response, resolved, and closed. Each change records the actor, time, explanation, and allowed transition. Prototype notifications remain sample status messages, not emergency or police notifications.

Audit Log records the original values, AI suggestion, reviewer action, routing decision, status changes, sources, actors, and timestamps. This lets a reviewer see what the system suggested and what a person decided.

Urgent Escalation Control looks for fire, smoke, immediate danger, blocked accessible exits, and possible crime. It flags the report for human review and displays the official contact path. It does not decide that an emergency, crime, or unsafe battery exists.

Information structures

Report: report_id, submitter_id or sample user ID, device_type, make, model, color, serial_number_or_unknown, distinguishing_marks, location, concern_category, description, attachment_ids, source_reference_ids, created_at, current_status, assigned_queue, next_action, and consent/data-use state.

AI candidate: candidate_id, report_id, candidate_category, extracted_fields, missing_information, urgency_flag, draft_summary, model_version, prompt_version, input_reference, created_at, and candidate_status.

Review decision: decision_id, report_id, candidate_id, reviewer_id, decision_type, corrected_values, destination, reason, next_action, created_at, and resulting_status.

Source reference: source_id, title, URL, publisher, topic, applicable location, verification_state, effective_date if known, last_checked, and notes.

Audit event: event_id, report_id, actor_type, actor_id, event_type, prior_value, new_value, source_reference, explanation, and timestamp.

Processing rules and control logic

1. Save the report before sending it to AI. If AI fails, the saved report remains available for manual review.
2. Treat empty information and unknown information differently. The user may mark a field unknown; the system must not fill it with a guess.
3. Preserve the original report. Corrections create new review or audit records.
4. Label every AI-generated field as candidate until accepted or changed by a reviewer.
5. If an urgent indicator is present, create an urgent human-review flag and show the official channel. Do not use wording that certifies a condition or proves a crime.
6. Do not commit an official destination until a reviewer approves it.
7. Do not claim a storage location has available capacity unless the source is current and capacity is verified.
8. Permit a reviewer to reject an AI candidate and route manually.
9. If an official source is stale, unavailable, or undated, label the guidance as needing verification.
10. A report cannot be closed without a recorded outcome or explanation.

Error and exception handling

If a photo upload fails, preserve the text report, show the failure, and let the user retry or continue without the photo. If the AI service times out, keep the report in submitted or needs-information status and expose a manual-review option. If a source page is unavailable, do not display it as current official guidance; show a verification warning and a contact path. If routing is ambiguous, place the report in a general human-review queue rather than guessing. If a reviewer lacks permission, deny the action and log the attempt. If a report includes private data in a prototype environment, remove or replace it before storage in the public project.

Architecture alternatives considered

A fully autonomous agent was rejected because it would make it too easy for an unverified classification to become an official action. A simple FAQ chatbot was rejected because it would not preserve incident evidence, review status, corrections, routing, or outcomes. A centralized enterprise platform was outside the bounded prototype scope and would require access to real campus records that are not available. The selected workflow architecture provides enough structure for the Final Project without pretending to solve every campus mobility problem.

8. Implementation Guidelines

8.1 Recommended implementation order

1. Create sample data and define the report, source, candidate, review, status, and audit structures.
2. Build the student guidance and intake form with clear unknown values and privacy warnings.
3. Build the report and evidence store and confirm that the original submission is preserved.
4. Add the policy/source registry with source URLs, verification state, and effective-date fields.
5. Implement deterministic category and routing rules for the supported sample concerns.
6. Add the AI assistance service behind a narrow interface that returns only approved candidate fields.
7. Build the review workspace and human approval gate.
8. Add status transitions, urgent flags, error handling, and audit events.
9. Test the vertical slice with storage, theft, unsafe charging, and blocked-access examples.
10. Document limitations and prepare a demonstration that shows both a normal report and a rejected or corrected AI candidate.

8.2 Implementation Process

Implementation followed a vertical-slice order: define sample report and audit structures; build intake and persistence; add bounded candidate assistance; add the human review and routing gate; add urgent flags and prohibited-action boundaries; write tests for normal and exception paths; then document setup, limitations, and evidence. The implementation uses deterministic sample logic so the behavior is inspectable and reproducible without an external model or secret credential.

8.3 Validation Evidence

The verified local commands are `python3 -m unittest discover -s tests -v` and `python3 app.py`. The test suite contains four passing tests covering human review before routing, preservation of an original candidate after correction, urgent charging review, and the absence of an automatic route before candidate processing. The demonstration shows a sample storage report moving from saved intake to candidate output, human review, approved routing, and audit history. It then shows an urgent charging report receiving an urgent human-review flag without a committed route. It also displays the explicit boundaries against police contact, battery certification, and storage-capacity guarantees.

8.4 Validation priorities and evidence

The first priority is the human-review control: a candidate must not become an official route without reviewer action. The next priorities are preservation of the original report, correct handling of missing information, urgent escalation without automated conclusions, source traceability, and failure recovery. Evidence should include screenshots or logs of sample submissions, candidate output, reviewer correction, status transitions, audit history, negative tests for prohibited actions, and a source-verification example.

The Final Project prototype should test at least these cases:

- Storage concern: source-linked guidance, location, missing details, and housing/facilities routing.
- Theft report: device details, evidence, missing information, human review, and official police-contact guidance without suspect identification.
- Unsafe charging concern: urgent human-review flag and official safety guidance without battery certification.
- Blocked accessible path: location/evidence capture and facilities/accessibility review without an automated accommodation decision.
- AI failure: preserved report and manual-review path.
- Incorrect AI candidate: reviewer correction preserved alongside the original candidate.

8.3 AI-assisted development boundaries

AI may help draft code, schemas, test cases, interface text, and documentation. Every generated change must be reviewed against the requirements and tested with sample data. AI must not be treated as a source of official FAU policy, legal advice, emergency instructions, or battery-safety certification. The developer remains responsible for choosing the architecture, checking source links, reviewing code, rejecting unsafe suggestions, and recording what was changed or verified.

8.4 Requirements traceability and handoff

FR-01 through FR-04 map to Student Guidance and Intake, Policy and Location Registry, and Report and Evidence Store. FR-05 and FR-06 map to AI Assistance Service and Review and Routing Workspace. FR-07 and FR-09 map to Review and Routing Workspace and Status Service. FR-08 and FR-11 map to Urgent Escalation Control, Review Workspace, and the human-authority gate. FR-10 and FR-12 map to Report Store, Audit Log, and Review Workspace.

NFR-01 through NFR-03 map to data minimization, access control, protected storage, and privacy handling. NFR-04 and NFR-06 map to the candidate schema and Audit Log. NFR-05 and NFR-14 map to the review gate and urgent-control rules. NFR-07 through NFR-10 map to interface design, response handling, testing, and accessibility checks. NFR-11 through NFR-13 map to field design, versioned configuration, and source verification.

The Final Project handoff is one demonstrable vertical slice, not a campus-wide deployment. The prototype should show a report moving from intake to saved record, candidate processing, human review, approved route, status update, and audit history. It should also show at least one failure path and one prohibited-action test.

AI-Assisted Development and Validation Record

For this report, GenAI was used to organize the Assignment 1 baseline into candidate component boundaries, information structures, interface responsibilities, controls, validation questions, and implementation order. The final decisions were limited by the Assignment 1 evidence and the stated prototype scope. The report does not claim interviews, live campus data, current storage capacity, or official approval of the proposed workflow. Those items remain discovery or validation work for the Final Project.

9. How the System Works

The workflow begins when a student requests policy guidance or submits a sample e-bike or e-scooter concern. Student Guidance and Intake collects the device type, location, concern, description, optional identifying details, and evidence. The Report and Evidence Store saves the original report before any candidate processing occurs.

The bounded assistance service then proposes a category, extracts relevant details, identifies missing information, flags possible urgency, and drafts a staff summary. This output is labeled as a candidate. It cannot route the report, contact police, certify a battery, identify a suspect, approve an exception, or close the report.

The Review and Routing Workspace shows the original report and candidate together. An authorized human reviewer can accept, correct, reject, or defer the candidate, request more information, choose the appropriate destination, and record the reason. Only after this review does the system commit a route and status update. The Audit Log preserves the candidate, reviewer decision, status changes, source references, and timestamps. Urgent indicators go to human escalation rather than an automated safety or legal conclusion.

The resulting vertical slice is: intake → saved report → candidate assistance → human review → approved route or manual follow-up → status and audit history.

10. Final Project Vertical Slice

The implemented prototype is intentionally bounded to one end-to-end workflow. A sample student submits an e-bike or e-scooter concern with a location and description. The report is saved before candidate processing. Bounded assistance proposes a category, missing-information list, urgency indicator, and draft summary. The candidate remains labeled as pending human review. An authorized reviewer then approves or corrects the category and commits a destination. The report preserves the original candidate, human decision, status, and audit events.

The prototype does not connect to live FAU systems, official police channels, real student records, real storage inventory, or emergency services. It does not identify suspects, certify batteries, approve policy exceptions, or guarantee storage capacity. All demonstration values are sample data.

9.1 Implemented Files

- `ev_policies.py` — report model, bounded candidate assistant, status handling, review gate, routing, and audit events.
- `app.py` — reproducible command-line demonstration of intake, candidate processing, and human-approved routing.
- `tests/test_ev_policies.py` — four tests covering review gating, candidate preservation, urgent charging review, and no automatic route before processing.
- `diagrams/vertical-slice.mmd` — architecture and behavior flow showing candidate assistance, human review, urgent escalation, and audit history.
- `README.md` — setup, run, test, privacy, evidence limits, and project boundaries.

9.2 Verification Evidence

The verified test command was `python3 -m unittest discover -s tests -v`. It ran four tests and returned `OK`. The verified demonstration command was `python3 app.py`. It showed a saved report entering `under review`, candidate output marked `pending human review`, a human reviewer approving the route, a final `routed` status, and three audit events. The demonstration explicitly states that the prototype does not contact police, certify battery safety, or guarantee storage capacity.

9.3 Final Project Evidence Limits

The prototype demonstrates software behavior with sample data. It does not prove that every FAU office uses the proposed routing map, that storage capacity is currently available, or that the public article measures campus-wide demand. Those claims require permission-based stakeholder validation and current official-source review. The next validation step is to compare the sample workflow with one or two FAU device owners and, if available, a responsible housing, parking, facilities, or safety representative.

Sources

[1] UPress, “No scooters indoors: FAU’s new policy frustrates students,” 2025. https://upressonline.com/2025/03/no-scooters-indoors-faus-new-policy-frustrates-students

[2] National Fire Protection Association, “E-Bike and E-Scooter Safety.” https://www.nfpa.org/education-and-research/energy-transition/ebikes

[3] U.S. Consumer Product Safety Commission, “Micromobility Information Center.” https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Micromobility-Information-Center

[4] Florida Atlantic University Parking and Transportation Services. https://www.fau.edu/parking/
