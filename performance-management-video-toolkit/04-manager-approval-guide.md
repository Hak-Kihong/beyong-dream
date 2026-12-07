# 04 · Manager Approval: Feature and Workflow Guide

**Navigation:** Your HR Partner → left menu **Manager Approval** (shown only to users with direct reports in Microsoft 365, or to the HR shared mailbox)
**Audience:** line managers, and HR for understanding the process
**Source:** `conMARoot` (L21977–24184), pop-ups `ovMACmt` (L26015) and `ovKPMAEYView` (L26198)

---

## 1. What happens when you open it
Selecting **Manager Approval** refreshes the three performance lists and loads your **direct reports from Microsoft 365**, with all their KPIs, mid-year rows and end-year rows. The same load runs after **Refresh** and after every approve, reject, comment or review action, so the screen is always current.

## 2. Screen anatomy

| Area | Content |
|---|---|
| Header | **Manager Approval**. "Review and approve your team's KPI setting, mid-year and end-year assessments." Year dropdown (**All**, two years ago, last year, **this year**). **Refresh** |
| Tabs | **Team KPI Setting** · **Mid-Year Review** · **End-Year Review** (short labels under 700 px). Switching tabs re-opens the team list |
| IDP note | "Development plan (IDP) approvals stay in Individual Development Plan → Manager Approval." |
| Team members panel | "Team members", "n direct report(s)", "Search team member...", one card per person (photo, name, job, **status for the current tab**). People who need action are listed first. "You have no direct reports in Microsoft 365." when empty |
| Panel toggle | Selecting a person **collapses** the team panel. The ☰ button (horizontal-lines icon) beside the employee re-opens it. The ☰ button inside the panel collapses it |
| Employee header | Photo, name, "job · department", status pill. "Select a team member to review." when nobody is selected |

**Status shown on each person card**

| Tab | Values |
|---|---|
| Team KPI Setting | **No KPIs** · "**n pending**" · **Up to date** |
| Mid-Year / End-Year Review | **No KPIs** · **Not submitted** · **To review** · **Reviewed** · **Acknowledged** |

These statuses are the manager's team-monitoring view: at a glance you can see who is waiting for you ("pending", "To review") and who still has to act ("Not submitted", "Reviewed" = waiting for acknowledgement).

---

## 3. Team KPI Setting: review, approve and reject

| Element | Detail |
|---|---|
| Stats line | "Total weight: x%   ·   n pending   ·   n approved   ·   n rejected" (rejected and not-applicable KPIs are excluded from the weight) |
| Warning | "⚠ The total weight is not 100%. Ask the employee to adjust before you approve everything." (shown when the weight ≠ 100%) |
| Empty | "This employee has no KPIs for the selected year." |
| KPI row | Title, details, "Related: … · Weight: … · Due: … · Status: …", approval pill. Pending KPIs are listed first |
| **✓ Approve** | Pending only. Sets **Approved** → "KPI approved." (**no email**) |
| **Reject** | Pending only. **Requires** text in the comment box, otherwise: "Type the reason for rejection in the comment box below first." Sets **Rejected** and emails the employee "Your KPI needs revision" with the comment → "KPI rejected and the employee has been notified." |
| Comment box | "Comment to employee (required when rejecting)". Hint "e.g. Please make KPI 2 more measurable..." |
| **Reject all pending** | Needs a comment ("Please add a comment explaining why the KPIs are rejected."). Rejects every pending KPI and emails "Your KPI setting has been returned for revision" → "n KPI(s) returned for revision." |
| **✓  Approve all pending** | Allowed **only when the total weight is exactly 100%**, otherwise: "Total weight is x%. It must be exactly 100% before approving all. Approve KPIs one by one or ask the employee to adjust." Approves every pending KPI and emails "Your KPI setting has been approved" (with the comment, if any) → "n KPI(s) approved." |
| No pending | "There are no pending KPIs for <name>." |

**Recommended manager workflow**
1. Select the person with "n pending".
2. Read every KPI: title, details, weight, due date and status.
3. Check the stats line. If the total is 100% and all KPIs are acceptable, select **✓  Approve all pending**.
4. If some KPIs need changes: write the reason in the comment box, select **Reject** on those KPIs, then approve the good ones individually.
5. After a single reject, **clear the comment box** before the next action. It is not cleared automatically (F-10).

---

## 4. Mid-Year Review

| Area | Content |
|---|---|
| Hero | "MID-YEAR REVIEW". "Review <name>'s mid-year assessment". Status sentence (below). Status pill. **xx% your review completed** and bar |
| Status sentence | "Waiting for the employee to submit the self-assessment." → "Self-assessment submitted. Add your comments, then select Complete review." → "Review completed. Waiting for the employee to acknowledge (you can still edit)." → "✓ Reviewed and acknowledged by the employee." |
| Steps | 1 Employee self-assessment · 2 Your review ("x of y KPI comments added") · 3 Employee acknowledgement |
| KPI review list | Approved KPIs only. Title, "Related · Weight", pill **Waiting / Needs comment / Commented**, "Employee self-assessment" box, "Your comment *", **Add / Edit** |
| Side panel | "EMPLOYEE OVERALL COMMENT" (photo, name, text). "Your overall review *" with hint, text box, **✓  Submit review** / **Update review** |

**Workflow**
1. Select the person showing **To review** (they have submitted their self-assessment and you received the email).
2. For each KPI, read the employee's self-assessment and select **Add**. A pop-up "MID-YEAR REVIEW · <name>" shows the KPI title and the employee's self-assessment. Write feedback under **Your comment \*** (hint: "Feedback on results, strengths and areas to develop for this KPI...") and select **Save comment** → "Your comment has been saved." The employee can see each per-KPI comment as soon as it is saved.
3. Read the EMPLOYEE OVERALL COMMENT and write **Your overall review** ("Summarise strengths, results and development areas.").
4. **✓  Submit review** is enabled only when the employee has submitted, every KPI has your comment, the overall text is filled in, and the employee has not acknowledged yet. If you select it early, the app tells you what is missing ("Please add your comment for every KPI first (n missing).", "Please add your overall comment.").
5. On submit, the overall review is saved, the employee is emailed "Your mid-year assessment has been reviewed", and you see "Review submitted. <name> can now acknowledge it." The status becomes **Reviewed**.
6. Until the employee acknowledges, you can still edit comments and select **Update review** (this emails the employee again). After **Acknowledged**, everything is read-only.

**Rules**
- Per-KPI Add/Edit is visible only after the employee has **submitted** the overall self-assessment and before they acknowledge.
- The overall review box is editable only in the same window.

## 5. End-Year Review
Same layout and workflow as Mid-Year, with:
- the step cards shown **above** the hero card;
- an extra **View** button per KPI that opens a detail pop-up (QA flag F-04: the pop-up is titled "End-Year Assessment · KPI detail" but reads the same columns as mid-year. Verify it in the test environment);
- per-KPI **Add/Edit** visible as soon as the employee has written a **self-comment on that KPI**, even before they submit the overall assessment (F-08). Recommend that managers still wait for the **To review** status;
- email "Your end-year assessment has been reviewed".

## 6. Responsibilities checklist for managers
- Act on "pending" KPIs promptly. Every rejection needs a clear, specific reason.
- Do not approve KPI sets that do not total 100% unless HR policy allows it.
- Comment on **every** KPI, then write a balanced overall review.
- Discuss the feedback with the employee before they acknowledge.
- Monitor the person list: **Not submitted** = remind the employee; **Reviewed** = remind them to acknowledge.

## 7. Flags relevant to Manager Approval
F-04 end-year column mapping · F-07 weight checks · F-08 mid-year and end-year comment gating differ · F-09 "Complete review" vs "Submit review" wording · F-10 the comment box is not cleared after a single reject · F-11 records are matched by display name · F-14 the HR mailbox only sees its own direct reports.
