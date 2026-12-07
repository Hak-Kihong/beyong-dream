# 15 · Reusable Video Production Templates

Use these templates for any new Performance Management video. Every storyboard in `08-storyboards/` was built from one of them. To create a new video, copy an entry in `source/videos-*.yaml`, set `template:` and run `python3 source/build.py`. The opening, recap (full template) and closing scenes are added automatically.

---

## T-FULL · Full tutorial (5–10 minutes)
**Use for:** complete user journeys with several screens (for example E02, M02).

| Block | Time | Content |
|---|---|---|
| Opening title | 0:00–0:12 | Branded opening + a one-sentence promise ("In this video you'll…") |
| Context | 0:12–0:40 | Where we are in the cycle and the starting screen |
| Chapters 1–3 | 0:40–end −1:00 | 6–12 scenes of 20–50 s each. A chapter card before each chapter |
| Tips / warnings | in context | Amber callout + narration ("One important tip…") |
| Recap | last 30 s before closing | Checklist of 3–5 steps |
| Closing | 10–12 s | "You're all set", takeaway, up next |

Scene rules: one action per scene, and narration explains **what** to do, **why** it matters and **what happens next**.

## T-QUICK · Quick tutorial (1–3 minutes)
**Use for:** one task on one screen (for example E03, E05, M04).

| Block | Time | Content |
|---|---|---|
| Opening | 0:00–0:08 | Short title card + one-line purpose |
| Steps | 3–6 scenes × 20–45 s | Minimal chapter cards (use the step pill only) |
| Closing | 8–10 s | Next video pointer |

## T-SINGLE · Single-feature demonstration (30–90 seconds)
**Use for:** one button or one view (for example E07, or cut-downs such as "How to Reject a KPI").

| Block | Time | Content |
|---|---|---|
| Opening | 0:00–0:05 | Title only, no music sting |
| Demo | 2–3 scenes | Click → result → why it matters |
| Closing | 5–8 s | One tip and a link to the full video |

**Ready-made cut-downs** from existing storyboards: E02 scene 9 (Edit/Remove draft) · E03 scene 6 (Save & resubmit) · M02 scenes 7–8 (Reject with comment) · M02 scene 10 (Approve all pending) · E06 scene 5 (Acknowledge) · M05 scene 6 (Add rating).

## T-EMP · Employee training format
- Audience voice: "you", supportive and reassuring. Explain consequences ("your manager is notified", "your comments are locked").
- Always show where the employee ends up and what status they should see.
- Include at least one "common mistake" callout per video.
- Demo account: **Alex Demo** (employee). Never show a manager-only screen in an employee video, except E01's menu mention.

## T-MGR · Manager training format
- Audience voice: "you" as a people leader. Emphasise quality of feedback and timeliness.
- Open with the triggering email (subject only, mailbox blurred) so managers recognise it.
- Always show the team-list status before and after the action (monitoring habit).
- Demo accounts: **Morgan Demo** (manager), **Alex Demo** and **Jamie Demo** (direct reports).

## T-FAQ · Troubleshooting and FAQ format
| Block | Content |
|---|---|
| Opening | "Something not working as expected?" |
| Q&A chapters | 20–35 s each: **Question card** (chapter style) → **symptom on screen** → **fix** → on-screen rule ("Q1 · Check the year filter") |
| Closing | Who to contact and what to send (a screenshot of the message) |

Add new questions by appending scenes to T01 in `source/videos-hr-faq.yaml`. Base every answer on an actual app message listed in the Feature Guides.

---

## Blank storyboard row (for manual drafting)

| Scene | Duration | Screen | Action | Navigation | Mouse Movement | Visual Highlight | Voice-over | On-screen Text | Transition |
|---|---|---|---|---|---|---|---|---|---|
| n | __s | App area → panel | What the presenter does | Menu → tab | Click target | Element to emphasise | Exact narration | Lower-third text | Cut / dissolve |

## YAML scene template
```yaml
    - dur: 30
      screen: KPI Setting → My KPIs
      action: One sentence describing the action.
      nav: Left menu → KPI Setting → tab My KPIs
      mouse: Click <exact button label>.
      highlight: <element>
      vo: >-
        Exact narration. Say what to do, why, and what happens next.
      text: Short lower-third text
      transition: Cut
      rec:
        enter: <demo data reference>
        fields: <fields completed>
        result: <exact app message or state>
        pause: <how long to hold>
        zoom: <percentage and element>
        callout: <callout text>
```
