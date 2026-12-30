# 2D PRODUCTION BRAIN (cloud BiboStudio 2D)

Read this before every 2D episode, and update it after every episode. Every rule here came from a real problem in a real episode, and the evidence is listed next to it.
(The owner's PC pipeline at `C:\Users\klien\2D_CARTOON_PIPELINE` has its own 2D_PRODUCTION_BRAIN. Merge the two when the PC is connected.)

## Stack (all free, runs in the cloud workspace, no PC needed)
| Part | File | Version |
|---|---|---|
| Character rig (original design, exact template shapes) | `studio/2d/puppet2.py` (v1 `puppet.py` kept) | v2, EP001 |
| Episode library: camera, easing, lip-sync, mood tracks, blinks, motion clips, props, FX, text/UI, garden set | `studio/2d/lib/ep_lib.py` (v1 backup `ep_lib_v1_backup.py`) | v2, EP001 |
| Voice tools: cut/trim/tighten | `studio/2d/lib/voice_tools.py` + `/home/claude/bibo/align.py` | v1, EP001 |
| SFX: crack, rattle, peep, scratch, thud, giggle, swell (+ tick/pop/ding/boing/... from `bibo/sound.py`) | `studio/2d/lib/sfx2.py` | v1, EP001 |
| Voice line library (Speko, Bibo = Puck x1.19, Mimi = Zephyr x1.12) | `/home/claude/bibo/lines_index.json` (backup before every change) | 228 lines |

## Workflow (EP001 proven, 62 s in about 5 min render)
1. `PLAN.md`: story analysis + shot table (time, camera, acting, mood, BG, FX, SFX, transition).
2. Record only the NEW lines: one Speko batch per character (lines separated by blank lines, instructions say "pause two seconds between lines"). Cost ~$0.004 per batch. Reuse stock lines from `lines_index.json`.
3. `align.py` → cut with `trim2` (leading/trailing silence only) → pitch → `voice_tools.tighten` (pauses > 0.45 s → 0.45 s). Lock the timeline to REAL line durations, never to the plan's guesses.
4. Write the episode script with one function per shot (`episodes/epNNN_*/epNNN.py`).
5. Still pass: one frame at the busiest moment of every beat → contact sheet → fix → repeat. Never full-render before the stills pass.
6. `render` (per-shot MP4s, every rsvg exit code asserted) → `final` (audio mix, concat, two-pass loudnorm to -14 LUFS).
7. Review: 2 fps contact sheets of the FINAL file. Fix and re-render, keeping the previous cut as `vN`.
8. Evaluate (6 categories below) → update this file → commit.

## QC standards (check every one before delivering)
| # | Standard | Why (evidence) |
|---|---|---|
| Q1 | Frame 0 already moving, subject (egg/book/challenge) clearly visible, characters big. | EP001 still pass 1: hook had the egg hidden between two giant characters. |
| Q2 | Mood changes ON a cut snap (`Actor.cuts`). Other mood changes use the 0.14 s blend + squash "pop". | EP001 v1: frame 0 showed green Bibo / purple Mimi; cuts showed half-blended colours; sky→orange passed through green for 10 frames. |
| Q3 | Vertical framing: ground line at about screen y 1300 (`cy_for`). The lower third needs leading lines + ground life; no empty area over about 400 px. | EP001 still passes 1-2: half the frame was empty grass. The dirt path to the nest fixed it and leads the eye to the subject. |
| Q4 | Text width is measured with the real font (`measure`), never estimated. | EP001: "WHAT COMES" overlapped with estimated widths. |
| Q5 | Check UI vs characters for overlaps on the still pass (bubbles, banners, timer vs heads). | EP001: sock bubble over the "?" card; like banner over Bibo's head. |
| Q6 | No 4 s+ stretch without a new motion beat (a camera push alone doesn't count). | EP001 shot 4: 8 s explanation; added egg reaction wiggles + bigger bubble art. |
| Q7 | Characters never cover the story object (egg, card, book) during its beat. | EP001: Bibo's dance hops covered the egg; hops narrowed. |
| Q8 | Voice: never "stop at first long silence" for lines with "..." pauses. Check every cut duration against its aligned segment. | EP001: "Huh? Nothing happened!" was cut to 0.23 s. |
| Q9 | Loudness: final -14 LUFS integrated, true peak ≤ -1.5 dB (two-pass loudnorm). | EP001 v1: one-pass landed at -15.3 LUFS. |
| Q10 | Brand rules: original design only, AI-labelled when posted, no store names, no "out now" unless KDP shows Live, kids never asked to comment, never "grown-ups" in kids' videos. | Brand bible. |

## Saved techniques (reuse)
- **Behind-the-back gag without a back view:** the character sits facing camera but LOOKS away (eye `look`). The object moves only while he isn't looking; snap zoom + record scratch the moment he looks; then one more tiny move after he gives up. (EP001 shot 5)
- **Shell cap = hat:** the broken top of the egg lands back on the chick's head and stays there for the rest of the episode (a cheap, cute continuity prop). `egg_cap`.
- **Inside-the-egg layering:** bottom shell → chick → the same bottom shell again on top (`egg_front_shell`), so the chick sits IN the egg.
- **Phrase-timed graphics:** pop graphics on speech-run onsets inside a long line (EP001 FIRST/NEXT/LAST bubbles).
- **Mood pop:** 0.14 s colour change + squash pulse reads as a cartoon emotion change and hides in-between hues.
- **Leading-line set dressing:** a path from the bottom of frame to the subject (nest) fixes vertical composition.
- **Whip-pan:** last 0.28 s of shot A pans fast + white streaks, first 0.25 s of shot B arrives with streaks. Iris wipe (brand pink) into a graphic segment.
- **Smash cut:** white flash 2 frames on the impact beat.

## Episode log
| Ep | Title | Length | Render | Notes |
|---|---|---|---|---|
| EP001 | The Egg That Wouldn't Wait (promo: Before, Now and Next!) | 62 s, 1080x1920, 24 fps | ~5 min on 2 CPUs (0.28 s/frame wall) | v1 → v2 fixes: Q2, Q6. See `episodes/ep001_egg/REPORT.md`. |

## Open problems (next episodes)
1. **No side/back views:** the locked template is front-only. Turning, walking sideways and true "turn your back" need owner-approved side and back views built from the same template shapes.
2. **Fins can't point or hold things:** gestures read weakly. Candidate: a pointing-fin pose, rotation + slight stretch of the same fin shape (needs owner OK, it's a shape change).
3. **Lip-sync is amplitude-only** (4 mouth shapes). Next: Speko transcribe timestamps → vowel shapes (o / open / mid).
4. **One set:** build the playroom, kitchen and bedroom sets with the same rules (Q3). Add a mid-ground parallax layer.
5. **Graphic segments are flat:** add subtle paper texture / shadows to cards.

## Dec 30: Jan batch EP002-EP007 (episodes/jan_batch/eps.py)
- One engine (`Ep` class) now builds a whole episode from a short spec: stage(), intro(), hook_title(), showcase(), chal_dlg/chal_cfg/chal_sfx. The room set was added for indoor stories.
- Lessons and fixes:
  - **Q11 staging:** SC 1.6 for two-character scenes, with characters at least 420 px apart. SC 2.0 made them overlap. Use screen_feet=1420.
  - **Q12 hook:** the title must be fully visible at frame 0 (pop_words t0=-.4). The hook banner shows from frame 0 and auto-fits to 900 px.
  - **Q13 audio:** "Point to it!" waits for the challenge question to finish (no voice overlap).
  - **Bug: Pool pickling of local functions.** Fixed with a module-level _job_fn plus a global episode, relying on fork.
  - **Bug: cover_href.** Pool workers wrote one tmp file at the same time and grey covers appeared. Each process now uses its own tmp file.
  - **Bug: afade 'd=.4'.** ffmpeg rejects it; it must be 'd=0.4'.
- Each episode takes about 4 min to render on 2 CPUs. Loudness lands between -14.4 and -14.8 LUFS.
