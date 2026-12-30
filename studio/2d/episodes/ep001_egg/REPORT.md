# EP001 production report: "The Egg That Wouldn't Wait"

**Deliverable:** `media/ep001/EP001_The_Egg_That_Wouldnt_Wait.mp4`. 62.0 s, 1080x1920, 24 fps, 1,488 frames, H.264 + AAC, -14.7 LUFS, true peak -1.3 dB.
**Promotes:** Bibo and Mimi: Before, Now and Next! (the egg → crack → chick sequence is the book's own art; the challenge uses the book's flower sequence).
**Cost:** $0.007 Speko voice (12 new lines; 6 stock lines reused). Everything else is free tools in the cloud workspace.
**Render:** 9 shots, about 5 min on 2 CPUs (0.28 s/frame wall), 0 failed frames. Two full renders (v1, v2).

## Versions
| Version | What changed |
|---|---|
| Still passes 1-3 | Hook reframed (egg visible), real-font text measuring, framing rule (`cy_for`), dirt path + ground life (snail, mushrooms, pebbles), rig mood FX restored, overlaps fixed, dance kept off the egg. |
| v1 | First full cut. Review: frame-0 / on-cut colour blends (green Bibo, purple Mimi), long static explanation beat, -15.3 LUFS. |
| v2 (final) | Mood snap on cuts + 0.14 s "pop" blends, egg reaction wiggles + bigger step bubbles, two-pass loudnorm. |

## Evaluation (1-5)
| Category | Score | Notes |
|---|---|---|
| Character animation | 3.5 | Strong: squash/stretch hops with anticipation, tuft/crown lag, blinks, lip-sync, mood colours carry the emotion. Weak: front view only, fins can't point, lip-sync has only 4 mouth shapes. |
| Environments | 3.5 | Garden has a sun, drifting clouds, a bird, butterflies, swaying grass/flowers, a snail, a leading path, foreground bushes with parallax, and a dim/warm light grade. Only one set, flat depth. |
| Cinematography | 4 | Push-ins, snap zoom for the gag, close hatch → pull-out reveal, whip-pan, smash cut, iris wipe. Consistent screen direction (Bibo left, Mimi right). |
| Visual effects | 3.5 | Dust, impact stars, crack growth, confetti physics, wobble lines, sparkles, spotlight, timer. All are now reusable library functions. |
| Storytelling | 4 | A clear want, an obstacle, a lesson, a payoff. The gag lands visually. Shot 4 is still the slowest beat. |
| Technical | 4.5 | No missing assets, no failed frames, exact duration, audio in sync (audio placed on the same timeline as the lip-sync). |

## Five biggest weaknesses (left for next time)
1. Characters exist only in front view: no turns, side walks or backs.
2. Fins can't point or hold props, so gestures read weakly ("Point to it!").
3. Amplitude lip-sync (4 shapes), not phoneme-accurate.
4. One flat set: no mid-ground parallax, no depth of field.
5. The steps explanation (shot 4) is still 8 s of mostly one character.

## Five strongest improvements (implemented this episode)
1. Rig v2: Mimi's crown and Bibo's tuft dots (missing in v1), the template's mood FX ("?", sparkles, steam, z's), flip, sit, crown wobble.
2. Mood system v2: snap on cuts + squash "pop" blends. No more off-model in-between colours.
3. Vertical composition rule (`cy_for`) + leading-line set dressing.
4. Voice tools: fixed a cutter bug that chopped lines with pauses, plus `tighten()` for long pauses.
5. Reusable library (`ep_lib.py`, `sfx2.py`): camera, props, FX, UI, timer and text, ready for EP002.

Documentation, QC standards (Q1-Q10) and saved techniques: `studio/2d/PRODUCTION_BRAIN.md`.

## Before posting (owner's call)
- Post only with the owner's OK. Label it AI-made.
- The book isn't called "out" anywhere in the video. If KDP shows it Live, the caption can say so.
- It ends with the brand's "give it a like" line. It never asks kids to comment.
