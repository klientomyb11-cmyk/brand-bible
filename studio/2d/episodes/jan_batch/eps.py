"""Jan 2027 promo batch: EP002-EP007 in the EP001 format (hook, intro, little story, 5-second challenge, book showcase).
Books: My Body Belongs to Me! (EP002, EP003), Love Bug Valentine's Day! (EP004, EP005), I Can Help! (EP006, EP007).
usage: python3 eps.py ep002 still kids 1.0 12.0 ...   |   python3 eps.py ep002 all"""
import os, sys, math, random, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lib'))
from ep_lib import *
from episode import Episode, challenge, book_showcase, hook_banner
INK = '#3B2E30'

def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
CL = _load('cov_lib_v', '/home/claude/bibo/books4/vday/cov_lib.py')
CP = _load('chores_props', '/home/claude/bibo/books4/chores/props.py')
COV = dict(body='/home/claude/bibo/pkg/BIBO & MIMI/BOOKS/2026-12 next 3 books/my_body_belongs_to_me_front.png',
           vday='/home/claude/bibo/books4/vday/front_B.png', chores='/home/claude/bibo/books4/chores/front_final.png')
TITLE = dict(body='My Body Belongs to Me!', vday="Love Bug Valentine's Day!", chores='I Can Help!')
FEET, SC = 1330, 1.6
G = CL.G

# ---------------- sets ----------------
def room(t):
    o = ['<defs><linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4E2"/><stop offset="1" stop-color="#FFE2D2"/></linearGradient>'
         '<linearGradient id="flr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E7B27A"/><stop offset="1" stop-color="#C98A52"/></linearGradient></defs>',
         '<rect x="-700" y="-700" width="2480" height="2000" fill="url(#wall)"/>']
    o.append(''.join(f'<rect x="{-700 + i * 90}" y="-700" width="45" height="1990" fill="#FFFFFF" opacity=".25"/>' for i in range(28)))
    o.append(f'<g transform="translate(200 640)"><rect x="-170" y="-200" width="340" height="380" rx="14" fill="#FFF8E6" stroke="{INK}" stroke-width="9"/>'
             f'<rect x="-150" y="-180" width="300" height="340" fill="#BFE6FF"/><circle cx="60" cy="-90" r="44" fill="#FFE27A"/>'
             f'<path d="M-150,100 Q-60,40 10,90 T150,70 V160 H-150Z" fill="#8ED081"/><path d="M0,-180 v340 M-150,-10 h300" stroke="{INK}" stroke-width="8"/>'
             f'<path d="M-200,-230 q60,180 0,440 M200,-230 q-60,180 0,440" fill="#FF8FAE" stroke="{INK}" stroke-width="6" opacity=".95"/></g>')
    o.append(f'<g transform="translate(860 520)"><rect x="-120" y="-90" width="240" height="180" rx="10" fill="#FFFFFF" stroke="{INK}" stroke-width="8"/>'
             f'<path d="M-90,60 L-30,-20 L10,30 L40,0 L90,60Z" fill="#9FD8F5"/><circle cx="50" cy="-40" r="18" fill="#FF8FAE"/></g>')
    o.append(G(860, 880, 3, 0, f'<rect x="-50" y="-6" width="100" height="12" rx="3" fill="#B9784A" {CL.L(3)}/>') + CP.book(800, 820, 1.6, '#6DBE6A') + CP.book(850, 822, 1.5, '#F5B942', 6) + CP.plant(940, 850, 1.3))
    o.append(f'<rect x="-700" y="1270" width="2480" height="1400" fill="url(#flr)"/>' + ''.join(f'<path d="M-700,{1300 + i * 70} H1780" stroke="#B9784A" stroke-width="3" opacity=".5"/>' for i in range(14)))
    o.append(f'<rect x="-700" y="1256" width="2480" height="26" fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<ellipse cx="540" cy="1400" rx="560" ry="110" fill="#FF8F7E" stroke="{INK}" stroke-width="8"/><ellipse cx="540" cy="1400" rx="490" ry="82" fill="none" stroke="#FFD3C8" stroke-width="7" stroke-dasharray="26 18"/>')
    return ''.join(o)

class Ep:
    """shared bits for one episode: actors, staging helpers, generic shots"""
    def __init__(self, key, book, setting):
        self.key, self.book, self.setting = key, book, setting
        self.B = Actor('bibo', seed=hash(key) % 97); self.M = Actor('mimi', seed=hash(key) % 89)
    def stage(self, t, bx=240, mx=840, cx=540, z=1.05, mods=None, back='', front='', ui=''):
        pb = self.B.base(t, bx, FEET, SC); pm = self.M.base(t, mx, FEET, SC); pb['look'] = (6, 0); pm['look'] = (-6, 0)
        if mods: mods(pb, pm)
        st = garden(t, butterflies=1) if self.setting == 'garden' else room(t)
        w = st + back + self.B.draw(pb, 'b') + self.M.draw(pm, 'm') + front
        out = cam_group(w, cx, cy_for(z, screen_feet=1420), z, t=t)
        if self.setting == 'garden': out += foreground(t, cx, z)
        return out + ui
    def intro(self, t):
        lt = t - 3.0; cx = keys(lt, [(0, -360), (.25, 540), (4.6, 575)], ease_out)
        def m(pb, pm):
            wave_arm(pb, t, 3.25, 5.5, 'R'); wave_arm(pm, t, 5.55, 7.2, 'R'); hop(pb, t, 3.35, .35, 40); hop(pm, t, 5.65, .35, 40)
        ui = streaks(1 - seg(lt, 0, .25), 1)
        if t > 3.5: ui += pill(270, 1440, 'Bibo', 64, '#4FB39A', k=back((t - 3.5) / .3))
        if t > 5.75: ui += pill(810, 1440, 'Mimi', 64, '#FF7FB5', k=back((t - 5.75) / .3))
        return self.stage(t, 240, 840, cx, 1.06, m, ui=ui)
    def hook_title(self, t, words, cols=None, y=230, size=118):
        return pop_words(words, 540, y, size, t, -.4, .12, cols=cols or {len(words) - 1: '#FFD84D'})
    def showcase(self, t0, end):
        return lambda t: book_showcase(t, t0, end, COV[self.book], 'Bibo and Mimi:', TITLE[self.book], self.B, self.M)
    def make(self, out, end, shots, dlg, sfx, music, hooks, chal):
        return Episode(self.key, out, end, shots, dlg, self.B, self.M, sfx, music, hooks, chal)

def chal_dlg(B, M, C0, q, wrong, answer_line=('B', 'There it is!'), like=('B', 'If you got it, give it a like!')):
    A = {'B': B, 'M': M}
    qd = line('M', q)['d']; tp = max(C0 + 1.9, C0 + .5 + qd + .15)
    return [(C0 + .5, M, 'M', q), (tp, M, 'M', 'Point to it!'), (C0 + 4.0, M, 'M', 'Think fast!'), (C0 + 5.0, B, 'B', wrong),
            (C0 + 7.8, A[answer_line[0]], answer_line[0], answer_line[1]), (C0 + 9.0, A[like[0]], like[0], like[1])]
def chal_sfx(C0):
    T0 = C0 + 2.3
    return [(C0 + .15, 'pop'), (C0 + .37, 'pop'), (C0 + .59, 'pop')] + [(T0 + i, 'tick', .9) for i in range(5)] + [(T0 + 5, 'timesup'), (C0 + 7.55, 'ding'), (C0 + 7.55, 'sparkle'), (C0 + 8.9, 'heart')]
def chal_cfg(C0, title, options, answer, wrong_svg, like_text, extra=None, **kw):
    T0 = C0 + 2.3
    c = dict(t0=C0, title=title, options=options, answer=answer, timer0=T0, wrong=(C0 + 5.0, C0 + 6.6, wrong_svg), reveal=T0 + 5.05, like_t=C0 + 8.9, like_text=like_text)
    c.update(kw); return c
def run_chal(E, C, extra_fn=None):
    def f(t):
        ex = extra_fn(t) if extra_fn else ''
        return challenge(t, C, E.B, E.M, ex)
    return f

# ---------------- small art ----------------
def bubble(x, y, r, t, k=1., col='#9FD8F5'):
    if k <= 0: return ''
    rr = r * back(k) if k < 1 else r
    return (f'<circle cx="{x}" cy="{y}" r="{rr:.0f}" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="10" stroke-dasharray="40 18" '
            f'transform="rotate({t * 30:.0f} {x} {y})"/><ellipse cx="{x - rr * .45:.0f}" cy="{y - rr * .5:.0f}" rx="{rr * .16:.0f}" ry="{rr * .08:.0f}" fill="#FFFFFF" opacity=".7" transform="rotate(-35 {x - rr * .45:.0f} {y - rr * .5:.0f})"/>')
def hand(kind, s=1.):
    """kid-friendly hand icons centred at 0,0 (about 200 px tall at s=1)"""
    skin = '#FFD6B8'
    if kind == 'stop':
        f = ''.join(f'<rect x="{-62 + i * 33}" y="{-110 + abs(i - 1.5) * 10}" width="28" height="90" rx="14" fill="{skin}" stroke="{INK}" stroke-width="7"/>' for i in range(4))
        return G(0, 0, s, 0, f + f'<rect x="-66" y="-40" width="132" height="120" rx="40" fill="{skin}" stroke="{INK}" stroke-width="7"/><rect x="-96" y="-20" width="34" height="70" rx="17" fill="{skin}" stroke="{INK}" stroke-width="7" transform="rotate(-30 -80 15)"/>'
                 f'<circle r="0" fill="none"/>')
    if kind == 'wave':
        return G(0, 0, s, 25, hand('stop', 1.) + ''.join(f'<path d="M{90 + i * 18},{-40 + i * 30} q16,-10 0,-24" fill="none" stroke="#6FAEE0" stroke-width="8" stroke-linecap="round"/>' for i in range(3)))
    if kind == 'thumb':
        return G(0, 0, s, 0, f'<rect x="-60" y="-20" width="120" height="110" rx="34" fill="{skin}" stroke="{INK}" stroke-width="7"/><rect x="-26" y="-112" width="40" height="110" rx="20" fill="{skin}" stroke="{INK}" stroke-width="7"/>'
                 + ''.join(f'<path d="M-50,{10 + i * 24} h70" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for i in range(3)))
    if kind == 'grab':
        f = ''.join(f'<path d="M{-50 + i * 33},-20 q0,-80 16,-80 q16,0 14,40" fill="{skin}" stroke="{INK}" stroke-width="7"/>' for i in range(4))
        return G(0, 0, s, 0, f + f'<rect x="-66" y="-30" width="132" height="110" rx="40" fill="{skin}" stroke="{INK}" stroke-width="7"/>' + ''.join(f'<path d="M{-110 - i * 14},{-60 + i * 50} l-30,-10" stroke="#E8394F" stroke-width="8" stroke-linecap="round"/>' for i in range(3)))
def ask_icon(s=1.):
    return G(0, 0, s, 0, f'<path d="M-110,-90 h220 a30,30 0 0 1 30,30 v100 a30,30 0 0 1 -30,30 h-120 l-50,44 l6,-44 h-56 a30,30 0 0 1 -30,-30 v-100 a30,30 0 0 1 30,-30Z" fill="#FFFFFF" stroke="{INK}" stroke-width="8"/>'
             + text(0, 34, '?', 140, '#4FB39A', sw=12) + CL.heart(90, -100, 1.0, '#FF7FB5', sw=4))
def run_icon(s=1.):
    return G(0, 0, s, 0, f'<path d="M-80,10 Q-80,-50 -30,-60 L20,-40 Q40,-10 80,0 Q110,8 106,40 L-80,40Z" fill="#6FAEE0" stroke="{INK}" stroke-width="8"/><path d="M-82,40 H108" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>'
             + ''.join(f'<path d="M{-120 - i * 10},{-30 + i * 30} h-50" stroke="#9AA7B4" stroke-width="9" stroke-linecap="round"/>' for i in range(3)))
def vcard(pattern, s=1., col='#FF8FAE', heart_col='#E8394F', rot=0):
    pat = ''
    if pattern == 'stripes': pat = ''.join(f'<rect x="-80" y="{-100 + i * 36}" width="160" height="16" fill="#FFFFFF" opacity=".75"/>' for i in range(6))
    elif pattern == 'dots': pat = ''.join(f'<circle cx="{-60 + (i % 4) * 40}" cy="{-80 + (i // 4) * 40}" r="9" fill="#FFFFFF" opacity=".8"/>' for i in range(20))
    elif pattern == 'zigzag': pat = ''.join(f'<path d="M-80,{-90 + i * 40} l20,-14 l20,14 l20,-14 l20,14 l20,-14 l20,14 l20,-14 l20,14" fill="none" stroke="#FFFFFF" stroke-width="6" opacity=".8"/>' for i in range(5))
    return G(0, 0, s, rot, f'<rect x="-80" y="-110" width="160" height="220" rx="14" fill="{col}" stroke="{INK}" stroke-width="8"/><clipPath id="vc{pattern}"><rect x="-80" y="-110" width="160" height="220" rx="14"/></clipPath><g clip-path="url(#vc{pattern})">{pat}</g>'
             + CL.heart(0, -6, 2.0, heart_col, sw=4))
def drawing(x, y, s=1., r=-8):
    return G(x, y, s, r, f'<rect x="-70" y="-90" width="140" height="180" fill="#FFFFFF" stroke="{INK}" stroke-width="7"/><path d="M-40,40 Q0,-60 40,40" fill="none" stroke="#FF8FAE" stroke-width="10" stroke-linecap="round"/>'
             f'<circle cx="30" cy="-50" r="22" fill="#FFD84D"/><path d="M-50,70 h100" stroke="#6DBE6A" stroke-width="10"/>')
def num_card(n): return text(0, 40, str(n), 170, '#FFD84D', sw=16)
def heart_row(n, x, y, s=2.6, gap=150):
    return ''.join(CL.heart(x + (i - (n - 1) / 2) * gap, y + 10 * math.sin(i), s, ['#E8394F', '#FF8FAE', '#F05A7E'][i % 3], sw=4) for i in range(n))

# ======================================================================= EP002 Body: Bibo's Bubble
def ep002(out):
    E = Ep('ep002', 'body', 'garden'); B, M = E.B, E.M; C0 = 29.6; END = C0 + 11.4 + 5.6
    dlg = [(0.3, B, 'B', 'Oops! Too close!'), (3.3, B, 'B', "Hi friends! I'm Bibo!"), (5.6, M, 'M', "And I'm Mimi!"),
           (7.9, B, 'B', 'Mimi! Mimi! Look at my drawing!'), (10.6, M, 'M', "Whoa, Bibo! That's my bubble!"), (14.3, B, 'B', 'Your bubble?'),
           (15.6, M, 'M', 'Everybody has a space bubble. Step back, please.'), (19.6, B, 'B', 'Oops! Like this?'), (21.4, M, 'M', 'Perfect! Thank you, Bibo!'),
           (24.0, B, 'B', 'Can I have a hug?'), (25.6, M, 'M', 'Yes! Thanks for asking!')]
    dlg += chal_dlg(B, M, C0, 'What does Bibo do first?', 'Do I just grab?', ('B', 'Ask first!')) + [(C0 + 11.6, M, 'M', "Want more? There's lots more fun in our books!")]
    for t0, m in [(0, 'excited'), (2.0, 'shy'), (3.0, 'happy'), (7.7, 'excited'), (10.8, 'surprised'), (14.2, 'confused'), (19.4, 'shy'), (21.4, 'happy'), (24.0, 'calm'), (25.8, 'excited')]: B.mood(t0, m)
    for t0, m in [(0, 'surprised'), (3.0, 'happy'), (10.6, 'surprised'), (15.4, 'calm'), (21.4, 'happy'), (25.6, 'excited')]: M.mood(t0, m)
    def hook(t, banner=None):
        def m(pb, pm): pm['tilt'] = -12; pb['tilt'] = 8; pb['look'] = (10, -2); pm['look'] = (-10, 2); gasp(pm, t, .1); pb['armR'] += 40
        ui = E.hook_title(t, ['TOO', 'CLOSE?']) + (hook_banner(t, banner) if banner else '')
        return E.stage(t, 330, 760, 545, 1.04 + .05 * ease(t / 3), m, back=bubble(760, 1110, 250, t, seg(t, .6, 1.0)), front=drawing(540, 960, 1.0, -14), ui=ui)
    def s3(t):
        bx = keys(t, [(7.6, 240), (8.4, 240), (9.4, 460)], ease)
        def m(pb, pm):
            hop(pb, t, 8.5, .45, 70, 240, 350); hop(pb, t, 9.0, .4, 60, 350, 460)
            if t > 10.6: pm['tilt'] = -10 * seg(t, 10.6, 11.0)
            gasp(pm, t, 10.7); pb['look'] = (10, 0)
        return E.stage(t, bx, 840, 560, 1.0, m, back=bubble(840, 1110, 250, t, seg(t, 10.9, 11.4)), front=drawing(bx + 120, 980, 1.0, -14))
    def s4(t):
        bx = 460 if t < 19.6 else keys(t, [(19.6, 460), (20.2, 240)], ease)
        def m(pb, pm): hop(pb, t, 19.7, .5, 80, 460, 240); pm['armR'] += 25 + 10 * math.sin(t * 4) if 15.6 < t < 19.4 else 0
        ok = seg(t, 20.3, 20.8); col = '#7FD18B' if t > 20.3 else '#9FD8F5'
        bk = bubble(840, 1110, 250, t, 1, col) + bubble(bx, 1110, 230, t, seg(t, 16.6, 17.1), col)
        ui = pill(540, 1520, 'My space bubble', 58, '#4FB39A', k=back((t - 16.0) / .3)) if t > 16 else ''
        ui += sparkles(540, 900, t, 5, 300, 1.2, 9) if t > 20.3 else ''
        return E.stage(t, bx, 840, 540, 1.0, m, back=bk, ui=ui)
    def s5(t):
        bx = keys(t, [(27.6, 240), (28.2, 360)], ease); mx = keys(t, [(27.6, 840), (28.2, 720)], ease)
        def m(pb, pm):
            if t > 28.2: pb['armR'] += 70; pm['armL'] += 70; pb['tilt'] = 8; pm['tilt'] = -8
        ui = ''.join(CL.heart(540 + 60 * math.sin(i * 2.1 + t), 900 - 160 * ((t - 28.2 + i * .3) % 1.2), 1.4, '#FF7FB5', sw=4) for i in range(4)) if t > 28.2 else ''
        ui += pill(540, 1520, 'Ask first!', 64, '#FF7FB5', k=back((t - 25.8) / .3)) if t > 25.8 else ''
        return E.stage(t, bx, mx, 540, 1.08, m, ui=ui)
    C = chal_cfg(C0, ['WHAT', 'COMES', 'FIRST?'], [(G(0, -10, .9, 0, hand('grab')), 'GRAB'), (ask_icon(.95), 'ASK'), (run_icon(1.0), 'RUN')], 1, hand('grab', .8), 'Got it? Give it a like!')
    shots = [('s1_hook', 0, 3.0, hook), ('s2_intro', 3.0, 7.6, E.intro), ('s3_close', 7.6, 15.4, s3), ('s4_bubble', 15.4, 23.4, s4), ('s5_hug', 23.4, C0, s5),
             ('s6_challenge', C0, C0 + 11.4, run_chal(E, C)), ('s7_book', C0 + 11.4, END, E.showcase(C0 + 11.4, END))]
    sfx = [(0, 'boing'), (.1, 'pop'), (.7, 'swell', .6), (3.5, 'pop'), (5.75, 'pop'), (8.5, 'boing'), (9.0, 'boing'), (9.4, 'thud'), (10.9, 'swell', .7), (16.6, 'sparkle'),
           (19.7, 'boing'), (20.3, 'ding'), (28.2, 'heart'), (28.3, 'giggle', .7)] + chal_sfx(C0) + [(C0 + 11.4, 'whoosh'), (C0 + 11.5, 'sparkle')]
    music = [('kids', 0, 10.5, .5, 2), ('calm', 10.5, 24.0, .8, 1), ('kids', 24.0, C0 + 1.8, .5, 5), ('kids', C0 + 7.3, END, .5, 7)]
    hooks = {'ig': lambda t: hook(t, 'Teach "ask first" in under a minute'), 'fb': lambda t: hook(t, 'A gentle body-safety lesson for little ones')}
    return E.make(out, END, shots, dlg, sfx, music, hooks, (C0, C0 + 11.4))

# ======================================================================= EP003 Body: Stop Means Stop
def ep003(out):
    E = Ep('ep003', 'body', 'garden'); B, M = E.B, E.M; C0 = 23.0; END = C0 + 11.4 + 5.6
    dlg = [(0.3, M, 'M', 'Stop, Bibo!'), (3.3, B, 'B', "Hi friends! I'm Bibo!"), (5.6, M, 'M', "And I'm Mimi!"),
           (7.9, B, 'B', 'Tickle time!'), (10.0, M, 'M', 'Hee hee! Stop, please!'), (12.0, B, 'B', 'Okay! I stopped!'), (13.4, M, 'M', 'Thank you! Stop means stop.'),
           (17.0, M, 'M', 'Can I tickle you?'), (18.5, B, 'B', 'Yes!')]
    dlg += chal_dlg(B, M, C0, 'Which hand says stop?', 'Is it the wave?', like=('B', 'Did you find it? Give it a like!')) + [(C0 + 11.6, M, 'M', "Want more? There's lots more fun in our books!")]
    for t0, m in [(0, 'silly'), (3.0, 'happy'), (7.7, 'silly'), (12.0, 'calm'), (13.4, 'proud'), (17.0, 'excited'), (18.8, 'silly')]: B.mood(t0, m)
    for t0, m in [(0, 'silly'), (1.2, 'calm'), (3.0, 'happy'), (8.6, 'silly'), (11.4, 'calm'), (13.4, 'happy'), (17.0, 'excited')]: M.mood(t0, m)
    def tickle(p, t, side='R'): p['arm' + side] += 40 + 30 * math.sin(t * 22); p['armL' if side == 'R' else 'armR'] += 40 + 30 * math.cos(t * 22)
    def hook(t, banner=None):
        def m(pb, pm):
            if t < 0.6: tickle(pb, t)
            pm['armR'] += 80 * seg(t, .3, .5); pm['squash'] *= 1 + .05 * math.sin(t * 30) * (t < .6)
        stopk = back((t - .5) / .3) if t > .5 else 0
        ui = E.hook_title(t, ['STOP', 'OR', 'GO?'], {0: '#FF5F6D', 2: '#7FD18B'}) + (hook_banner(t, banner) if banner else '')
        ui += f'<g transform="translate(780 760) scale({stopk * .9:.2f})">{hand("stop")}</g>' if stopk else ''
        return E.stage(t, 300, 780, 545, 1.03, m, ui=ui)
    def s3(t):
        bx = keys(t, [(7.6, 240), (9.0, 470)], ease)
        def m(pb, pm):
            if 8.0 < t < 12.0: tickle(pb, t)
            if 9.0 < t < 11.4: pm['squash'] *= 1 + .06 * math.sin(t * 30); pm['tilt'] = 6 * math.sin(t * 12)
            if t > 10.6: pm['armR'] += 80 * seg(t, 10.6, 10.9)
            if t > 12.0: pb['armL'] += 70; pb['armR'] += 70     # hands up: stopped
        ui = ''
        if t > 10.6: ui += f'<g transform="translate(840 700) scale({back((t - 10.6) / .3) * .9:.2f})">{hand("stop")}</g>' + pill(840, 920, 'STOP', 70, '#FF5F6D', k=back((t - 10.7) / .3))
        if t > 13.4: ui += pill(540, 1520, 'Stop means stop', 64, '#4FB39A', k=back((t - 13.4) / .3))
        return E.stage(t, bx, 840, 560, 1.0, m, ui=ui)
    def s4(t):
        mx = keys(t, [(18.8, 840), (19.6, 640)], ease)
        def m(pb, pm):
            if t > 19.6: tickle(pm, t, 'L'); pb['squash'] *= 1 + .06 * math.sin(t * 30); pb['tilt'] = 6 * math.sin(t * 12)
            hop(pb, t, 18.5, .4, 60)
        ui = pill(540, 1520, 'Ask first, then play!', 60, '#FF7FB5', k=back((t - 18.6) / .3)) if t > 18.6 else ''
        return E.stage(t, 280, mx, 500, 1.0, m, ui=ui)
    C = chal_cfg(C0, ['WHICH', 'HAND', 'SAYS', 'STOP?'], [(hand('wave', .9), ''), (hand('thumb', .9), ''), (hand('stop', .9), '')], 2, hand('wave', .7), 'Found it? Give it a like!', title_size=84)
    shots = [('s1_hook', 0, 3.0, hook), ('s2_intro', 3.0, 7.6, E.intro), ('s3_tickle', 7.6, 16.6, s3), ('s4_turn', 16.6, C0, s4),
             ('s6_challenge', C0, C0 + 11.4, run_chal(E, C)), ('s7_book', C0 + 11.4, END, E.showcase(C0 + 11.4, END))]
    sfx = [(0, 'giggle', .8), (.5, 'pop'), (3.5, 'pop'), (5.75, 'pop'), (8.6, 'giggle', .8), (10.6, 'thud'), (10.7, 'pop'), (12.0, 'ding'), (13.4, 'sparkle'),
           (18.5, 'boing'), (19.6, 'giggle', .8)] + chal_sfx(C0) + [(C0 + 11.4, 'whoosh'), (C0 + 11.5, 'sparkle')]
    music = [('kids', 0, 12.0, .5, 3), ('calm', 12.0, 17.0, .8, 2), ('kids', 17.0, C0 + 1.8, .5, 4), ('kids', C0 + 7.3, END, .5, 8)]
    hooks = {'ig': lambda t: hook(t, 'How to teach "stop means stop" at 3'), 'fb': lambda t: hook(t, 'Little ones learning kindness, one game at a time')}
    return E.make(out, END, shots, dlg, sfx, music, hooks, (C0, C0 + 11.4))

# ======================================================================= EP004 Love Bug: Love Bug Mail
def ep004(out):
    E = Ep('ep004', 'vday', 'garden'); B, M = E.B, E.M; C0 = 25.0; END = C0 + 11.4 + 5.6
    dlg = [(0.3, B, 'B', 'Mail is coming!'), (3.3, B, 'B', "Hi friends! I'm Bibo!"), (5.6, M, 'M', "And I'm Mimi!"),
           (7.9, M, 'M', 'Here comes the Love Bug!'), (10.0, B, 'B', 'Letters for me?'), (14.8, M, 'M', "Let's count them!"), (16.2, B, 'B', 'One, two, three, four!'),
           (19.6, M, 'M', 'And one for you, Love Bug!'), (22.4, B, 'B', "Happy Valentine's Day!")]
    dlg += chal_dlg(B, M, C0, 'How many hearts?', 'Is it five?') + [(C0 + 11.6, M, 'M', "Want more? There's lots more fun in our books!")]
    for t0, m in [(0, 'excited'), (3.0, 'happy'), (10.0, 'surprised'), (12.8, 'excited'), (16.2, 'proud'), (22.2, 'excited')]: B.mood(t0, m)
    for t0, m in [(0, 'surprised'), (3.0, 'happy'), (7.9, 'excited'), (14.8, 'happy'), (19.6, 'shy'), (21.0, 'excited')]: M.mood(t0, m)
    def bug(x, y, t, s=2.6): return CL.lovebug(x, y + 10 * math.sin(t * 8), s, 6 * math.sin(t * 4), wings=True) if True else ''
    def hook(t, banner=None):
        bx = 640 - 40 * t; ui = E.hook_title(t, ['HOW', 'MANY', 'LETTERS?'], size=96) + (hook_banner(t, banner) if banner else '')
        front = bug(bx, 820, t) + ''.join(CL.envelope(bx - 90 + i * 70, 960 + 30 * ((t * 1.3 + i * .25) % 1) * 4, 110, -15 + i * 12, '#FFF4E6', '#E8394F') for i in range(4))
        def m(pb, pm): pb['look'] = (6, -10); pm['look'] = (-6, -10); gasp(pb, t, .2); pb['armR'] += 50
        return E.stage(t, 240, 840, 540, 1.05, m, front=front, ui=ui)
    def s3(t):
        bx = keys(t, [(7.6, 1300), (9.6, 540)], ease_out); front = bug(bx, 760, t)
        for i, td in enumerate((11.4, 11.8, 12.2, 12.6)):
            k = seg(t, td, td + .45); x = 540 + (-180 + i * 120) * k; y = 830 + (1290 - 830) * k
            front += CL.envelope(x, y, 120, (i * 13) % 30 - 15, '#FFF4E6', ['#E8394F', '#FF8FAE', '#F05A7E', '#9B7FE0'][i])
        def m(pb, pm): pb['look'] = (6, -12); pm['look'] = (-6, -12); gasp(pb, t, 10.0); wave_arm(pm, t, 8.0, 9.6, 'L')
        return E.stage(t, 240, 840, 540, 1.0, m, front=front)
    def s4(t):
        front = bug(540 + 30 * math.sin(t), 700, t)
        for i, tc in enumerate((16.3, 16.9, 17.5, 18.1)):
            x = 360 + i * 120; k = back((t - tc) / .25) if t > tc else 0
            front += CL.envelope(x, 1290 - 30 * k, 120 * (1 + .15 * k), (i * 13) % 30 - 15, '#FFF4E6', ['#E8394F', '#FF8FAE', '#F05A7E', '#9B7FE0'][i])
            if k: front += pill(x, 1150, str(i + 1), 60, '#FFA94D', k=k)
        if t > 19.8: front += CL.heart(540, 600 - 60 * seg(t, 19.8, 20.8), 3 * back((t - 19.8) / .3), '#FF7FB5', sw=5) + sparkles(540, 600, t, 5, 160, 1.0, 3)
        def m(pb, pm): pb['armR'] += 30 * (16.2 < t < 19.0); pm['armL'] += 60 * seg(t, 19.6, 19.9)
        return E.stage(t, 220, 860, 540, 1.0, m, front=front)
    def s5(t):
        def m(pb, pm): hop(pb, t, 22.4, .45, 90); hop(pm, t, 22.6, .45, 90)
        ui = confetti(540, 700, t - 22.4, 40, 4) + pill(540, 1520, "Happy Valentine's Day!", 60, '#FF7FB5', k=back((t - 22.5) / .3)) if t > 22.4 else ''
        return E.stage(t, 260, 820, 540, 1.04, m, front=bug(540, 700, t), ui=ui)
    C = chal_cfg(C0, ['HOW', 'MANY', 'HEARTS?'], [(num_card(3), ''), (num_card(4), ''), (num_card(5), '')], 1, num_card(5), 'Got it? Give it a like!')
    extra = lambda t: heart_row(4, 540, 400, 2.4, 170) if t > C0 + .7 else ''
    shots = [('s1_hook', 0, 3.0, hook), ('s2_intro', 3.0, 7.6, E.intro), ('s3_mail', 7.6, 14.6, s3), ('s4_count', 14.6, 22.2, s4), ('s5_happy', 22.2, C0, s5),
             ('s6_challenge', C0, C0 + 11.4, run_chal(E, C, extra)), ('s7_book', C0 + 11.4, END, E.showcase(C0 + 11.4, END))]
    sfx = [(0, 'whoosh'), (.4, 'sparkle'), (3.5, 'pop'), (5.75, 'pop'), (7.8, 'whoosh'), (11.4, 'pop'), (11.8, 'pop'), (12.2, 'pop'), (12.6, 'pop'),
           (16.3, 'ding'), (16.9, 'ding'), (17.5, 'ding'), (18.1, 'ding'), (19.8, 'heart'), (22.4, 'tada'), (22.5, 'sparkle')] + chal_sfx(C0) + [(C0 + 11.4, 'whoosh'), (C0 + 11.5, 'sparkle')]
    music = [('kids', 0, C0 + 1.8, .5, 6), ('kids', C0 + 7.3, END, .5, 9)]
    hooks = {'ig': lambda t: hook(t, "A 45-second counting game for Valentine's"), 'fb': lambda t: hook(t, 'Sweet Valentine counting fun for little ones')}
    return E.make(out, END, shots, dlg, sfx, music, hooks, (C0, C0 + 11.4))

# ======================================================================= EP005 Love Bug: The Twin Valentine
def ep005(out):
    E = Ep('ep005', 'vday', 'garden'); B, M = E.B, E.M; C0 = 24.0; END = C0 + 11.4 + 5.6
    dlg = [(0.3, M, 'M', 'Which card is the twin?'), (3.3, B, 'B', "Hi friends! I'm Bibo!"), (5.6, M, 'M', "And I'm Mimi!"),
           (7.9, B, 'B', 'I made a valentine for you!'), (9.9, M, 'M', 'I made one too!'), (12.0, B, 'B', 'Oh no! The wind!'),
           (15.8, M, 'M', 'Look closely. Which one is mine?'), (19.0, B, 'B', 'This one has stripes!'), (21.0, M, 'M', 'Yes! They match!')]
    dlg += chal_dlg(B, M, C0, 'Which card is the twin?', 'Is it the polka dots?', like=('M', 'You did it! Give it a like!')) + [(C0 + 11.6, M, 'M', "Want more? There's lots more fun in our books!")]
    for t0, m in [(0, 'confused'), (3.0, 'happy'), (7.9, 'proud'), (12.0, 'surprised'), (15.6, 'confused'), (19.0, 'excited'), (21.0, 'happy')]: B.mood(t0, m)
    for t0, m in [(0, 'happy'), (3.0, 'happy'), (9.9, 'shy'), (12.0, 'surprised'), (15.6, 'calm'), (21.0, 'excited')]: M.mood(t0, m)
    PAT = ['dots', 'stripes', 'zigzag']
    def hook(t, banner=None):
        ui = E.hook_title(t, ['FIND', 'THE', 'TWIN!']) + (hook_banner(t, banner) if banner else '')
        front = ''.join(G(540 + (i - 1) * 270, 740 + 20 * math.sin(t * 3 + i), 1.0, 0, vcard(p, 1.15, rot=8 * math.sin(t * 2 + i))) for i, p in enumerate(PAT))
        front += G(540, 470, 1, 0, '')
        def m(pb, pm): pb['look'] = (8, -10); pm['look'] = (-8, -10)
        return E.stage(t, 240, 840, 540, 1.1, m, front=front, ui=ui)
    def s3(t):
        wind = seg(t, 12.0, 13.4)
        def card_pos(i, home):
            if t < 12.0: return home
            a = (t - 12.0) * 2.6 + i * 2.1; r = 260 * wind
            return (540 + r * math.cos(a), 760 + r * .5 * math.sin(a) - 200 * wind)
        cards = [('stripes', (420, 1080)), ('stripes', (660, 1080)), ('dots', (540, -300)), ('zigzag', (540, -300))]
        front = ''
        for i, (p, home) in enumerate(cards):
            if i >= 2 and t < 12.0: continue
            x, y = card_pos(i, home)
            front += G(x, y, 1, 0, vcard(p, .9, rot=(t - 12) * 90 * (i % 2 * 2 - 1) * wind))
        if t > 12.0: front += streaks(.6 * wind * (1 - seg(t, 14.6, 15.4)), 1)
        def m(pb, pm):
            if t < 12: pb['armR'] += 40; pm['armL'] += 40
            gasp(pb, t, 12.0); gasp(pm, t, 12.1)
        return E.stage(t, 300, 780, 540, 1.05, m, front=front)
    def s4(t):
        front = ''.join(G(300 + i * 240, 780, 1, 0, vcard(p, .95)) for i, p in enumerate(['dots', 'stripes', 'zigzag']))
        if t > 19.2: front += f'<circle cx="540" cy="780" r="150" fill="none" stroke="#FFD84D" stroke-width="14"/>' + sparkles(540, 780, t, 5, 160, 1.0, 5)
        if t > 21.0: front += CL.heart(540, 560, 2.4 * back((t - 21) / .3), '#FF7FB5', sw=5)
        def m(pb, pm): pb['armR'] += 50 * seg(t, 19.0, 19.3); hop(pb, t, 21.1, .45, 80); hop(pm, t, 21.2, .45, 80)
        return E.stage(t, 160, 920, 540, 1.0, m, front=front)
    C = chal_cfg(C0, ['FIND', 'THE', 'TWIN!'], [(vcard('dots', .8), ''), (vcard('zigzag', .8), ''), (vcard('stripes', .8), '')], 2, vcard('dots', .55), 'You did it! Give it a like!')
    extra = lambda t: (G(540, 430, 1, 0, vcard('stripes', .85)) + pill(540, 590, 'twin of this', 40, '#4FB39A')) if t > C0 + .7 else ''
    shots = [('s1_hook', 0, 3.0, hook), ('s2_intro', 3.0, 7.6, E.intro), ('s3_wind', 7.6, 15.6, s3), ('s4_match', 15.6, C0, s4),
             ('s6_challenge', C0, C0 + 11.4, run_chal(E, C, extra)), ('s7_book', C0 + 11.4, END, E.showcase(C0 + 11.4, END))]
    sfx = [(0, 'sparkle'), (3.5, 'pop'), (5.75, 'pop'), (7.9, 'pop'), (9.9, 'pop'), (12.0, 'whoosh'), (12.6, 'whoosh'), (13.4, 'whoosh'), (19.2, 'ding'), (21.0, 'tada'), (21.1, 'heart')] \
        + chal_sfx(C0) + [(C0 + 11.4, 'whoosh'), (C0 + 11.5, 'sparkle')]
    music = [('kids', 0, 12.0, .5, 10), ('calm', 12.0, 19.0, .8, 3), ('kids', 19.0, C0 + 1.8, .5, 11), ('kids', C0 + 7.3, END, .5, 12)]
    hooks = {'ig': lambda t: hook(t, 'Can your toddler spot the twin?'), 'fb': lambda t: hook(t, 'A Valentine matching game for grandkids')}
    return E.make(out, END, shots, dlg, sfx, music, hooks, (C0, C0 + 11.4))

# ======================================================================= EP006 I Can Help: Bibo's Big Mess
def ep006(out):
    E = Ep('ep006', 'chores', 'room'); B, M = E.B, E.M; C0 = 25.6; END = C0 + 11.4 + 5.6
    dlg = [(0.3, B, 'B', 'Uh oh! Big mess!'), (3.3, B, 'B', "Hi friends! I'm Bibo!"), (5.6, M, 'M', "And I'm Mimi!"),
           (7.9, M, 'M', 'Bibo, your toys are everywhere!'), (11.0, B, 'B', 'I can help!'), (14.6, B, 'B', 'Ball in the box!'), (16.4, B, 'B', 'Teddy in the box!'),
           (18.2, M, 'M', 'Books go on the shelf!'), (20.2, B, 'B', 'All done! So tidy!'), (23.0, M, 'M', "You're a super helper!")]
    dlg += chal_dlg(B, M, C0, 'Where does the sock go?', 'In the toy box?') + [(C0 + 11.6, M, 'M', "Want more? There's lots more fun in our books!")]
    for t0, m in [(0, 'surprised'), (3.0, 'happy'), (7.9, 'shy'), (11.0, 'proud'), (14.6, 'excited'), (20.2, 'proud'), (23.0, 'happy')]: B.mood(t0, m)
    for t0, m in [(0, 'surprised'), (3.0, 'happy'), (7.9, 'confused'), (11.0, 'happy'), (20.2, 'excited')]: M.mood(t0, m)
    TOY = [('ball', 380, 1330), ('teddy', 660, 1320), ('book', 250, 1350), ('book2', 820, 1345)]
    def toy(k, x, y, s=3.6, r=0):
        return {'ball': lambda: CP.ball(x, y - 40, s), 'teddy': lambda: CP.teddy(x, y - 70, s), 'book': lambda: CP.book(x, y - 50, s * .8, '#6DBE6A', r or 30),
                'book2': lambda: CP.book(x, y - 50, s * .8, '#9B7FE0', r or -40)}[k]()
    def arc(t, t0, x0, y0, x1, y1, h=380, d=.6):
        u = clamp((t - t0) / d); return lerp(x0, x1, u), lerp(y0, y1, u) - h * math.sin(u * math.pi)
    def scene_toys(t):
        o = CP.toybox(540, 1250, 2.6)
        for k, x, y in TOY:
            if k == 'ball' and t > 14.8: x, y = arc(t, 14.8, x, y, 540, 1140); o += toy(k, x, y) if t < 15.4 else ''; continue
            if k == 'teddy' and t > 16.6: x, y = arc(t, 16.6, x, y, 560, 1130); o += toy(k, x, y) if t < 17.2 else ''; continue
            if k.startswith('book') and t > 18.4:
                tx = 800 if k == 'book' else 850; x, y = arc(t, 18.4 + (k == 'book2') * .3, x, y, tx, 880, 300); o += toy(k, x, y, 2.8, 1); continue
            o += toy(k, x, y)
        return o
    def hook(t, banner=None):
        ui = E.hook_title(t, ['BIG', 'MESS!'], {1: '#FF7FB5'}) + (hook_banner(t, banner) if banner else '')
        def m(pb, pm): gasp(pb, t, .2); gasp(pm, t, .35); pb['look'] = (4, 8); pm['look'] = (-4, 8)
        return E.stage(t, 180, 900, 540, 1.1 + .06 * ease(t / 3), m, front=scene_toys(0) + sparkles(540, 1200, t, 3, 300, .9, 2), ui=ui)
    def intro(t): return E.intro(t)
    def s3(t):
        def m(pb, pm): hop(pb, t, 11.0, .45, 90); pb['armR'] += 60 * seg(t, 11.0, 11.3); pm['armL'] += 30 * (7.9 < t < 10.7)
        return E.stage(t, 180, 900, 540, 1.05, m, front=scene_toys(t))
    def s4(t):
        bx = keys(t, [(14.4, 180), (14.9, 300)], ease)
        def m(pb, pm):
            pb['armR'] += 60 * (14.6 < t < 15.2 or 16.4 < t < 17.0); hop(pb, t, 20.3, .45, 100); hop(pm, t, 20.4, .45, 100)
        fx = sparkles(540, 1050, t, 6, 400, 1.2, 8) if t > 20.2 else ''
        ui = pill(540, 1520, 'So tidy!', 64, '#4FB39A', k=back((t - 20.3) / .3)) if t > 20.3 else ''
        return E.stage(t, bx, 900, 540, 1.0, m, front=scene_toys(t) + fx, ui=ui)
    def s5(t):
        k = back((t - 23.1) / .35) if t > 23.1 else 0
        ui = (f'<g transform="translate(330 860) scale({k:.2f})">' + CP.star(0, 0, 5, '#FFD84D') + text(0, 14, 'HELPER', 34, '#E8394F', sw=6) + '</g>') if k else ''
        def m(pb, pm): hop(pb, t, 23.2, .45, 70); wave_arm(pm, t, 23.0, 25.4, 'L')
        return E.stage(t, 330, 760, 540, 1.1, m, front=CP.toybox(540, 1250, 2.6), ui=ui)
    C = chal_cfg(C0, ['WHERE', 'DOES', 'IT', 'GO?'], [(CP.toybox(0, 20, 1.8), ''), (CP.basket(0, 10, 2.2), ''), (CP.bowl(0, 10, 3.6), '')], 1, CP.toybox(0, 0, 1.3), 'Got it? Give it a like!', title_size=88)
    extra = lambda t: CP.sock(540, 440 + 10 * math.sin(t * 3), 3.2, '#FF8FAE', r=10 * math.sin(t * 2)) if t > C0 + .7 else ''
    shots = [('s1_hook', 0, 3.0, hook), ('s2_intro', 3.0, 7.6, intro), ('s3_mess', 7.6, 14.4, s3), ('s4_tidy', 14.4, 22.8, s4), ('s5_star', 22.8, C0, s5),
             ('s6_challenge', C0, C0 + 11.4, run_chal(E, C, extra)), ('s7_book', C0 + 11.4, END, E.showcase(C0 + 11.4, END))]
    sfx = [(0, 'thud'), (.2, 'boing'), (3.5, 'pop'), (5.75, 'pop'), (11.0, 'boing'), (14.8, 'whoosh'), (15.4, 'thud'), (16.6, 'whoosh'), (17.2, 'thud'), (18.4, 'whoosh'), (18.7, 'whoosh'),
           (19.0, 'ding'), (20.2, 'tada'), (20.3, 'sparkle'), (23.1, 'sparkle'), (23.2, 'ding')] + chal_sfx(C0) + [(C0 + 11.4, 'whoosh'), (C0 + 11.5, 'sparkle')]
    music = [('kids', 0, C0 + 1.8, .5, 13), ('kids', C0 + 7.3, END, .5, 14)]
    hooks = {'ig': lambda t: hook(t, 'Turn clean-up into a game kids love'), 'fb': lambda t: hook(t, 'Little helpers at home: a cute tidy-up game')}
    return E.make(out, END, shots, dlg, sfx, music, hooks, (C0, C0 + 11.4))

# ======================================================================= EP007 I Can Help: The Sock Twin
def ep007(out):
    E = Ep('ep007', 'chores', 'room'); B, M = E.B, E.M; C0 = 24.0; END = C0 + 11.4 + 5.6
    dlg = [(0.3, M, 'M', 'Where is its twin?'), (3.3, B, 'B', "Hi friends! I'm Bibo!"), (5.6, M, 'M', "And I'm Mimi!"),
           (7.9, B, 'B', 'Laundry day!'), (9.3, M, 'M', "Let's match the socks!"), (11.2, B, 'B', 'Stripes and stripes!'), (13.6, M, 'M', 'Dots and dots!'),
           (15.4, B, 'B', 'Hmm... this one is alone.'), (19.0, M, 'M', 'Pip has it!'), (20.4, B, 'B', 'Silly Pip! A match!')]
    dlg += chal_dlg(B, M, C0, 'Where is its twin?', 'The pink one?', like=('B', 'Did you find it? Give it a like!')) + [(C0 + 11.6, M, 'M', "Want more? There's lots more fun in our books!")]
    for t0, m in [(0, 'confused'), (3.0, 'happy'), (7.9, 'excited'), (11.2, 'proud'), (15.4, 'sad'), (19.0, 'surprised'), (20.4, 'silly')]: B.mood(t0, m)
    for t0, m in [(0, 'confused'), (3.0, 'happy'), (9.3, 'excited'), (15.4, 'calm'), (19.0, 'surprised'), (20.4, 'happy')]: M.mood(t0, m)
    def sock(x, y, kind, s=2.6, r=0):
        col, st = {'stripes': ('#6FAEE0', '#FFFFFF'), 'dots': ('#F5B942', '#E8394F'), 'lone': ('#9B7FE0', '#FFD84D'), 'pink': ('#FF8FAE', '#FFFFFF'), 'green': ('#6DBE6A', '#FFFFFF')}[kind]
        o = CP.sock(x, y, s, col, st, r)
        if kind == 'dots': o += ''.join(f'<circle cx="{x + dx * s:.0f}" cy="{y + dy * s:.0f}" r="{3 * s:.0f}" fill="#FFFFFF"/>' for dx, dy in ((-4, 0), (4, 10), (-2, 20), (14, 26)))
        return o
    def hook(t, banner=None):
        ui = E.hook_title(t, ['FIND', 'MY', 'TWIN!']) + (hook_banner(t, banner) if banner else '')
        front = sock(540, 930 + 14 * math.sin(t * 3), 'lone', 4.2, 12 * math.sin(t * 2)) + sparkles(540, 930, t, 4, 220, 1.0, 6) + CP.basket(220, 1260, 2.2)
        def m(pb, pm): pb['look'] = (10, -6); pm['look'] = (-10, -6); droop(pb, .4)
        return E.stage(t, 220, 860, 540, 1.1, m, front=front, ui=ui)
    def s3(t):
        o = CP.basket(540, 1260, 2.6)
        def fly(kind, t0, xa, xb, y):
            k = seg(t, t0, t0 + .5); return sock(lerp(540, xa, k), lerp(1150, y, k), kind, 3.2, -20) + sock(lerp(540, xb, k), lerp(1150, y, k), kind, 3.2, 20)
        if t > 11.3: o += fly('stripes', 11.3, 330, 460, 860) + (CL.heart(395, 730, 1.6 * back((t - 11.9) / .3), '#FF7FB5', sw=4) if t > 11.9 else '')
        if t > 13.7: o += fly('dots', 13.7, 620, 750, 860) + (CL.heart(685, 730, 1.6 * back((t - 14.2) / .3), '#FF7FB5', sw=4) if t > 14.2 else '')
        def m(pb, pm): hop(pb, t, 7.95, .4, 70); pb['armR'] += 40 * (11.2 < t < 13.2); pm['armL'] += 40 * (13.6 < t < 15.0)
        return E.stage(t, 220, 860, 540, 1.05, m, front=o)
    def s4(t):
        o = CP.basket(540, 1260, 2.6) + sock(340, 860, 'stripes', 2.6, -20) + sock(440, 860, 'stripes', 2.6, 20) + sock(640, 860, 'dots', 2.6, -20) + sock(740, 860, 'dots', 2.6, 20)
        px = keys(t, [(17.8, 1400), (18.8, 700)], ease_out)
        if t > 17.8: o += CP.pet(px, 1250, 2.4, '#F5B942', flip=True) + sock(px - 110, 1210, 'lone', 2.2, 60)
        lone_x = 300 if t < 20.4 else lerp(300, 520, seg(t, 20.4, 20.9))
        o += sock(lone_x, 1040, 'lone', 3.2, -10)
        if t > 20.9: o += CL.heart(560, 960, 2.0 * back((t - 20.9) / .3), '#FF7FB5', sw=5) + sparkles(560, 1060, t, 5, 160, 1.0, 7)
        def m(pb, pm):
            if 15.4 < t < 18.8: droop(pb, .6)
            gasp(pm, t, 18.9); hop(pb, t, 20.5, .45, 80)
        return E.stage(t, 200, 900, 540, 1.0, m, front=o)
    C = chal_cfg(C0, ['FIND', 'MY', 'TWIN!'], [(sock(0, 0, 'pink', 2.8), ''), (sock(0, 0, 'lone', 2.8), ''), (sock(0, 0, 'green', 2.8), '')], 1, sock(0, 0, 'pink', 2.0), 'Found it? Give it a like!')
    extra = lambda t: sock(540, 440 + 10 * math.sin(t * 3), 'lone', 3.0, 10) if t > C0 + .7 else ''
    shots = [('s1_hook', 0, 3.0, hook), ('s2_intro', 3.0, 7.6, E.intro), ('s3_match', 7.6, 15.2, s3), ('s4_pip', 15.2, C0, s4),
             ('s6_challenge', C0, C0 + 11.4, run_chal(E, C, extra)), ('s7_book', C0 + 11.4, END, E.showcase(C0 + 11.4, END))]
    sfx = [(0, 'sparkle'), (3.5, 'pop'), (5.75, 'pop'), (7.95, 'boing'), (11.3, 'whoosh'), (11.9, 'heart'), (13.7, 'whoosh'), (14.2, 'heart'), (15.4, 'swell', .5),
           (17.8, 'boing'), (18.2, 'boing'), (18.9, 'giggle', .8), (20.9, 'tada'), (21.0, 'sparkle')] + chal_sfx(C0) + [(C0 + 11.4, 'whoosh'), (C0 + 11.5, 'sparkle')]
    music = [('kids', 0, 15.4, .5, 15), ('calm', 15.4, 19.0, .8, 4), ('kids', 19.0, C0 + 1.8, .5, 16), ('kids', C0 + 7.3, END, .5, 17)]
    hooks = {'ig': lambda t: hook(t, 'Sock matching = early math skills'), 'fb': lambda t: hook(t, 'Laundry day becomes a matching game')}
    return E.make(out, END, shots, dlg, sfx, music, hooks, (C0, C0 + 11.4))

EPS = dict(ep002=ep002, ep003=ep003, ep004=ep004, ep005=ep005, ep006=ep006, ep007=ep007)
if __name__ == '__main__':
    key = sys.argv[1]; ep = EPS[key](f'/tmp/{key}')
    ep.main([sys.argv[0]] + sys.argv[2:])
