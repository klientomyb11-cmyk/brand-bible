"""EP001 "The Egg That Wouldn't Wait" — Bibo & Mimi 2D promo episode (vertical 1080x1920, 24 fps, ~62 s).
Usage:
  python3 ep001.py still 12.5 [more times...]   -> /tmp/ep1/still_<t>.png (look-dev)
  python3 ep001.py render [shot ...]             -> per-shot mp4s in OUT, then final mux
"""
import os, sys, math, base64, subprocess, json, time, random
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lib')); sys.path.insert(0, '/home/claude/bibo/book_kitchen'); sys.path.insert(0, '/home/claude/bibo/books3')
from ep_lib import *
import pics
OUT = '/tmp/ep1'; os.makedirs(OUT, exist_ok=True)

# ---------------- staging (continuity: Bibo screen-left, Mimi screen-right, nest centre) ----------------
EX, EY, ES = 540, 1196, 3.7          # egg centre + scale
NX, NY, NS = 540, 1300, 1.5          # nest
BX, MX, FEET, SC = 210, 870, 1330, 2.0
CS = 2.6                             # chick scale
B = Actor('bibo', seed=4); M = Actor('mimi', seed=9)

# ---------------- dialogue (global seconds) ----------------
DLG = [(0.35, B, 'B', "It's gonna hatch!"), (3.3, B, 'B', "Hi friends! I'm Bibo!"), (5.6, M, 'M', "And I'm Mimi!"),
       (7.9, B, 'B', "Hatch now, little egg! Now! Now! Now!"), (12.1, M, 'M', "Bibo, eggs go one step at a time."),
       (16.7, M, 'M', "First comes the egg... next, a crack... and last, a chick!"),
       (25.0, B, 'B', "But waiting is sooo long."), (28.3, M, 'M', "Bibo, look!"), (30.0, B, 'B', "Huh? Nothing happened!"),
       (33.0, M, 'M', "Let's wait together."), (40.6, B, 'B', "First the egg, next the crack, then... a chick!"),
       (45.5, M, 'M', "What comes next?"), (46.5, M, 'M', "Point to it!"), (49.0, M, 'M', "Think fast!"),
       (50.0, B, 'B', "Is it... a sock?"), (52.8, B, 'B', "There it is!"), (54.0, B, 'B', "If you got it, give it a like!"),
       (57.0, M, 'M', "Want more? There's lots more fun in our books!")]
for t0, a, sp, txt in DLG: a.say(t0, sp, txt)
for t0, m in [(0, 'excited'), (3.0, 'happy'), (7.6, 'excited'), (12.4, 'confused'), (15.0, 'happy'), (24.9, 'sad'), (29.35, 'surprised'),
              (30.0, 'confused'), (33.4, 'calm'), (36.25, 'surprised'), (40.5, 'excited'), (43.6, 'proud'), (45.0, 'happy'),
              (50.0, 'silly'), (52.5, 'excited'), (54.0, 'happy')]: B.mood(t0, m)
for t0, m in [(0, 'surprised'), (3.0, 'happy'), (9.0, 'calm'), (12.0, 'happy'), (22.9, 'excited'), (24.8, 'happy'), (28.1, 'surprised'),
              (30.2, 'happy'), (31.9, 'silly'), (32.6, 'happy'), (33.8, 'calm'), (36.25, 'surprised'), (38.4, 'excited'), (45.0, 'happy'),
              (49.0, 'excited'), (51.0, 'silly'), (52.5, 'excited'), (56.4, 'happy')]: M.mood(t0, m)

SHOTS = [('s1_hook', 0.0, 3.0), ('s2_intro', 3.0, 7.6), ('s3_dance', 7.6, 16.4), ('s4_steps', 16.4, 24.8), ('s5_gag', 24.8, 32.6),
         ('s6_wait', 32.6, 37.4), ('s7_hatch', 37.4, 45.0), ('s8_challenge', 45.0, 56.4), ('s9_book', 56.4, 62.0)]
END = 62.0
CUTS = [a for _, a, _ in SHOTS] + [29.35, 29.95, 30.0]   # shot cuts + the snap-zoom in/out
B.cuts = M.cuts = CUTS

# ---------------- helpers ----------------
def head_top(p): return p['y'] - 218 * p['scale'] * math.sqrt(p.get('squash', 1)) + 14 * p.get('sit', 0)
def egg_wobble(t):
    """egg rotation: hook wobble, the sneaky wobbles in the gag, the crack jolt"""
    r = 0.
    if t < 3.0: r += 9 * math.sin(t * 15) * (.6 + .4 * math.sin(t * 2))
    for a, b, amp in ((28.0, 29.35, 13), (31.85, 32.35, 10)):
        if a <= t < b: r += amp * math.sin((t - a) * 22) * min(1, (t - a) / .15)
    if 36.2 <= t < 36.7: r += 6 * math.sin((t - 36.2) * 40) * (1 - (t - 36.2) / .5)
    if 37.4 <= t < 37.8: r += 5 * math.sin(t * 50)
    for a in (19.6, 23.3):
        if a <= t < a + .35: r += 7 * math.sin((t - a) * 36) * (1 - (t - a) / .35)
    return r
def wob_k(t):
    k = 0.
    for a, b in ((0, 3.0), (28.0, 29.35), (31.85, 32.35), (19.6, 19.95), (23.3, 23.65)):
        if a <= t < b: k = max(k, min(1, (t - a) / .1) * min(1, (b - t) / .08))
    return k
def egg_layer(t, crack=0.):
    return nest(NX, NY, NS) + egg(EX, EY, ES, rot=egg_wobble(t), crack=crack, uid='E') + wobble_lines(EX, EY - 20, wob_k(t), 1.1) + nest_front(NX, NY, NS)
def card_art(fn, cx, cy, s): return fn(cx, cy, s)
def lift(p, k):        # a small shared "both react" jump
    p['y'] -= 40 * k; p['squash'] *= 1 + .1 * k

# ======================= SHOTS =======================
def s1_hook(t):
    lt = t
    z = 1.32 + .16 * ease(lt / 3.0)
    cx = 540 + (keys(lt, [(2.72, 0), (3.0, 900)], ease_in) if lt > 2.72 else 0)
    pb = B.base(t, BX + 10, FEET, SC, tilt=10 + 3 * math.sin(t * 3)); pm = M.base(t, MX - 10, FEET, SC, tilt=-10 - 3 * math.sin(t * 3))
    pb['look'] = (10, 4); pm['look'] = (-10, 4)
    pb['armR'] += 20 + 10 * math.sin(t * 9); pm['armL'] += 25
    gasp(pm, t, .05)
    w = garden(t) + egg_layer(t) + B.draw(pb, 'b') + M.draw(pm, 'm') + sparkles(EX, EY - 40, t, 5, 170, 1.1, 2)
    ui = pop_words(['WHAT', 'COMES'], 540, 230, 118, t, .28, .26) + pop_words(['NEXT?'], 540, 400, 168, t, .9, cols={0: '#FFD84D'})
    ui += streaks(seg(lt, 2.72, 2.95), 1)
    return cam_group(w, cx, cy_for(z, screen_feet=1390), z, t=t) + foreground(t, cx, z) + ui

def s2_intro(t):
    lt = t - 3.0
    cx = keys(lt, [(0, -360), (.25, 540), (4.6, 575)], ease_out)
    pb = B.base(t, BX, FEET, SC); pm = M.base(t, MX, FEET, SC)
    wave_arm(pb, t, 3.25, 5.5, 'R'); wave_arm(pm, t, 5.55, 7.2, 'R')
    hop(pb, t, 3.35, .35, 40); hop(pm, t, 5.65, .35, 40)
    pb['look'] = (2, 0); pm['look'] = (-2, 0)
    w = garden(t, butterflies=1) + egg_layer(t) + B.draw(pb, 'b') + M.draw(pm, 'm')
    ui = streaks(1 - seg(lt, 0, .25), 1)
    if t > 3.5: ui += pill(BX + 30, 1440, 'Bibo', 64, '#4FB39A', k=back((t - 3.5) / .3))
    if t > 5.75: ui += pill(MX - 60, 1440, 'Mimi', 64, '#FF7FB5', k=back((t - 5.75) / .3))
    ui += sparkles(BX + 30, 1440, t, 3, 140, .8, 4) if t > 3.5 else ''
    return cam_group(w, cx, cy_for(1.12), 1.12, t=t) + foreground(t, cx, 1.12) + ui

DANCE = [(8.0, 210, 295, False), (8.55, 295, 200, True), (9.1, 200, 290, False), (9.95, 290, 290, True), (10.55, 290, 290, False), (11.15, 290, 250, True)]
def s3_dance(t):
    lt = t - 7.6
    pb = B.base(t, BX, FEET, SC); pm = M.base(t, MX, FEET, SC)
    x = BX; flip = False; land = []
    for t0, x0, x1, fl in DANCE:
        if t >= t0: x = x1; flip = fl
        land.append(t0 + .42)
    pb['x'] = x; pb['flip'] = flip
    for t0, x0, x1, fl in DANCE:
        h = 95 if x0 != x1 else 70
        if hop(pb, t, t0, .42, h, x0, x1): pb['flip'] = fl
    if 9.9 <= t <= 11.8: pb['armL'] += 55; pb['armR'] += 55          # "Now! Now! Now!" arms up
    if t > 11.9: pb['x'] = keys(t, [(11.6, 250), (12.0, 210)], ease); pb['flip'] = False; pb['look'] = (12, -2)
    pm['tilt'] = -6 * seg(t, 8.6, 9.3) * (1 - seg(t, 11.9, 12.2)); pm['look'] = (-12, 4) if t < 12.0 else (-8, 0)
    if 12.1 <= t <= 16.0: pm['armR'] += 25 + 15 * math.sin(t * 4)                        # explaining gesture
    bounce = sum(8 * math.exp(-(t - l) * 9) * (t > l) for l in land)
    fx = ''.join(dust(pb['x'], FEET + 8, t - l, 1.2) for l in land)
    w = garden(t) + egg_layer(t) + fx + B.draw(pb, 'b') + M.draw(pm, 'm')
    for t0, x0, x1, fl in DANCE:
        if x0 != x1: w += motion_lines(pb['x'], pb['y'] - 200, 1 if x1 > x0 else -1, max(0, 1 - abs(t - t0 - .21) / .25), 3, 1.2)
    return cam_group(w, 540, cy_for(1.02) + bounce, 1.02, t=t) + foreground(t, 540, 1.02)

STEP_T = [17.6, 19.6, 23.3]
def s4_steps(t):
    lt = t - 16.4
    z = 1.42 + .14 * ease(lt / 8.4)
    pm = M.base(t, MX, FEET, SC); pm['look'] = (-4, -10)
    for i, ts in enumerate(STEP_T):
        u = (t - ts) / .45
        if 0 <= u <= 1: pm['armR'] += 60 * math.sin(u * math.pi); pm['squash'] *= 1 + .05 * math.sin(u * math.pi)
    if t > 23.3: pm['fx'] = ('sparkle',)
    w = garden(t) + egg_layer(t) + M.draw(pm, 'm')
    ui = ''
    xs = [190, 540, 890]; arts = [pics.egg1, pics.egg2, pics.egg4]
    for i, (ts, x) in enumerate(zip(STEP_T, xs)):
        if t < ts - .05: continue
        k = back((t - ts) / .35, 2.2); y = 330 + 8 * math.sin(t * 3 + i)
        ui += (f'<g transform="translate({x} {y:.1f}) scale({k:.3f})"><circle r="138" fill="#FFFFFF" stroke="{INK}" stroke-width="10"/>'
               f'{arts[i](0, 8, 2.1)}</g>')
        ui += pill(x, y - 150 * k, ['FIRST', 'NEXT', 'LAST'][i], 46, ['#4FB39A', '#FFA94D', '#FF7FB5'][i], k=k)
        if i > 0:
            ka = seg(t, ts - .05, ts + .2)
            ui += f'<path d="M{xs[i - 1] + 150},{y:.0f} l{(x - xs[i - 1] - 300) * ka:.0f},0" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
        ui += sparkles(x, y, t, 3, 150, .7, 10 + i) if t - ts < .8 else ''
    return cam_group(w, 740, cy_for(z, screen_feet=1400), z, t=t) + foreground(t, 740, z) + ui

def s5_gag(t):
    light = -seg(t, 24.9, 25.6) * (1 - seg(t, 32.3, 33.5))
    pb = B.base(t, BX, FEET, SC); pm = M.base(t, MX, FEET, SC)
    k = seg(t, 25.1, 25.9); pb['sit'] = k; droop(pb, k * (1 - seg(t, 29.3, 29.45)))
    pb['look'] = (-10, 8) if t < 29.35 else ((12, 0) if t < 31.6 else (0, 0))
    if 29.35 <= t < 29.6: pb['tilt'] += 9 * (1 - (t - 29.35) / .25); pb['squash'] *= 1.08
    pm['look'] = (-12, 6)
    gasp(pm, t, 28.1)
    if 28.3 <= t <= 29.9: pm['armL'] += 55
    if 31.9 <= t <= 32.6: pm['tilt'] = 5 * math.sin((t - 31.9) * 22); pm['look'] = (0, 0)
    snap = 29.35 <= t < 29.95
    w = garden(t, light=light) + egg_layer(t) + B.draw(pb, 'b') + M.draw(pm, 'm')
    if snap: return cam_group(w, EX - 120, EY - 60, 1.75, t=t, shake=10 * max(0, 1 - (t - 29.35) / .2)) + vignette(.45)
    return cam_group(w, 540, cy_for(1.05), 1.05, t=t) + foreground(t, 540, 1.05) + vignette(.25 * -light)

def s6_wait(t):
    z = 1.08 + .26 * ease((t - 32.6) / 4.8)
    light = -(1 - seg(t, 32.6, 34.0)); warm = seg(t, 33.0, 35.5)
    pb = B.base(t, BX + 20, FEET, SC, sit=1); pm = M.base(t, MX - 20, FEET, SC)
    pm['sit'] = seg(t, 33.5, 34.0)
    if 33.4 < t < 36.2: br = math.sin((t - 33.4) * 2 * math.pi / 2.4); pb['squash'] *= 1 + .02 * br; pm['squash'] *= 1 + .02 * br
    pb['look'] = (10, 4); pm['look'] = (-10, 4)
    if 32.9 < t < 33.6: pm['armL'] += 30 * math.sin((t - 32.9) / .7 * math.pi)
    for p in (pb, pm):
        gasp(p, t, 36.3)
    crack = seg(t, 36.22, 36.7)
    sh = 14 * max(0, 1 - (t - 36.2) / .3) if t >= 36.2 else 0
    w = garden(t, light=light, warm=warm) + egg_layer(t, crack) + impact(EX, EY - 40, t - 36.2, 1.3) + B.draw(pb, 'b') + M.draw(pm, 'm')
    return cam_group(w, 540, cy_for(z), z, t=t, shake=sh) + foreground(t, 540, z) + flash(seg(t, 37.3, 37.4))

LID_T, POP_T, HOP0, HOP1 = 37.8, 37.85, 39.7, 40.45
def chick_state(t, pb):
    """chick position (world) + anim; before HOP0 it sits in the egg, after HOP1 it rides on Bibo's head"""
    base_y = EY + 30; up_y = EY - 70
    if t < POP_T: return None
    u = (t - POP_T) / .3
    if t < HOP0:
        y = lerp(base_y, up_y, back(u, 2.5)) if u < 1 else up_y + 4 * math.sin(t * 6)
        sq = 1 + .25 * math.sin(min(1, u) * math.pi)
        return dict(x=EX, y=y, sq=sq, in_egg=True, look=(-1 if 38.5 < t < 38.8 else (1 if 38.8 < t < 39.1 else 0)))
    hx, hy = pb['x'], head_top(pb) - 22 * CS + 8
    if t < HOP1:
        k = (t - HOP0) / (HOP1 - HOP0)
        return dict(x=lerp(EX, hx, k), y=lerp(up_y, hy, k) - 260 * math.sin(k * math.pi), sq=1 + .2 * math.sin(k * math.pi), in_egg=False, look=-1)
    d = t - HOP1
    return dict(x=hx, y=hy, sq=1 - .2 * math.exp(-d * 10) * math.cos(d * 30), in_egg=False, look=1 if t < 44.5 else 0)
def cap_pos(t, c):
    """the shell cap pops up and lands on the chick's head like a little hat"""
    if t < LID_T: return None
    d = t - LID_T
    if d < .55:
        y0 = EY + 2 * ES; return (EX + 30 * d, y0 - 520 * math.sin(d / .55 * math.pi * .5) + (0 if d < .3 else 0), d * 520)
    if c is None: return None
    land = c['y'] - 22 * CS * c['sq'] + 6
    dd = d - .55
    if dd < .35:
        y0 = EY + 2 * ES - 520
        return (lerp(EX + 16, c['x'], ease(dd / .35)), lerp(y0, land, ease_in(dd / .35)), 286 + dd * 220)
    return (c['x'] + 4, land, 362 - 0 + 6 * math.sin(t * 5))
def draw_chick(t, c, scale_mul=1.0):
    if c is None: return ''
    blink = 1. if (t % 2.7) < .12 else 0.
    beak = 1. if any(0 <= t - p < .14 for p in (38.15, 38.31, 40.5, 40.66)) else 0.
    flap = abs(math.sin(t * 18)) if (38.15 < t < 38.8 or HOP0 < t < HOP1 + .2 or t > 52.5) else 0.
    return chick(c['x'], c['y'], CS * scale_mul, blink, beak, flap, c['sq'], c['look'], uid='C')
def s7_hatch(t):
    pb = B.base(t, BX + 20, FEET, SC); pm = M.base(t, MX - 20, FEET, SC)
    up = seg(t, 38.0, 38.4); pb['sit'] = 1 - up; pm['sit'] = 1 - up
    for p in (pb, pm):
        p['tilt'] += (6 if p is pb else -6) * up * (1 - seg(t, 39.6, 40.2))
    pb['look'] = (10, -4) if t < 39.7 else (4, -14); pm['look'] = (-10, -4) if t < 40.4 else (-14, -6)
    if t >= HOP1:
        d = t - HOP1; pb['squash'] *= 1 - .14 * math.exp(-d * 8) * math.cos(d * 22)
    for t0 in (40.85, 42.05):
        u = (t - t0) / .4
        if 0 <= u <= 1: pb['armR'] += 55 * math.sin(u * math.pi)
    if t > 43.55: pb['armL'] += 70 * seg(t, 43.55, 43.75); pb['armR'] += 70 * seg(t, 43.55, 43.75); hop(pb, t, 43.65, .45, 60)
    if t > 40.5: pm['squash'] *= 1 + .03 * math.sin(t * 14)          # Mimi giggles
    c = chick_state(t, pb); cp = cap_pos(t, c)
    w = garden(t, warm=1) + nest(NX, NY, NS)
    if t < LID_T: w += egg(EX, EY, ES, rot=egg_wobble(t), crack=1, uid='E')
    else: w += egg_bottom(EX, EY, ES, 'E')
    if c and c['in_egg']: w += draw_chick(t, c) + egg_front_shell(EX, EY, ES, 'F')
    w += nest_front(NX, NY, NS)
    w += impact(EX, EY - 60, t - LID_T, 1.2, '#FFFFFF') + confetti(BX + 20, 860, t - 43.75, 70, 3, 1.1)
    w += B.draw(pb, 'b') + M.draw(pm, 'm')
    if c and not c['in_egg']: w += draw_chick(t, c)
    if cp: w += egg_cap(cp[0], cp[1], ES * .92, cp[2] % 360 if cp[2] < 362 else cp[2] - 360, 'K')
    zk = seg(t, 38.75, 39.65)
    z = lerp(2.25, 1.05, zk); cx = lerp(EX, 540, zk); cy = lerp(EY - 40, cy_for(1.05), zk)
    return cam_group(w, cx, cy, z, t=t, shake=8 * max(0, 1 - (t - LID_T) / .25) if t > LID_T else 0) + (foreground(t, cx, z) if zk > .9 else '') + flash(1 - seg(t, 37.4, 37.55)) + iris(seg(t, 44.62, 45.0))

def bg_pastel(t, c1='#FFF1D6', c2='#FFD9EA'):
    dots = ''.join(f'<circle cx="{(i * 173) % 1080}" cy="{(i * 311 + t * 20) % 1920:.0f}" r="{10 + (i % 4) * 6}" fill="#FFFFFF" opacity=".45"/>' for i in range(26))
    return (f'<defs><linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#pg)"/>{dots}')
TIMER0, TIMER1, REVEAL = 47.3, 52.3, 52.35
SOCK = f'<g transform="scale(.95)"><path d="M-22,-40 h34 v40 q0,10 10,16 l22,12 q16,10 6,26 q-8,14 -26,6 l-46,-24 q-12,-6 -12,-20 Z" fill="#7FB8FF" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><rect x="-26" y="-48" width="42" height="14" rx="5" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/></g>'
def s8_challenge(t):
    ui = bg_pastel(t)
    ui += pop_words(['WHAT', 'COMES', 'NEXT?'], 540, 170, 96, t, 45.15, .22, cols={2: '#FFD84D'})
    xs = [190, 540, 890]; arts = [pics.flower1, pics.flower2, pics.flower3]
    for i, x in enumerate(xs):
        k = back((t - 45.3 - i * .15) / .3)
        if k <= 0: continue
        ui += (f'<g transform="translate({x} {520 + 6 * math.sin(t * 2.5 + i):.1f}) scale({k:.3f})"><rect x="-140" y="-140" width="280" height="280" rx="34" fill="#FFFFFF" stroke="{INK}" stroke-width="9"/>'
               f'{arts[i](0, 0, 2.05)}</g>' + pill(x, 690, str(i + 1), 44, ['#4FB39A', '#FFA94D', '#FF7FB5'][i], k=k))
    # the mystery card (flips at the reveal)
    k = back((t - 45.8) / .35)
    if k > 0:
        fl = 1.
        if REVEAL <= t < REVEAL + .4: fl = abs(math.cos((t - REVEAL) / .4 * math.pi))
        bob = 1 + (.04 * math.sin(t * 6) if t < REVEAL else 0)
        face = (f'<rect x="-170" y="-170" width="340" height="340" rx="40" fill="#FFF7E0" stroke="{INK}" stroke-width="10" stroke-dasharray="26 16"/>' + text(0, 0, '?', 230, '#FFA94D', sw=22)) \
            if t < REVEAL + .2 else (f'<rect x="-170" y="-170" width="340" height="340" rx="40" fill="#FFFFFF" stroke="{INK}" stroke-width="10"/>' + pics.flower4(0, 0, 2.55))
        ui += f'<g transform="translate(530 1000) scale(.9) scale({k * fl * bob:.3f} {k * bob:.3f})">{face}</g>'
    if TIMER0 - .3 <= t:
        kk = back((t - TIMER0 + .3) / .3)
        frac = 1 - clamp((t - TIMER0) / (TIMER1 - TIMER0)); left = TIMER1 - t
        if t < TIMER1 + .4: ui += f'<g transform="translate(890 1000) scale({kk:.3f})">{ring_timer(0, 0, 92, frac, left if t >= TIMER0 else 5, t)}</g>'
    # characters
    pb = B.base(t, 200, 1745, 1.45); pm = M.base(t, 880, 1745, 1.45, flip=False)
    pm['look'] = (-14, -8); pb['look'] = (10, -8)
    if 46.5 <= t <= 48.2: pm['armL'] += 60 * seg(t, 46.5, 46.7)
    if 50.0 <= t <= 52.0: pb['armR'] += 50 * seg(t, 50.0, 50.2); pb['look'] = (-6, -10)
    if 51.0 <= t <= 51.9: pm['tilt'] = 7 * math.sin((t - 51.0) * 20)
    for p in (pb, pm): hop(p, t, 52.6, .45, 90)
    if t > 54.0: wave_arm(pb, t, 54.0, 56.3, 'R')
    c = dict(x=pb['x'], y=head_top(pb) - 22 * CS * .725 + 6, sq=1., look=1, in_egg=False)
    ui += B.draw(pb, 'b') + M.draw(pm, 'm') + draw_chick(t, c, .725) + egg_cap(c['x'] + 3, c['y'] - 22 * CS * .725 + 5, ES * .92 * .725, 2 + 6 * math.sin(t * 5), 'K')
    if 50.05 <= t <= 52.1:
        ui += thought(195, 1000, 190, 150, SOCK, back((t - 50.05) / .3) * (1 - seg(t, 51.9, 52.1)))
    if t >= REVEAL + .1:   # spotlight + sparkles on the answer
        sk = seg(t, REVEAL + .1, REVEAL + .4) * (1 - seg(t, 53.8, 54.3))
        ui += (f'<path fill-rule="evenodd" d="M0,0 H{W} V{H} H0Z M{530 - 230},1000 a230,230 0 1,0 500,0 a250,250 0 1,0 -500,0Z" fill="#1a1a2e" opacity="{.5 * sk:.2f}"/>')
        ui += sparkles(530, 1000, t, 6, 210, 1.2, 21) if t < 54.6 else ''
    if t > 53.9:
        kb = back((t - 53.9) / .35)
        ui += pill(540, 1318, 'Got it? Give it a like!', 50, '#FF7FB5', k=kb) + heart(540, 1222 - 10 * abs(math.sin(t * 6)), 1.25 * kb)
    ui += iris(1 - seg(t, 45.0, 45.4))
    return ui

COVER = None
def cover_href():
    global COVER
    if COVER is None:
        src = '/home/claude/bibo/pkg/BIBO & MIMI/BOOKS/2026-12 next 3 books/before_now_next_front.png'
        subprocess.run(['convert', src, '-resize', '620x', '-quality', '90', f'{OUT}/cover.jpg'], check=True)
        COVER = 'data:image/jpeg;base64,' + base64.b64encode(open(f'{OUT}/cover.jpg', 'rb').read()).decode()
    return COVER
def s9_book(t):
    lt = t - 56.4
    rays = ''.join(f'<path d="M0,0 L{1500 * math.cos(math.radians(a - 6)):.0f},{1500 * math.sin(math.radians(a - 6)):.0f} L{1500 * math.cos(math.radians(a + 6)):.0f},{1500 * math.sin(math.radians(a + 6)):.0f}Z" fill="#FFFFFF" opacity=".35"/>' for a in range(0, 360, 24))
    ui = bg_pastel(t, '#FFF3C4', '#FFD9EA') + f'<g transform="translate(540 820) rotate({t * 10:.1f})">{rays}</g>'
    k = back(lt / .45); fy = 820 + 10 * math.sin(t * 2.2)
    ui += (f'<g transform="translate(540 {fy:.1f}) rotate({-2 + 1.5 * math.sin(t * 1.6):.2f}) scale({k:.3f})"><rect x="-322" y="-415" width="644" height="830" rx="18" fill="#1a1a2e" opacity=".25" transform="translate(14 16)"/>'
           f'<image x="-310" y="-401" width="620" height="802" href="{cover_href()}"/><rect x="-310" y="-401" width="620" height="802" rx="6" fill="none" stroke="{INK}" stroke-width="8"/></g>')
    ui += sparkles(540, 820, t, 7, 420, 1.3, 33)
    ui += text(540, 170, 'Bibo and Mimi:', 64, '#FFFFFF', k=back((lt - .15) / .3)) + text(540, 268, 'Before, Now and Next!', 76, '#FFD84D', k=back((lt - .3) / .3))
    pb = B.base(t, 205, 1760, 1.3); pm = M.base(t, 875, 1760, 1.3)
    wave_arm(pb, t, 56.6, 61.8, 'R'); wave_arm(pm, t, 56.9, 61.8, 'L'); pm['look'] = (-6, -6); pb['look'] = (6, -6)
    c = dict(x=pb['x'], y=head_top(pb) - 22 * CS * .65 + 6, sq=1., look=0, in_egg=False)
    ui += B.draw(pb, 'b') + M.draw(pm, 'm') + draw_chick(t, c, .65) + egg_cap(c['x'] + 3, c['y'] - 22 * CS * .65 + 5, ES * .92 * .65, 4 + 6 * math.sin(t * 5), 'K')
    ui += flash(seg(t, END - .5, END), '#FFF6E8')
    return ui

FN = dict(s1_hook=s1_hook, s2_intro=s2_intro, s3_dance=s3_dance, s4_steps=s4_steps, s5_gag=s5_gag, s6_wait=s6_wait, s7_hatch=s7_hatch, s8_challenge=s8_challenge, s9_book=s9_book)
def shot_at(t):
    for name, a, b in SHOTS:
        if a <= t < b: return name
    return SHOTS[-1][0]
def frame_svg(t): return svg_doc(FN[shot_at(t)](t))

def render_frame(args):
    n, path = args; t = n / FPS
    r = subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H), '-f', 'png', '-o', path], input=frame_svg(t).encode())
    return n, r.returncode

# ---------------- audio ----------------
def build_audio(path):
    import sfx2; from sfx2 import SFX
    sys.path.insert(0, '/home/claude/bibo'); import sound
    mx = sound.Mix(END + 1)
    for t0, a, sp, txt in DLG: mx.add(sound.load_wav(line(sp, txt)['f']), t0, 1.0, 'voice')
    mx.music('kids', 0, 24.9, .5, seed=2); mx.music('calm', 24.9, 37.4, .9, seed=1); mx.music('kids', 37.4, 47.2, .5, seed=5)
    mx.music('kids', 52.4, END, .5, seed=7)
    ev = [(.28, 'pop'), (.54, 'pop'), (.9, 'pop'), (0, 'rattle'), (1.0, 'rattle'), (2.0, 'rattle'), (2.72, 'whoosh'),
          (3.5, 'pop'), (5.75, 'pop'), (3.0, 'sparkle')]
    for t0, x0, x1, fl in DANCE: ev += [(t0, 'boing'), (t0 + .42, 'thud')]
    ev += [(17.6, 'ding'), (19.6, 'ding'), (23.3, 'ding'), (23.3, 'sparkle'), (28.0, 'rattle'), (29.35, 'scratch'), (31.85, 'rattle'), (31.95, 'giggle'),
           (33.6, 'swell'), (36.2, 'crack'), (37.4, 'crack'), (37.8, 'pop'), (38.15, 'peep'), (39.7, 'boing'), (40.45, 'thud'), (40.5, 'peep'),
           (43.75, 'tada'), (44.6, 'whoosh'), (45.15, 'pop'), (45.37, 'pop'), (45.59, 'pop'), (45.8, 'pop')]
    ev += [(TIMER0 + i, 'tick') for i in range(5)] + [(TIMER1, 'timesup'), (REVEAL + .2, 'ding'), (REVEAL + .2, 'sparkle'), (52.6, 'boing'), (53.9, 'heart'),
           (56.4, 'whoosh'), (56.5, 'sparkle'), (59.5, 'peep')]
    vol = dict(rattle=.6, thud=.7, boing=.55, scratch=.8, giggle=.8, swell=1.0, peep=.9, tick=.9)
    for t0, k in ev:
        x = SFX[k] if k != 'rattle' else sfx2.rattle(1.0 if t0 < 3 else (1.35 if t0 < 29 else .5))
        mx.add(x, t0, vol.get(k, .8))
    mx.render(path, END)

def encode_shot(name, a, b):
    fr = f'{OUT}/frames/{name}'; os.makedirs(fr, exist_ok=True)
    n0, n1 = int(round(a * FPS)), int(round(b * FPS))
    jobs = [(n, f'{fr}/f_{n - n0:04d}.png') for n in range(n0, n1)]
    t = time.time()
    with Pool(2) as pool: res = pool.map(render_frame, jobs, chunksize=4)
    bad = [n for n, rc in res if rc != 0]
    assert not bad, f'{name}: failed frames {bad[:10]}'
    tmp = f'{OUT}/{name}.tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', f'{fr}/f_%04d.png', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                    '-pix_fmt', 'yuv420p', tmp], check=True)
    os.replace(tmp, f'{OUT}/{name}.mp4')
    return round(time.time() - t, 1), n1 - n0

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'still':
        for ts in sys.argv[2:]:
            t = float(ts); svg = frame_svg(t)
            subprocess.run(['rsvg-convert', '-o', f'{OUT}/still_{t:05.2f}.png'], input=svg.encode(), check=True)
    elif cmd == 'render':
        names = sys.argv[2:] or [s[0] for s in SHOTS]; log = {}
        for name, a, b in SHOTS:
            if name in names: log[name] = encode_shot(name, a, b); print(name, log[name], flush=True)
        json.dump(log, open(f'{OUT}/render_log.json', 'a'))
    elif cmd == 'final':
        build_audio(f'{OUT}/mix.wav')
        open(f'{OUT}/list.txt', 'w').write(''.join(f"file '{OUT}/{n}.mp4'\n" for n, a, b in SHOTS))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-c', 'copy', f'{OUT}/video.mp4'], check=True)
        meas = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{OUT}/mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
        m = json.loads(meas[meas.rindex('{'):meas.rindex('}') + 1])
        ln = (f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
              f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{OUT}/video.mp4', '-i', f'{OUT}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', ln, '-ar', '48000', '-c:a', 'aac', '-b:a', '192k',
                        '-shortest', f'{OUT}/EP001_The_Egg_That_Wouldnt_Wait.mp4'], check=True)
        print('done')
