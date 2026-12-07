# 11 · AI Video Generation Prompts

Prompts for AI-assisted production tools (motion-graphics generators, AI editors, caption tools, TTS). **Rule:** AI may create title cards, transitions, callouts, captions and voice. It must **never** generate, redraw or replace the Power Apps interface. Every app screen comes from the authentic screen recording.

## Shared style block (prepend to every prompt)

```text
Brand: "Your HR Partner" · Module: Performance Management. Style: minimal, professional, corporate, flat, generous white space. Colours: primary #1746FF, background #F5F7FB, cards #FFFFFF with 16 px radius and soft shadow, text #172033, success #16A36A. Font: Inter (fallback Segoe UI), modern sans-serif. Format 16:9, 1920×1080, 30 fps. Language: English. No stock people, no fake software UI, no extra logos, no lens flares.
```

## E01

### Welcome to Performance Management in Your HR Partner

**1 · Animated introduction**

```text
[Shared style block] Create a 17-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Welcome to Performance Management in Your HR Partner" types on in #172033, bold 64 px, with the subtitle "Employee series · E01 · 2:38" in 28 px. A simple icon that hints at "Overview (KPI Setting, Rating)" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:17–0:37: Show the full screen, then circle the header. Auto-follow cursor; 125% on the header; soft spotlight (dim the rest to 60%) on: Header bar (greeting, photo, name, job title).
- 0:37–1:07: Point at each menu item in turn. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Menu items KPI Setting and Rating; dashed outline on the Manager Approval slot.
- 1:07–1:42: Select each tab in turn, then return to My KPIs. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Tab bar; the active tab turns blue.
- 1:42–2:02: Open the Performance year dropdown and show the options, then close it without changing. Auto-follow cursor; 150% on the dropdown; soft spotlight (dim the rest to 60%) on: Performance year dropdown.
- 2:02–2:27: Open Rating and show My Rating. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Latest rating card and Rating History.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/5" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Manager Approval appears only for people managers"
- "Shows All plus the last three years"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:17 "Your HR Partner · signed in as you"
- 0:37 "KPI Setting · Rating · Manager Approval (people managers only)"
- 1:07 "My KPIs → Mid-Year Assessment → End-Year Assessment"
- 1:42 "Tip - check the Performance year first"
- 2:02 "Rating → My Rating"
Closed captions: burn-in optional; import captions/E01.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Smooth pan to the left menu
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Fade to closing
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 11-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "The viewer knows where every part of their performance year happens in the app." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · E02 · Setting Your KPIs: From Draft to Manager Approval". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → E01.
```

---

## E02

### Setting Your KPIs: From Draft to Manager Approval

**1 · Animated introduction**

```text
[Shared style block] Create a 18-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Setting Your KPIs: From Draft to Manager Approval" types on in #172033, bold 64 px, with the subtitle "Employee series · E02 · 7:05" in 28 px. A simple icon that hints at "KPI Setting" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:18–0:43: Show the empty My KPIs page and the weight panel at 0%. Auto-follow cursor; 130% on the weight panel; soft spotlight (dim the rest to 60%) on: Weight panel (0%) and the message Total weight must reach 100%.
- 0:43–1:03: Open the KPI form. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: + Add New KPI button (pulse).
- 1:03–1:48: Type the title and detail of DEMO-KPI-1. Auto-follow cursor; 140% on the two text boxes; soft spotlight (dim the rest to 60%) on: KPI title and KPI detail fields (red asterisk callout).
- 1:48–2:23: Point at KPI year, then pick the due date. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: KPI year (read-only) and Due date.
- 2:23–3:08: Select Category, Related to, Weight and KPI status. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Category (multi-select), Related to, Weight, KPI status.
- 3:08–3:38: Add to draft and show the draft panel. Auto-follow cursor; 140% on the draft heading; soft spotlight (dim the rest to 60%) on: Success message, then the heading Draft KPIs (1) · weight after submit: 40%.
- 3:38–4:18: Add DEMO-KPI-2 and DEMO-KPI-3 (sped up 2x in edit). Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: The draft count rising to 3 and the weight to 100%.
- 4:18–4:53: Edit a draft, change one word, then Update draft. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Draft row Edit and Remove buttons; the Update draft button label.
- 4:53–5:18: Point at the footer note, then explain the drafts warning. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Footer note plus a warning callout.
- 5:18–5:58: Submit to manager. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Submit to manager button, then the success message.
- 5:58–6:28: Show the list with Pending approval pills and the weight panel at 100%. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Amber Pending pills; message Total weight is complete (100%).
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/11" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Fields marked * are required"
- "Category allows more than one choice"
- "Aim for exactly 100%"
- "Remove deletes a draft before submission"
- "Drafts are lost if you close or refresh the app before submitting"
- "Training environment only - this sends a real email"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:18 "Your total weight must reach 100%"
- 0:43 "Step 1 · Add New KPI"
- 1:03 "Clear title + measurable success criteria"
- 1:48 "KPI year is automatic · choose a Due date"
- 2:23 "Category · Related to · Weight · KPI status"
- 3:08 "Add to draft → check "weight after submit""
- 3:38 "3 drafts · 100% ✓"
- 4:18 "Edit · Update draft · Remove"
- 4:53 "⚠ Submit before you close the app"
- 5:18 "Submit to manager → your manager is notified by email"
- 5:58 "Pending = waiting for your line manager"
Closed captions: burn-in optional; import captions/E02.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Zoom into the form
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Cut
- After scene 7: Cut
- After scene 8: Speed ramp (2x), then back to normal speed
- After scene 9: Cut
- After scene 10: Cut
- After scene 11: Fade back to the KPI list
- After scene 12: Fade to closing
- After scene 13: Fade to the closing card
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 12-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "Three KPIs totalling 100% are saved with Approval = Pending, and the line manager is notified by email." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · E03 · Tracking and Updating Your KPIs". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → E02.
```

---

## E03

### Tracking and Updating Your KPIs

**1 · Animated introduction**

```text
[Shared style block] Create a 12-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Tracking and Updating Your KPIs" types on in #172033, bold 64 px, with the subtitle "Employee series · E03 · 3:18" in 28 px. A simple icon that hints at "KPI Setting" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:12–0:42: Use the approval chips. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Chips All · Pending · Approved · Rejected.
- 0:42–1:02: Type the first word of a KPI title in search. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Search box.
- 1:02–1:32: View a KPI. Auto-follow cursor; 130% on the card; soft spotlight (dim the rest to 60%) on: KPI detail card.
- 1:32–2:02: Show the rejected KPI and the manager's email. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Red Rejected pill and Edit button. Insert the email "Your KPI needs revision" as a picture-in-picture.
- 2:02–2:47: Edit the rejected KPI and save. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Form title Edit KPI and the Save & resubmit button.
- 2:47–3:07: Show the Pending row, then a reminder callout. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Pending pill and a callout.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/6" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Edit is not available on Approved KPIs"
- "No automatic email on resubmission"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:12 "Filter by approval status"
- 0:42 "Search matches the start of the title"
- 1:02 "View = full KPI detail"
- 1:32 "Rejected → read your manager's comment"
- 2:02 "Edit → Save & resubmit → Pending"
- 2:47 "Tip - tell your manager you've resubmitted"
Closed captions: burn-in optional; import captions/E03.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Cut
- After scene 7: Fade to closing
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 11-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "The rejected KPI is corrected and back to Pending, and the employee knows how to track approval status." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · E04 · Completing Your Mid-Year Self-Assessment". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → E03.
```

---

## E04

### Completing Your Mid-Year Self-Assessment

**1 · Animated introduction**

```text
[Shared style block] Create a 16-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Completing Your Mid-Year Self-Assessment" types on in #172033, bold 64 px, with the subtitle "Employee series · E04 · 5:28" in 28 px. A simple icon that hints at "Rating (KPI Setting → Mid-Year Assessment)" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:16–0:36: Open the Mid-Year Assessment tab. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Tab Mid-Year Assessment.
- 0:36–1:11: Explain % completed and the three steps. Auto-follow cursor; 120% on the step cards; soft spotlight (dim the rest to 60%) on: % completed, then the step cards 1 → 2 → 3.
- 1:11–1:41: Walk through one KPI row. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Row parts.
- 1:41–2:26: Add a comment to KPI 1. Auto-follow cursor; 130% on the pop-up; soft spotlight (dim the rest to 60%) on: Pop-up eyebrow MID-YEAR SELF-ASSESSMENT, the hint text, the Save comment button.
- 2:26–2:56: Add comments to KPIs 2 and 3 (sped up), then show the overall hint. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: % completed rising; hint Add your comment to every approved KPI first (x of y done).
- 2:56–3:16: Edit an existing comment. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Edit button.
- 3:16–3:51: Write the overall comment. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Overall comment box and the now-enabled Submit assessment button.
- 3:51–4:31: Submit the assessment. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Success message, the button changing to ✓ Assessment submitted, Add/Edit buttons disappearing.
- 4:31–4:56: Show step 1 ticked and step 2 waiting. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Step 1 ✓ Submitted to your line manager; MANAGER FEEDBACK card.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/9" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Pending KPIs can't be assessed until approved"
- "Comments are locked after submission"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:16 "KPI Setting → Mid-Year Assessment"
- 0:36 "1 Self-assessment · 2 Manager review · 3 Acknowledgement"
- 1:11 "One comment per approved KPI"
- 1:41 "What went well · what you achieved · where you need support"
- 2:26 "Comment on every KPI to unlock the overall comment"
- 2:56 "Edit anytime before you submit"
- 3:16 "Overall comment = your half-year summary"
- 3:51 "Submitted → your manager is notified · comments are now locked"
- 4:31 "Next - your manager reviews"
Closed captions: burn-in optional; import captions/E04.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Speed ramp
- After scene 7: Cut
- After scene 8: Cut
- After scene 9: Cut
- After scene 10: Fade to closing
- After scene 11: Fade to the closing card
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 12-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "The mid-year self-assessment is submitted, locked for editing, and the line manager is notified by email." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · E06 · Reading and Acknowledging Your Manager's Feedback". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → E04.
```

---

## E05

### Completing Your End-Year Self-Assessment

**1 · Animated introduction**

```text
[Shared style block] Create a 13-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Completing Your End-Year Self-Assessment" types on in #172033, bold 64 px, with the subtitle "Employee series · E05 · 2:38" in 28 px. A simple icon that hints at "Rating (KPI Setting → End-Year Assessment)" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:13–0:38: Open the End-Year tab. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Eyebrow END-YEAR ASSESSMENT and the description.
- 0:38–1:28: Add comments to all three KPIs (first in full, others sped up). Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Pop-up eyebrow END-YEAR SELF-ASSESSMENT.
- 1:28–2:08: Write the overall comment and submit. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Submit assessment, then ✓ Assessment submitted.
- 2:08–2:28: Show the steps. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Step 1 ✓.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/4" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- (none beyond the on-screen text)
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:13 "KPI Setting → End-Year Assessment"
- 0:38 "Results · evidence · learning"
- 1:28 "Submit assessment → manager notified"
- 2:08 "Next - manager review, then acknowledgement"
Closed captions: burn-in optional; import captions/E05.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Speed ramp on KPIs 2 and 3
- After scene 4: Cut
- After scene 5: Fade to closing
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 10-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "The end-year self-assessment is submitted and the manager is notified." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · E06 · Reading and Acknowledging Your Manager's Feedback". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → E05.
```

---

## E06

### Reading and Acknowledging Your Manager's Feedback

**1 · Animated introduction**

```text
[Shared style block] Create a 11-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Reading and Acknowledging Your Manager's Feedback" types on in #172033, bold 64 px, with the subtitle "Employee series · E06 · 3:02" in 28 px. A simple icon that hints at "Rating (KPI Setting → Mid-Year / End-Year Assessment)" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:11–0:36: Show the notification email, then open the tab. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Email subject "Your mid-year assessment has been reviewed".
- 0:36–1:16: Read per-KPI comments and open View. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Manager comment text; View pop-up fields.
- 1:16–1:41: Read the overall feedback. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: MANAGER FEEDBACK card.
- 1:41–2:26: Acknowledge with a comment. Auto-follow cursor; 130% on the pop-up text; soft spotlight (dim the rest to 60%) on: Explanation text in the pop-up; Comment on acknowledgement *.
- 2:26–2:51: Show that end-year works the same way. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Acknowledge button on the End-Year hero.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/5" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Blur all mailbox details except the subject"
- "Do not narrate the end-year comment box (QA flag F-03)"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:11 "You've got feedback"
- 0:36 "Manager comment per KPI"
- 1:16 "Read and discuss before you acknowledge"
- 1:41 "Acknowledge ≠ agree with every point"
- 2:26 "Same steps at end-year"
Closed captions: burn-in optional; import captions/E06.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cross-dissolve from the email to the app
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Fade to closing
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 11-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "The feedback is acknowledged and step 3 shows a tick." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · E07 · Viewing Your Performance Rating". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → E06.
```

---

## E07

### Viewing Your Performance Rating

**1 · Animated introduction**

```text
[Shared style block] Create a 9-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Viewing Your Performance Rating" types on in #172033, bold 64 px, with the subtitle "Employee series · E07 · 1:40" in 28 px. A simple icon that hints at "Rating → My Rating" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:09–0:34: Open My Rating and point at the FY selector. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: FY dropdown; badge FY yyyy · Finalized.
- 0:34–1:09: Read the rating card and the scale. Auto-follow cursor; 130% on the rating card; soft spotlight (dim the rest to 60%) on: Score, rating name, description; the highlighted bar on the 1–5 scale.
- 1:09–1:29: Show history. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Row - FY, date, Rated by, badge.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/3" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- (none beyond the on-screen text)
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:09 "Rating → My Rating"
- 0:34 "1 Unsatisfactory → 5 Exceptional"
- 1:09 "Your rating history"
Closed captions: burn-in optional; import captions/E07.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Cut
- After scene 4: Fade to closing
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 11-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "The employee can read their finalised rating and history." (28 px, max 2 lines). End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → E07.
```

---

## M01

### Your Manager Approval Dashboard

**1 · Animated introduction**

```text
[Shared style block] Create a 11-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Your Manager Approval Dashboard" types on in #172033, bold 64 px, with the subtitle "Line Manager series · M01 · 2:50" in 28 px. A simple icon that hints at "Manager Approval" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:11–0:36: Open Manager Approval. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Menu item and page header.
- 0:36–1:01: Show the year filter, Refresh and the IDP note. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Year dropdown, Refresh button, IDP note.
- 1:01–1:41: Explain the team list and statuses on each tab. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Status pills - "1 pending", Up to date, To review, Not submitted, Reviewed, Acknowledged.
- 1:41–2:06: Search for a team member. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Search box and the direct report count.
- 2:06–2:41: Select a person, then reopen the list. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Employee header (photo, job, status); ☰ button.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/5" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "To review and "pending" = your action"
- "☰ re-opens the team list"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:11 "Manager Approval - for people managers"
- 0:36 "Year · Refresh"
- 1:01 "Waiting for you = listed first"
- 1:41 "Search your team"
- 2:06 "Select a person · ☰ to switch"
Closed captions: burn-in optional; import captions/M01.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Fade to closing
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 9-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "The manager can see, for each phase, which team members need their action." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · M02 · Reviewing, Approving and Rejecting Team KPIs". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → M01.
```

---

## M02

### Reviewing, Approving and Rejecting Team KPIs

**1 · Animated introduction**

```text
[Shared style block] Create a 17-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Reviewing, Approving and Rejecting Team KPIs" types on in #172033, bold 64 px, with the subtitle "Line Manager series · M02 · 5:51" in 28 px. A simple icon that hints at "Manager Approval → Team KPI Setting" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:17–0:42: Show the KPI Submission for Approval email, then open the app. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Email subject; Team KPI Setting tab.
- 0:42–1:02: Select the employee with pending KPIs. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Status pill "3 pending".
- 1:02–1:37: Explain the stats line and the weight warning. Auto-follow cursor; 140% on the stats line; soft spotlight (dim the rest to 60%) on: Total weight: 100% · 3 pending · 0 approved · 0 rejected.
- 1:37–2:12: Read each KPI. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: KPI row content.
- 2:12–2:42: Approve KPI 1 and KPI 2 individually. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: ✓ Approve button; pill turns green.
- 2:42–3:27: Type the rejection reason, then reject KPI 3. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Comment label (required when rejecting); Reject button.
- 3:27–3:47: Clear the comment box. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Comment box.
- 3:47–4:12: Switch to the second employee. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Stats line: Total weight 100% · 2 pending.
- 4:12–4:52: Approve all pending with an optional comment. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: ✓ Approve all pending; Reject all pending.
- 4:52–5:17: Show updated statuses. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Status pills.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/10" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Blur mailbox details"
- "The warning appears when the total ≠ 100%"
- "Training environment only - this sends a real email"
- "Not cleared automatically"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:17 "KPI Submission for Approval"
- 0:42 "Start with "pending""
- 1:02 "Check the total weight first"
- 1:37 "Specific · measurable · weighted · dated"
- 2:12 "✓ Approve - one KPI at a time"
- 2:42 "Comment first → then Reject"
- 3:27 "Tip - clear the box after rejecting"
- 3:47 "Complete set at 100%"
- 4:12 "✓ Approve all pending · requires 100%"
- 4:52 "Resubmitted KPIs return as "pending""
Closed captions: burn-in optional; import captions/M02.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cross-dissolve
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Cut
- After scene 7: Cut
- After scene 8: Cut
- After scene 9: Cut
- After scene 10: Cut
- After scene 11: Fade to closing
- After scene 12: Fade to the closing card
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 11-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "Pending KPIs are approved or returned with clear feedback, and employees are notified where applicable." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · M03 · Conducting the Mid-Year Review". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → M02.
```

---

## M03

### Conducting the Mid-Year Review

**1 · Animated introduction**

```text
[Shared style block] Create a 12-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Conducting the Mid-Year Review" types on in #172033, bold 64 px, with the subtitle "Line Manager series · M03 · 5:16" in 28 px. A simple icon that hints at "Manager Approval → Mid-Year Review" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:12–0:37: Open the tab and select the employee. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Status pill To review.
- 0:37–1:12: Explain the hero and steps. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Status sentence; % your review completed; step cards.
- 1:12–1:42: Walk through a KPI row. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Needs comment pill; Employee self-assessment box.
- 1:42–2:27: Add a comment on KPI 1. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Pop-up header MID-YEAR REVIEW · name; employee self-assessment block; hint text.
- 2:27–2:57: Comment on KPIs 2 and 3 (sped up). Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: % your review completed rising.
- 2:57–3:37: Read the employee's overall comment and write the overall review. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Both cards.
- 3:37–4:17: Submit the review. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Success message; status pill → Reviewed; button → Update review.
- 4:17–4:47: Explain editing before and after acknowledgement. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Status sentence: you can still edit.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/8" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Employees see per-KPI comments immediately"
- "Training environment only - this sends a real email"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:12 "To review = ready for you"
- 0:37 "Your progress · their progress"
- 1:12 "Read their view first"
- 1:42 "Results · strengths · areas to develop"
- 2:27 "Comment on every KPI"
- 2:57 "Summarise strengths, results and development areas"
- 3:37 "Submit review → employee asked to acknowledge"
- 4:17 "Editable until acknowledged"
Closed captions: burn-in optional; import captions/M03.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Speed ramp
- After scene 7: Cut
- After scene 8: Cut
- After scene 9: Fade to closing
- After scene 10: Fade to the closing card
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 10-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "The mid-year review is submitted and the employee is asked by email to acknowledge it." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · M04 · Conducting the End-Year Review". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → M03.
```

---

## M04

### Conducting the End-Year Review

**1 · Animated introduction**

```text
[Shared style block] Create a 10-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Conducting the End-Year Review" types on in #172033, bold 64 px, with the subtitle "Line Manager series · M04 · 2:35" in 28 px. A simple icon that hints at "Manager Approval → End-Year Review" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:10–0:35: Open the tab and select the employee. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Status To review; eyebrow END-YEAR REVIEW.
- 0:35–1:05: Open View on a KPI. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: View button and pop-up.
- 1:05–1:50: Comment on each KPI (first in full, others sped up). Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Pop-up header END-YEAR REVIEW · name.
- 1:50–2:25: Write the overall review and submit. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Success message; status → Reviewed.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/4" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Verify the pop-up content in the test environment first (QA flag F-04)"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:10 "End-Year Review"
- 0:35 "View = full KPI details"
- 1:05 "Final results · next year"
- 1:50 "Submit review"
Closed captions: burn-in optional; import captions/M04.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Cut
- After scene 4: Speed ramp
- After scene 5: Fade to closing
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 10-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "The end-year review is submitted and the employee is asked to acknowledge." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · M05 · Rating Your Team's Performance". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → M04.
```

---

## M05

### Rating Your Team's Performance

**1 · Animated introduction**

```text
[Shared style block] Create a 14-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Rating Your Team's Performance" types on in #172033, bold 64 px, with the subtitle "Line Manager series · M05 · 5:04" in 28 px. A simple icon that hints at "Rating → My Team Rating / Team Structure" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:14–0:39: Open My Team Rating. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Tab My Team Rating; FY dropdown.
- 0:39–1:09: Explain the stats and progress. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Stats tiles and progress bar.
- 1:09–1:34: Use the status chips and search. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Chips and search box.
- 1:34–1:59: Explain a card. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Card parts.
- 1:59–2:49: Add a rating. Auto-follow cursor; 125% on the option list; soft spotlight (dim the rest to 60%) on: Five options with descriptions; selected ✓.
- 2:49–3:19: Edit a saved rating. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Status Saved; title Edit employee rating; footer note.
- 3:19–3:54: Explain Submitted and employee visibility. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: ✓ Submitted (disabled).
- 3:54–4:34: Rate from the org chart. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Direct report cards; + Add rating.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/8" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Search applies when you leave the box"
- "Do not show or describe a bulk "Submit all" button (QA flag F-01)"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:14 "Rating → My Team Rating"
- 0:39 "Direct reports · Completed · Pending"
- 1:09 "Filter · search"
- 1:34 "● Not Rated"
- 1:59 "Choose the level that best reflects performance"
- 2:49 "Saved = still editable"
- 3:19 "Submitted = locked · visible to the employee"
- 3:54 "Team Structure → + Add rating"
Closed captions: burn-in optional; import captions/M05.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Cut
- After scene 7: Cut
- After scene 8: Cut
- After scene 9: Fade to closing
- After scene 10: Fade to the closing card
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 11-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "Every direct report has a Saved rating that remains editable until it is finalised." (28 px, max 2 lines). End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → M05.
```

---

## H01

### The Performance Cycle End to End: An HR Guide

**1 · Animated introduction**

```text
[Shared style block] Create a 16-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "The Performance Cycle End to End: An HR Guide" types on in #172033, bold 64 px, with the subtitle "HR Administrator series · H01 · 6:49" in 28 px. A simple icon that hints at "KPI Setting, Rating, Manager Approval" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:16–1:01: Animate the 13-stage cycle from the Overview. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Each stage lights up in sequence.
- 1:01–1:51: Show the KPI list and weight panel. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Weight rule message; Pending, Approved and Rejected pills.
- 1:51–2:36: Show approve and reject controls. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Bulk buttons; comment box.
- 2:36–3:26: Show the steps and locks. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Step cards; lock hint.
- 3:26–4:11: Show the review statuses. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Status pills.
- 4:11–5:01: Show the Saved and Submitted statuses. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Saved vs Submitted.
- 5:01–5:41: Preview analytics. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Actual vs Target.
- 5:41–6:16: Show the list of external dependencies. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Checklist items appear one by one.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/8" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Confirm with IT how assessment rows are created (QA flag F-19)"
- "Bulk submit is unavailable in this build (QA flag F-01)"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:16 "KPIs → Mid-Year → End-Year → Rating"
- 1:01 "Pending → Approved / Rejected → resubmit"
- 1:51 "Reject needs a comment · Approve all needs 100%"
- 2:36 "Assessment rows must exist before the window opens"
- 3:26 "Not submitted → To review → Reviewed → Acknowledged"
- 4:11 "Saved (editable) → Submitted (final, visible)"
- 5:01 "Rating Analytics → calibration"
- 5:41 "Microsoft 365 managers · assessment rows · final ratings"
Closed captions: burn-in optional; import captions/H01.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Wipe to screen recording
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Cut
- After scene 7: Cut
- After scene 8: Cut
- After scene 9: Fade to closing
- After scene 10: Fade to the closing card
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 13-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "HR can answer process questions and support users at every stage." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · H02 · Using Rating Analytics for Calibration". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → H01.
```

---

## H02

### Using Rating Analytics for Calibration

**1 · Animated introduction**

```text
[Shared style block] Create a 11-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Using Rating Analytics for Calibration" types on in #172033, bold 64 px, with the subtitle "HR Administrator series · H02 · 2:45" in 28 px. A simple icon that hints at "Rating → Rating Analytics" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:11–0:36: Open the tab. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Tab and header HR & MANAGEMENT INSIGHTS.
- 0:36–1:01: Select the year and a division. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: FY dropdown and DIVISION filter.
- 1:01–1:31: Read the cards. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Total Employees Rated; level cards; Improvement Required.
- 1:31–2:11: Compare actual vs target. Auto-follow cursor; 130% on the distribution card; soft spotlight (dim the rest to 60%) on: Bars, target markers, variance pills (amber above / red below / green on target), insight text.
- 2:11–2:36: Search an employee. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Search box and result row.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/5" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Use demo data only - never show real employees' ratings"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:11 "Restricted to approved accounts"
- 0:36 "FY · Division"
- 1:01 "Counts and % by level"
- 1:31 "Actual vs Target → calibrate"
- 2:11 "Find an individual rating"
Closed captions: burn-in optional; import captions/H02.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Cut
- After scene 6: Fade to closing
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 9-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "HR can identify where the distribution deviates from target and prepare calibration discussions." (28 px, max 2 lines). A next-video card slides in from the right: "Up next · H03 · Team Structure, HR Rating Access and Monitoring Limits". End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → H02.
```

---

## H03

### Team Structure, HR Rating Access and Monitoring Limits

**1 · Animated introduction**

```text
[Shared style block] Create a 11-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Team Structure, HR Rating Access and Monitoring Limits" types on in #172033, bold 64 px, with the subtitle "HR Administrator series · H03 · 2:42" in 28 px. A simple icon that hints at "Rating → Team Structure; Manager Approval" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:11–0:41: Open Team Structure. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: SELECTED MANAGER card; direct reports grid.
- 0:41–1:16: Drill down and move up. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: The "n reports ›" button; REPORTS TO (tap to move up).
- 1:16–1:51: Show + Add rating on any card (HR mailbox). Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: + Add rating.
- 1:51–2:31: Show the HR mailbox's Manager Approval view, then the summary graphic. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Team count; the "Where to monitor" graphic.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/4" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- "Other users see "You are not allowed to navigate upward in the org chart.""
- "Do not save a rating in this scene"
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:11 "Team Structure"
- 0:41 "Drill down · move up"
- 1:16 "HR mailbox → + Add rating on any card"
- 1:51 "Monitoring - manager views · Analytics · (no org-wide completion report)"
Closed captions: burn-in optional; import captions/H03.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Cut
- After scene 3: Cut
- After scene 4: Cut
- After scene 5: Fade to closing
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 11-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "HR understands their special access and the limits of in-app monitoring." (28 px, max 2 lines). End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → H03.
```

---

## T01

### Performance Management Troubleshooting and FAQ

**1 · Animated introduction**

```text
[Shared style block] Create a 12-second animated opening. 0–1.5 s: background #F5F7FB with a soft #1746FF gradient sweep. 1.5–3 s: the "Your HR Partner" wordmark fades up, with the line "Performance Management" in #1746FF. 3 s+: the title "Performance Management Troubleshooting and FAQ" types on in #172033, bold 64 px, with the subtitle "All users series · T01 · 4:07" in 28 px. A simple icon that hints at "KPI Setting, Rating, Manager Approval" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. Hold the last frame 2 s. No app screenshots.
```

**2 · Screen recording (AI-assisted editing of the real capture)**

```text
Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. Apply these edits by timestamp:
- 0:12–0:42: Q1 - My KPIs or assessments are missing. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Performance year dropdown.
- 0:42–1:12: Q2 - I can't submit my KPIs. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Disabled Submit to manager; error Total weight would be X%.
- 1:12–1:37: Q3 - My drafts disappeared. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Draft list.
- 1:37–2:07: Q4 - I can't edit my KPI or comment. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Missing Edit buttons.
- 2:07–2:37: Q5 - Approve all pending doesn't work. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Weight warning.
- 2:37–3:02: Q6 - I can't see Manager Approval, or someone is missing from my team. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Menu; empty team message.
- 3:02–3:32: Q7 - I can't add a rating. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Disabled Not rated; ✓ Submitted.
- 3:32–3:57: Q8 - My rating doesn't appear. Auto-follow cursor; no zoom; soft spotlight (dim the rest to 60%) on: Message text.
Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.
```

**3 · Motion graphics**

```text
[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill "Step n/8" (top-left, #1746FF fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px #1746FF stroke, 4% #1746FF fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar #1746FF (use #16A36A for success, #E99A32 for warnings), 20 px text in #172033, arrow pointer, pop-in 0.25 s. Callout texts:
- (none beyond the on-screen text)
```

**4 · Text and captions**

```text
[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, #172033 30 px semibold, 6 px #1746FF accent bar, in 0.3 s / out 0.3 s. Lines in order:
- 0:12 "Q1 · Check the year filter"
- 0:42 "Q2 · Drafts · 100% · required fields"
- 1:12 "Q3 · Submit drafts before closing"
- 1:37 "Q4 · Approved and submitted items are locked"
- 2:07 "Q5 · Approve all = exactly 100%"
- 2:37 "Q6 · Team = Microsoft 365 reporting line"
- 3:02 "Q7 · Current year only · Submitted = locked"
- 3:32 "Q8 · Ratings appear once finalised"
Closed captions: burn-in optional; import captions/T01.srt. Style: Inter 34 px, white on #172033 at 80%, max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).
```

**5 · Visual transitions**

```text
[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:
- After scene 1: Fade through #F5F7FB into the first screen
- After scene 2: Chapter card
- After scene 3: Chapter card
- After scene 4: Chapter card
- After scene 5: Chapter card
- After scene 6: Chapter card
- After scene 7: Chapter card
- After scene 8: Chapter card
- After scene 9: Fade to closing
Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background #F5F7FB, chapter title in #1746FF.
```

**6 · Closing animation**

```text
[Shared style block] 10-second closing. A #16A36A check mark draws in a circle (0.6 s), then the text "You're all set" in #172033 56 px. Below it, the key takeaway: "Users can self-diagnose the eight most common issues." (28 px, max 2 lines). End on the "Your HR Partner · Performance Management" wordmark over the background #F5F7FB, then fade to black over 1 s.
```

**Optional · AI voice (TTS)**

```text
Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; 0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → T01.
```

---
