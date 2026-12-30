"""Reusable 2D episode library (v1, built for EP001 "The Egg That Wouldn't Wait", Dec 2026).
Everything here is episode-agnostic: camera, easing, lip-sync, mood tracks, blinks, props, FX, text, UI, sets.
Units: screen px for a 1080x1920 vertical frame. World coords == screen coords at camera zoom 1 centred on (540, 960).
"""
import math, random, functools, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from puppet2 import character, mood_hex, blend_hsv, shade, INK
from voice_tools import read

W, H, FPS = 1080, 1920, 24
FONT = "Poppins, 'Comic Relief', sans-serif"

# ---------------- easing ----------------
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(p): p = clamp(p); return p * p * (3 - 2 * p)
def ease_out(p): p = clamp(p); return 1 - (1 - p) ** 3
def ease_in(p): p = clamp(p); return p ** 3
def back(p, c=1.7): p = clamp(p); return 1 + (c + 1) * (p - 1) ** 3 + c * (p - 1) ** 2      # overshoot
def elastic(p):
    p = clamp(p)
    return 1 if p == 1 else 2 ** (-10 * p) * math.sin((p * 10 - .75) * 2 * math.pi / 3) + 1
def seg(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)
def lerp(a, b, k): return a + (b - a) * k
def keys(t, ks, fn=ease):
    """piecewise interpolation through [(t, value), ...] (values can be tuples)"""
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1:
            k = fn((t - t0) / (t1 - t0)) if t1 > t0 else 1
            return tuple(lerp(a, b, k) for a, b in zip(v0, v1)) if isinstance(v0, tuple) else lerp(v0, v1, k)
    return ks[-1][1]

# ---------------- camera ----------------
def cy_for(z, feet=1330, screen_feet=1300):
    """camera y that puts the ground line at screen_feet (vertical framing rule)"""
    return feet - (screen_feet - H / 2) / z
def cam_group(body, cx, cy, zoom, rot=0., shake=0., t=0.):
    sx = shake * (math.sin(t * 91) + .5 * math.sin(t * 57)); sy = shake * (math.cos(t * 77) + .5 * math.sin(t * 43))
    return f'<g transform="translate({W / 2 + sx:.1f} {H / 2 + sy:.1f}) scale({zoom:.4f}) rotate({rot:.2f}) translate({-cx:.1f} {-cy:.1f})">{body}</g>'

# ---------------- voice / lip-sync ----------------
LINES = json.load(open('/home/claude/bibo/lines_index.json'))
def line(sp, text):
    L = dict(LINES[sp + '|' + text]); L['f'] = os.path.join('/home/claude/bibo', L['f']); return L
@functools.lru_cache(maxsize=None)
def envelope(path):
    x, sr = read(path); hop = sr // FPS; n = len(x) // hop + 1
    e = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(x) else 0 for i in range(n)])
    return e / (e.max() + 1e-9)
def viseme(path, lt):
    """amplitude lip-sync: rest/mid/open/o, with 'o' on rising peaks for variety"""
    e = envelope(path); i = int(lt * FPS)
    if i < 0 or i >= len(e): return None
    v = e[i]
    if v < .10: return 'talk_rest'
    if v < .32: return 'talk_mid'
    if i > 0 and v > .6 and e[i - 1] < v and (i // 3) % 3 == 0: return 'talk_o'
    return 'talk_open' if v > .45 else 'talk_mid'

class Actor:
    """per-character state: mood keys, talk lines, blink schedule"""
    def __init__(self, who, seed=0):
        self.who = who; self.moods = [(-9, 'happy')]; self.talks = []
        r = random.Random(seed or hash(who) % 999); t = .8; self.blinks = []
        while t < 400: self.blinks.append(t); t += r.uniform(2.2, 4.2)
    def mood(self, t, m): self.moods.append((t, m)); self.moods.sort(); return self
    def say(self, t, sp, text):
        L = line(sp, text); self.talks.append((t, L, text)); return L['d']
    cuts = ()          # set by the episode: mood keys within 1 frame of a cut SNAP (no blend across a cut)
    BLEND = .14        # v2: short blend + squash "pop" hides the in-between hues (v1 used .4 s and showed odd greens)
    def _snap(self, tk): return any(abs(tk - c) < 1 / FPS + 1e-6 for c in self.cuts)
    def mood_at(self, t):
        cur = self.moods[0][1]; col = mood_hex(self.who, cur)
        for (t0, m0), (t1, m1) in zip(self.moods, self.moods[1:]):
            if t >= t1:
                k = 1. if self._snap(t1) else clamp((t - t1) / self.BLEND)
                col = blend_hsv(mood_hex(self.who, m0), mood_hex(self.who, m1), k)
                cur = m1 if k > .5 else m0
        return cur, col
    def mood_pop(self, t):
        """squash pulse right after a (non-cut) mood change: the body 'pops' into the new feeling"""
        s = 1.
        for tk, m in self.moods[1:]:
            d = t - tk
            if 0 <= d < .3 and not self._snap(tk): s *= 1 + .09 * math.sin(d / .3 * math.pi)
        return s
    def talking(self, t):
        for t0, L, _ in self.talks:
            if t0 <= t <= t0 + L['d']: return viseme(L['f'], t - t0), envelope(L['f'])[min(len(envelope(L['f'])) - 1, int((t - t0) * FPS))]
        return None, 0.
    def base(self, t, x, y, scale=2.0, **kw):
        face, col = self.mood_at(t)
        p = dict(x=x, y=y, scale=scale, squash=1.0, tilt=0, armL=0, armR=0, footL=0, footR=0, tuft=0, crown=0,
                 face=face, mouth=None, blink=0, look=(0, 0), color=col, fx=())
        # idle breathing + secondary motion (tuft / crown lag the breath)
        ph = t * 2 * math.pi / 2.3 + (0 if self.who == 'bibo' else 1.7)
        p['squash'] *= 1 + .02 * math.sin(ph); p['tuft'] = 7 * math.sin(ph - .9); p['crown'] = 2.2 * math.sin(ph - .9)
        p['squash'] *= self.mood_pop(t)
        for b in self.blinks:
            u = (t - b) / .16
            if 0 <= u <= 1: p['blink'] = math.sin(u * math.pi)
        vis, amp = self.talking(t)
        if vis:
            p['mouth'] = vis; p['squash'] *= 1 + .035 * amp; p['tilt'] += 1.5 * math.sin(t * 7) * amp
        p.update(kw); return p
    def draw(self, p, uid): return character(self.who, p, uid)

# ---------------- reusable motion clips (mutate a pose dict) ----------------
def hop(p, t, t0, dur=.42, height=90, x0=None, x1=None):
    """one hop with anticipation squash, stretch in air, squash on landing"""
    u = (t - t0) / dur
    if u < -.25 or u > 1.25: return False
    if u < 0: p['squash'] *= 1 - .14 * math.sin((u + .25) / .25 * math.pi / 2); return True     # anticipation
    if u > 1: p['squash'] *= 1 - .16 * math.sin((u - 1) / .25 * math.pi); return True           # landing
    p['y'] -= height * math.sin(u * math.pi); p['squash'] *= 1 + .14 * math.sin(u * math.pi)
    p['armL'] += 30 * math.sin(u * math.pi); p['armR'] += 30 * math.sin(u * math.pi)
    p['footL'] = p['footR'] = 8 * math.sin(u * math.pi)
    p['tuft'] -= 18 * math.sin(u * math.pi); p['crown'] -= 5 * math.sin(u * math.pi)
    if x0 is not None: p['x'] = lerp(x0, x1, ease(u))
    return True
def wave_arm(p, t, t0, t1, side='R'):
    if not (t0 <= t <= t1): return
    k = seg(t, t0, t0 + .2) * (1 - seg(t, t1 - .2, t1)); a = k * (60 + 22 * math.sin((t - t0) * 15))
    p['arm' + side] += a
def droop(p, k):
    p['squash'] *= 1 - .08 * k; p['armL'] -= 28 * k; p['armR'] -= 28 * k; p['tilt'] -= 2 * k
def gasp(p, t, t0):
    u = (t - t0) / .35
    if 0 <= u <= 1:
        p['squash'] *= 1 + .12 * math.sin(u * math.pi); p['y'] -= 30 * math.sin(u * math.pi)
        p['armL'] += 45 * math.sin(u * math.pi); p['armR'] += 45 * math.sin(u * math.pi)

# ---------------- props (book art shapes, character ink) ----------------
EGG_D = 'M0,-26 C16,-26 22,0 22,8 C22,22 12,30 0,30 C-12,30 -22,22 -22,8 C-22,0 -16,-26 0,-26Z'   # book egg (props.egg)
ZIG = [(-26, 2), (-17, -8), (-9, 4), (0, -10), (9, 4), (17, -8), (26, 2)]
def egg(cx, cy, s, rot=0, crack=0., lid=None, uid='e'):
    """lid=None: whole egg. lid=(dx, dy, rot): egg split along the zigzag, top piece offset."""
    sw = 7 / s * 1.0
    zig = ' '.join(f'{x},{y}' for x, y in ZIG)
    out = [f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.2f} 0 30) scale({s:.3f})">',
           f'<defs><clipPath id="bot{uid}"><polygon points="-40,60 -40,2 {zig} 40,2 40,60"/></clipPath>'
           f'<clipPath id="top{uid}"><polygon points="-40,-60 -40,2 {zig} 40,2 40,-60"/></clipPath>'
           f'<radialGradient id="eg{uid}" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#FFF6E2"/><stop offset="1" stop-color="#EBD9B8"/></radialGradient></defs>']
    body = f'<path d="{EGG_D}" fill="url(#eg{uid})" stroke="{INK}" stroke-width="{sw:.2f}"/><ellipse cx="-8" cy="-8" rx="4" ry="7" fill="#FFFFFF" opacity=".95"/>'
    if lid is None:
        out.append(body)
        if crack > 0:
            L = sum(math.dist(a, b) for a, b in zip(ZIG, ZIG[1:]))
            out.append(f'<polyline points="{zig}" fill="none" stroke="{INK}" stroke-width="{sw * .55:.2f}" stroke-linejoin="round" stroke-linecap="round" '
                       f'stroke-dasharray="{L:.1f}" stroke-dashoffset="{L * (1 - crack):.1f}" transform="translate(0 -1)"/>')
    else:
        dx, dy, r = lid
        out.append(f'<g clip-path="url(#bot{uid})">{body}</g><polyline points="{zig}" fill="none" stroke="{INK}" stroke-width="{sw * .6:.2f}" stroke-linejoin="round"/>')
        out.append(f'<g transform="translate({dx:.1f} {dy:.1f}) rotate({r:.1f} 0 -12)"><g clip-path="url(#top{uid})">{body}</g>'
                   f'<polyline points="{zig}" fill="none" stroke="{INK}" stroke-width="{sw * .6:.2f}" stroke-linejoin="round"/></g>')
    out.append('</g>'); return ''.join(out)
def _eggdefs(uid):
    zig = ' '.join(f'{x},{y}' for x, y in ZIG)
    return (f'<defs><clipPath id="bot{uid}"><polygon points="-40,60 -40,2 {zig} 40,2 40,60"/></clipPath><clipPath id="top{uid}"><polygon points="-40,-60 -40,2 {zig} 40,2 40,-60"/></clipPath>'
            f'<radialGradient id="eg{uid}" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#FFF6E2"/><stop offset="1" stop-color="#EBD9B8"/></radialGradient></defs>'), zig
def egg_bottom(cx, cy, s, uid='eb'):
    d, zig = _eggdefs(uid); sw = 7 / s
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.3f})">{d}<g clip-path="url(#bot{uid})"><path d="{EGG_D}" fill="url(#eg{uid})" stroke="{INK}" stroke-width="{sw:.2f}"/></g>'
            f'<polyline points="{zig}" fill="none" stroke="{INK}" stroke-width="{sw * .6:.2f}" stroke-linejoin="round"/></g>')
def egg_cap(bx, by, s, rot=0., uid='ec'):
    """top shell piece; (bx, by) = centre of its zigzag edge (egg-local 0,0)"""
    d, zig = _eggdefs(uid); sw = 7 / s
    return (f'<g transform="translate({bx:.1f} {by:.1f}) rotate({rot:.1f}) scale({s:.3f})">{d}<g clip-path="url(#top{uid})"><path d="{EGG_D}" fill="url(#eg{uid})" stroke="{INK}" stroke-width="{sw:.2f}"/>'
            f'<ellipse cx="-8" cy="-8" rx="4" ry="7" fill="#FFFFFF" opacity=".95"/></g><polyline points="{zig}" fill="none" stroke="{INK}" stroke-width="{sw * .6:.2f}" stroke-linejoin="round"/></g>')
def egg_front_shell(cx, cy, s, uid='e'):
    """front half of the bottom shell, drawn over the chick so it sits IN the egg"""
    zig = ' '.join(f'{x},{y}' for x, y in ZIG)
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.3f})"><defs><clipPath id="bf{uid}"><polygon points="-40,60 -40,2 {zig} 40,2 40,60"/></clipPath></defs>'
            f'<g clip-path="url(#bf{uid})"><path d="{EGG_D}" fill="url(#eg{uid})" stroke="{INK}" stroke-width="{7 / s:.2f}"/></g>'
            f'<polyline points="{zig}" fill="none" stroke="{INK}" stroke-width="{7 / s * .6:.2f}" stroke-linejoin="round"/></g>')
def chick(cx, cy, s, blink=0., beak=0., flap=0., squash=1., look=0., uid='c'):
    """the book's chick (pics.chick_body) + little wings, feet and a head fluff for animation"""
    sw = 6 / s; sx, sy = 1 / math.sqrt(squash), math.sqrt(squash); eo = max(.08, 1 - blink)
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s * sx:.3f} {s * sy:.3f})">'
            f'<path d="M-10,22 l-4,9 M10,22 l4,9" stroke="#F5A13B" stroke-width="{sw:.2f}" stroke-linecap="round"/>'
            f'<g transform="rotate({-25 * flap:.1f} -24 2)"><ellipse cx="-27" cy="4" rx="9" ry="6" fill="#FFC93C" stroke="{INK}" stroke-width="{sw * .8:.2f}"/></g>'
            f'<g transform="rotate({25 * flap:.1f} 24 2)"><ellipse cx="27" cy="4" rx="9" ry="6" fill="#FFC93C" stroke="{INK}" stroke-width="{sw * .8:.2f}"/></g>'
            f'<ellipse cx="0" cy="0" rx="26" ry="24" fill="#FFD84D" stroke="{INK}" stroke-width="{sw:.2f}"/>'
            f'<ellipse cx="-8" cy="-10" rx="7" ry="5" fill="#FFF3B0" opacity=".8"/>'
            f'<path d="M-2,-24 q-2,-9 4,-10 M2,-24 q3,-7 8,-5" fill="none" stroke="{INK}" stroke-width="{sw * .7:.2f}" stroke-linecap="round"/>'
            f'<g transform="translate({look * 3:.1f} 0)"><ellipse cx="-8" cy="-6" rx="3.8" ry="{3.8 * eo:.2f}" fill="{INK}"/><ellipse cx="8" cy="-6" rx="3.8" ry="{3.8 * eo:.2f}" fill="{INK}"/>'
            f'<circle cx="-9" cy="-7.5" r="1.2" fill="#fff" opacity="{eo:.2f}"/><circle cx="7" cy="-7.5" r="1.2" fill="#fff" opacity="{eo:.2f}"/></g>'
            f'<path d="M-5,2 L5,2 L0,{9 + 0 * beak:.1f} Z" fill="#F5A13B" stroke="{INK}" stroke-width="{sw * .6:.2f}" stroke-linejoin="round" transform="translate(0 {-2 * beak:.1f})"/>'
            f'<path d="M-5,4 L5,4 L0,{9 + 4 * beak:.1f} Z" fill="#E8862B" stroke="{INK}" stroke-width="{sw * .6:.2f}" stroke-linejoin="round" opacity="{beak:.2f}"/>'
            f'<ellipse cx="-17" cy="4" rx="4" ry="2.5" fill="#FF9AAE" opacity=".7"/><ellipse cx="17" cy="4" rx="4" ry="2.5" fill="#FF9AAE" opacity=".7"/></g>')
def nest(cx, cy, s, uid='n'):
    tw = ''.join(f'<path d="M{-70 + i * 14},{(i % 3) * 4 - 6} q{20 - (i % 4) * 6},{-12 + (i % 2) * 10} {44 - (i % 5) * 4},{(i % 3) * 3 - 2}" fill="none" stroke="#8B5A2B" stroke-width="3.5" stroke-linecap="round"/>' for i in range(10))
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.3f})">'
            f'<ellipse cx="0" cy="4" rx="80" ry="26" fill="#B37A43" stroke="{INK}" stroke-width="{7 / s:.2f}"/>'
            f'<ellipse cx="0" cy="-4" rx="62" ry="13" fill="#7A4E26"/>{tw}</g>')
def nest_front(cx, cy, s):
    tw = ''.join(f'<path d="M{-76 + i * 16},{12 + (i % 2) * 5} q{18},{-8 + (i % 3) * 6} {36},{(i % 3) * 2}" fill="none" stroke="#6B421F" stroke-width="4" stroke-linecap="round"/>' for i in range(9))
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.3f})"><path d="M-80,4 Q-80,30 0,30 Q80,30 80,4 Q40,16 0,16 Q-40,16 -80,4Z" fill="#C88B4E" stroke="{INK}" stroke-width="{7 / s:.2f}" stroke-linejoin="round"/>{tw}</g>')
def flower(cx, cy, s, col='#FF5F8F', center='#FFD84D', rot=0.):
    pet = ''.join(f'<circle cx="{7.6 * math.cos(math.radians(a)):.1f}" cy="{-7.6 * math.sin(math.radians(a)):.1f}" r="7"/>' for a in (90, 18, -54, -126, 162))
    return f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.1f}) scale({s:.2f})" stroke="{INK}" stroke-width="{3 / s * 1.6:.2f}"><g fill="{col}">{pet}</g><circle r="4" fill="{center}"/></g>'

# ---------------- FX ----------------
def dust(cx, cy, dt, s=1.0, n=5):
    if not (0 <= dt <= .55): return ''
    u = dt / .55; out = []
    for i in range(n):
        a = math.pi * (i / (n - 1)) if n > 1 else 0; d = 60 * s * ease_out(u)
        x = cx + math.cos(a) * d * 1.6 - 0; y = cy - math.sin(a) * d * .35
        r = s * (16 + 10 * u) * (1 - u * .3)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#F3E7D2" stroke="{INK}" stroke-width="{3 * s:.1f}" opacity="{(1 - u) ** .8:.2f}"/>')
    return ''.join(out)
def impact(cx, cy, dt, s=1.0, col='#FFD84D', dur=.38):
    if not (0 <= dt <= dur): return ''
    u = dt / dur; k = back(min(1, u * 2.5)) * s * (1 + .3 * u); pts = []
    for i in range(16):
        r = (78 if i % 2 == 0 else 34) * k; a = i * math.pi / 8 + .2
        pts.append(f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="{INK}" stroke-width="{5 * s:.1f}" stroke-linejoin="round" opacity="{1 - ease_in(u):.2f}"/>'
def sparkles(cx, cy, t, n=4, rad=120, s=1.0, seed=1, col='#FFD84D'):
    r = random.Random(seed); out = []
    for i in range(n):
        a = r.uniform(0, 6.28); d = rad * r.uniform(.6, 1.1); ph = r.uniform(0, 6.28)
        k = max(0, math.sin(t * 5 + ph)); sc = s * (.4 + .8 * k)
        out.append(f'<path transform="translate({cx + d * math.cos(a):.1f} {cy + d * math.sin(a) * .8:.1f}) scale({sc:.2f}) rotate({t * 60 + ph * 50:.1f})" d="M0 -16 Q2 -2 16 0 Q2 2 0 16 Q-2 2 -16 0 Q-2 -2 0 -16 Z" fill="{col}" stroke="{INK}" stroke-width="3" opacity="{.3 + .7 * k:.2f}"/>')
    return ''.join(out)
def wobble_lines(cx, cy, k, s=1.0):
    if k <= .02: return ''
    o = []
    for sgn in (-1, 1):
        for j, (dx, dy, l) in enumerate(((95, -30, 34), (112, 10, 26))):
            x = cx + sgn * dx * s; y = cy + dy * s
            o.append(f'<path d="M{x:.1f},{y - l / 2 * s:.1f} q{sgn * 10 * s:.1f},{l / 2 * s:.1f} 0,{l * s:.1f}" fill="none" stroke="{INK}" stroke-width="{6 * s:.1f}" stroke-linecap="round" opacity="{k:.2f}"/>')
    return ''.join(o)
def motion_lines(x, y, dirx, k, n=3, s=1.0):
    if k <= .02: return ''
    return ''.join(f'<path d="M{x - dirx * (40 + i * 8) * s:.1f},{y + (i - 1) * 26 * s:.1f} h{-dirx * (50 + 25 * (i % 2)) * s:.1f}" stroke="{INK}" stroke-width="{6 * s:.1f}" stroke-linecap="round" opacity="{k * (1 - i * .2):.2f}"/>' for i in range(n))
CONF_COLS = ['#FF5F8F', '#FFD84D', '#4FB39A', '#6FD0F5', '#FFA94D', '#BDE35F', '#A889E8']
def confetti(cx, cy, dt, n=46, seed=3, spread=1.0, dur=2.4):
    if not (0 <= dt <= dur): return ''
    r = random.Random(seed); out = []
    for i in range(n):
        vx = r.uniform(-520, 520) * spread; vy = r.uniform(-1250, -550); g = 1500; rot0 = r.uniform(0, 360); w = r.uniform(14, 24)
        x = cx + vx * dt * (1 - .25 * dt); y = cy + vy * dt + .5 * g * dt * dt; fl = math.cos(dt * r.uniform(6, 14) + i)
        out.append(f'<rect x="{-w / 2:.1f}" y="-6" width="{w:.1f}" height="12" rx="3" fill="{r.choice(CONF_COLS)}" stroke="{INK}" stroke-width="2.5" '
                   f'transform="translate({x:.1f} {y:.1f}) rotate({rot0 + dt * 400 * (1 if i % 2 else -1):.0f}) scale(1 {fl:.2f})" opacity="{1 - ease_in(dt / dur):.2f}"/>')
    return ''.join(out)
def flash(k, col='#FFFFFF'): return f'<rect width="{W}" height="{H}" fill="{col}" opacity="{clamp(k):.2f}"/>' if k > .01 else ''
def streaks(k, dirx=1, seed=5):
    if k <= .02: return ''
    r = random.Random(seed); o = []
    for i in range(22):
        y = r.uniform(0, H); l = r.uniform(300, 900); x = r.uniform(-200, W)
        o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{l:.0f}" height="{r.uniform(4, 14):.0f}" rx="6" fill="#FFFFFF" opacity="{k * r.uniform(.4, .9):.2f}"/>')
    return ''.join(o)
def iris(k, col='#FF9CC8', cx=W / 2, cy=H / 2):
    """iris wipe: k 0..1 closes to the colour, use 1-k to open"""
    if k <= .01: return ''
    R = 2300 * (1 - ease_in(k)); return (f'<path fill-rule="evenodd" d="M-50,-50 H{W + 50} V{H + 50} H-50Z M{cx - R:.1f},{cy:.1f} a{R:.1f},{R:.1f} 0 1,0 {2 * R:.1f},0 a{R:.1f},{R:.1f} 0 1,0 {-2 * R:.1f},0Z" fill="{col}"/>')
def vignette(k=.35):
    return (f'<defs><radialGradient id="vig" cx=".5" cy=".46" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#2a1a3a" stop-opacity="{k:.2f}"/></radialGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')

# ---------------- text / UI ----------------
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def text(x, y, s, size, fill='#FFFFFF', stroke=INK, sw=None, anchor='middle', weight=700, k=1., rot=0., opacity=1.):
    sw = sw if sw is not None else size * .16
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({k:.3f})" opacity="{opacity:.2f}"><text x="0" y="{size * .35:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.1f}" stroke-linejoin="round" paint-order="stroke">{esc(s)}</text></g>')
from PIL import ImageFont
_FT = {}
def measure(s, size):
    """real text width with Poppins Bold (the font rsvg uses)"""
    if size not in _FT: _FT[size] = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', size)
    return _FT[size].getlength(s)
def pop_words(words, x, y, size, t, t0, step=.28, cols=None, gap=.28, line_w=None):
    """words slam in one by one with overshoot (hook titles). words on one line, centred."""
    widths = [measure(w, size) for w in words]; tot = sum(widths) + gap * size * (len(words) - 1)
    cx = x - tot / 2; out = []
    for i, w in enumerate(words):
        u = (t - (t0 + i * step)) / .22
        if u >= 0:
            k = back(u, 2.4); col = (cols or {}).get(i, '#FFFFFF')
            out.append(text(cx + widths[i] / 2, y, w, size, col, k=k, rot=(-4 if i % 2 else 3) * (1 - clamp(u))))
        cx += widths[i] + gap * size
    return ''.join(out)
def pill(x, y, s, size, bg, fg='#FFFFFF', k=1., pad=.55):
    w = measure(s, size) + size * pad * 2; h = size * 1.5
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.3f})"><rect x="{-w / 2:.1f}" y="{-h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" fill="{bg}" stroke="{INK}" stroke-width="{size * .12:.1f}"/>'
            + text(0, 0, s, size, fg, stroke='none', sw=0) + '</g>')
def ring_timer(x, y, r, frac, secs_left, t):
    col = '#4CC26A' if secs_left > 3 else '#F0605A'
    pulse = 1 + (.08 * abs(math.sin(t * math.pi * 2)) if secs_left <= 3 else 0)
    C = 2 * math.pi * r
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({pulse:.3f})"><circle r="{r + 18}" fill="#FFFFFF" stroke="{INK}" stroke-width="8"/>'
            f'<circle r="{r}" fill="none" stroke="#E9E2D6" stroke-width="22"/>'
            f'<circle r="{r}" fill="none" stroke="{col}" stroke-width="22" stroke-linecap="round" stroke-dasharray="{C:.1f}" stroke-dashoffset="{C * (1 - frac):.1f}" transform="rotate(-90)"/>'
            + text(0, 0, str(max(0, math.ceil(secs_left))), r * 1.1, col, sw=r * .14) + '</g>')
def heart(x, y, s, fill='#FF5F8F'):
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({s:.3f})" d="M0,30 C-40,0 -40,-30 -18,-34 C-6,-36 0,-26 0,-20 C0,-26 6,-36 18,-34 C40,-30 40,0 0,30Z" fill="{fill}" stroke="{INK}" stroke-width="{6 / s:.1f}"/>'
def thought(x, y, w, h, inner, k=1.):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.3f})"><circle cx="{-w * .42:.0f}" cy="{h * .62:.0f}" r="12" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="{-w * .3:.0f}" cy="{h * .48:.0f}" r="18" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w}" height="{h}" rx="{h / 2:.0f}" fill="#fff" stroke="{INK}" stroke-width="6"/>{inner}</g>')

# ---------------- set: garden (vertical) ----------------
def garden(t, light=0., warm=0., cam=(540, 960, 1.0), bird=True, butterflies=0.):
    """light: -1 dim/cool (sad), 0 normal; warm 0..1 golden. Covers world x -700..1780, y -700..2600."""
    o = [f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9B8"/><stop offset=".55" stop-color="#FFF4DA"/><stop offset="1" stop-color="#DDF3E4"/></linearGradient>'
         f'<linearGradient id="grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9BDC86"/><stop offset="1" stop-color="#6CC070"/></linearGradient>'
         f'<radialGradient id="sunglow"><stop offset="0" stop-color="#FFF3B0"/><stop offset="1" stop-color="#FFF3B0" stop-opacity="0"/></radialGradient></defs>',
         '<rect x="-700" y="-700" width="2480" height="3300" fill="url(#sky)"/>']
    sx, sy = 860, 300
    o.append(f'<circle cx="{sx}" cy="{sy}" r="300" fill="url(#sunglow)"/>')
    rays = ''.join(f'<path d="M0,-150 L22,-330 L-22,-330Z" transform="rotate({i * 30 + t * 8:.1f})" fill="#FFE28A" opacity=".55"/>' for i in range(12))
    o.append(f'<g transform="translate({sx} {sy})">{rays}<circle r="110" fill="#FFD84D" stroke="{INK}" stroke-width="7"/>'
             f'<path d="M-40,10 Q0,45 40,10" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><circle cx="-34" cy="-18" r="9" fill="{INK}"/><circle cx="34" cy="-18" r="9" fill="{INK}"/>'
             f'<ellipse cx="-62" cy="16" rx="14" ry="8" fill="#FF9A6E" opacity=".7"/><ellipse cx="62" cy="16" rx="14" ry="8" fill="#FF9A6E" opacity=".7"/></g>')
    for i, (cx0, cy0, s) in enumerate(((120, 220, 1.0), (620, 520, .75), (-300, 440, .9), (1300, 160, .8))):
        cx = (cx0 + t * (14 + 6 * i) + 700) % 2400 - 700
        o.append(f'<g transform="translate({cx:.1f} {cy0}) scale({s})" fill="#FFFFFF" stroke="{INK}" stroke-width="6"><path d="M-110,30 Q-120,-10 -70,-12 Q-60,-60 -10,-48 Q20,-80 60,-44 Q110,-50 108,0 Q130,30 90,34 Z"/></g>')
    o.append(f'<path d="M-700,1180 Q-300,980 120,1110 Q520,900 900,1080 Q1300,950 1780,1120 V1400 H-700Z" fill="#BFE8B0" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M-700,1240 Q-200,1110 300,1200 Q700,1100 1100,1190 Q1500,1120 1780,1210 V1500 H-700Z" fill="#A6DB93" stroke="{INK}" stroke-width="6"/>')
    # tree (left) with a bird on the branch
    o.append(f'<g transform="translate(-40 1210)"><path d="M-30,0 L-22,-330 Q-10,-360 10,-330 L30,0Z" fill="#A87444" stroke="{INK}" stroke-width="7"/>'
             f'<path d="M5,-250 Q70,-280 130,-262" fill="none" stroke="#A87444" stroke-width="16" stroke-linecap="round"/><path d="M5,-250 Q70,-280 130,-262" fill="none" stroke="{INK}" stroke-width="3" opacity=".4"/>'
             f'<g transform="rotate({1.5 * math.sin(t * 1.3):.2f} 0 -330)"><circle cx="-10" cy="-430" r="150" fill="#6CC070" stroke="{INK}" stroke-width="7"/><circle cx="110" cy="-380" r="100" fill="#7FCB75" stroke="{INK}" stroke-width="7"/>'
             f'<circle cx="-50" cy="-480" r="22" fill="#FF5F8F" stroke="{INK}" stroke-width="5"/><circle cx="60" cy="-410" r="20" fill="#FF5F8F" stroke="{INK}" stroke-width="5"/><circle cx="-90" cy="-380" r="18" fill="#FF5F8F" stroke="{INK}" stroke-width="5"/></g></g>')
    if bird:
        bb = abs(math.sin(t * 3.1)) * 10
        o.append(f'<g transform="translate(150 {955 - bb:.1f})"><ellipse rx="30" ry="24" fill="#6FD0F5" stroke="{INK}" stroke-width="5"/><circle cx="14" cy="-6" r="4.5" fill="{INK}"/>'
                 f'<path d="M26,0 l16,5 l-16,5z" fill="#FFA94D" stroke="{INK}" stroke-width="3"/><path d="M-12,-2 q-8,-18 -26,-10" fill="#4BB3DA" stroke="{INK}" stroke-width="4" transform="rotate({20 * math.sin(t * 9):.1f} -12 -2)"/></g>')
    # ground
    o.append(f'<path d="M-700,1290 Q-200,1260 300,1285 Q800,1310 1780,1275 V2600 H-700Z" fill="url(#grass)" stroke="{INK}" stroke-width="7"/>')
    # leading-line dirt path to the nest + ground life (fills the lower third, adds depth)
    o.append(f'<path d="M120,2600 C260,2100 420,1700 470,1338 L612,1338 C680,1700 860,2100 1000,2600Z" fill="#F2D7A6" stroke="{INK}" stroke-width="7"/>')
    o.append(f'<path d="M330,2600 C420,2100 500,1700 520,1360 M760,2600 C690,2100 600,1700 575,1360" fill="none" stroke="#E2BF85" stroke-width="10" stroke-linecap="round" opacity=".7"/>')
    rp = random.Random(4)
    for i in range(16):
        u = i / 15; side = -1 if i % 2 else 1
        y = 1360 + u * u * 1200; xe = 540 + side * (70 + 380 * u * u) + rp.uniform(-20, 20)
        o.append(f'<ellipse cx="{xe:.0f}" cy="{y:.0f}" rx="{10 + 22 * u:.0f}" ry="{7 + 14 * u:.0f}" fill="#D9D4CC" stroke="{INK}" stroke-width="{3 + 4 * u:.1f}"/>')
    for (mx, my, ms) in ((150, 1520, 1.3), (230, 1580, .9), (930, 1480, 1.1)):
        o.append(f'<g transform="translate({mx} {my}) scale({ms})"><rect x="-10" y="-30" width="20" height="34" rx="8" fill="#FFF4DA" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M-38,-26 Q0,-72 38,-26Z" fill="#F0605A" stroke="{INK}" stroke-width="5"/><circle cx="-12" cy="-40" r="6" fill="#fff"/><circle cx="12" cy="-36" r="5" fill="#fff"/></g>')
    sx2 = 760 + (t * 9) % 400; sy2 = 1700
    o.append(f'<g transform="translate({sx2:.1f} {sy2}) scale(1.4)"><path d="M-30,10 Q-30,-2 -10,0 L26,0 Q34,0 34,10Z" fill="#BFE3A0" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="0" cy="-12" r="20" fill="#FFA94D" stroke="{INK}" stroke-width="4"/><path d="M0,-12 m-10,0 a10,10 0 1,0 10,-10" fill="none" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M28,0 l4,-18 M33,0 l8,-15" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><circle cx="32" cy="-19" r="3" fill="{INK}"/><circle cx="41" cy="-16" r="3" fill="{INK}"/></g>')
    r = random.Random(11)
    for i in range(60):
        x = r.uniform(-650, 1730); y = r.uniform(1330, 2300); s = r.uniform(1.2, 2.0) * (y - 1100) / 500
        u = (y - 1338) / 1262; half = 70 + 430 * u ** 1.4
        if abs(x - 540) < half + 30: continue
        sw = 6 * math.sin(t * 2.2 + x * .01)
        if r.random() < .3:
            o.append(f'<path d="M{x:.0f},{y:.0f} q{-2 + sw:.1f},{-40 * s:.1f} {4 + sw * 1.5:.1f},{-70 * s:.1f}" fill="none" stroke="#3E9B4F" stroke-width="{6 * s:.1f}" stroke-linecap="round"/>')
            o.append(flower(x + 4 + sw * 1.5, y - 70 * s, .9 * s, r.choice(['#FF5F8F', '#FFFFFF', '#FFD84D', '#A889E8']), rot=sw * 2))
        else:
            o.append(f'<path d="M{x - 14 * s:.0f},{y:.0f} q{sw:.1f},{-30 * s:.1f} {6 * s + sw:.1f},{-44 * s:.1f} M{x:.0f},{y:.0f} q{sw:.1f},{-40 * s:.1f} {sw * 1.4:.1f},{-56 * s:.1f} M{x + 14 * s:.0f},{y:.0f} q{sw:.1f},{-30 * s:.1f} {-6 * s + sw:.1f},{-44 * s:.1f}" fill="none" stroke="#4FA956" stroke-width="{6 * s:.1f}" stroke-linecap="round"/>')
    if butterflies > 0:
        for i in range(2):
            bx = -200 + ((t * 140 + i * 700) % 1500); by = 760 + i * 160 + 60 * math.sin(t * 2 + i)
            fl = abs(math.cos(t * 16 + i))
            o.append(f'<g transform="translate({bx:.1f} {by:.1f})" opacity="{butterflies:.2f}"><g transform="scale({fl:.2f} 1)"><path d="M0,0 C-30,-34 -46,-6 -26,8 C-40,26 -10,30 0,6 C10,30 40,26 26,8 C46,-6 30,-34 0,0Z" fill="{["#FF9CC8", "#FFA94D"][i]}" stroke="{INK}" stroke-width="4"/></g><rect x="-3" y="-10" width="6" height="22" rx="3" fill="{INK}"/></g>')
    # light grading
    if light < 0: o.append(f'<rect x="-700" y="-700" width="2480" height="3300" fill="#4B63B8" opacity="{-light * .22:.2f}"/>')
    if warm > 0: o.append(f'<rect x="-700" y="-700" width="2480" height="3300" fill="#FFB347" opacity="{warm * .12:.2f}"/>')
    return ''.join(o)

def foreground(t, camx=540., camz=1.0, k=1.0):
    """screen-space foreground bushes + flowers at the bottom corners, with parallax (depth)"""
    px = -(camx - 540) * .35 * camz; sway = 4 * math.sin(t * 1.7)
    o = []
    for side in (-1, 1):
        bx = (W / 2 + side * 520 + px * k)
        o.append(f'<g transform="translate({bx:.1f} {H + 40}) scale({side * 1.0} 1)">'
                 f'<circle cx="0" cy="-60" r="150" fill="#5DB86A" stroke="{INK}" stroke-width="8"/><circle cx="-120" cy="-10" r="110" fill="#6CC070" stroke="{INK}" stroke-width="8"/>'
                 f'<circle cx="120" cy="-20" r="95" fill="#4FA956" stroke="{INK}" stroke-width="8"/>'
                 + flower(-60, -150 + sway, 3.2, '#FFFFFF') + flower(50, -120 - sway, 2.8, '#FF5F8F') + flower(-140, -70, 2.4, '#FFD84D', '#FF9A3D') + '</g>')
    return ''.join(o)

def svg_doc(body): return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg>'
