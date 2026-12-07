# Performance Management: Video Tutorial Toolkit

**Your HR Partner · Performance Management · KPI Setting · Rating · Manager Approval**

A production-ready toolkit for recording, editing and publishing training videos for employees, line managers and HR administrators. Every feature, label, message and rule was cross-checked against the full Power Apps YAML source. Nothing here describes behaviour the app does not have. Unclear or broken behaviour is flagged in *14 · QA Checklist*.

## Deliverables

| # | Deliverable | File |
|---|---|---|
| 1 | Performance Management Overview (cycle, statuses, roles, feature inventory, video library) | [01-performance-management-overview.md](01-performance-management-overview.md) |
| 2 | KPI Setting Feature and Workflow Guide | [02-kpi-setting-guide.md](02-kpi-setting-guide.md) |
| 3 | Rating Feature and Workflow Guide (self-assessments + rating hub) | [03-rating-guide.md](03-rating-guide.md) |
| 4 | Manager Approval Feature and Workflow Guide | [04-manager-approval-guide.md](04-manager-approval-guide.md) |
| 5 | Employee Video Tutorial Series | [05-employee-video-series.md](05-employee-video-series.md) |
| 6 | Line Manager Video Tutorial Series | [06-line-manager-video-series.md](06-line-manager-video-series.md) |
| 7 | HR Administrator Video Tutorial Series | [07-hr-administrator-video-series.md](07-hr-administrator-video-series.md) |
| 8 | Detailed Video Storyboards (one per video) | [08-storyboards/](08-storyboards/README.md) |
| 9 | Complete Voice-over Scripts | [09-voice-over-scripts.md](09-voice-over-scripts.md) |
| 10 | Screen Recording Instructions | [10-screen-recording-instructions.md](10-screen-recording-instructions.md) |
| 11 | AI Video Generation Prompts | [11-ai-video-generation-prompts.md](11-ai-video-generation-prompts.md) |
| 12 | Video Branding Guidelines | [12-video-branding-guidelines.md](12-video-branding-guidelines.md) |
| 13 | Video Production Checklist (incl. Demo Data Sheet) | [13-video-production-checklist.md](13-video-production-checklist.md) |
| 14 | Testing and Quality Assurance Checklist (incl. 21 QA findings) | [14-testing-and-qa-checklist.md](14-testing-and-qa-checklist.md) |
| + | Reusable Video Production Templates | [15-video-production-templates.md](15-video-production-templates.md) |
| + | Caption files (SRT, one per video) | [captions/](captions/) |
| + | Video library with computed timings | [video-library.md](video-library.md) |

## The video library at a glance
16 videos, about 64 minutes in total. 7 for employees, 5 for line managers, 3 for HR administrators and 1 troubleshooting/FAQ video for everyone. See [video-library.md](video-library.md).

## Read this first
1. **Record only in a training environment.** Submitting, approving, rejecting, reviewing and acknowledging all write to SharePoint, and most of them send real Outlook emails (01 §5, 13 Phase 0).
2. **The mid-year and end-year self-assessments are under KPI Setting**, not under the Rating menu. The Rating menu is the final 5-point performance rating.
3. **Blocker F-01:** the bulk "Submit all team ratings" step cannot be reached in this build. The rating videos are written around it. Ask IT to restore it, or to confirm the official finalisation process, before you record M05 and H01.
4. Review the 🟠 findings in *14 · QA Checklist*. The scripts already avoid narrating behaviour that is broken.

## How the toolkit is built
Deliverables 1–4 and 12–15 are written documents. Deliverables 5–11, the storyboards and the captions are **generated** from a single source per video in `source/videos-*.yaml`, so the storyboard, script, recording steps, prompts and captions never drift apart.

```bash
cd performance-management-video-toolkit
python3 source/build.py      # needs Python 3 + PyYAML
```

To change a video, edit its scenes in `source/videos-*.yaml` and rebuild. Scene durations are automatically extended if the narration would not fit, and the opening, recap and closing scenes are added automatically. Field reference: [source/README.md](source/README.md).

## Source analysed
Power Apps YAML export `EmployeeProfile Screen` (26,485 lines). The in-scope regions are: the navigation menu (L82–378), KPI Setting (L16832–18838), Rating (L18839–21976), Manager Approval (L21977–24184) and the pop-ups (L24185–26485). The IDP and Career Profile regions were checked only to confirm that they do not affect these modules.
