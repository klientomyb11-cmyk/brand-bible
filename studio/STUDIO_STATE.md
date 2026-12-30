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

## Pipeline design (proposed Dec 10, 2026, awaiting owner OK)
1. Script-built characters: simple shapes like the 2D design, rebuilt the same way every time. Faces: glossy 3D eyes plus swappable mouth and brow decals drawn from the existing 2D face set, so the faces match the books exactly.
2. Small rig per character: root, body squash/stretch, fins, feet, eye target, jiggle on horns/tuft/crown. No full humanoid skeleton.
3. Animation library of about 20 scripted clips (parameterised, e.g. walk speed and mood) stored as Actions in `lib/anim.blend`, placed via NLA.
4. Sets: 4 to start (home, bedroom, garden, playroom), each with day/evening/night lights and 5 named cameras (wide, medium, closeA, closeB, OTS).
5. Episodes are built from `shots.json`: one script builds every shot file (linked assets, marks, clips, mood/face keys, amplitude lip-sync, camera preset).
6. Render cache: each shot is hashed (shot JSON + asset versions). An unchanged shot is never re-rendered. Intro, outro and title cards are rendered once and reused.
7. Preview: 50% size, 12 fps, low samples. Final: full HD, 24 fps.
8. One pasted command starts the whole overnight render queue. Claude checks contact sheets; the owner reviews the cut.

## 2D vs 3D test (Dec 10, 2026)
- 2D puppet rig, original design (`studio/2d/puppet.py`, `proto_bibo.py`): exact template paths plus plush shading (soft gradient, fabric grain, inner rim, contact shadow). Controls: squash, tilt, fins, feet, tuft, blink, eye look, 12 mood faces, 4 talk visemes, HSV mood colour. **0.093 s/frame on the cloud 2-CPU box** (12 s clip = 27 s), no PC needed.
- Cut-out sprites from the Dec 8 sheet (`proto_sheet.py`): 0.035 s/frame, mood recolour works, but only 7 drawings, so no wave, no blink, no lip-sync, no sad face, and soft upscaled pixels (the sheet sprites are about 150 px). A full rig would need layered high-res art.
- 3D test 01: 1.07 s/frame on the owner's RTX 4060; needs the PC + a paste per batch; full models not built.
- Owner to choose the direction. The 3D work is kept (studio/pipeline, lib/textures).

## NEW official design (Dec 10, 2026): owner's new character sheet replaces the gumdrop design
- Reference sheet: Bibo teal, cream horns, curly teal tuft, round plush body, light belly; Mimi pink, flower crown, lashes, light belly. Sampled colours: Bibo body #97D9CE, belly #DEEEDF, horns #F6EBD6 (sheet palette #62B6B2 / #B6E4D9 / #F4EDD7 / #9FD1C7); Mimi #FE9BC9 / #FEDBDB / #FAEEDD / #D0AEE3.
- `studio/2d/bibo_v2.py`: Bibo cut-out rig traced from the sheet's front view (awaiting approval). Parts: body, belly (follows the mood colour), horns, tuft, arms (in front when raised), feet, eyes with blink and look, brows, 8 faces, 4 talk visemes. Same control dict and animation clips as the old rig.
- `studio/2d/proto_v2.py`: the 12 s motion test, **0.087 s/frame on the cloud**. Comparison video: compare_old_vs_new.mp4.
- Old-design work and the 3D work are kept as a fallback.

## Dec 10, 2026: owner rule, "use the character sheet as is, change nothing"
- Source of truth: `characters/bibo_mimi_official_sheet_2026-12-10.png`. NO tracing or redrawing. `bibo_v2.py` (the traced rig) is retired and kept only for reference.
- `studio/2d/sheet_asis/lib/`: the 21 sheet drawings cut out unchanged (transparent background, neighbour fragments removed), listed in `catalog.json`:
  - Bibo: front, side, back, laughing, excited, surprised, wink, angry, wave, reading
  - Mimi: front, side, back, laughing, excited, surprised, content, upset, dance
  - Pairs: hug, sleep
- Allowed operations: move, scale, squash/stretch, tilt, mirror, swap between drawings, mood recolour (body and pale belly only; horns, eyes, cheeks and outline untouched).
- `proto_v3.py` Bibo test: 0.04 s/frame. The limits come from the drawings available: no blink, no lip-sync, no independent arm motion, no sad Bibo drawing. The sheet sprites are only ~150 px, so they look soft when enlarged.
- Mimi as-is mood recolour works (`sheet_asis/mimi_mood_test.png`). Body, ears and fins change colour; cheeks, crown, eyes and outline are protected. Mimi base measured #FDC1C9.
- Higgsfield has 0 credits (free plan), so extra drawings must come from the owner's own image tool (prompt pack sent Dec 10).

## Dec 10, 2026: owner said "ignore everything, back to the old form"
- The ORIGINAL Bibo & Mimi design (gumdrop monsters, the template SVG rig in `2d/puppet.py` + `2d/proto_bibo.py`) is the active design again.
- The new character sheet (Dec 8 and Dec 10 versions), the traced rig `bibo_v2` and the as-is sprite work (`2d/sheet_asis/`) are paused and kept for reference only. Nothing was deleted.
- The extra-drawings / Higgsfield / Canva plan is dropped.
- Mood colours: approved palette on the original base (bibo #4FB39A, mimi #FF9CC8); curious and nervous still not approved.

## Dec 30, 2026: EP001 produced (2D, cloud, free tools)
- First full 2D episode: "The Egg That Wouldn't Wait" (62 s vertical, promo for Before, Now and Next!). Video: `media/ep001/` (v1 cut kept for history). Report: `studio/2d/episodes/ep001_egg/REPORT.md`.
- New: rig v2 `studio/2d/puppet2.py`, library `studio/2d/lib/` (ep_lib, voice_tools, sfx2), and **`studio/2d/PRODUCTION_BRAIN.md`** (QC standards Q1-Q10, saved techniques, episode log, open problems). Read it before EP002.
- Speed: 0.28 s/frame wall on the 2-CPU cloud box, so a 60 s episode renders in about 5 min, no PC needed.
- The owner's PC pipeline (`C:\Users\klien\2D_CARTOON_PIPELINE`) was not reachable this session. Merge its lessons with PRODUCTION_BRAIN.md when it's connected.
