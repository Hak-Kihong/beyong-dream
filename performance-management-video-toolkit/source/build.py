#!/usr/bin/env python3
"""Generate the video deliverables from the YAML video definitions.

Usage (from the toolkit folder):  python3 source/build.py

Reads   source/videos-*.yaml
Writes  05-employee-video-series.md
        06-line-manager-video-series.md
        07-hr-administrator-video-series.md
        08-storyboards/<ID>.md  (+ 08-storyboards/README.md)
        09-voice-over-scripts.md
        10-screen-recording-instructions.md
        11-ai-video-generation-prompts.md
        captions/<ID>.srt
        video-library.md
"""
import glob
import math
import os
import re
import textwrap

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WPS = 2.4  # comfortable narration pace: ~145 words per minute

BRAND = {
    "primary": "#1746FF",
    "background": "#F5F7FB",
    "card": "#FFFFFF",
    "text": "#172033",
    "success": "#16A36A",
}

TEMPLATES = {
    "full": "Full tutorial (5–10 min)",
    "quick": "Quick tutorial (1–3 min)",
    "single": "Single-feature demonstration (30–90 s)",
    "troubleshooting": "Troubleshooting & FAQ",
}
OPEN_MIN = {"full": 10, "quick": 7, "single": 5, "troubleshooting": 7}
SERIES = {
    "employee": "Employee",
    "manager": "Line Manager",
    "hr": "HR Administrator",
    "all": "All users",
}

# Next-video pointers used on the closing card
NEXT = {
    "E01": "E02", "E02": "E03", "E03": "E04", "E04": "E06", "E05": "E06",
    "E06": "E07", "M01": "M02", "M02": "M03", "M03": "M04", "M04": "M05",
    "H01": "H02", "H02": "H03",
}


def words(s):
    return len(re.findall(r"[\w'’%-]+", s or ""))


def fmt_time(sec):
    return f"{int(sec // 60)}:{int(sec % 60):02d}"


def srt_time(sec):
    ms = int(round((sec - int(sec)) * 1000))
    s = int(sec)
    return f"{s // 3600:02d}:{(s % 3600) // 60:02d}:{s % 60:02d},{ms:03d}"


def cell(s):
    """Make text safe for a markdown table cell."""
    return (str(s) if s is not None else "—").replace("|", "\\|").replace("\n", " ").strip() or "—"


def load():
    vids = []
    for f in sorted(glob.glob(os.path.join(ROOT, "source", "videos-*.yaml"))):
        vids.extend(yaml.safe_load(open(f, encoding="utf-8")))
    order = {"E": 0, "M": 1, "H": 2, "T": 3}
    vids.sort(key=lambda v: (order[v["id"][0]], v["id"]))
    return vids


def expand(v, by_id):
    """Add opening/closing scenes and fit durations to narration length."""
    notes = []
    t = v["template"]
    opening_vo = v["intro_vo"].strip()
    nxt = NEXT.get(v["id"])
    closing_vo = v["closing"].strip() + " Thanks for watching."
    scenes = [{
        "dur": max(OPEN_MIN[t], math.ceil(words(opening_vo) / WPS) + 3),
        "screen": "Branded opening title card (motion graphic, no app UI)",
        "action": "Play the animated opening (see 11 · AI prompts → Animated introduction).",
        "nav": "None",
        "mouse": "None (cursor hidden)",
        "highlight": "Logo, module name, video title",
        "vo": opening_vo,
        "text": f"Your HR Partner · Performance Management  /  {v['title']}",
        "transition": "Fade through #F5F7FB into the first screen",
        "rec": {"result": "Graphic only; nothing to record.", "pause": "None"},
        "auto": True,
    }]
    for s in v["scenes"]:
        need = math.ceil(words(s["vo"]) / WPS) + 2
        if s["dur"] < need:
            notes.append(f"{v['id']}: scene '{s['action'][:40]}' {s['dur']}s → {need}s")
            s = dict(s, dur=need)
        scenes.append(s)
    if v.get("recap_vo"):
        rv = v["recap_vo"].strip()
        scenes.append({
            "dur": math.ceil(words(rv) / WPS) + 4,
            "screen": "Recap checklist (motion graphic over a blurred final app screen)",
            "action": "Animate the recap checklist; each item ticks in turn.",
            "nav": "None",
            "mouse": "None (cursor hidden)",
            "highlight": "Checklist items tick green (#16A36A) in sync with the narration",
            "vo": rv,
            "text": "Recap  ·  " + "  ·  ".join(v["steps"][:4]) + ("  ·  …" if len(v["steps"]) > 4 else ""),
            "transition": "Fade to the closing card",
            "rec": {"result": "Graphic only; use a blurred frame from the last recorded scene as the background.", "pause": "None"},
            "auto": True,
        })
    scenes.append({
        "dur": max(8, math.ceil(words(closing_vo) / WPS) + 3),
        "screen": "Branded closing card (motion graphic)",
        "action": "Play the closing animation (see 11 · AI prompts → Closing animation).",
        "nav": "None",
        "mouse": "None (cursor hidden)",
        "highlight": "✓ success mark (#16A36A), next-video card",
        "vo": closing_vo,
        "text": "You're all set ✓" + (f"  ·  Up next: {nxt} {by_id[nxt]['title']}" if nxt else ""),
        "transition": "Fade to black (end)",
        "rec": {"result": "Graphic only; nothing to record.", "pause": "None"},
        "auto": True,
    })
    t0 = 0
    for i, s in enumerate(scenes, 1):
        s["n"] = i
        s["start"] = t0
        t0 += s["dur"]
    v["all_scenes"] = scenes
    v["total"] = t0
    return notes


def slug(v):
    return f"{v['id']}-" + re.sub(r"[^a-z0-9]+", "-", v["title"].lower()).strip("-")[:60]


def card(v, link_prefix=""):
    L = [f"### {v['id']} · {v['title']}", ""]
    L += [
        "| | |", "|---|---|",
        f"| **Target audience** | {cell(v['audience'])} |",
        f"| **Module** | {cell(v['module'])} |",
        f"| **Template** | {TEMPLATES[v['template']]} |",
        f"| **Estimated duration** | {fmt_time(v['total'])} ({len(v['all_scenes'])} scenes) |",
        f"| **Starting screen** | {cell(v['starting_screen'])} |",
        f"| **Storyboard** | [{v['id']} storyboard]({link_prefix}08-storyboards/{slug(v)}.md) |",
        "",
        "**Learning objectives**", "",
    ]
    L += [f"- {o}" for o in v["objectives"]]
    L += ["", "**Prerequisites**", ""] + [f"- {p}" for p in v["prerequisites"]]
    if v.get("demo_data"):
        L += ["", "**Demo data** (see 13 · Production Checklist → Demo Data Sheet)", ""] + [f"- {d}" for d in v["demo_data"]]
    L += ["", "**Step-by-step instructions**", ""] + [f"{i}. {s}" for i, s in enumerate(v["steps"], 1)]
    L += ["", f"**Expected outcome:** {v['outcome']}", "", "**Common mistakes**", ""]
    L += [f"- {m}" for m in v["mistakes"]]
    L += ["", f"**Closing message:** {v['closing']}", "", "---", ""]
    return "\n".join(L)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text.rstrip() + "\n")


def series_doc(num, name, intro, vids):
    total = sum(v["total"] for v in vids)
    L = [f"# {num} · {name} Video Tutorial Series", "", intro, "",
         f"**Videos:** {len(vids)} · **Total running time:** about {fmt_time(total)}", "",
         "| ID | Title | Template | Duration |", "|---|---|---|---|"]
    L += [f"| {v['id']} | [{v['title']}](08-storyboards/{slug(v)}.md) | {TEMPLATES[v['template']]} | {fmt_time(v['total'])} |" for v in vids]
    L += ["", "---", ""] + [card(v) for v in vids]
    return "\n".join(L)


def storyboard(v):
    L = [f"# {v['id']} · {v['title']}", "",
         f"**Series:** {SERIES[v['series']]} · **Module:** {v['module']} · **Template:** {TEMPLATES[v['template']]} · "
         f"**Duration:** {fmt_time(v['total'])} · **Format:** 16:9, 1920×1080, English", "",
         f"**Audience:** {v['audience']}  ", f"**Starting screen:** {v['starting_screen']}", "",
         "> Record only in the **training environment** with demo accounts (13 · Production Checklist). "
         "Scene timings already allow for the narration at ~145 words per minute.", "",
         "## Storyboard", "",
         "| Scene | Duration | Screen | Action | Navigation | Mouse Movement | Visual Highlight | Voice-over | On-screen Text | Transition |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    n = len([x for x in v["all_scenes"] if not x.get("auto")])
    for s in v["all_scenes"]:
        step = "" if s.get("auto") else f"Step {s['n'] - 1}/{n} · "
        L.append("| " + " | ".join([
            f"{s['n']}<br>{fmt_time(s['start'])}", f"{s['dur']}s", cell(s["screen"]), cell(s["action"]),
            cell(s["nav"]), cell(s["mouse"]), cell(s["highlight"]), cell(s["vo"]),
            cell(step + s["text"]), cell(s["transition"])]) + " |")
    L += ["", "## Related production files", "",
          f"- Voice-over: [09 · Voice-over Scripts](../09-voice-over-scripts.md#{v['id'].lower()})",
          f"- Recording steps: [10 · Screen Recording Instructions](../10-screen-recording-instructions.md#{v['id'].lower()})",
          f"- AI prompts: [11 · AI Video Generation Prompts](../11-ai-video-generation-prompts.md#{v['id'].lower()})",
          f"- Captions: [captions/{v['id']}.srt](../captions/{v['id']}.srt)"]
    return "\n".join(L)


def vo_doc(vids):
    L = ["# 09 · Complete Voice-over Scripts", "",
         "Word-for-word narration for every video, in recording order within each series. Read at a calm, friendly pace "
         "(about 145 words per minute). Scene markers match the storyboards. Square-bracket notes are directions, not "
         "narration.", "",
         "**Delivery notes**", "",
         "- Speak to one person (\"you\"), smile while reading, and pause briefly at every scene marker.",
         "- Say button names exactly as written on screen (for example \"Submit to manager\", \"Save and resubmit\").",
         "- Numbers: say \"one hundred percent\", \"forty percent\"; read KPI examples naturally.",
         "- Pronunciation: KPI = \"kay-pee-eye\"; FY = \"F-Y\" or \"financial year\"; HR = \"aitch-ar\".",
         "- Record each scene as a separate take so that edits match the storyboard.", ""]
    for v in vids:
        wc = sum(words(s["vo"]) for s in v["all_scenes"])
        L += [f"## {v['id']}", "", f"### {v['title']}", "",
              f"*Audience: {v['audience']} · {wc} words · runtime {fmt_time(v['total'])}*", ""]
        for s in v["all_scenes"]:
            L += [f"**[Scene {s['n']} · {fmt_time(s['start'])} · {s['screen']}]**", "", s["vo"].strip(), ""]
        L += ["---", ""]
    return "\n".join(L)


CURSOR = ("Cursor highlight ON: 40 px halo in #1746FF at 25% opacity, click ripple ON, cursor size 1.5×. "
          "Move slowly and stop on the target for ~0.5 s before clicking.")


def rec_doc(vids):
    L = ["# 10 · Screen Recording Instructions", "",
         "Scene-by-scene instructions for the person recording the authentic Power Apps screens. Scenes 1 and the last "
         "scene of each video are motion graphics, so there is nothing to record for them.", "",
         "## Global settings (every video)", "",
         "| Setting | Value |", "|---|---|",
         "| Environment | **Training copy of Your HR Partner**, connected to test SharePoint lists, signed in with demo accounts only |",
         "| Browser | Chrome or Edge, 100% zoom, bookmarks bar hidden, only one tab, notifications off |",
         "| Window | Exactly 1920 × 1080 (full screen, F11). The app renders its wide layout (≥ 1000 px), with the left menu and full KPI table |",
         "| Capture | 60 fps, lossless or high-bitrate MP4. System audio off. Record narration separately |",
         f"| Cursor | {CURSOR} |",
         "| Zoom | Apply zoom in the edit (not the browser): ease-in-out 0.4 s, hold for the narration, ease out |",
         "| Pauses | After every click wait for Power Apps to finish loading (dots at the top stop), then hold 1 s unless the scene says otherwise |",
         "| Typing | Paste long demo text from the Demo Data Sheet, then speed up any live typing 2× in the edit |",
         "| Notifications | Green and amber Power Apps banners appear at the top for ~5 s. Keep them in frame and hold until they can be read |",
         "| Privacy | Blur every real name, photo or email that is not a demo account (including the header and Outlook) |",
         "| Safety | Never press Submit, Approve, Reject, Submit assessment, Submit review, Confirm acknowledgement or Submit rating in production. All of them write data and most send emails |",
         ""]
    for v in vids:
        L += [f"## {v['id']}", "", f"### {v['title']}", "",
              f"**Sign in as:** {'demo manager (Morgan Demo)' if v['series']=='manager' else 'HR shared mailbox (training)' if v['id'] in ('H03',) else 'allow-listed HR demo account' if v['id']=='H02' else 'demo employee (Alex Demo) and demo manager as noted' if v['id'] in ('H01','T01') else 'demo employee (Alex Demo)'}  ",
              f"**Starting screen:** {v['starting_screen']}  ",
              f"**Reset before recording:** prepare the data state listed under Prerequisites in the series guide.", ""]
        for s in v["all_scenes"]:
            if s.get("auto"):
                continue
            r = s.get("rec", {}) or {}
            L += [f"**Scene {s['n']} ({fmt_time(s['start'])}, {s['dur']} s): {s['action']}**", "",
                  f"1. **Navigate (menu / tab):** {s['nav']}",
                  f"2. **Click / mouse:** {s['mouse']}",
                  f"3. **Enter:** {r.get('enter', 'Nothing to type')}",
                  f"4. **Fields:** {r.get('fields', 'None')}",
                  f"5. **Result to wait for:** {r.get('result', 'Screen matches the storyboard: ' + s['highlight'])}",
                  f"6. **Pause:** {r.get('pause', 'Hold 1 s after the last action')}",
                  f"7. **Zoom / highlight:** {r.get('zoom', 'No zoom')}; highlight → {s['highlight']}",
                  f"8. **Callout:** {r.get('callout', 'None')}",
                  f"9. **Transition out:** {s['transition']}", ""]
        L += ["---", ""]
    return "\n".join(L)


def ai_doc(vids, by_id):
    b = BRAND
    L = ["# 11 · AI Video Generation Prompts", "",
         "Prompts for AI-assisted production tools (motion-graphics generators, AI editors, caption tools, TTS). "
         "**Rule:** AI may create title cards, transitions, callouts, captions and voice. It must **never** generate, "
         "redraw or replace the Power Apps interface. Every app screen comes from the authentic screen recording.", "",
         "## Shared style block (prepend to every prompt)", "",
         "```text",
         f"Brand: \"Your HR Partner\" · Module: Performance Management. Style: minimal, professional, corporate, flat, generous white space. "
         f"Colours: primary {b['primary']}, background {b['background']}, cards {b['card']} with 16 px radius and soft shadow, "
         f"text {b['text']}, success {b['success']}. Font: Inter (fallback Segoe UI), modern sans-serif. Format 16:9, 1920×1080, 30 fps. "
         "Language: English. No stock people, no fake software UI, no extra logos, no lens flares.",
         "```", ""]
    for v in vids:
        sc = [s for s in v["all_scenes"] if not s.get("auto")]
        op, cl = v["all_scenes"][0], v["all_scenes"][-1]
        callouts = [s.get("rec", {}).get("callout") for s in sc if (s.get("rec") or {}).get("callout")]
        nxt = NEXT.get(v["id"])
        L += [f"## {v['id']}", "", f"### {v['title']}", ""]
        L += ["**1 · Animated introduction**", "", "```text",
              f"[Shared style block] Create a {op['dur']}-second animated opening. 0–1.5 s: background {b['background']} with a soft "
              f"{b['primary']} gradient sweep. 1.5–3 s: the \"Your HR Partner\" wordmark fades up, with the line \"Performance Management\" "
              f"in {b['primary']}. 3 s+: the title \"{v['title']}\" types on in {b['text']}, bold 64 px, with the subtitle "
              f"\"{SERIES[v['series']]} series · {v['id']} · {fmt_time(v['total'])}\" in 28 px. A simple icon that hints at "
              f"\"{v['module']}\" (a target for KPIs, a star for rating, a check-shield for approval) draws on in line-art. "
              "Hold the last frame 2 s. No app screenshots.",
              "```", ""]
        L += ["**2 · Screen recording (AI-assisted editing of the real capture)**", "", "```text",
              "Use ONLY the supplied authentic Power Apps screen recording. Do not regenerate, upscale-hallucinate or restyle UI. "
              "Apply these edits by timestamp:"]
        for s in sc:
            z = (s.get("rec") or {}).get("zoom", "no zoom")
            L.append(f"- {fmt_time(s['start'])}–{fmt_time(s['start']+s['dur'])}: {s['action']} Auto-follow cursor; {z}; "
                     f"soft spotlight (dim the rest to 60%) on: {s['highlight']}.")
        L += ["Keep the cursor halo and click ripples. Blur any non-demo names, photos or email addresses.", "```", ""]
        L += ["**3 · Motion graphics**", "", "```text",
              f"[Shared style block] Create overlay assets on a transparent background: (a) a step indicator pill \"Step n/{len(sc)}\" "
              f"(top-left, {b['primary']} fill, white text, 24 px); (b) highlight rectangles with 12 px radius, 3 px {b['primary']} stroke, "
              f"4% {b['primary']} fill, gentle 1.2 s pulse; (c) callout boxes: white card, 4 px left accent bar {b['primary']} "
              f"(use {b['success']} for success, #E99A32 for warnings), 20 px text in {b['text']}, arrow pointer, pop-in 0.25 s. "
              "Callout texts:"]
        L += [f"- \"{c}\"" for c in callouts] or ["- (none beyond the on-screen text)"]
        L += ["```", ""]
        L += ["**4 · Text and captions**", "", "```text",
              f"[Shared style block] Lower-third on-screen text, bottom-left, white card at 92% opacity, {b['text']} 30 px semibold, "
              f"6 px {b['primary']} accent bar, in 0.3 s / out 0.3 s. Lines in order:"]
        L += [f"- {fmt_time(s['start'])} \"{s['text']}\"" for s in sc]
        L += [f"Closed captions: burn-in optional; import captions/{v['id']}.srt. Style: Inter 34 px, white on {b['text']} at 80%, "
              "max 2 lines × 42 characters, bottom-centre, 90 px from the edge, never covering the highlighted UI (move to the top if needed).",
              "```", ""]
        L += ["**5 · Visual transitions**", "", "```text",
              "[Shared style block] Transitions between scenes, 0.4–0.6 s, ease-in-out, no 3D or flashy wipes:"]
        L += [f"- After scene {s['n']}: {s['transition']}" for s in v["all_scenes"][:-1]]
        L += ["Chapter cards (full or troubleshooting templates): 1.5 s, white card sliding up over the background "
              f"{b['background']}, chapter title in {b['primary']}.", "```", ""]
        L += ["**6 · Closing animation**", "", "```text",
              f"[Shared style block] {cl['dur']}-second closing. A {b['success']} check mark draws in a circle (0.6 s), then the text "
              f"\"You're all set\" in {b['text']} 56 px. Below it, the key takeaway: \"{v['outcome']}\" (28 px, max 2 lines). "
              + (f"A next-video card slides in from the right: \"Up next · {nxt} · {by_id[nxt]['title']}\". " if nxt else "")
              + "End on the \"Your HR Partner · Performance Management\" wordmark over the background "
              f"{b['background']}, then fade to black over 1 s.",
              "```", ""]
        L += ["**Optional · AI voice (TTS)**", "", "```text",
              "Voice: warm, professional, gender-neutral or as the brand prefers; English (neutral international accent); 145 wpm; "
              f"0.4 s pause between sentences, 0.8 s between scenes. Script: 09 · Voice-over Scripts → {v['id']}.",
              "```", "", "---", ""]
    return "\n".join(L)


def srt(v):
    """Captions: max 2 lines x 42 characters, timed proportionally within each scene."""
    out, i = [], 1
    for s in v["all_scenes"]:
        lines = []
        for sent in re.split(r"(?<=[.!?])\s+", s["vo"].strip()):
            sl = textwrap.wrap(sent, 42)
            lines += [sl[k:k + 2] for k in range(0, len(sl), 2)]
        total_chars = sum(len(" ".join(c)) for c in lines) or 1
        t = s["start"] + 0.3
        span = s["dur"] - 0.6
        for c in lines:
            d = span * len(" ".join(c)) / total_chars
            out += [str(i), f"{srt_time(t)} --> {srt_time(t + d - 0.05)}", "\n".join(c), ""]
            i += 1
            t += d
    return "\n".join(out)


def main():
    vids = load()
    by_id = {v["id"]: v for v in vids}
    notes = []
    for v in vids:
        notes += expand(v, by_id)
    emp = [v for v in vids if v["series"] == "employee"]
    mgr = [v for v in vids if v["series"] == "manager"]
    hr = [v for v in vids if v["series"] == "hr"]
    faq = [v for v in vids if v["series"] == "all"]

    write("05-employee-video-series.md", series_doc(
        "05", "Employee",
        "For every employee: setting KPIs, self-assessment, acknowledging feedback and viewing the final rating. "
        "The shared Troubleshooting & FAQ video (T01) is included at the end.", emp + faq))
    write("06-line-manager-video-series.md", series_doc(
        "06", "Line Manager",
        "For people managers: the Manager Approval dashboard, KPI approval, mid-year and end-year reviews, team "
        "monitoring and performance ratings. Managers should also watch the Employee series for their own KPIs.", mgr + faq))
    write("07-hr-administrator-video-series.md", series_doc(
        "07", "HR Administrator",
        "For HR: the end-to-end workflow, Rating Analytics, Team Structure access and the limits of in-app "
        "monitoring. HR administrators should also watch E02, M02 and M05 to support users.", hr + faq))

    sb_index = ["# 08 · Detailed Video Storyboards", "",
                "One file per video. Each storyboard follows the required structure (Scene, Duration, Screen, Action, "
                "Navigation, Mouse Movement, Visual Highlight, Voice-over, On-screen Text, Transition). Scene 1 and the "
                "last scene are the standard branded opening and closing.", "",
                "| ID | Video | Series | Scenes | Duration |", "|---|---|---|---|---|"]
    for v in vids:
        write(f"08-storyboards/{slug(v)}.md", storyboard(v))
        write(f"captions/{v['id']}.srt", srt(v))
        sb_index.append(f"| {v['id']} | [{v['title']}]({slug(v)}.md) | {SERIES[v['series']]} | {len(v['all_scenes'])} | {fmt_time(v['total'])} |")
    write("08-storyboards/README.md", "\n".join(sb_index))
    write("09-voice-over-scripts.md", vo_doc(vids))
    write("10-screen-recording-instructions.md", rec_doc(vids))
    write("11-ai-video-generation-prompts.md", ai_doc(vids, by_id))

    lib = ["# Video Library (generated)", "", "| ID | Title | Series | Template | Scenes | Duration | Narration words |",
           "|---|---|---|---|---|---|---|"]
    for v in vids:
        lib.append(f"| {v['id']} | [{v['title']}](08-storyboards/{slug(v)}.md) | {SERIES[v['series']]} | "
                   f"{TEMPLATES[v['template']]} | {len(v['all_scenes'])} | {fmt_time(v['total'])} | "
                   f"{sum(words(s['vo']) for s in v['all_scenes'])} |")
    total = sum(v["total"] for v in vids)
    lib += ["", f"**Total:** {len(vids)} videos · {fmt_time(total)} ({total/60:.0f} minutes)"]
    write("video-library.md", "\n".join(lib))

    for n in notes:
        print("duration adjusted:", n)
    print(f"Built {len(vids)} videos, total {fmt_time(total)}")


if __name__ == "__main__":
    main()
