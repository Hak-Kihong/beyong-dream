# 12 · Video Branding Guidelines

**Product:** Your HR Partner · **Module:** Performance Management · **Language:** English · **Format:** 16:9, 1920 × 1080, 30 fps (screen capture at 60 fps)

## 1. Colour palette

| Token | Hex | Use |
|---|---|---|
| Primary | `#1746FF` | Titles, accents, highlight strokes, step pills, progress bars, links. It matches the app's selected-menu blue (RGBA 23, 70, 255) |
| Background | `#F5F7FB` | Title and chapter backgrounds (matches the app background, RGBA 245, 247, 251) |
| Card | `#FFFFFF` | Callout boxes, lower thirds, end cards |
| Dark text | `#172033` | Body text, caption box background (at 80%) |
| Success green | `#16A36A` | ✓ marks, "done" states, closing check mark (matches the app's success bars) |
| Warning amber (support) | `#E99A32` | Warning callouts only (matches the app's Pending amber) |
| Error red (support) | `#D74B55` | "Don't do this" callouts only (matches the app's Rejected red) |
| Muted text (support) | `#66758A` | Secondary text, timestamps |

Rules: a maximum of two accent colours per frame. Never place `#1746FF` text on `#172033`. Keep a contrast ratio of at least 4.5:1 for all text.

## 2. Typography
- **Font:** Inter (fallback: Segoe UI, then Arial). It is a modern sans-serif.
- Sizes at 1080p: title 64 px bold · chapter title 48 px semibold · lower third 30 px semibold · callout 22 px regular · captions 34 px medium · step pill 24 px semibold.
- Sentence case everywhere. Write UI labels exactly as in the app (for example **+ Add New KPI**, **Submit to manager**).

## 3. Layout and safe areas
- Title-safe margin: 96 px on every side. Action-safe: 48 px.
- Lower thirds: bottom-left, 96 px from the left and bottom edges, maximum width 900 px.
- Step indicator: top-left, 48 px from the edges.
- Captions: bottom-centre, 90 px from the bottom. Move them to the top when the highlighted UI is at the bottom.
- Never cover the element being demonstrated.

## 4. Consistent elements

| Element | Specification |
|---|---|
| **Opening title** (5–10 s) | `#F5F7FB` background, soft `#1746FF` gradient sweep, "Your HR Partner" wordmark, "Performance Management" in Primary, video title typed on, subtitle "<Series> series · <ID> · <duration>", line-art module icon (target = KPI, star = Rating, check-shield = Approval) |
| **Chapter titles** (1.5 s) | White card slides up 40 px over `#F5F7FB`. Chapter number in a Primary circle and the chapter name in Dark text 48 px |
| **Step indicators** | Pill "Step n/N", Primary fill, white text, radius 999. Stays visible for the whole scene |
| **Screen highlights** | Rounded rectangle, 12 px radius, 3 px Primary stroke, 4% Primary fill, 1.2 s gentle pulse (2 cycles). Spotlight: dim the rest to 60% |
| **Cursor** | 40 px halo in Primary at 25%, click ripple, 1.5× cursor |
| **Zoom** | 120–150% depending on the element, 0.4 s ease-in-out, never more than 150% (Power Apps text blurs) |
| **Callout boxes** | White card, 16 px radius, soft shadow (0 8 24 rgba(23,32,51,0.12)), 4 px left accent bar (Primary = info, Green = success, Amber = warning, Red = don't), arrow pointer, pop-in 0.25 s |
| **Lower thirds** | White card at 92%, 6 px Primary left bar, Dark text 30 px, in and out 0.3 s |
| **Captions** | Inter 34 px, white text on `#172033` at 80%, max 2 lines × 42 characters. SRT files are in `captions/` |
| **Recap** (full template) | Checklist on a blurred last frame. Items tick in Success green in sync with the narration |
| **Closing screen** (8–12 s) | Green check mark draws in, "You're all set", one-line takeaway, "Up next" card, wordmark, then fade to black |

## 5. Iconography and motion
- Line icons, 2 px stroke, rounded caps, Primary or Dark text colour.
- Motion: ease-in-out only, 0.25–0.6 s. No bounces, spins, 3D or glitch effects.
- Transitions: cut (default between steps in the same screen), cross-dissolve 0.4 s (between screens), fade through `#F5F7FB` (title to content), speed ramp (2× for repetitive data entry).

## 6. Audio
- Narration: warm, clear, friendly and professional. About 145 wpm. Peak −3 dBFS, average −16 LUFS.
- Music: light corporate bed only on the opening, recap and closing, at −28 dB under the voice. No music during step-by-step instruction.
- UI sounds: none (click ripples are visual only).

## 7. Authentic UI rule
Always show the **real Power Apps interface** from screen recordings. Do not recreate, redraw, restyle or AI-generate any app screen. Motion graphics may only *overlay* the recording, or appear on title, chapter, recap and closing cards.

## 8. File naming
`YHP-PM-<ID>-<short-title>-v<version>.mp4`, for example `YHP-PM-E02-setting-your-kpis-v1.mp4`. Captions: `YHP-PM-E02-v1.en.srt`. Thumbnails: `YHP-PM-E02-thumb.png` (1280 × 720, title on `#F5F7FB` with the module icon).
