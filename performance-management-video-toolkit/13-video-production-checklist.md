# 13 · Video Production Checklist

Work through the phases in order. ☐ = to do. Owners: **HR** (content owner), **IT** (Power Platform admin), **Prod** (recording and editing), **VO** (voice talent or TTS operator).

## Phase 0: Safe recording environment (IT + HR) · must be complete before any recording
- ☐ A **training copy** of Your HR Partner exists and points to **test copies** of: Goal Setting – HR, Mid-Year Assessment (KPI Setting), End-Year Assessment (KPI Setting), Employee Rating – HR, Rating for Employee.
- ☐ Demo accounts exist in the training tenant (or as approved test accounts): **Alex Demo** (employee), **Jamie Demo** (employee), **Morgan Demo** (manager of Alex and Jamie, with the reporting line set in Microsoft 365), **HR mailbox (training)**, and one **allow-listed analytics account**.
- ☐ Demo accounts have neutral profile photos and job titles (for example "Customer Service Officer", "Team Lead").
- ☐ Outlook emails from demo actions go only to demo mailboxes. **No real employee or manager receives anything.**
- ☐ The process that creates mid-year and end-year assessment rows works in the training environment (QA flag F-19).
- ☐ Final ratings can be placed in the test *Rating for Employee* list for E07 and H02 (QA flag F-01).
- ☐ Decision recorded on each **open QA flag** (14 · QA Checklist): fix before recording, or record around it as written in the storyboards.

## Phase 1: Demo Data Sheet (HR fills in the bracketed values once)

| Ref | Field values |
|---|---|
| DEMO-KPI-1 | **Title:** Reduce average customer-claim turnaround to 5 working days · **Detail:** Average working days from complete claim receipt to decision, measured monthly from the claims report. Target: 5 days or less by 31 December. · **Due:** 31 Dec (current year) · **Category:** [choose] · **Related to:** [choose] · **Weight:** 40% [use the closest list value] · **KPI status:** [choose an active status] |
| DEMO-KPI-2 | **Title:** Achieve 95% on-time delivery of monthly service reports · **Detail:** Reports delivered by the 5th working day of each month; target 95% across the year, tracked in the team report log. · **Weight:** 30% · other fields as above |
| DEMO-KPI-3 (draft version) | **Title:** Improve processes · **Detail:** Make our processes better. · **Weight:** 30%. Deliberately vague, so the manager rejects it in M02 |
| DEMO-KPI-3 (revised) | **Title:** Complete two process-improvement initiatives · **Detail:** Two documented improvements approved by the department head by 30 November, each with a measured time or cost saving. |
| JAMIE-KPI-1/2 | Two clear KPIs at 60% + 40% (= 100%) for the Approve-all demo |
| REJECT-COMMENT | Please make this KPI measurable: name the specific initiatives, the target number and how you'll measure the saving. |
| APPROVE-ALL-COMMENT | Great, clear KPIs. Approved. Let's review progress at mid-year. |
| MY-SELF-1 | Average turnaround is now 6.2 days, down from 8 in January. The new triage checklist helped. I need support with access to the claims dashboard. |
| MY-SELF-2 | 5 of 6 reports delivered on time (83%). One delay was caused by late data from Finance; I've agreed a new cut-off date with them. |
| MY-SELF-3 | First initiative (digital intake form) is live and saves about 2 hours a week. The second is in planning. |
| MY-OVERALL | Good progress on turnaround and the first improvement. My focus for the second half is on-time reporting and launching the second initiative. |
| MY-MGR-1 / 2 / 3 | Strong improvement, keep tracking weekly. · Good fix with Finance; aim for 6 of 6 next half. · Great result on the intake form; please share it with the wider team. |
| MY-MGR-OVERALL | Solid first half with measurable results. Strengths: ownership and problem-solving. Development area: earlier escalation of dependencies. |
| MY-ACK | Thank you. We discussed this on [date]; I agree with the development focus. |
| EY-SELF-1..3, EY-OVERALL | Year-end versions of the above (for example "Average turnaround 4.8 days in Q4, target achieved.") |
| EY-MGR-1..3, EY-MGR-OVERALL | Year-end manager versions |
| Demo rating | Alex Demo: Effective → edited to Highly Effective (M05) |

## Phase 2: Pre-production (HR + Prod)
- ☐ Read 01–04 (overview and feature guides) and the storyboard for the video.
- ☐ Agree the recording order: **E02 → M02 → E03 → (manager re-approves KPI 3) → E04 → M03 → E06 → E05 → M04 → M05 → E07 → H02 → H03 → H01 → M01 → E01 → T01.** Each video creates the data state the next one needs.
- ☐ Before each video, set the data state listed under **Prerequisites** (series guides 05–07).
- ☐ Approve the voice-over script (09) with HR. Lock the wording.

## Phase 3: Recording setup (Prod)
- ☐ Display 1920 × 1080, browser full screen, 100% zoom, one tab, extensions and bookmarks hidden, OS notifications off.
- ☐ Signed in as the correct demo account (see 10 · Recording Instructions).
- ☐ Cursor highlighting on (halo `#1746FF` at 25%, click ripple).
- ☐ The capture tool records at 60 fps, without system audio.
- ☐ A test recording of 10 s has been checked for sharpness and lag.

## Phase 4: Recording (Prod)
- ☐ Record scene by scene, following 10 · Recording Instructions, with a 2 s handle before and after each action.
- ☐ Wait for loading to finish after each click, and keep the notification banners readable.
- ☐ Re-take any scene where a real (non-demo) name, photo or email appears, or blur it in the edit.
- ☐ Log the take numbers against the scene numbers.

## Phase 5: Voice-over (VO)
- ☐ Record in a quiet room or use the approved TTS voice. Target −16 LUFS, peak −3 dBFS.
- ☐ One file per scene, named `<ID>-S<scene>.wav`.
- ☐ Check pronunciation of KPI, FY and HR (see 09).

## Phase 6: Edit (Prod)
- ☐ Assemble per the storyboard. Apply the zooms, highlights and callouts from 10 and 11.
- ☐ Add the opening, chapter, recap and closing cards (12 · Branding and 11 · AI prompts).
- ☐ Import `captions/<ID>.srt`, then re-time it to the final narration and fix line breaks.
- ☐ Audio: voice −16 LUFS, music bed −28 dB only on the title, recap and closing.
- ☐ Export H.264 1920 × 1080, 30 fps, 10–12 Mbps, AAC 48 kHz.

## Phase 7: Review and approval
- ☐ Content review by HR against 14 · QA Checklist (accuracy).
- ☐ Branding review against 12.
- ☐ Accessibility: captions are accurate, contrast is checked, and nothing important is conveyed by colour alone.
- ☐ Sign-off by the HR owner, with date and version recorded.

## Phase 8: Publish
- ☐ Naming: `YHP-PM-<ID>-<short-title>-v1.mp4` and `.en.srt`. Thumbnail at 1280 × 720.
- ☐ Upload to the agreed channel (for example Microsoft Stream or the LMS) with the title, description (learning objectives) and audience tags.
- ☐ Link the videos from the portal's help area, or announce them to the series audience.
- ☐ Schedule a review whenever the app is updated (re-run the QA cross-check).
