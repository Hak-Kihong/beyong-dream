# 02 · KPI Setting: Feature and Workflow Guide

**Navigation:** Your HR Partner → left menu **KPI Setting** → tab **My KPIs**
**Audience:** all employees, including managers setting their own KPIs
**Source:** `conKPRoot` (L16832–18838), `ovKPForm` (L24185), `ovKPGoal` (L24862)

---

## 1. Screen anatomy: My KPIs

| Area | What the user sees | Behaviour |
|---|---|---|
| Tab bar | **My KPIs** · **Mid-Year Assessment** · **End-Year Assessment** | The selected tab is blue. Selecting My KPIs refreshes the KPI list |
| Year filter | "Performance year" dropdown: **All**, two years ago, last year, **this year** (default) | Applies to the list, the weight total and both assessment tabs |
| Intro card | **My KPIs**. "Set and manage your annual performance goals. New or edited KPIs go to your line manager for approval." | |
| Add button | **+  Add New KPI** | Opens an empty KPI form |
| Weight panel | "Your KPIs total weight (excluding rejected / not applicable)", **xx%**, progress bar, message | See weight rules below |
| Filter chips | **All · Pending · Approved · Rejected** | Filters by approval status |
| Search | "Search KPIs..." | Shows KPIs whose **title starts with** the typed text |
| Table header (≥ 900 px) | KPI · Weight · Due date · Status · Approval | |
| KPI row | Title; "Related to" value beneath; weight; due date (dd mmm yyyy); KPI status pill; approval pill; **View**; **Edit** | **Edit appears only for Pending (or blank) and Rejected KPIs** |
| Empty state | "No KPIs found for this year / filter. Select 'Add New KPI' to create one." | |
| Info note | "ⓘ About KPI approvals: Draft KPIs are saved on this device until you select Submit. Submitted KPIs are Pending until your line manager approves them. Pending or rejected KPIs can still be edited; editing sends them back for approval." | See QA flag F-05 about drafts |

### Approval pill colours
Approved: green · Pending: amber · Rejected: red (other values grey).

---

## 2. The KPI form ("KPI SETTING" pop-up)

Title: **Add new KPIs** (new) or **Edit KPI** (when editing a submitted KPI).

| Field | Required | Control | Notes |
|---|:-:|---|---|
| KPI title | ✱ | Multi-line text | Hint: "Enter a clear and measurable KPI title" |
| KPI detail | ✱ | Multi-line text | Hint: "Expected outcome and success criteria" |
| KPI year | – | Read-only | Always the **current calendar year** for new KPIs |
| Due date | ✱ | Date picker | |
| Category | ✱ | Drop-down, **multiple selections allowed** | Values come from the SharePoint list |
| Related to | ✱ | Drop-down, single | Values come from the SharePoint list |
| Weight | ✱ | Drop-down, single | Values come from the SharePoint list (percentages) |
| KPI status | ✱ | Drop-down, single | Values come from the SharePoint list. "No longer applicable" removes the KPI from the weight total |

**Buttons**

| Button | When shown | Result |
|---|---|---|
| ✕ / Close / click outside | Always | Closes the pop-up. Drafts stay in the list while the app stays open |
| **Reset** | Always | Clears the form fields (does not delete drafts) |
| **Add to draft** | New KPI | Adds the KPI to the draft list → "KPI added to your draft list. Select Submit when you are done." |
| **Update draft** | After selecting **Edit** on a draft | Updates the draft → "Draft KPI updated." |
| **Save & resubmit** | Editing a submitted KPI | Saves the changes, sets Approval to **Pending**, closes → "KPI updated and sent back to your manager for approval." |
| Draft row **Edit** / **Remove** | Draft list | Loads the draft into the form / removes it → "KPI removed from draft." |
| **Submit to manager** | New KPIs (hidden while editing a submitted KPI). Disabled when there are no drafts | See section 3 |

If any required field is empty: **"Please fill in all required KPI information."** (warning, nothing saved).

Draft panel heading: **"Draft KPIs (n)   ·   weight after submit: xx%"**. This is the current total plus all drafts, so the employee can check they reach 100% before submitting.

---

## 3. Workflow: create and submit KPIs

1. **KPI Setting → My KPIs.** Check the Performance year is the current year.
2. Select **+  Add New KPI**.
3. Complete every starred field and select **Add to draft**. Repeat for each KPI. The form clears after each one.
4. Watch **weight after submit** in the draft panel and aim for **100%**.
5. Optional: **Edit** a draft, change it, then **Update draft**. Or **Remove** it.
6. Select **Submit to manager**.
   - If the total would be over 100%: **"Total weight would be X%. It cannot be more than 100%."** Nothing is submitted.
   - Otherwise every draft is saved with Approval **Pending**, the drafts are cleared, the pop-up closes, and the manager receives the email **"KPI Submission for Approval"**.
   - Message: **"KPIs submitted to your manager."** If the total is below 100% the message adds **"Note: your total weight is X%, it must reach 100%."** and shows as a warning.
7. The KPIs now appear in the list as **Pending**.

## 4. Workflow: after the manager decides

| Outcome | What the employee sees | What to do |
|---|---|---|
| Approved | Green **Approved** pill. **Edit** disappears | Nothing. The KPI appears in the Mid-Year and End-Year assessments* |
| Rejected | Red **Rejected** pill. An email "Your KPI needs revision" (or "...returned for revision") with the manager's comment | Select **Edit**, fix the KPI, then **Save & resubmit** → Pending again |
| Still Pending | Amber pill | Edit is still allowed. Each save resubmits it |

\*Only once the matching assessment rows exist (see F-19).

## 5. Responsibilities

| Employee | Line manager |
|---|---|
| Write clear, measurable KPIs with success criteria | Review each KPI for clarity and alignment |
| Keep the total weight at exactly 100% (excluding rejected and not-applicable KPIs) | Approve or reject. Give a reason when rejecting |
| Resubmit rejected KPIs promptly | Use **Approve all pending** only when the total is 100% |
| Keep the KPI status up to date (it can only be changed while a KPI is Pending or Rejected) | |

## 6. Conditional visibility and disabled states

| Element | Rule |
|---|---|
| Edit (KPI row) | Visible only when Approval is blank, Pending or Rejected |
| Weight and Due date columns, table header | Hidden when the module is narrower than 900 px |
| Submit to manager | Disabled when the draft list is empty. Hidden while editing a submitted KPI |
| Draft list and "weight after submit" | Hidden while editing a submitted KPI |
| "Drafts are kept on this device until you submit." | Hidden on narrow pop-ups (< 520 px) |
| Empty-state message | Shown when the filtered list is empty |

## 7. Flags relevant to KPI Setting
F-05 drafts are not persisted · F-06 no email on resubmit · F-07 weight checks differ between employee and manager · F-11 records are matched by display name · F-20 the KPI year is always the current calendar year. See *14 · QA Checklist* for details.
