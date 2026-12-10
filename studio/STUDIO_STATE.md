# BiboStudio: state and inventory

Read this first in every studio session. Update it after every milestone.

**Last updated:** Dec 10, 2026

## Status: Phase 1 (system inspection), blocked on access

| Check | Status |
|---|---|
| Blender on the owner's computer | ⏳ Owner's computer not connected to Claude yet (desktop app + `BiboStudio` folder needed). Blender version and GPU unknown. |
| Blender in the Claude cloud workspace | ❌ Install blocked (pypi.org refused by network settings). Not suitable for final renders anyway: 2 CPU, no GPU. |
| Test 01 (plush + mood + benchmark) | Script written, **never run** |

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
| `studio/pipeline/test_01_mood_plush.py` | Blender/GPU check, plush shader, animatable `mood_color` system, 48-frame benchmark | ❌ not yet |

## Mood system design (to be used by every character file)

1. Each body part carries an object custom property, `mood_color` (RGBA, animatable).
2. The plush material reads it with an Attribute node (Object type) and mixes `base → mood_color` at 0.88.
3. Happy = base color. Transitions = keyframes on `mood_color`, so shifts are smooth, render in any engine, and never touch geometry.
4. Helper to build next: `set_mood(char, mood, frame, blend_frames=12)`.

## Lessons / knowledge base

- In Blender 4.x the Mix node has same-named float, vector and color sockets. Select them by `type == 'RGBA'`.
