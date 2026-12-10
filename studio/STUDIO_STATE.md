# BiboStudio: state and inventory

Read this first in every studio session. Update it after every milestone.

**Last updated:** Dec 10, 2026

## Status: Phase 1 done (Dec 10, 2026); Phase 2 next

| Check | Status |
|---|---|
| Blender on the owner's computer | ✅ Blender 4.5.17 LTS, Windows 11, NVIDIA RTX 4060 (OptiX), EEVEE Next. Folder `C:\\Users\\klien\\BiboStudio`. No shell access: start scripts from Blender's Python console with `exec(open(r"...").read())`; launchers start a background `blender -b`. |
| Blender in the Claude cloud workspace | ❌ Install blocked (pypi.org refused by network settings). Not suitable for final renders anyway: 2 CPU, no GPU. |
| Test 01 (plush + mood + benchmark) | ✅ PASSED Dec 10: 48 frames 1920x1080 in 51 s = **1.07 s/frame** (simple scene) → ~3 h render per 7-min episode |

## Approved (locked: change only with the owner's OK)

**Character identity:** the published book, website and Reels designs.
- **Bibo:** teal, horns, curly tuft.
- **Mimi:** pink, flower crown.
- Source template: `toolkit/bibo_mimi_original.svg.tpl`. It is front view only; side and back views are still needed.

**Mood colors:** `studio/config/mood_palette.json`, section `approved` (brand rules, Nov 27, 2026).
- The body color is mixed 88% toward the mood color.
- In the 2D art the **whole body, including horns and fins, changes color**. The eyes, flower crown and tuft outline do not.

## Pending the owner's approval

- **Mood colors for `curious` (#FFC2A1) and `nervous` (#B8C4C9).** These are proposals; see `studio/docs/mood_palette_sheet.png`.

## Assets

| Asset | Version | Status |
|---|---|---|
| None yet | | |

## Scripts

| Script | Purpose | Tested |
|---|---|---|
| `studio/pipeline/test_01_mood_plush.py` + `RUN_TEST_01.py` | Blender/GPU check, plush shader, animatable `mood_color` system, 48-frame benchmark | ✅ Dec 10 |

## Mood system design (to be used by every character file)

1. Each body part carries an object custom property, `mood_color` (RGBA, animatable).
2. The plush material reads it with an Attribute node (Object type) and mixes `base → mood_color` at 0.88.
3. Happy = base color. Transitions = keyframes on `mood_color`, so shifts are smooth, render in any engine, and never touch geometry.
4. Helper to build next: `set_mood(char, mood, frame, blend_frames=12)`.

## Lessons / knowledge base

- In Blender 4.x the Mix node has same-named float, vector and color sockets. Select them by `type == 'RGBA'`.
- Test 01 findings to fix in Phase 2: (1) colours render too pale/washed (AgX + exposure 0.3 + white sheen): use Standard view transform or lower exposure, tint sheen with body colour; (2) a straight RGB blend teal→orange passes through muddy grey mid-transition: blend in HSV (animate hue/sat/value) or keep transitions short; (3) real scenes will render slower than the 1.07 s/frame test scene: re-benchmark on the first real shot.
- Computer-use clicks can land in the wrong place if the owner is moving the mouse: ask them to keep hands off during runs.
