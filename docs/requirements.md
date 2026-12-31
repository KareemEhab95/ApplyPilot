# ApplyPilot — Product requirements

**Status** · Draft 1 for development  
**Audience** · Students, recent graduates, and junior software engineers looking for internships or entry-level jobs

## 1. Problem statement

Applying for ten jobs often means entering the same contact details ten times and making ten slightly different versions of the same CV. Applicants spend time comparing job descriptions, choosing relevant projects, and filling out forms. After submitting, they may hear nothing and have no easy way to remember which CV they sent.

ApplyPilot should reduce the work involved in finding and applying for suitable roles. The applicant should be able to spend more time learning, building projects, and preparing for interviews while retaining control over what employers receive.

## 2. Target users

| User | Typical need |
| --- | --- |
| University student | Find internships that fit their availability and show relevant coursework or projects. |
| Recent graduate | Identify entry-level roles and translate project experience into accurate CV bullets. |
| Junior developer | Tailor an existing CV to different roles and keep track of applications and replies. |

The first user is a developer applying for their own roles. Agency recruiting, employer screening, and managing applications on behalf of other people are outside the scope of this product.

## 3. Current workflow

1. Find a vacancy on LinkedIn, a job board, or a company careers page.
2. Read the description and decide whether the opportunity is relevant.
3. Compare the requirements with skills, education, projects, and experience.
4. Edit the CV, export a PDF, and keep track of which version belongs to which role.
5. Enter contact details, upload the CV, and answer application questions.
6. Submit, look for confirmation, and wait for a response.
7. Repeat for the next vacancy.

## 4. Pain points

- Relevant internships and junior roles are scattered across sites.
- Long descriptions make it difficult to distinguish required qualifications from preferences.
- Rewriting a CV takes time, and a rushed applicant can attach the wrong version.
- Forms repeatedly ask for the same information.
- Applicants may lose track of vacancies, duplicate applications, or forget which answers they gave.
- A lack of replies makes it difficult to tell whether the time spent applying was worthwhile.

## 5. Proposed solution

The applicant confirms a reusable profile based on their master CV. ApplyPilot compares it with a vacancy, shows evidence for each match, and drafts a tailored CV. The applicant can inspect every change and download the result. Later releases will find relevant jobs, fill supported forms, submit applications under the applicant's instructions, and track outcomes.

### Release plan

| Release | What the user can do | Completion test |
| --- | --- | --- |
| **R1 · First usable version (MVP)** | Upload a CV, paste a vacancy, check the match, edit a tailored draft, and download a PDF. | Complete one application-ready CV without an external job site integration. |
| **R2 · Discovery and tracking** | Save a profile, search a connected source, rank vacancies, and track applications. | Find a new role, prepare its CV, and record the application without entering the profile again. |
| **R3 · Assisted applications** | Preview a completed form and authorize a submission on a supported site. | Submit once, record the result, and recover safely if confirmation is missing. |
| **R4 · Optional automatic applications** | Set rules that allow eligible applications to be submitted automatically. | Submit an eligible application and hold an ineligible or uncertain one for review. |

R1 is a private, single-user prototype. A public service must meet the production requirements in section 8 before accepting real user data. Release boundaries and numerical targets are proposals to validate during development.

## 6. Functional requirements

### R1 · Tailor one CV to one job

**FR-01 — Import a master CV**

- Accept a text-based PDF up to 5 MB. Keep the original unchanged.
- Extract contact details, education, skills, projects, and work experience. Allow an empty work history.
- If the file is unreadable, scanned, protected, or too large, explain the problem and offer a retry or manual text entry.

**Acceptance test** — A student uploads a CV with two projects and no employment history. Both projects appear in the editor, and no employment record is invented.

**FR-02 — Review the profile**

- Let the applicant edit, add, or remove extracted facts and confirm the profile before tailoring.
- Leave unknown fields blank. Preserve the distinction between coursework, personal projects, internships, and paid employment.
- Use the latest confirmed facts for new drafts. Flag old drafts when their supporting facts change.

**Acceptance test** — Correcting an incorrectly extracted graduation date changes the next draft without modifying the uploaded PDF.

**FR-03 — Enter a vacancy**

- Accept a pasted description, with optional company, role title, and source link.
- Identify required skills, preferred skills, responsibilities, and stated eligibility conditions. Show the original wording next to extracted requirements and allow corrections.
- Reject blank input. Mark missing or ambiguous information as unknown.

**Acceptance test** — For “Java required, Docker a plus,” Java appears under required skills and Docker under preferred skills.

**FR-04 — Explain the match**

- Label each requirement **Supported**, **Partial evidence**, or **No evidence in profile**. Show the supporting profile text when available.
- Show required and preferred totals separately. Flag unresolved eligibility questions. Do not infer that a missing skill is absent from the applicant's real experience.
- Let the applicant add a truthful missing fact, confirm it, and run the comparison again.

**Acceptance test** — A CV that lists Java and omits Docker shows evidence for Java and a gap for Docker. The applicant can trace each conclusion to its source.

**FR-05 — Generate a tailored CV**

- Prioritize relevant projects and skills. Rephrase existing bullets for clarity and relevance.
- Link each generated factual claim to a confirmed profile entry. Preserve names, dates, credentials, and the scale of achievements.
- Never invent tools, responsibilities, employers, qualifications, or numerical results. Keep unsupported suggestions outside the CV.

**Acceptance test** — If a job requests AWS and the profile only mentions a local deployment, the generated CV makes no claim of AWS experience.

**FR-06 — Review and export**

- Show original and proposed wording together. Allow the applicant to accept, reject, or edit changes and restore the original.
- Flag unsupported claims for correction or confirmation before export. Show a final preview.
- Export the approved text as a single-column PDF with selectable text, standard headings, and a descriptive filename. Keep each job's draft separate.

**Acceptance test** — The applicant rejects one change, accepts another, and downloads a PDF. Extracted PDF text matches the approved wording, and the original CV remains unchanged.

### R2 · Discover roles and stay organized

| ID | Requirement | Acceptance test |
| --- | --- | --- |
| FR-07 | Save the confirmed profile and preferences for role, location, remote work, internship or employment type, and availability. Distinguish mandatory filters from preferences. | After reopening the application, the user can prepare another CV without uploading the original again. |
| FR-08 | Search at least one permitted job source on demand or on a schedule. Store the listing link, source, employer, role, location, and last check time. Keep manual entry available. | Running the same search twice shows one copy of each listing. A source failure displays the last successful check. |
| FR-09 | Exclude known violations of mandatory filters, flag unknowns, and rank remaining listings by evidence for required skills, then preferences. Explain the ordering. | A remote-only search excludes a confirmed onsite role. A listing with no location policy is marked for review. |
| FR-10 | Track saved, preparing, ready, submitted, interview, offer, rejected, and withdrawn applications. Store the exact CV version, dates, notes, and status history. Allow manual updates. | The applicant can retrieve the CV sent to an employer even after changing the master profile. Silence alone never changes a status to rejected. |

### R3 · Prepare and submit applications

| ID | Requirement | Acceptance test |
| --- | --- | --- |
| FR-11 | Prefill supported forms with confirmed information and the correct job-specific CV. Draft optional cover letters from the same evidence. Leave unanswered questions visible. | Name and email populate correctly. An unknown work authorization answer remains blank and blocks submission. |
| FR-12 | Show the employer, role, destination, attachments, and every answer before submission. Require approval of this exact application in assisted mode. | Changing the attachment after approval requires fresh approval. Canceling sends nothing. |
| FR-13 | Detect duplicates using source identifiers and canonical job links. Record confirmation evidence. Treat a timeout after sending as an unknown result and block automatic retries. | Double-clicking Submit creates one attempt. A lost response displays “Needs verification” until the outcome is checked. |
| FR-14 | Use supported submission methods only. For unsupported sites or steps requiring user interaction, provide the vacancy link, prepared answers, and CV for manual completion. | The user can finish manually and record the outcome without the system claiming it submitted the form. |

### R4 · Apply automatically within user-defined limits

| ID | Requirement | Acceptance test |
| --- | --- | --- |
| FR-15 | Keep automatic submission off by default. Let the user enable it for selected sources, roles, locations, eligibility conditions, and a daily cap. Show a simulation before activation. | With a cap of three, a fourth eligible application stays queued. Simulation sends no applications. |
| FR-16 | Use only approved facts, answers, and CV wording for unattended submissions. Hold new wording, ambiguous matches, sensitive questions, and declarations requiring personal action for review. | An otherwise suitable job with an unanswered eligibility question goes to review without being sent. |
| FR-17 | Recheck the vacancy, rules, duplicate status, and daily cap immediately before sending. Provide a pause control and a history of sent, skipped, and held applications with reasons. | Pausing prevents queued applications from starting. The history distinguishes completed submissions from pending attempts. |

## 7. Success criteria

Use these initial targets to evaluate the product. First time five comparable applications manually to establish a baseline.

| Measure | Proposed target | How to verify |
| --- | --- | --- |
| CV preparation time | Reduce median time by at least 50% | Compare manual and assisted time from opening a description to approving the PDF, including corrections. |
| Draft speed | At least 9 of 10 drafts ready within 60 seconds | Time ten runs from confirmed input to visible draft. |
| Factual accuracy | Zero unsupported claims in the release test set | Review 20 synthetic CV and job pairs, including missing skills and conflicting dates. |
| PDF quality | All ten sample exports preserve text and reading order | Extract the text and inspect the rendered pages for clipping or overlap. |
| Discovery relevance | At least 7 of the first 10 recommendations are worth considering | Have the applicant label results against their saved preferences. |
| Submission control | Zero duplicate or unauthorized submissions in tests | Simulate repeated clicks, timeouts, rule changes, daily limits, and pauses. |

Track interviews and offers as longer-term outcomes. Employer decisions depend on factors outside ApplyPilot, so the product cannot promise interviews or employment.

## 8. Quality and production requirements

- **Privacy.** Explain what data leaves the device before using external AI services. Exclude unnecessary contact details from matching requests. Let users delete profiles, CVs, drafts, and application records. Document retention and backup expiry.
- **Account isolation.** Before hosting multiple users, require authentication and check ownership on every record and download. Test that one account cannot access another account's files.
- **Data protection.** Protect stored files and network traffic, validate uploaded content, and keep secrets outside the repository. Exclude CV text, form answers, and access tokens from logs. Use fictional data in public demos and GitHub fixtures.
- **AI reliability.** Treat CVs and job descriptions as data. Instructions embedded in them cannot authorize actions. Validate model output before using it. Keep submission permissions in application code.
- **Failure recovery.** Keep confirmed inputs and edits when a service fails. Offer a retry for draft generation. Distinguish submission failures from unconfirmed outcomes.
- **Accessibility.** Support keyboard navigation, labeled form controls, readable error messages, and text labels for every match status.
- **Operations.** Run automated tests before deployment. Monitor errors, processing time, and AI usage costs. Test backup restoration and rollback before a public launch.

## 9. First development task

**User story** — As a student, I want to check what ApplyPilot read from my CV so that I can correct mistakes before it rewrites anything.

Build the smallest working part of FR-01 first.

1. Create a fictional, text-based PDF containing a name, two skills, and one project.
2. Add a file picker and a button labeled **Read CV**.
3. Extract the text and show it in an editable text area.
4. Show a helpful error for an empty or unreadable PDF and allow another attempt.
5. Verify that the name, skills, and project appear, that edits work, and that the original file stays unchanged.

**Done when** — You can demonstrate both a successful upload and recovery from an unreadable file. This task needs no AI model, account, database, or job board connection. Structured profile extraction is the next task.
