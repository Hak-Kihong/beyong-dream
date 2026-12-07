# 14 · Testing and Quality Assurance Checklist

This document has two parts. **Part 1** lists issues found while cross-checking the YAML: behaviour that is unclear, incomplete or inconsistent, which HR and IT must decide on before recording. **Part 2** is the checklist that every video must pass before it is published.

Severity: 🔴 **Blocker** (affects what a video can show) · 🟠 **High** (could mislead users; the scripts work around it) · 🟡 **Medium** · ⚪ **Low**.

---

## Part 1: QA findings from the YAML cross-check

| ID | Sev. | Area | Finding (with source lines) | Impact on training | How the toolkit handles it | Owner action |
|---|---|---|---|---|---|---|
| F-01 | 🔴 | Rating | The "Submit all team ratings?" overlay (`conRHConfirmOverlay`, L21669) is shown only when `varRHConfirm` is true, and **nothing in the YAML sets it to true**. Its list `galRHReview` and the "Review" page (`varRHPage = "Review"`, L18977) **do not exist**. Managers cannot move ratings from Saved to Submitted (`'Start Sending'`) in the app. | No video can show final rating submission | M05 and H01 describe Saved → Submitted without showing a button. Recording notes forbid showing it | IT: restore the Review Team Ratings page, or confirm the official finalisation process |
| F-02 | 🟠 | Rating | Year logic is inconsistent. A new rating stores `RatingYear = current year − 1` from January to April (L21618), but My Team Rating status uses the **Created** date's calendar year, My Rating filters on **RatingYear**, and the badge shows **Year(Created)** (L19249). New ratings are only allowed when the selected FY = **current calendar year**. | The FY shown can differ between manager and employee views early in the year | Scripts say "current year" and avoid naming the fiscal-year rules | HR and IT: confirm the FY definition and align the formulas |
| F-03 | 🟠 | Assessments | End-year acknowledgement: the label "Comment on acknowledgement *" is hidden for end-year (L25371), but the text box still shows, and the end-year Patch saves **only** "Acknowledged". The comment is discarded (L25426). The text box also defaults to the end-year record's comment for both phases (L25384). | Employees may type a comment that is lost | E06 shows end-year acknowledgement without the comment. H01 states this | IT: save the comment or hide the box |
| F-04 | 🟠 | Manager Approval | The End-Year Review panel reads columns `Mid_x002d_YearAssessment_x0028_S/L` from the **End-Year** list (L23324 onward), while the employee side uses `'End-Year Assessment (Self Employee)'`. The End-Year "View" pop-up (`ovKPMAEYView`, L26198) is titled End-Year but also shows these mid-year-named fields. This works only if the End-Year list was cloned from the Mid-Year list (same internal names). | Managers might see blank self-assessments | M04 tells the recorder to verify the pop-up in the test environment | IT: confirm the internal column names in the End-Year list |
| F-05 | 🟠 | KPI Setting | Drafts (`colKPIDraft`) are an in-memory collection with no `SaveData`. The text "Drafts are kept on this device until you submit" (L24772, L17940) is inaccurate: closing or refreshing the app loses the drafts. | Employees may lose work | E02 and T01 tell users to submit in the same session | IT: add SaveData/LoadData or change the wording |
| F-06 | 🟡 | KPI Setting | Editing a submitted KPI (**Save & resubmit**) sets it to Pending but **sends no email** to the manager (L24575). Only the initial **Submit to manager** emails the manager. | Managers may not notice resubmissions | E03 tells employees to tell their manager | IT: optional notification |
| F-07 | 🟡 | Weights | The employee can submit below 100% (warning only). Single **✓ Approve** does not check the weight. **Approve all pending** requires exactly 100% (L22817). | Inconsistent rule | Explained in E02, M02 and T01 | HR: confirm the policy |
| F-08 | 🟡 | Manager Approval | Per-KPI manager **Add/Edit** is visible at mid-year only after the employee's **overall** submission (L23970), but at end-year as soon as the employee has a **per-KPI** self-comment (L23324). | Managers may start the end-year review early | M04 tells managers to wait for **To review** | IT: align the conditions |
| F-09 | ⚪ | Manager Approval | The status sentence says "select **Complete review**" (L23016, L23580) but the button is "**✓  Submit review**". | Wording mismatch | Narration uses "Submit review" | IT: align the text |
| F-10 | 🟡 | Manager Approval | After a single **Reject**, the comment box is not reset (the bulk actions do reset it) (L22708). | The same comment could be sent with another rejection | M02 scene "clear the box" | IT: add Reset(txtMAKPIComment) |
| F-11 | 🟡 | All | Records are matched by **display name** (`'Employee Full Name'.DisplayName = User().FullName` and `E.displayName`; ratings by `'Employee Name (Text)'`). Two people with the same name, or a name change, will mix or hide data. | Data can appear missing | T01 Q1 mentions contacting HR | IT: match by email or claims |
| F-12 | ⚪ | Rating | The rate panel button is labelled **Submit rating**, but it saves a **Saved**, editable rating ("Rating saved successfully!") (L21556). | Users may think it has been sent to HR | M05 narration: "select Submit rating to save it" | IT: rename to "Save rating" |
| F-13 | ⚪ | Rating | My Team Rating "Completed" counts Saved + Submitted. The caption "saved rating(s) waiting to be submitted" (L19764) is static text with no number. | Progress may be overstated | M05 says "how many you've rated" | IT: optional |
| F-14 | 🟠 | HR | There is no organisation-wide KPI or assessment completion view. The HR shared mailbox sees Manager Approval, but only **its own** direct reports (L21994). Rating Analytics covers final ratings only. | HR cannot monitor completion in the app | H03 states the limits explicitly | HR and IT: decide on a reporting approach |
| F-15 | ⚪ | Assessments | The employee's overall comment and acknowledgement are patched onto **all** rows, including Pending KPIs (L18315, L25426). The % completed counts only Approved KPIs. | None visible | — | Information only |
| F-16 | ⚪ | KPI Setting | Approved KPIs cannot be edited by the employee, and managers cannot revoke an approval. | A change process is needed outside the app | E03 and T01 say "ask your manager or HR" | HR: define the change process |
| F-17 | ⚪ | Search | KPI search (`StartsWith` on the title) and Analytics search (`StartsWith` on the name) only match the **beginning** of the text. The team searches use "contains". | Users may think search is broken | E03 and H02 say "beginning of the title/name" | — |
| F-18 | ⚪ | Rating | Access to Rating Analytics is a hard-coded list of 18 email addresses (L19015). The HR rating exceptions are also hard-coded (L20225, L20579). | Maintenance risk | H02 says "approved list" | IT: move to a security group |
| F-19 | 🟠 | Assessments | The app never **creates** Mid-Year or End-Year assessment rows. It only reads and updates them. They must be created outside the app (for example by a flow when KPIs are approved). | Without them, employees see "There are no approved KPIs in the mid-year assessment…" | E04 prerequisites; H01 narration | IT: document the process; check it in the test environment |
| F-20 | ⚪ | KPI Setting | The KPI year on new KPIs is always the current calendar year (L24364). KPIs for next year cannot be prepared in December. | Timing constraint | — | HR: plan the KPI-setting window |
| F-21 | ⚪ | Navigation | The Manager Approval and Rating year lists differ: Manager Approval offers All / −2 / −1 / current, while Rating offers −1 / current / +1. | Minor inconsistency | Scripts say "check the year" | — |

### Features in the brief that are **not** in the YAML (excluded from all scripts)
- A per-KPI numeric rating or achievement score (assessments are free text; the only score is the overall 5-point rating).
- Manager editing of employee KPIs; undoing an approval.
- Deadlines, reminders or escalations enforced by the app.
- An HR completion dashboard for KPIs and assessments.
- IDP and Career Profile (out of scope, and hidden from the menu in this build).

---

## Part 2: Per-video QA checklist (copy for every video)

**Video ID:** ____ **Version:** ____ **Reviewer:** ____ **Date:** ____

### A. Accuracy against the app (cross-check with 02–04)
- ☐ The navigation sequence matches the real app: menu → tab → button, with the exact labels.
- ☐ Every button, field, message and status text on screen matches the narration word for word.
- ☐ Only features that exist in the YAML are shown. Nothing from the "not supported" list appears.
- ☐ Role is correct: an employee video uses an employee account; a manager-only screen appears only in manager or HR videos.
- ☐ Conditional visibility is shown correctly (for example Edit only on Pending/Rejected; Acknowledge only after the manager review; Add rating only for the current year).
- ☐ Disabled states are explained where they appear (Submit to manager without drafts; Submit assessment before all comments are done; Submit review before all KPI comments are done).
- ☐ Submission requirements are stated (required fields, 100% weight, a comment for every KPI, a rejection comment, the mid-year acknowledgement comment).
- ☐ Approval and acknowledgement stages are in the correct order: Pending → Approved/Rejected; Self-assessment → Manager review → Acknowledgement; Saved → Submitted.
- ☐ Emails are described only where the app sends them (see 01 §5).
- ☐ Relevant QA flags (Part 1) are handled as written in the storyboard.

### B. Data and privacy
- ☐ Recorded in the training environment with demo accounts only.
- ☐ No real employee names, photos, emails, ratings or comments are visible (check the header, team lists, Outlook and the Analytics list).
- ☐ No production submissions or approvals were triggered during recording.

### C. Production quality
- ☐ 1920 × 1080, 16:9, sharp text, no browser chrome.
- ☐ Opening, step indicators, highlights, callouts, captions and closing follow 12 · Branding.
- ☐ Zoom ≤ 150%, smooth easing, and the cursor is visible with its halo.
- ☐ The narration matches the approved script (09). The pace allows the viewer to follow, and pauses are held on messages.
- ☐ Captions are accurate, ≤ 2 lines × 42 characters, and synced within 0.2 s.
- ☐ Audio at −16 LUFS, with no clipping and no music under instructions.
- ☐ The duration is within ±15% of the storyboard.

### D. Learning design
- ☐ Learning objectives (05–07) are all covered.
- ☐ The "why" and "what happens next" are explained for every submit, approve or acknowledge action.
- ☐ Common mistakes are mentioned.
- ☐ The closing message and next-video pointer are correct.

### E. Sign-off
| Role | Name | Decision | Date |
|---|---|---|---|
| HR content owner | | ☐ Approved ☐ Changes | |
| IT / app owner (accuracy) | | ☐ Approved ☐ Changes | |
| Production lead | | ☐ Approved ☐ Changes | |

---

## Part 3: Regression check when the app changes
Re-run this whenever a new YAML version is released:
1. Diff the new YAML against this version for the controls listed in 01 §6 (inventory) and Part 1 (line references).
2. For every changed control, find the affected scenes (search `source/videos-*.yaml` for the label).
3. Update the YAML scenes, run `python3 source/build.py`, and re-record only the affected scenes.
4. Close or re-grade QA findings that the change fixes (F-01 to F-21).
