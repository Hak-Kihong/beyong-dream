# 03 · Rating: Feature and Workflow Guide

This guide covers everything the brief groups under "Rating":

- **Part A: Mid-Year and End-Year self-assessments.** In the app these are under **KPI Setting → Mid-Year Assessment / End-Year Assessment**.
- **Part B: the overall Performance Rating hub.** In the app this is the **Rating** menu: My Rating, My Team Rating, Team Structure, Rating Analytics.

The manager's side of the mid-year and end-year assessments is in *04 · Manager Approval Guide*.

---

# Part A: Employee Self-Assessments (Mid-Year and End-Year)

**Navigation:** KPI Setting → tab **Mid-Year Assessment** (or **End-Year Assessment**). Check the **Performance year** filter at the top right.
**Source:** `conKPMYHero`, `galKPMYSteps`, `conKPMYBody` (L17084–18410); End-Year equivalents (L17188, L17438, L18411); pop-ups `ovKPCmt`, `ovKPAck`, `ovKPMYView`, `ovKPEYView`.

The Mid-Year and End-Year screens are identical apart from their wording and the two differences listed in A6.

## A1. Screen anatomy

| Area | Content |
|---|---|
| Hero card | Eyebrow "MID-YEAR ASSESSMENT", title, description ("Reflect on progress and priorities. Review your KPI progress and share what is going well or where you need support."), large **xx% completed**, progress bar, **Acknowledge** button |
| Step cards | 1 Employee self-assessment · 2 Manager review · 3 Employee acknowledgement. Each shows ✓ when done plus a status sentence |
| KPI assessment card | "KPI assessment: Review progress against each approved KPI". One row per **Approved** or **Pending** KPI |
| KPI row | Title · "Related: … · Weight: …" · status pill (**Pending approval / Not yet / Completed**) · **My comment** · **Manager comment** · **View** · **Add/Edit** |
| Overall comments card | Hint while locked, then the "Overall comment..." box and **Submit assessment** |
| MANAGER FEEDBACK card | Manager photo and name, plus the overall manager comment or "Your line manager has not shared overall feedback yet." |
| Empty state | "There are no approved KPIs in the mid-year assessment for the selected year yet." |

**% completed** = (approved KPIs with a self-comment + 1 if the overall comment has been submitted) ÷ (number of approved KPIs + 1).

## A2. Workflow: complete the self-assessment

1. Open the tab and check the year.
2. On each **Approved** KPI select **Add**. A pop-up opens ("MID-YEAR SELF-ASSESSMENT", KPI title, **Your comment \***, hint "What went well, what was achieved, where you need support...").
3. Write the comment and select **Save comment** → "Your comment has been saved." (An empty comment gives "Please enter a comment before saving.") The row pill changes to **Completed** and the button changes to **Edit**.
4. Pending KPIs show "This KPI is still pending approval. Ask your manager to approve it first." They have no Add button.
5. When **every approved KPI** has a comment, the overall comment box unlocks. Until then the hint reads "Add your comment to every approved KPI first (x of y done). The overall comment box unlocks afterwards."
6. Type the overall comment. **Submit assessment** becomes active.
7. Select **Submit assessment**:
   - the overall comment is saved on every row of the assessment;
   - the manager receives **"Mid-Year Assessment submitted for your review"**;
   - message: **"Your mid-year assessment has been submitted to your line manager."**;
   - the button changes to **✓  Assessment submitted**, the overall box becomes read-only, and the per-KPI **Add/Edit** buttons disappear (the assessment is locked).

## A3. Workflow: read feedback and acknowledge

1. While the manager is reviewing, step 2 shows "Waiting for your line manager to review" or "x of y KPIs reviewed by your manager". Each KPI row shows the manager's comment as it is saved.
2. When the manager submits the overall review: step 2 shows "Manager feedback received", the MANAGER FEEDBACK card shows the overall comment, and the employee receives the email "Your mid-year assessment has been reviewed".
3. **Acknowledge** becomes active. Select it. The pop-up "Acknowledge mid-year feedback" explains: *"By acknowledging, you confirm that you have read and discussed your line manager's feedback. This does not necessarily mean you agree with every point."*
4. **Mid-Year:** "Comment on acknowledgement *" is required ("Please enter a comment before you acknowledge."). Select **Confirm acknowledgement**.
5. Result: "Thank you. Your acknowledgement has been recorded." The button changes to **✓  Acknowledged** (disabled) and step 3 shows ✓.

**View** on any row opens "Mid-Year Assessment · KPI detail": KPI, KPI details, Weight, Status, KPI approval, My self-assessment, Manager comment, Acknowledgement ("Not yet" until acknowledged).

## A4. Conditional rules

| Element | Rule |
|---|---|
| Add/Edit per KPI | Visible only if the KPI is Approved **and** neither the overall employee comment nor the overall manager comment exists |
| Overall comment box | Visible only when every approved KPI has a self-comment. Read-only after submission |
| Submit assessment | Enabled only when every approved KPI has a comment, the overall text is not blank, and it has not already been submitted |
| Acknowledge | Enabled only when the manager's overall comment exists and the employee has not yet acknowledged |

## A5. Responsibilities
**Employee:** comment honestly on every approved KPI, submit the overall comment, read the feedback, discuss it, then acknowledge.
**Manager:** see *04 · Manager Approval Guide*, Mid-Year and End-Year Review.

## A6. End-Year differences
- Wording: "END-YEAR ASSESSMENT" and "Review your final results against each approved KPI, highlight your achievements and share where you need support next year."
- Acknowledgement: the comment label is **not shown** and **no acknowledgement comment is saved** at end-year, although a text box still appears (QA flag F-03). Training must not tell employees their end-year acknowledgement comment is recorded.

---

# Part B: The Performance Rating Hub (Rating menu)

**Navigation:** Your HR Partner → left menu **Rating**
**Source:** `conRHRoot` (L18839–21976)

## B1. Header and tabs
- Breadcrumb "Performance Management ›" followed by the page name.
- **FY dropdown**: last year, **this year** (default), next year. **Refresh** reloads the rating lists.
- Tabs: **★ My Rating**, **👥 My Team Rating**, **🏢 Team Structure**, and **📊 Rating Analytics** (only for 18 allow-listed accounts, including the HR shared mailbox).

## B2. ★ My Rating (all employees)
| Area | Content |
|---|---|
| Profile card | Photo, name, job title and department, "MANAGER <name>". Badge "FY yyyy · Finalized" or "FY yyyy · No rating yet" |
| Latest rating card | "FY yyyy PERFORMANCE RATING". Title "FY yyyy Performance Review" or "No rating for FY yyyy yet". "Finalized on <date>" or "Your rating will appear here once your manager submits it." Score (1–5), rating name badge, description |
| Scale | The five levels, with the employee's level highlighted in blue |
| Rating History | "n performance cycle(s)". Each row: "FY yyyy Performance Review", date "· Rated by <manager>", rating badge. "No rating history yet." when empty |

Data comes only from the **final** ratings list (*Rating for Employee*). A manager's saved-but-unsubmitted rating is **not** visible to the employee.

## B3. 👥 My Team Rating (line managers)
| Area | Content |
|---|---|
| Intro | "My Team Rating: Evaluate, manage, and submit performance ratings for your team." |
| Banner | MANAGER, name, job. Stats: **Direct reports**, **Completed** (Saved + Submitted), **Pending** (Not Rated). **Submission progress xx%** and bar. Caption "saved rating(s) waiting to be submitted" |
| Toolbar | Search "🔍  Search by name, title, or department..." (applies when you leave the box). Chips **All · Not Rated · Saved · Submitted** |
| Heading | "Direct Reports · FY yyyy · n employees" |
| Employee card | Status pill (● Not Rated / Saved / Submitted), photo, name, job, department, "Current rating", action button |

**Action button**

| Status | Selected FY = current calendar year | Other year |
|---|---|---|
| Not Rated | **+  Add rating** | "Not rated" (disabled) |
| Saved | **✎  Edit rating** | **✎  Edit rating** |
| Submitted | "✓  Submitted" (disabled) | same |

## B4. Rating a team member (rate panel)
1. Select **+  Add rating** (or **✎  Edit rating**).
2. The panel "EMPLOYEE PERFORMANCE EVALUATION" opens with the title "Rate employee performance" (or "Edit employee rating"), the employee's photo, name, job and an "FY yyyy" badge.
3. Under "Performance rating *: Select the rating that best reflects this employee's performance.", select one option. Each shows its score, name and description, and the selected one shows ✓.
4. Footer note: "🛡 Saved ratings remain editable until deadline." Select **Submit rating**.
5. Checks, in order:
   - nothing selected → "Please select a performance rating.";
   - new rating for a non-current year → "New ratings can only be added for the current year (FY yyyy).";
   - a rating already exists → "You already added this employee's rating for FY yyyy.".
6. Success: **"Rating saved successfully!"** The card status becomes **Saved** and the button **✎  Edit rating**.

> **Terminology for narration.** The button says *Submit rating*, but the result is a **Saved** rating that can still be edited. Say "select **Submit rating** to save the rating". Never say the rating has been sent to HR at this point.

## B5. Finalising ratings (Saved → Submitted)
The app contains a confirmation pop-up **"Submit all team ratings?"** ("You're about to send n rating(s) to HR for processing. Once submitted, they can no longer be edited." → **Yes, submit ratings**), which marks saved ratings for sending. **In this build nothing opens that pop-up and the review list it relies on does not exist (QA flag F-01).** A rating shows **Submitted** only after it has been sent or finalised outside the app. **Do not record or narrate a bulk-submit step until IT restores it.**

## B6. 🏢 Team Structure (all users)
| Area | Behaviour |
|---|---|
| **⌂  My organization** | Returns the view to the signed-in user |
| REPORTS TO (tap to move up) | Shows the selected person's manager, with "Direct Report: n". Selecting it moves up a level **only if** you are that person or one of their managers up to 7 levels above, or one of the HR exception accounts. Otherwise: "You are not allowed to navigate upward in the org chart." |
| SELECTED MANAGER | Photo, "You" or "Team Manager" badge, name, job, department, number of direct reports |
| Direct report cards | Name, job, department. "👥 n reports ›" drills down (disabled when 0) |
| **+ Add rating** on a card | Visible only to that employee's **direct manager** or the **HR shared mailbox**. Enabled only for the current year when no rating exists. Otherwise it shows "✓ Rated" or "Not rated". Opens the same rate panel |

## B7. 📊 Rating Analytics (allow-listed HR and management)
| Area | Content |
|---|---|
| Header | "HR & MANAGEMENT INSIGHTS", **Rating Analytics**, "Monitor organizational rating outcomes and distribution alignment." |
| Filter | "⛉  DIVISION": **All divisions** plus each division found in the final ratings |
| Summary cards | Total Employees Rated · Exceptional · Highly Effective · Effective · Improvement Required (scores 1–2), each with "% of employees" |
| Rating Distribution | For each level: "Actual x% · Target y%", variance pill (amber = above target, red = below, green = on target), and a bar with a target marker |
| Insight | "↗ Distribution insight: <level> is x% above/below target. Consider calibration before cycle close." or "No ratings recorded for this selection yet." Plus "Total: 100%" |
| Employee Rating list | "Total Employee: n", search "🔍  Search employee name..." (name starts with), each row shows photo, name, division and rating badge |

Analytics uses **final ratings only** (*Rating for Employee*) for the selected FY. Saved ratings are not included.

## B8. Flags relevant to Rating
F-01 bulk submission unreachable · F-02 rating year logic is inconsistent · F-03 the end-year acknowledgement comment is not saved · F-12 the "Submit rating" label saves rather than submits · F-13 progress counts Saved as Completed · F-18 the analytics allow-list is hard-coded.
