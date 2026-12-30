# EP001 "The Egg That Wouldn't Wait" (Bibo & Mimi, 2D, 60 s, vertical 1080x1920)

Promo episode for **Bibo and Mimi: Before, Now and Next!** (sequencing, ages 3-5).
Rig: `studio/2d/puppet2.py` (original design). Voices: Speko, Bibo = Puck, Mimi = Zephyr.

## Phase 1: story
| Item | Answer |
|---|---|
| Objective | Bibo wants the egg in the nest to hatch, right NOW. |
| Conflict | Impatience vs. the order of things: an egg goes first, next, last, and won't skip a step. |
| Motivations | Bibo: meet the chick. Mimi: help Bibo understand (and wait with him). |
| Comedy | 1) Bibo's "hatch now" dance next to a perfectly still egg. 2) Classic behind-the-back gag: the egg wobbles every time Bibo looks away, freezes when he turns. 3) The chick ignores Mimi and hops straight into Bibo's tuft. |
| Emotional moment | Bibo gives up and turns blue (sad), Mimi sits with him: "Let's wait together." They both go calm (mint). Waiting together is the payoff, not the dance. |
| Visual reveals | Crack lines grow → shell pops → chick. Mood colours change on every beat (excited orange, sad blue, surprised sky, calm mint, proud gold). |
| Ending / payoff | Bibo names the steps himself ("First the egg, next the crack, then a chick!") → 5-second "What comes next?" challenge using a sequence from the book → like line → book showcase. |
| Book tie-in | The egg → crack → chick art is the book's own sequence art (`books3/pics.py`), the challenge uses the book's flower sequence. |

## Phase 2: shot list (24 fps)
| # | Time | Cam / move | Positions + acting | Mood / face | BG activity, light | FX | SFX / music | Out |
|---|---|---|---|---|---|---|---|---|
| 1 Hook | 0.0–3.0 | Close, nest low-centre; fast push-in from frame 0 | Bibo left, Mimi right, both BIG (~45% width), leaning in to the egg. Egg already wobbling on frame 0. | Bibo excited, Mimi surprised | Garden morning, sun rays rotating | Title "WHAT COMES NEXT?" slams in word by word (0.3–1.2 s), egg wobble lines | Pop on each word, music sting. Bibo: "It's gonna hatch!" | Whip-pan |
| 2 Intro | 3.0–8.0 | Medium-wide, slight drift right | Both wave in turn, name tags pop under them | happy | Butterflies cross, grass sways | Name tags (teal/pink), sparkles | Bibo "Hi friends! I'm Bibo!", Mimi "And I'm Mimi!" | Cut |
| 3 Dance | 8.0–14.5 | Wide, camera bounces with Bibo's hops | Bibo hop-dances around the nest (3 hops, spin), Mimi watches with a half-smile, tilting | Bibo excited → Mimi calm | Bird in tree bobs | Motion lines, dust puffs on landings | Boing per hop. Bibo "Hatch now, little egg! Now! Now! Now!" Mimi "Bibo, eggs go one step at a time." | Cut |
| 4 Steps | 14.5–21.0 | Medium on Mimi, slow push | Mimi counts on her fin; 3 picture bubbles pop above in order (egg, crack, chick) | Mimi happy, Bibo confused → happy | Soft bokeh | Bubbles pop with scale overshoot, numbers 1-2-3 | Ding-ding-ding. Mimi "First comes the egg... next, a crack... and last, a chick!" | Cut |
| 5 Gag | 21.0–28.0 | Two-shot, static then snap zoom | Bibo droops, turns his back ("sooo long"); egg wobbles behind him, Mimi gasps; Bibo whips round, egg freezes. Repeat faster. | Bibo sad (blue), Mimi surprised (sky) | Cloud covers sun (darker) | Wobble lines, "?" over Bibo | Wobble rattle, record-scratch freeze. Bibo "But waiting is sooo long." ... "Huh?" | Cut |
| 6 Wait | 28.0–33.5 | Slow push in on both + egg | Mimi sits next to Bibo, fin round him; both breathe slowly; then CRACK, both jump | calm (mint) → surprised | Sun returns, warm light | Crack lines grow, impact star | Gentle music swell, crack SFX. Mimi "Let's wait together." | Smash cut |
| 7 Hatch | 33.5–40.5 | Close on egg, then pull out to two-shot | Shell top pops, chick pops up, "peep", hops onto Bibo's head. Bibo jumps, cheers | excited → proud (gold) | Petals burst | Shell pieces fly with gravity, confetti | Pop, peep, cheer. Bibo "First the egg, next the crack, then... a chick!" | Wipe |
| 8 Challenge | 40.5–51.0 | Graphic layout, characters bottom | 3 cards: seed → sprout → bud → "?". 5 s ring timer (green, red last 3 s, ticks). Bibo guesses wrong on purpose (points at a sock). Reveal: flower in a spotlight. | Bibo silly → happy, Mimi excited | Card shelf | Timer ring, spotlight, sparkles, heart banner | Ticks, ding. Mimi "What comes next? Point to it!" "Think fast!" Bibo "Is it... a sock?" ... "If you got it, give it a like!" | Cut |
| 9 Book | 51.0–60.0 | Cover centre, gentle float | Cover big centre, Bibo + Mimi with chick at the sides | happy | Sunburst rays | Sparkles | Mimi "Want more? There's lots more fun in our books!" Music outro | End |

## Phase 3: visual development
- Characters: only the original template shapes (rig `puppet2.py`). Mimi's crown and Bibo's tuft dots now drawn (they were missing in rig v1).
- Palette: garden morning, cream sky #FFF4DA to mint #DFF5E6, grass #8DD47A/#6CC070, nest #C8945A. Ink outline #1a1a2e, 7 px in template units (same weight as the characters) so the world matches the characters.
- Light: morning key from top-left (sun), sad beat dims 20 % with a cool tint, wait beat warms up.
- Composition: vertical safe area, characters in the lower 55 %, text in the top 30 %, nothing important in the bottom 12 % (Reels UI).
