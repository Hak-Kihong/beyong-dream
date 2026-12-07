# 01 · Performance Management Overview

**Product:** Your HR Partner · **Module:** Performance Management
**Scope of this toolkit:** KPI Setting · Rating · Manager Approval (IDP and Career Profile are out of scope)
**Source analysed:** the full Power Apps YAML export (`EmployeeProfile Screen`, 26,485 lines). Every behaviour in this toolkit is traced to a control in that file. Line numbers are shown as `L12345`.

---

## 1. How the app is organised

All three modules live on a single Power Apps screen (`EmployeeProfile Screen`). A left-hand menu (`Gallery18_1`, L255) switches the main area between modules. On narrow screens (under 1000 px wide) the menu becomes a row of short labels at the top.

| Menu item (wide / narrow label) | Shown to | What it contains |
|---|---|---|
| **KPI Setting** / KPI | Everyone | Three tabs: **My KPIs**, **Mid-Year Assessment**, **End-Year Assessment** |
| **Rating** / Rating | Everyone | Tabs: **★ My Rating**, **👥 My Team Rating**, **🏢 Team Structure**, **📊 Rating Analytics** (restricted) |
| **Manager Approval** / Approval | Only people who have at least one direct report in Microsoft 365, **or** the HR shared mailbox account | Tabs: **Team KPI Setting**, **Mid-Year Review**, **End-Year Review** |

> **Important mapping for trainers.** In the app, the employee **Mid-Year and End-Year self-assessments are under KPI Setting**, not under the Rating menu. The **Rating** menu is the overall **performance rating** (a 5-point scale given by the manager). This toolkit's *Rating Feature Guide* covers both, and always gives the real navigation path.

IDP (menu ID 1) and Career Profile (menu ID 5) are filtered out of the menu in this build (`ID <> 1 && ID <> 5`, L268–270), so they never appear on screen while recording.

### Header (always visible)
- Company logo (selecting it navigates to `Main Respond Screen`, which is outside this toolkit).
- Greeting: "Good morning / Good afternoon / Good evening, *<last name>*".
- The signed-in user's photo, full name and job title.

---

## 2. The end-to-end performance cycle

```mermaid
flowchart LR
  A[Employee adds KPIs to draft] --> B[Employee: Submit to manager]
  B -->|status Pending + email to manager| C{Manager: Team KPI Setting}
  C -->|Approve| D[KPI Approved]
  C -->|Reject + comment + email| E[KPI Rejected]
  E -->|Employee edits: Save & resubmit| B2[Pending again]
  B2 --> C
  D --> F[Mid-Year: employee comments on each approved KPI + overall comment]
  F -->|Submit assessment + email to manager| G[Manager: Mid-Year Review — comment per KPI + overall review]
  G -->|Submit review + email to employee| H[Employee: Acknowledge mid-year feedback]
  H --> I[End-Year: same three steps]
  I --> J[Manager: My Team Rating — select 1 of 5 ratings — Saved]
  J --> K[Rating Submitted / finalised]
  K --> L[Employee: My Rating shows finalised rating]
  K --> M[HR: Rating Analytics — distribution vs target]
```

| Stage | Who | Where in the app | What the system does |
|---|---|---|---|
| 1. Draft KPIs | Employee | KPI Setting → My KPIs → **+ Add New KPI** | Adds the KPI to a draft list **held in app memory only** (see QA flag F-05) |
| 2. Submit KPIs | Employee | KPI form → **Submit to manager** | Creates one record per draft in *Goal Setting – HR* with Approval = **Pending**. Emails the line manager: "KPI Submission for Approval" |
| 3. Approve / reject | Line manager | Manager Approval → Team KPI Setting | Sets Approval to **Approved** or **Rejected**. Rejections need a comment and email the employee |
| 4. Fix rejected KPIs | Employee | My KPIs → **Edit** → **Save & resubmit** | Sets Approval back to **Pending**. No email is sent (F-06) |
| 5. Mid-Year self-assessment | Employee | KPI Setting → Mid-Year Assessment | Comment per approved KPI, then overall comment → **Submit assessment**. Emails the manager |
| 6. Mid-Year review | Line manager | Manager Approval → Mid-Year Review | Comment per KPI + overall review → **Submit review**. Emails the employee |
| 7. Mid-Year acknowledgement | Employee | Mid-Year Assessment → **Acknowledge** | Records "Acknowledged" plus the employee's acknowledgement comment |
| 8–10. End-Year | Employee → manager → employee | End-Year Assessment / End-Year Review | Same as stages 5–7 (the acknowledgement comment is not saved at end-year, F-03) |
| 11. Performance rating | Line manager (or HR shared mailbox) | Rating → My Team Rating, or Team Structure | Picks one of five ratings → status **Saved** (editable) |
| 12. Rating finalised | — | — | Status becomes **Submitted**, the rating shows on the employee's **My Rating** page, and it is counted in Rating Analytics. **The in-app bulk "Submit all team ratings" step cannot be reached in this build (F-01)** |
| 13. Calibration | Allow-listed HR and management accounts | Rating → Rating Analytics | Compares the actual distribution with the target distribution, by division |

> The mid-year and end-year assessment rows (one per KPI) live in separate SharePoint lists. **This app never creates them.** It only reads and updates them. They must be created by a process outside the app (most likely an automated flow), so confirm this works in the training environment before recording (F-19).

---

## 3. Status reference (exact on-screen wording)

### KPI approval status (`Status Approval`, *Goal Setting – HR*)
| Pill | Colour | Meaning | Employee can Edit? | Manager actions |
|---|---|---|---|---|
| **Pending** (also shown when blank) | Amber | Submitted or resubmitted, waiting for the manager | Yes | ✓ Approve · Reject |
| **Approved** | Green | Accepted. Appears in the mid-year and end-year assessments | **No** | None (cannot be undone in the app) |
| **Rejected** | Red | Returned for revision | Yes. Editing sends it back as Pending | None |

### KPI status (`Status`)
A choice field the employee picks in the form (the values come from the SharePoint list). The value **"No longer applicable"** excludes the KPI from the total weight.

### Weight rule
- **Total weight** = sum of weights of KPIs that are not Rejected and not "No longer applicable".
- The employee sees: "✅ Total weight is complete (100%)." / "⚠ Total weight is over 100%. Reduce one or more KPI weights." / "Total weight must reach 100%. Add or adjust your KPIs."
- **Submitting is blocked if the total would exceed 100%.** Under 100% is allowed with a warning.
- The manager's **Approve all pending** is blocked unless the total is **exactly 100%**. Approving KPIs one by one is not checked.

### Assessment progress (employee view, Mid-Year and End-Year tabs)
Three step cards:
1. **Employee self-assessment**: "Not started" → "*x* of *y* KPI comments done" → "Submitted to your line manager"
2. **Manager review**: "Starts after you submit your self-assessment" → "Waiting for your line manager to review" / "*x* of *y* KPIs reviewed by your manager" → "Manager feedback received"
3. **Employee acknowledgement**: "Available after the manager review" → "Ready: read the feedback and select Acknowledge" → "You acknowledged your manager's feedback"

Row pill per KPI: **Pending approval** · **Not yet** · **Completed**.

### Assessment status (manager view, person list and header pill)
**No KPIs** · **Not submitted** · **To review** · **Reviewed** · **Acknowledged**
Per-KPI pill: **Waiting** (employee has not submitted) · **Needs comment** · **Commented**

### KPI status in the manager's person list
**No KPIs** · "*n* pending" · **Up to date**. People with something pending or "To review" are listed first.

### Performance rating status (Rating → My Team Rating)
| Status | Meaning | Button |
|---|---|---|
| **Not Rated** | No rating record this year | "+  Add rating" (current year only), otherwise "Not rated" (disabled) |
| **Saved** | Rating stored and still editable | "✎  Edit rating" |
| **Submitted** | Rating sent or finalised. Locked | "✓  Submitted" (disabled) |

### Rating scale (hard-coded in `galRHScale`, L18849)
| Score | Name | Description shown | Target distribution |
|---|---|---|---|
| 5 | Exceptional | Far exceeds all expectations and creates outstanding impact. | 5% |
| 4 | Highly Effective | Frequently exceeds expectations with strong, consistent results. | 15% |
| 3 | Effective | Consistently meets expectations and delivers expected outcomes. | 65% |
| 2 | Needs Improvement | Partially meets expectations; focused development is required. | 10% |
| 1 | Unsatisfactory | Does not meet role expectations; immediate improvement is needed. | 5% |

---

## 4. Roles and permissions (as implemented, nothing added)

| Capability | Employee | Line manager | HR shared mailbox | Allow-listed HR / management accounts |
|---|:-:|:-:|:-:|:-:|
| Create, submit, edit (Pending/Rejected) own KPIs | ✅ | ✅ (as an employee) | ✅ | ✅ |
| Mid-Year and End-Year self-assessment, acknowledge | ✅ | ✅ | ✅ | ✅ |
| See own finalised rating and history (My Rating) | ✅ | ✅ | ✅ | ✅ |
| See **Manager Approval** menu | ❌ | ✅ (has direct reports) | ✅ (always) | Only if they have direct reports |
| Approve or reject direct reports' KPIs | ❌ | ✅ | Own direct reports only | Own direct reports only |
| Review mid-year and end-year assessments | ❌ | ✅ | Own direct reports only | Own direct reports only |
| My Team Rating (rate direct reports) | Tab visible, but the list is empty | ✅ | Own direct reports | Own direct reports |
| Team Structure: browse down the org chart | ✅ | ✅ | ✅ | ✅ |
| Team Structure: move **up** the org chart | Only to their own managers' level | Only within their own line (up to 7 levels) | ✅ unrestricted | Two named HR accounts unrestricted |
| Team Structure: **+ Add rating** on a card | Only for their own direct reports | Own direct reports | ✅ **any employee shown** | Own direct reports |
| **Rating Analytics** tab | ❌ | ❌ unless allow-listed | ✅ | ✅ (18 accounts hard-coded in `galRHTabs`, L19015) |
| Organisation-wide view of KPI or assessment completion | ❌ | ❌ | ❌ **not available in the app** (F-14) | ❌ |

---

## 5. Data sources and automatic emails

| SharePoint list (display name) | Used for | Written by the app when… |
|---|---|---|
| Goal Setting – HR | KPIs | Employee submits or edits; manager approves or rejects |
| Mid-Year Assessment (KPI Setting) | One row per KPI per employee | Employee comment, overall comment, acknowledgement; manager comment and overall review |
| End-Year Assessment (KPI Setting) | Same, for end-year | Same |
| Employee Rating – HR | Manager's working rating (Saved) | Manager saves a rating |
| Rating for Employee | Final ratings (My Rating, Analytics) | Never written by this app (it is filled outside the app) |
| Office 365 Users | Direct reports, managers, photos, job titles | Read only |

| Trigger | Email sent to | Subject |
|---|---|---|
| Employee: Submit to manager | Employee's manager | KPI Submission for Approval |
| Manager: Reject (single KPI) | Employee | Your KPI needs revision |
| Manager: Reject all pending | Employee | Your KPI setting has been returned for revision |
| Manager: Approve all pending | Employee | Your KPI setting has been approved |
| Employee: Submit assessment (mid-year / end-year) | Manager | Mid-Year / End-Year Assessment submitted for your review |
| Manager: Submit review / Update review (mid-year / end-year) | Employee | Your mid-year / end-year assessment has been reviewed |

No email is sent for: approving a single KPI, editing and resubmitting a KPI, saving per-KPI comments, acknowledging, or saving a rating.

> ⚠ **Recording safety.** Every action in the second table sends a real Outlook email and writes to SharePoint. Record only in a training copy of the app with training accounts and test lists (see *13 · Production Checklist*).

---

## 6. Complete feature inventory

### A. KPI Setting (`conKPRoot`, L16832)
| # | Feature | Control(s) | Notes |
|---|---|---|---|
| A1 | Tabs: My KPIs / Mid-Year Assessment / End-Year Assessment | `btnKPTab1-3` | Labels shorten to "Mid-Year" or "End-Year" under 760 px |
| A2 | Performance year filter: All, current year − 2, − 1, current (default) | `drpKPYear` | Filters all three tabs |
| A3 | Page intro and **+  Add New KPI** | `conKPMyIntro`, `btnKPAdd` L16987 | Opens the KPI form empty |
| A4 | Total weight indicator, bar and message | `lblKPWeightVal`, `lblKPWeightMsg` L17074 | Excludes Rejected and "No longer applicable" |
| A5 | Approval filter chips: All / Pending / Approved / Rejected | `galKPApprChips` | |
| A6 | Search "Search KPIs..." | `txtKPSearch` | Matches the **start** of the KPI title |
| A7 | KPI list: KPI (title + related to), Weight, Due date, Status, Approval | `galKPList` L17737 | The Weight and Due date columns are hidden under 900 px |
| A8 | **View** → "KPI detail" pop-up (9 fields) | `ovKPGoal` | KPI, KPI details, Category, Related to, Weight, Due date, KPI status, Approval, KPI year |
| A9 | **Edit** (Pending / Rejected only) → "Edit KPI" → **Save & resubmit** | `btnKPRowEdit` L17906, `btnKPFormSave` | Resets Approval to Pending |
| A10 | "ⓘ About KPI approvals" note | `conKPMyNote` L17940 | |
| A11 | KPI form fields: KPI title *, KPI detail *, KPI year (read-only), Due date *, Category * (multi), Related to *, Weight *, KPI status * | `ovKPForm` L24185 | All starred fields are required |
| A12 | **Reset**, **Add to draft** / **Update draft** | `btnKPFormReset`, `btnKPFormSave` L24575 | |
| A13 | Draft list "Draft KPIs (n) · weight after submit: x%", with **Edit** / **Remove** per draft | `lblKPDraftTitle` L24670, `galKPDraft` | |
| A14 | **Close**, **Submit to manager** | `btnKPFormCancel`, `btnKPFormSubmit` L24793 | Submit is disabled with no drafts; blocked over 100% |

### B. Rating: employee assessments (inside KPI Setting) and performance rating (Rating menu)
| # | Feature | Control(s) | Notes |
|---|---|---|---|
| B1 | Mid-Year / End-Year hero: title, description, % completed, progress bar, **Acknowledge** | `conKPMYHero`, `btnKPMYAck` L17172, `btnKPEYAck` L17276 | Acknowledge is enabled only after the manager's overall review and before acknowledging |
| B2 | Three step cards | `galKPMYSteps` L17292, `galKPEYSteps` | See status reference |
| B3 | KPI assessment list (Approved + Pending KPIs) | `galKPMYList` L18044, `galKPEYList` | Pending rows show "This KPI is still pending approval…" |
| B4 | Per-KPI **Add** / **Edit** self-assessment comment → pop-up "MID-YEAR / END-YEAR SELF-ASSESSMENT" → **Save comment** | `btnKPMYRowEdit` L18191, `ovKPCmt` L25168 | Hidden after the overall comment is submitted |
| B5 | Per-KPI **View** → "Mid-Year Assessment · KPI detail" | `ovKPMYView`, `ovKPEYView` | Shows self-assessment, manager comment, acknowledgement |
| B6 | Overall comments box: locked until every approved KPI has a comment | `txtKPMYOverall` L18295 | Read-only after submission |
| B7 | **Submit assessment** → "✓  Assessment submitted" | `btnKPMYSubmit` L18315, `btnKPEYSubmit` L18743 | Emails the manager |
| B8 | MANAGER FEEDBACK card (photo, name, overall manager comment) | `conKPMYMgr` | |
| B9 | Acknowledge pop-up: "Comment on acknowledgement *" (mid-year only) → **Confirm acknowledgement** | `ovKPAck` L25313 | |
| B10 | Rating hub header: "Performance Management ›" breadcrumb, FY dropdown (previous / current / next year), **Refresh** | `drpMAYear_1` L18981 | |
| B11 | **★ My Rating**: profile, FY badge, latest rating card, score, 5-point scale, Rating History | `conRHPgMy` L19127 | Reads *Rating for Employee* |
| B12 | **👥 My Team Rating**: banner stats (Direct reports, Completed, Pending), Submission progress, search, status chips (All / Not Rated / Saved / Submitted), employee cards | `conRHPgTeam` L19566 | |
| B13 | Rate panel "EMPLOYEE PERFORMANCE EVALUATION": pick 1 of 5 → **Submit rating** (saves as Saved) | `conRHRateOverlay` L21231, `btnRHRateSave` L21556 | |
| B14 | **🏢 Team Structure**: ⌂ My organization, REPORTS TO (move up), SELECTED MANAGER, direct report cards, "👥 n reports ›", **+ Add rating** | `conRHPgOrg` L20069 | |
| B15 | **📊 Rating Analytics**: division filter, summary cards, Rating Distribution vs target, distribution insight, Employee Rating list with search | `conRHPgAna` L20637 | Allow-listed accounts only |
| B16 | "Submit all team ratings?" confirmation | `conRHConfirmOverlay` L21669 | **Cannot be opened in this build (F-01)** |

### C. Manager Approval (`conMARoot`, L21977)
| # | Feature | Control(s) | Notes |
|---|---|---|---|
| C1 | Team load on opening (direct reports and their KPIs and assessments) | `btnMALoad` L21994 (hidden) | Runs when the menu item is selected, on Refresh and after every action |
| C2 | Header: title, subtitle, year (All / −2 / −1 / current), **Refresh** | `drpMAYear` L22070 | |
| C3 | Tabs: Team KPI Setting / Mid-Year Review / End-Year Review | `btnMATab1-3` | Switching tab re-opens the team list |
| C4 | IDP note: "Development plan (IDP) approvals stay in Individual Development Plan → Manager Approval." | `lblMAIDPNote` L22166 | |
| C5 | Team members panel: count, search, status per person, sorted by "needs action" | `galMAPeople` L22252 | Selecting a person collapses the panel; the ☰ button re-opens it (`Button5` L24168) |
| C6 | Employee header: photo, name, job · department, status pill | `conMADetail` | |
| C7 | KPI review: stats line, weight warning, KPI rows, **✓ Approve** / **Reject** per KPI | `galMAKPI`, `btnMAKRowOk` L22686, `btnMAKRowNo` L22708 | |
| C8 | "Comment to employee (required when rejecting)", **Reject all pending**, **✓  Approve all pending** | `btnMAKPIRejAll` L22779, `btnMAKPIOkAll` L22817 | Approve all needs exactly 100% |
| C9 | Mid-Year Review: hero with status sentence, % "your review completed", steps, KPI review list, EMPLOYEE OVERALL COMMENT, "Your overall review *", **✓  Submit review** / **Update review** | `conMAMYPanel` L23521, `btnMAMYDone` L24126 | |
| C10 | Per-KPI manager **Add** / **Edit** → pop-up "MID-YEAR REVIEW · name" → **Save comment** | `btnMAMYRowEdit` L23970, `ovMACmt` L26015 | |
| C11 | End-Year Review: same as C9 plus per-KPI **View** pop-up | `conMAEYPanel` L22855, `btnMAEYDone` L23479, `ovKPMAEYView` L26198 | See F-04, F-08 |

### Not supported by the YAML (do not show or narrate)
- A numeric or scored rating **per KPI**, or a KPI "achievement %". Assessments are free-text comments only. The only score is the overall 5-point performance rating.
- Manager editing an employee's KPI, or undoing an approval.
- Deadlines or cycle dates enforced by the app (the rating footer mentions a "deadline", but the code has no deadline logic).
- Any HR dashboard of KPI or assessment completion across the organisation.
- File attachments, evidence uploads, reminders or escalations.

---

## 7. Proposed video library (16 videos)

| ID | Title | Series | Template | Length |
|---|---|---|---|---|
| E01 | Welcome to Performance Management in Your HR Partner | Employee | Quick | 2:38 |
| E02 | Setting Your KPIs: From Draft to Manager Approval | Employee | Full | 7:05 |
| E03 | Tracking and Updating Your KPIs | Employee | Quick | 3:18 |
| E04 | Completing Your Mid-Year Self-Assessment | Employee | Full | 5:28 |
| E05 | Completing Your End-Year Self-Assessment | Employee | Quick | 2:38 |
| E06 | Reading and Acknowledging Your Manager's Feedback | Employee | Quick | 3:02 |
| E07 | Viewing Your Performance Rating | Employee | Single-feature | 1:40 |
| M01 | Your Manager Approval Dashboard | Line manager | Quick | 2:50 |
| M02 | Reviewing, Approving and Rejecting Team KPIs | Line manager | Full | 5:51 |
| M03 | Conducting the Mid-Year Review | Line manager | Full | 5:16 |
| M04 | Conducting the End-Year Review | Line manager | Quick | 2:35 |
| M05 | Rating Your Team's Performance | Line manager | Full | 5:04 |
| H01 | The Performance Cycle End to End: An HR Guide | HR administrator | Full | 6:49 |
| H02 | Using Rating Analytics for Calibration | HR administrator | Quick | 2:45 |
| H03 | Team Structure, HR Rating Access and Monitoring Limits | HR administrator | Quick | 2:42 |
| T01 | Performance Management Troubleshooting and FAQ | All users | Troubleshooting | 4:07 |

**Total:** about 64 minutes of finished video (timings are computed from the narration length; see `video-library.md`). Record in the order given in *13 · Production Checklist → Phase 2*, because each video creates the data the next one needs.
