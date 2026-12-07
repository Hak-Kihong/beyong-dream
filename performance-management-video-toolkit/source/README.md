# Video source format

Each `videos-*.yaml` file is a list of videos. `build.py` turns them into deliverables 5–11, the storyboards and the SRT captions.

## Video fields
| Field | Required | Meaning |
|---|:-:|---|
| `id` | ✓ | E## employee, M## manager, H## HR, T## troubleshooting (sets the series order) |
| `title` | ✓ | Video title (quote it if it contains a colon) |
| `series` | ✓ | `employee`, `manager`, `hr` or `all` |
| `module` | ✓ | App area, with the real navigation path |
| `template` | ✓ | `full`, `quick`, `single` or `troubleshooting` (see 15 · Templates) |
| `audience`, `objectives`, `prerequisites`, `starting_screen`, `steps`, `outcome`, `mistakes`, `closing` | ✓ | Tutorial card content |
| `demo_data` | | References into the Demo Data Sheet (13) |
| `intro_vo` | ✓ | Narration for the automatic opening scene |
| `recap_vo` | | Narration for the automatic recap scene (full template) |
| `scenes` | ✓ | List of scenes (below) |

## Scene fields
| Field | Storyboard column / use |
|---|---|
| `dur` | Duration in seconds (raised automatically if the narration needs longer at 145 wpm) |
| `screen` | Screen |
| `action` | Action |
| `nav` | Navigation, and recording step 1 |
| `mouse` | Mouse Movement, and recording step 2 |
| `highlight` | Visual Highlight |
| `vo` | Voice-over (exact narration) |
| `text` | On-screen Text (the step pill is added automatically) |
| `transition` | Transition |
| `rec.enter` / `rec.fields` / `rec.result` / `rec.pause` / `rec.zoom` / `rec.callout` | Recording instructions 3–8 and the AI editing prompts |

YAML tip: use `>-` for any text that contains `: ` or starts with a quote or a symbol.
