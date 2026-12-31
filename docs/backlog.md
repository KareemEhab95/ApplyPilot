# ApplyPilot | Development backlog

**First demo** · Choose a fictional CV, see its text, correct a word, then recover from a file that cannot be read.

The [product requirements](requirements.md) describe what the product should do. This backlog puts that work in an order you can build and test. AP numbers are local issue labels. Each Sprint 1 heading and its checklist can be copied into a GitHub issue.

## How to break down a feature

Start with one thing a user should be able to demonstrate. Work backward from that result.

| Planning step | Example from ApplyPilot |
| --- | --- |
| Epic — a broad goal | Build a trustworthy profile from a CV. |
| User story — a reason to build it | As a student, I want to inspect the text extracted from my CV so I can catch mistakes before the AI uses it. |
| Issue — one change you can demonstrate | AP-01, read a text-based PDF and show its words. |
| Technical task — one implementation step | Extract the text from each page in order. |
| Acceptance test — evidence the change works | Select the sample PDF and press **Read CV**. Both project names appear in the same order as in the PDF. |

One requirement can take several issues. Reading words from a PDF and deciding which words describe a project are different problems. Separating them lets you see whether a missing project came from the PDF reader or the profile parser.

## Sprint 1 | Read and correct a CV

**Scope** · The first part of FR-01. Use fictional data and keep it in memory for this demo. The user can start over by reloading the page. Structured fields, persistence, accounts, and AI come later.

### AP-01 · Display text from a selected PDF

**User story** — As an applicant, I want to see the text ApplyPilot read so I can compare it with my CV.

**Tasks**

- [ ] Create one page with a labeled file picker, a **Read CV** button, and an area for extracted text.
- [ ] Keep the button disabled until the user selects a file. Show its filename.
- [ ] Read the selected PDF with a PDF library. Collect the text from each page in reading order.
- [ ] Display the result as plain text. Keep the original PDF untouched.
- [ ] Compare the displayed result with the [sample student CV](../backend/tests/fixtures/sample-student-cv.pdf).

**Acceptance test** — Given the sample file, when I press **Read CV**, I see Maya Chen, Java, SQL, Git, Campus Library, and Study Planner. Campus Library appears before Study Planner. Differences in line wrapping are acceptable.

### AP-02 · Correct the extracted text

**Depends on** AP-01

**User story** — As an applicant, I want to correct a reading error without changing my original file.

- [ ] Make the preview editable and label it **CV text**.
- [ ] Store the editable draft separately from the original extracted text.
- [ ] Add **Reset changes** and enable it only when the draft differs from the original.

**Acceptance test** — Change “Study Planner” to “Weekly Planner.” The edit appears in the draft. Reset restores “Study Planner.” Opening the PDF separately still shows “Study Planner.”

### AP-03 · Recover from a failed import

**Depends on** AP-02

**User story** — As an applicant, I want a clear way to continue when ApplyPilot cannot read my file.

- [ ] Check file type and the 5 MB limit before extraction. Handle damaged or protected files and PDFs with no readable text.
- [ ] Explain the failure and offer another file or manual text entry.
- [ ] Keep any existing draft when an import fails. Make clear which file failed.
- [ ] Test an invalid file followed by a valid file in the same session.

**Acceptance test** — Edit the draft, then try an unreadable PDF. The draft survives and an error identifies the failed import. I can paste text or retry without reloading. A successful retry clears the error.

### Sprint review

Run all three acceptance tests. Record what passed and what still fails. Include a short local setup command in the README once the stack is chosen. Use only fictional data in screenshots and commits.

## Remaining work for the first release

These are proposed sprint goals. Revisit the size of each sprint after the first demo.

| Sprint | Issue | User outcome | Requirement |
| --- | --- | --- | --- |
| 2 · Confirm a profile | AP-04 | I can see extracted education, skills, projects, and experience in separate fields. A student with no jobs has an empty work history. | FR-01 |
| 2 · Confirm a profile | AP-05 | I can correct and confirm facts. Changes flag old drafts for review. | FR-02 |
| 3 · Understand one vacancy | AP-06 | I can paste a description and correct the required and preferred qualifications. | FR-03 |
| 3 · Understand one vacancy | AP-07 | I can see which qualifications my profile supports, with evidence for each result. | FR-04 |
| 4 · Tailor and export | AP-08 | I can trace proposed CV wording to facts I confirmed. | FR-05 |
| 4 · Tailor and export | AP-09 | I can compare, edit, accept, or reject a change before approving the final draft. | FR-06 |
| 4 · Tailor and export | AP-10 | I can download a readable PDF that matches the approved draft for this job. | FR-06 |

**First release demo** — Use the student CV and a fictional vacancy that says “Java required, Docker preferred.” Confirm that the match cites Java, identifies missing evidence for Docker, and exports a CV that never claims Docker experience.

## Later epics

| Release | Epic | Requirements | Demonstration |
| --- | --- | --- | --- |
| R2 | Find and track vacancies | FR-07, FR-08, FR-09, FR-10 | Save preferences, find a relevant vacancy without duplicates, and retrieve the exact CV used. |
| R3 | Assist with applications | FR-11, FR-12, FR-13, FR-14 | Review a completed test form, approve it once, and handle a missing confirmation without submitting twice. |
| R4 | Apply under user-defined rules | FR-15, FR-16, FR-17 | Simulate a daily cap, a missing answer, and a pause before enabling automatic submission. |

Before a public release, verify the privacy, access control, reliability, accessibility, and operational requirements in section 8 of the product requirements.

## Practice | Break down AP-06

Take five minutes to write a smaller issue for the first part of AP-06. Assume the applicant can paste a job description, but there is no AI service yet. Decide what the applicant can usefully do at this stage.

- **User story** — As a … I want … so that …
- **Input** — What does the user provide?
- **Tasks** — What three small changes would you implement in order?
- **Acceptance test** — Given … when … then …
- **Edge case** — What should happen if the input contains only spaces?
