"""Bibo and Mimi: Cut and Build! - 72 pages.
Spread logic (cutting never destroys another activity):
  even page = BUILD MAT (glue here) | odd page = PIECES (cut out)
  next even page = back of the pieces page = PATTERNED BACKS (color, then cut) | next odd = PRACTICE (trace / color, no cutting)
p1 title, p2 grown-up guide, p3 warm-up, p4-p67 16 projects x 4 pages, p68 design your own, p69 skills chart, p70 gallery,
p71 certificate, p72 more books."""
import sys, math, random
sys.path.insert(0, '/home/claude/bibo/books3')
from kit import *
OUT = '/home/claude/bibo/books3/b2'
random.seed(20261216)
CUT = 'stroke="#2B2224" stroke-width="3.2" stroke-dasharray="10 7" stroke-linejoin="round"'
_cid = [0]

def tint(hexc, a):
    r, g, b = int(hexc[1:3], 16), int(hexc[3:5], 16), int(hexc[5:7], 16)
    return '#%02X%02X%02X' % tuple(int(255 - (255 - c) * a) for c in (r, g, b))

# ---------- shapes (local coords centred at 0,0) ----------
def path_of(sp):
    t = sp['t']
    if t == 'rect': w, h = sp['w'], sp['h']; return f'M{-w / 2},{-h / 2} h{w} v{h} h{-w} Z'
    if t == 'tri':
        w, h = sp['w'], sp['h']
        return f'M0,{h / 2} L{w / 2},{-h / 2} L{-w / 2},{-h / 2} Z' if sp.get('inv') else f'M0,{-h / 2} L{w / 2},{h / 2} L{-w / 2},{h / 2} Z'
    if t == 'trap':
        w, h, k = sp['w'], sp['h'], sp.get('k', .6); sg = -1 if sp.get('inv') else 1
        return f'M{-w * k / 2},{-h / 2 * sg} L{w * k / 2},{-h / 2 * sg} L{w / 2},{h / 2 * sg} L{-w / 2},{h / 2 * sg} Z'
    if t == 'circ': r = sp['r']; return f'M{-r},0 a{r},{r} 0 1,0 {2 * r},0 a{r},{r} 0 1,0 {-2 * r},0 Z'
    if t == 'ell': rx, ry = sp['w'] / 2, sp['h'] / 2; return f'M{-rx},0 a{rx},{ry} 0 1,0 {2 * rx},0 a{rx},{ry} 0 1,0 {-2 * rx},0 Z'
def bbox(sp):
    if sp['t'] == 'circ': return 2 * sp['r'], 2 * sp['r']
    w, h = sp['w'], sp['h']; a = math.radians(sp.get('prot', 0))
    return abs(w * math.cos(a)) + abs(h * math.sin(a)), abs(w * math.sin(a)) + abs(h * math.cos(a))
def deco(sp):
    d = sp.get('d', '')
    if d == 'snips': return ''.join(f'<path d="M{x},{-sp["h"] / 2} v{sp["h"]}" stroke="#2B2224" stroke-width="2.5" stroke-dasharray="6 5"/>' for x in range(int(-sp['w'] / 2) + 42, int(sp['w'] / 2), 42))
    if d == 'face': return f'<circle cx="-14" cy="-6" r="5" fill="{INK}"/><circle cx="14" cy="-6" r="5" fill="{INK}"/><path d="M-12,12 q12,10 24,0" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    if d == 'eye': return f'<circle cx="0" cy="0" r="{sp["r"] * .55}" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/><circle cx="4" cy="2" r="{sp["r"] * .3}" fill="{INK}"/>'
    if d == 'fish': return f'<circle cx="{sp["w"] * .28}" cy="-12" r="11" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/><circle cx="{sp["w"] * .28 + 2}" cy="-11" r="5" fill="{INK}"/>' + ''.join(f'<path d="M{x},-22 q12,22 0,44" fill="none" stroke="#FFFFFF" stroke-width="3" opacity=".7"/>' for x in (-60, -30, 0))
    if d == 'window': return f'<rect x="-{sp["w"] * .3}" y="-{sp["h"] * .32}" width="{sp["w"] * .6}" height="{sp["h"] * .45}" rx="6" fill="#DFF1FB" stroke="{INK}" stroke-width="2.5"/>'
    if d == 'pane': return f'<path d="M0,-{sp["h"] / 2} V{sp["h"] / 2} M-{sp["w"] / 2},0 H{sp["w"] / 2}" stroke="#FFFFFF" stroke-width="4"/>'
    if d == 'knob': return f'<circle cx="{sp["w"] * .28}" cy="4" r="5" fill="#FFD23F" stroke="{INK}" stroke-width="2"/>'
    if d == 'hub': return f'<circle cx="0" cy="0" r="{sp["r"] * .4}" fill="#DCE3EA" stroke="{INK}" stroke-width="2.5"/>'
    if d == 'sprinkles': return ''.join(f'<rect x="{x}" y="{y}" width="12" height="4" rx="2" fill="{c}" transform="rotate({a} {x} {y})"/>' for x, y, a, c in ((-30, -20, 30, '#FFFFFF'), (10, -30, -20, '#FFD23F'), (20, 10, 40, '#6FAEE0'), (-20, 16, -30, '#FFFFFF'), (-4, -4, 10, '#6DBE6A')))
    if d == 'bricks': return ''.join(f'<path d="M{-sp["w"] / 2 + 10},{y} h{sp["w"] - 20}" stroke="#FFFFFF" stroke-width="3" opacity=".6"/>' for y in (-sp['h'] * .25, 0, sp['h'] * .25))
    if d == 'feathers': return ''.join(f'<path d="M{x - 12},{y} q12,12 24,0" fill="none" stroke="#FFFFFF" stroke-width="3" opacity=".7"/>' for x in (-40, 0, 40) for y in (20, 60, 100))
    return ''
def shape(sp, mode, x, y, rot=0, flip=False):
    """mode: piece | target | outline | back"""
    col = sp['c']; p = path_of(sp); r = rot + sp.get('prot', 0) if mode in ('piece', 'back') else rot
    tf = f'translate({x:.1f},{y:.1f}) rotate({r:.1f})' + (' scale(-1,1)' if flip else '')
    if mode == 'piece':
        return f'<g transform="{tf}"><path d="{p}" fill="{col}"/>{deco(sp)}<path d="{p}" fill="none" {CUT}/></g>'
    if mode == 'target':
        return (f'<g transform="{tf}"><path d="{p}" fill="{tint(col, .22)}" stroke="#9C9095" stroke-width="2.5" stroke-dasharray="6 5"/>'
                + (f'<text x="0" y="6" text-anchor="middle" font-family="Poppins" font-weight="bold" font-size="14" fill="#9C9095">{sp["lab"]}</text>' if sp.get('lab') and min(bbox(sp)) > 48 else '') + '</g>')
    if mode == 'outline':
        return f'<g transform="{tf}"><path d="{p}" fill="#FFFFFF" stroke="{INK}" stroke-width="3.5"/></g>'
    if mode == 'back':
        _cid[0] += 1; pid = f'pt{_cid[0]}'
        pat = (f'<pattern id="{pid}" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#FFFFFF"/>'
               + (f'<circle cx="11" cy="11" r="5" fill="{tint(col, .55)}"/>' if _cid[0] % 3 == 0 else (f'<path d="M0,22 L22,0" stroke="{tint(col, .55)}" stroke-width="6"/>' if _cid[0] % 3 == 1 else f'<path d="M0,11 h22" stroke="{tint(col, .55)}" stroke-width="6"/>')) + '</pattern>')
        return f'<defs>{pat}</defs><g transform="{tf}"><path d="{p}" fill="url(#{pid})" stroke="#C9BFB3" stroke-width="2"/></g>'

# ---------- projects ----------
def S(t, c, lab=None, **k): d = dict(t=t, c=c, lab=lab); d.update(k); return d
def radial(n, dist, sp, start=-90):
    out = []
    for i in range(n):
        a = math.radians(start + i * 360 / n)
        out.append((dict(sp), dist * math.cos(a), dist * math.sin(a), math.degrees(a) + 90))
    return out
OR, YE, RD, BL, GR, PU, PK, BR, TL = '#FF9B4A', '#FFD23F', '#F0556B', '#6FAEE0', '#6DBE6A', '#9B7FE0', '#F28DA6', '#B27A4A', '#2F9E86'
def face_circle(x, y, r, col, mane=False):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="3.5"/>'
            f'<circle cx="{x - r * .3}" cy="{y - r * .1}" r="{r * .09}" fill="{INK}"/><circle cx="{x + r * .3}" cy="{y - r * .1}" r="{r * .09}" fill="{INK}"/>'
            f'<path d="M{x - r * .25},{y + r * .28} q{r * .25},{r * .22} {r * .5},0" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<circle cx="{x - r * .55}" cy="{y + r * .2}" r="{r * .12}" fill="#F7A8C4"/><circle cx="{x + r * .55}" cy="{y + r * .2}" r="{r * .12}" fill="#F7A8C4"/>')
PROJECTS = [
    # Level 1: snip straight strips
    dict(n='Sunny Sun', lv=1, bg='#FFF6D9', ground='#BFE3B4', parts=radial(8, 118, S('rect', OR, w=32, h=92)),
         printed=lambda x, y: face_circle(x, y, 72, YE), tip='Cut each strip with one big snip line. Strips can be a little wobbly!'),
    dict(n='Lion Mane', lv=1, bg='#FFF1E0', ground='#F5D27A', parts=radial(10, 112, S('rect', BR, w=28, h=88)) ,
         printed=lambda x, y: face_circle(x, y, 74, '#F5B942') + f'<path d="M{x - 8},{y + 4} l16,0 l-8,10 Z" fill="{INK}"/>', tip='Glue the mane strips around the face like sunshine.'),
    dict(n='Garden Fence', lv=1, bg='#E9F6FC', ground='#BFE3B4', parts=[(S('rect', BR, w=40, h=180), -165 + i * 66, 30, 0) for i in range(6)],
         printed=lambda x, y: ''.join(P.sparkle(x - 200 + i * 80, y - 160, 10) for i in range(6)) + ''.join(f'<circle cx="{x - 190 + i * 76}" cy="{y + 150}" r="12" fill="{c}" stroke="{INK}" stroke-width="2.5"/>' for i, c in enumerate((PK, YE, PU, PK, YE, PU))), tip='Line the fence posts up on the dashed boxes.'),
    dict(n='Rainy Cloud', lv=1, bg='#EEF3F8', ground=None, parts=[(S('rect', BL, w=24, h=100), -132 + i * 44, 90, 12) for i in range(7)],
         printed=lambda x, y: f'<path d="M{x - 190},{y + 10} Q{x - 200},{y - 70} {x - 120},{y - 70} Q{x - 100},{y - 150} {x - 10},{y - 130} Q{x + 60},{y - 170} {x + 110},{y - 100} Q{x + 200},{y - 100} {x + 190},{y + 10} Z" fill="#FFFFFF" stroke="{INK}" stroke-width="3.5"/>' + f'<circle cx="{x - 40}" cy="{y - 50}" r="7" fill="{INK}"/><circle cx="{x + 40}" cy="{y - 50}" r="7" fill="{INK}"/><path d="M{x - 20},{y - 25} q20,14 40,0" fill="none" stroke="{INK}" stroke-width="3.5"/>', tip='Snip, snip! Each raindrop strip is one straight cut.'),
    dict(n='Birthday Cake', lv=1, bg='#FFF0F5', ground=None, parts=[(S('rect', c, w=30, h=104), -120 + i * 60, -40, 0) for i, c in enumerate((BL, YE, GR, PU, OR))],
         printed=lambda x, y: f'<rect x="{x - 190}" y="{y + 15}" width="380" height="150" rx="18" fill="#F7A8C4" stroke="{INK}" stroke-width="3.5"/><path d="M{x - 190},{y + 50} q24,24 48,0 q24,24 48,0 q24,24 48,0 q24,24 48,0 q24,24 48,0 q24,24 48,0 q24,24 48,0 q24,24 48,0" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<path d="M{x - 120 + i * 60},{y - 104} q-10,-14 0,-28 q10,14 0,28 Z" fill="#FFB347" stroke="{INK}" stroke-width="2.5"/>' for i in range(5)), tip='Count the candles together: 1, 2, 3, 4, 5!'),
    # Level 2: straight-sided shapes
    dict(n='Cozy House', lv=2, bg='#EAF5FC', ground='#BFE3B4', parts=[(S('rect', YE, 'wall', w=210, h=170, d='bricks'), 0, 80, 0), (S('tri', RD, 'roof', w=270, h=120), 0, -65, 0),
         (S('rect', BL, 'door', w=58, h=92, d='knob'), 0, 119, 0), (S('rect', '#BDE3F5', 'window', w=54, h=54, d='pane'), -62, 45, 0), (S('rect', '#BDE3F5', 'window', w=54, h=54, d='pane'), 62, 45, 0)],
         printed=lambda x, y: P.sparkle(x + 190, y - 170, 14) + f'<circle cx="{x - 190}" cy="{y - 170}" r="28" fill="#FFD23F" stroke="{INK}" stroke-width="3"/>', tip='Big pieces first (wall, roof), then the small ones on top.'),
    dict(n='Zoom Rocket', lv=2, bg='#2B3A67', ground=None, parts=[(S('rect', BL, 'body', w=120, h=220), 0, 20, 0), (S('tri', RD, 'nose', w=120, h=92), 0, -136, 0),
         (S('tri', YE, 'fin', w=72, h=104), -96, 78, 0), (S('tri', YE, 'fin', w=72, h=104), 96, 78, 0), (S('rect', '#BDE3F5', 'window', w=56, h=56, d='pane'), 0, -20, 0), (S('tri', OR, 'flame', w=84, h=74, inv=True), 0, 167, 0)],
         printed=lambda x, y: ''.join(f'<circle cx="{x + dx}" cy="{y + dy}" r="3" fill="#FFFFFF"/>' for dx, dy in ((-200, -180), (-150, -60), (-210, 90), (170, -170), (210, -40), (180, 120), (-120, 170), (130, 40))), tip='Count the triangles on the rocket before you glue!'),
    dict(n='Beep-Boop Robot', lv=2, bg='#F1ECFB', ground=None, parts=[(S('rect', BL, 'head', w=130, h=100, d='face'), 0, -150, 0), (S('rect', YE, 'body', w=190, h=160), 0, -10, 0),
         (S('rect', PK, 'arm', w=50, h=140), -124, -10, 0), (S('rect', PK, 'arm', w=50, h=140), 124, -10, 0), (S('rect', GR, 'leg', w=56, h=96), -50, 122, 0), (S('rect', GR, 'leg', w=56, h=96), 50, 122, 0)],
         printed=lambda x, y: f'<path d="M{x},{y - 200} l0,-22" stroke="{INK}" stroke-width="4"/><circle cx="{x}" cy="{y - 228}" r="10" fill="{RD}" stroke="{INK}" stroke-width="3"/>', tip='Match each piece to its shape: square, rectangle, tall rectangle.'),
    dict(n='Sail Boat', lv=2, bg='#E6F4FB', ground=None, parts=[(S('trap', RD, 'boat', w=320, h=84, k=.72, inv=True), 0, 140, 0), (S('tri', '#FFF4DC', 'sail', w=150, h=220), 40, -10, 0),
         (S('tri', YE, 'sail', w=100, h=160), -80, 20, 0), (S('rect', PK, 'flag', w=64, h=40), 66, -150, 0)],
         printed=lambda x, y: f'<path d="M{x - 250},{y + 185} q30,-14 60,0 q30,14 60,0 q30,-14 60,0 q30,14 60,0 q30,-14 60,0 q30,14 60,0 q30,-14 60,0 q30,14 60,0" fill="none" stroke="#6FAEE0" stroke-width="6"/>' + f'<rect x="{x - 4}" y="{y - 175}" width="8" height="275" fill="#8B5A2B"/>', tip='The boat shape is a trapezoid: a fancy word for this shape!'),
    dict(n='Castle', lv=2, bg='#FFF4E6', ground='#BFE3B4', parts=[(S('rect', '#C9B8E8', 'wall', w=240, h=160, d='bricks'), 0, 95, 0), (S('rect', PU, 'tower', w=74, h=220), -150, 65, 0), (S('rect', PU, 'tower', w=74, h=220), 150, 65, 0),
         (S('tri', RD, 'roof', w=96, h=80), -150, -85, 0), (S('tri', RD, 'roof', w=96, h=80), 150, -85, 0), (S('rect', BR, 'door', w=70, h=96), 0, 127, 0)],
         printed=lambda x, y: f'<path d="M{x - 150},{y - 125} l0,-40 l30,10 l-30,10" fill="{YE}" stroke="{INK}" stroke-width="3"/><path d="M{x + 150},{y - 125} l0,-40 l30,10 l-30,10" fill="{YE}" stroke="{INK}" stroke-width="3"/>', tip='Glue the towers first, then the roofs on top.'),
    # Level 3: curves and circles
    dict(n='Snowman', lv=3, bg='#E4F1FB', ground='#FFFFFF', parts=[(S('circ', '#EEF6FD', 'big', r=86), 0, 115, 0), (S('circ', '#EEF6FD', 'middle', r=64), 0, -28, 0), (S('circ', '#EEF6FD', 'head', r=48, d='face'), 0, -134, 0), (S('rect', INK, 'hat', w=74, h=56), 0, -200, 0)],
         printed=lambda x, y: f'<path d="M{x - 64},{y - 30} l-60,-40 M{x + 64},{y - 30} l60,-40" stroke="#8B5A2B" stroke-width="6" stroke-linecap="round"/>' + ''.join(f'<circle cx="{x + dx}" cy="{y + dy}" r="5" fill="#FFFFFF" stroke="#CFE0EE"/>' for dx, dy in ((-200, -150), (190, -120), (-170, 40), (200, 60), (-210, -40))), tip='Turn the paper, not the scissors, when you cut a circle.'),
    dict(n='Caterpillar', lv=3, bg='#F0F8E6', ground='#BFE3B4', parts=[(S('circ', c, None, r=46, d='face' if i == 4 else ''), -188 + i * 94, 40 + (18 if i % 2 else -18), 0) for i, c in enumerate((GR, '#9BD58F', GR, '#9BD58F', GR))],
         printed=lambda x, y: f'<path d="M{x + 188},{y - 10} l-14,-56 M{x + 200},{y - 10} l18,-54" stroke="{INK}" stroke-width="3.5"/><circle cx="{x + 174}" cy="{y - 68}" r="7" fill="{PK}" stroke="{INK}" stroke-width="2.5"/><circle cx="{x + 218}" cy="{y - 66}" r="7" fill="{PK}" stroke="{INK}" stroke-width="2.5"/>' + f'<path d="M{x - 240},{y + 140} Q{x},{y + 90} {x + 240},{y + 140}" fill="none" stroke="#6DBE6A" stroke-width="10" stroke-linecap="round"/>', tip='Round and round! Go slowly around each circle.'),
    dict(n='Happy Fish', lv=3, bg='#E3F3FB', ground=None, parts=[(S('ell', OR, 'body', w=260, h=160, d='fish'), -20, 10, 0), (S('tri', YE, 'tail', w=130, h=120), 150, 10, -90), (S('tri', YE, 'fin', w=100, h=60), -30, -95, 0)],
         printed=lambda x, y: ''.join(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="#FFFFFF" stroke="#6FAEE0" stroke-width="3"/>' for dx, dy, r in ((-210, -120, 12), (-190, -160, 8), (-230, -60, 6))) + f'<path d="M{x - 240},{y + 170} q20,-40 0,-80 M{x + 220},{y + 175} q20,-40 0,-80" fill="none" stroke="#6DBE6A" stroke-width="8" stroke-linecap="round"/>', tip='The fish body is an oval: a stretched circle.'),
    dict(n='Ice Cream', lv=3, bg='#FFF0F5', ground=None, parts=[(S('tri', '#E9B26A', 'cone', w=150, h=200, inv=True), 0, 118, 0), (S('circ', PK, 'scoop', r=72, d='sprinkles'), 0, -30, 0), (S('circ', '#FFF3D6', 'scoop', r=60), 0, -140, 0), (S('circ', RD, 'cherry', r=28), 0, -214, 0)],
         printed=lambda x, y: P.sparkle(x - 170, y - 150, 14) + P.sparkle(x + 170, y - 60, 12) + P.sparkle(x - 150, y + 120, 10), tip='Stack the scoops: biggest at the bottom, cherry on top!'),
    dict(n='Speedy Car', lv=3, bg='#EEF6EA', ground='#C9C2BA', parts=[(S('rect', RD, 'car', w=330, h=92), 0, 30, 0), (S('trap', RD, 'top', w=190, h=80, k=.62, d='window'), 0, -55, 0), (S('circ', INK, 'wheel', r=46, d='hub'), -100, 88, 0), (S('circ', INK, 'wheel', r=46, d='hub'), 100, 88, 0)],
         printed=lambda x, y: f'<path d="M{x - 250},{y - 20} h-0 M{x - 240},{y} h40 M{x - 250},{y + 30} h30" stroke="#9C9095" stroke-width="5" stroke-linecap="round"/>' + f'<circle cx="{x + 160}" cy="{y + 20}" r="10" fill="{YE}" stroke="{INK}" stroke-width="2.5"/>', tip='Wheels are circles. Cut slowly and turn the paper.'),
    dict(n='Night Owl', lv=3, bg='#ECE8F6', ground=None, parts=[(S('ell', BR, 'body', w=220, h=270, d='feathers'), 0, 30, 0), (S('circ', '#FFFFFF', 'eye', r=40, d='eye'), -46, -50, 0), (S('circ', '#FFFFFF', 'eye', r=40, d='eye'), 46, -50, 0),
         (S('ell', '#8B5A2B', 'wing', w=72, h=150), -118, 60, 15), (S('ell', '#8B5A2B', 'wing', w=72, h=150), 118, 60, -15), (S('tri', YE, 'beak', w=56, h=50, inv=True), 0, 6, 0)],
         printed=lambda x, y: f'<path d="M{x - 240},{y + 180} L{x + 240},{y + 180}" stroke="#8B5A2B" stroke-width="12" stroke-linecap="round"/><path d="M{x + 160},{y - 200} A26,26 0 1,0 {x + 176},{y - 160} A20,20 0 1,1 {x + 160},{y - 200} Z" fill="#FFE04D" stroke="{INK}" stroke-width="3"/>', tip='Eyes, wings, beak: count all 6 pieces first!'),
]
LVNAME = {1: ('Level 1 · Snip Strips', YEL), 2: ('Level 2 · Straight Shapes', BLUE), 3: ('Level 3 · Curves &amp; Circles', LPINK)}
B_MO = ['happy', 'excited', 'proud', 'silly', 'surprised', 'happy', 'excited', 'calm']

def board_center(pg):
    ax, ay, aw, ah = area(pg); return ax + aw / 2, ay + 250
def page_build(pg, pr, k):
    x0, y0, cw, ch = frame(pg); cx, cy = board_center(pg); sec, col = LVNAME[pr['lv']]
    b = f'<rect x="{x0 - 4}" y="{y0 + 96}" width="{cw + 8}" height="520" rx="24" fill="{pr["bg"]}"/>'
    if pr['ground']: b += f'<path d="M{x0 - 4},{y0 + 520} Q{x0 + cw / 2},{y0 + 490} {x0 + cw + 4},{y0 + 520} L{x0 + cw + 4},{y0 + 592} Q{x0 + cw + 4},{y0 + 616} {x0 + cw - 20},{y0 + 616} L{x0 + 20},{y0 + 616} Q{x0 - 4},{y0 + 616} {x0 - 4},{y0 + 592} Z" fill="{pr["ground"]}"/>'
    b += pr['printed'](cx, cy)
    for sp, dx, dy, rot in pr['parts']: b += shape(sp, 'target', cx + dx, cy + dy, rot)
    b += header(pg, sec, col, f'Project {k + 1}: {pr["n"]}', 'Glue each piece on its matching shape.')
    return b + footer(pg, pr['tip'], B_MO[k % 8], 'happy', 'none', 'none', 'Glue here!', 'wave', 'stand')
def layout(parts, aw, top, maxh):
    """shelf-pack piece bboxes; returns [(sp, cx, cy)] relative to area left/top"""
    items = sorted([sp for sp, *_ in parts], key=lambda s: -bbox(s)[1]); gap = 26
    rows, row, x, rh = [], [], 0, 0
    for sp in items:
        w, h = bbox(sp)
        if x + w > aw - 10 and row: rows.append((row, rh)); row, x, rh = [], 0, 0
        row.append((sp, x, w, h)); x += w + gap; rh = max(rh, h)
    rows.append((row, rh))
    total = sum(r[1] for r in rows) + gap * (len(rows) - 1)
    assert total <= maxh + 1, (total, maxh)
    out, y = [], top + (maxh - total) / 2
    for row, rh in rows:
        wsum = sum(w for _, _, w, _ in row) + gap * (len(row) - 1); off = (aw - wsum) / 2
        for sp, x, w, h in row: out.append((sp, off + x + w / 2, y + rh / 2))
        y += rh + gap
    return out
def page_pieces(pg, pr, k):
    ax, ay, aw, ah = area(pg, top=100, h=500); sec, col = LVNAME[pr['lv']]
    parts = list(pr['parts'])
    if pr['lv'] == 1:
        bon = S('rect', '#FFE9A8', w=420, h=44, d='snips', bonus=True)
        parts += [(bon, 0, 0, 0), (dict(bon, c='#CFE6F8'), 0, 0, 0)]
    PL = layout(parts, aw, 0, 500)
    b = header(pg, sec, col, f'Cut out the {pr["n"]} pieces!', 'Cut on the dashed lines. Ask a grown-up to help.')
    for sp, x, y in PL: b += shape(sp, 'piece', ax + x, ay + y)
    if pr['lv'] == 1: b += T(ax + aw / 2, ay + 492, 'Bonus: snip the long strips into little squares for confetti!', 13, fill=GREY, font='Comic Relief')
    b += P.sparkle(ax + aw - 10, ay - 10, 10)
    return b + footer(pg, 'Safety scissors only, and a grown-up nearby. Cut, then turn back one page to glue.', 'excited', B_MO[(k + 3) % 8], 'none', 'none', 'Snip snip!', 'cheer', 'wave'), [(sp, ax + x, ay + y) for sp, x, y in PL]
def page_backs(pg, pr, placed):
    b = header(pg, 'The back of the pieces', TEAL, 'Color the backs first!', 'Then turn the page over and cut.')
    for sp, x, y in placed: b += shape(sp, 'back', W - x, y, flip=True)
    return b + footer(pg, 'This page is the back of the cutting page, so the pieces have pretty backs. It will be cut away.', 'silly', 'happy', 'none', 'none', 'Pretty!', 'stand', 'wave')
PATHS = {1: ['straight', 'straight', 'zig', 'straight'], 2: ['zig', 'step', 'zig', 'straight'], 3: ['wave', 'arc', 'wave', 'loop']}
def trace_path(kind, x1, x2, y):
    if kind == 'straight': return f'M{x1},{y} L{x2},{y}'
    n = 6; dx = (x2 - x1) / n
    if kind == 'zig': return f'M{x1},{y} ' + ' '.join(f'L{x1 + (i + .5) * dx:.0f},{y + (-26 if i % 2 == 0 else 26)} L{x1 + (i + 1) * dx:.0f},{y}' for i in range(n))
    if kind == 'step': return f'M{x1},{y + 20} ' + ' '.join(f'L{x1 + i * dx:.0f},{y + (20 if i % 2 == 0 else -20)} L{x1 + (i + 1) * dx:.0f},{y + (20 if i % 2 == 0 else -20)}' for i in range(n))
    if kind == 'wave': return f'M{x1},{y} ' + ' '.join(f'Q{x1 + (i + .5) * dx:.0f},{y + (-50 if i % 2 == 0 else 50)} {x1 + (i + 1) * dx:.0f},{y}' for i in range(n))
    if kind == 'arc': return f'M{x1},{y + 20} C{x1 + 80},{y - 70} {x2 - 80},{y - 70} {x2},{y + 20}'
    if kind == 'loop': return f'M{x1},{y} C{x1 + 90},{y - 70} {x1 + 160},{y + 60} {x1 + 120},{y + 10} C{x1 + 90},{y - 40} {x1 + 200},{y - 60} {x2},{y}'
def scissor_icon(x, y, s=.55):
    return (f'<g transform="translate({x},{y}) scale({s})"><g transform="rotate(-12)"><path d="M0,0 L70,-4 L70,4 Z" fill="#DCE3EA" stroke="{INK}" stroke-width="3"/><ellipse cx="-24" cy="0" rx="20" ry="13" fill="none" stroke="#F0556B" stroke-width="9"/></g>'
            f'<g transform="rotate(12)"><path d="M0,0 L70,-4 L70,4 Z" fill="#EEF2F6" stroke="{INK}" stroke-width="3"/><ellipse cx="-24" cy="0" rx="20" ry="13" fill="none" stroke="#F0556B" stroke-width="9"/></g><circle r="5" fill="{INK}"/></g>')
GOALS = [lambda x, y: P.apple(x, y, .9), lambda x, y: P.cookie(x, y, 1.1), lambda x, y: P.strawberry(x, y, 1.1), lambda x, y: P.cup(x, y, 1.0), lambda x, y: P.orange(x, y, 1.0)]
def page_practice(pg, pr, k):
    ax, ay, aw, ah = area(pg); sec, col = LVNAME[pr['lv']]
    if k % 2 == 0:
        b = header(pg, sec, col, 'Practice paths: trace with a crayon!', 'No cutting on this page. Get your hands ready.')
        for j, kind in enumerate(PATHS[pr['lv']]):
            y = ay + 50 + j * 118
            b += box(ax + 4, y - 50, aw - 8, 104, '#FFFDF6', '#EFE4D6', 2.5, 18)
            b += scissor_icon(ax + 46, y) + f'<path d="{trace_path(kind, ax + 90, ax + aw - 80, y)}" fill="none" stroke="#B9AEB2" stroke-width="5" stroke-dasharray="11 8" stroke-linecap="round" stroke-linejoin="round"/>'
            b += GOALS[(j + k) % 5](ax + aw - 44, y)
        tip = 'Tracing the path first trains the same hand movement as cutting.'
    else:
        cx, cy = board_center(pg)
        b = header(pg, sec, col, f'Color your own {pr["n"]}!', 'Use any colors you like. Polka dots? Stripes?')
        b += pr['printed'](cx, cy) + ''.join(shape(sp, 'outline', cx + dx, cy + dy, rot) for sp, dx, dy, rot in pr['parts'])
        tip = 'Coloring the finished shape helps your child see how the pieces fit together.'
    return b + footer(pg, tip, B_MO[(k + 5) % 8], 'calm', 'none', 'none', 'Ready?' if k % 2 == 0 else 'So pretty!', 'stand', 'cheer')

def build():
    bodies = [title_page(1, ['Cut and', 'Build!'], 'Scissor Skills: Cut, Paste &amp; Make!', '#FFD23F',
                         extra=scissor_icon(306, 430, 1.1)),
              guide_page(2, 'Grown-ups: how to use this book', [
                  ('Safety first', 'Use child-safe scissors and stay close by. Show how to hold scissors with the thumb on top ("thumbs up!").'),
                  ('How the pages work', 'Each project has a build mat on the left page and the pieces on the right page, so they face each other. Cut the pieces out, then glue them onto the mat.'),
                  ('Nothing gets ruined', 'The back of every cutting page has patterned "piece backs" to color first. The page after that is a no-cut practice page, so cutting never spoils another activity.'),
                  ('Three gentle levels', 'Level 1: snip simple strips. Level 2: cut straight-sided shapes. Level 3: cut curves and circles. All pieces are big for little hands.'),
                  ('Tips', 'A glue stick is easiest. Turn the paper, not the scissors, on curves. Wobbly cuts are fine: confidence comes first!')],
                  'Bibo and Mimi will cheer your little builder on every page!', YEL)]
    # p3 warm-up (odd, no cutting)
    x0, y0, cw, ch = frame(3); ax, ay, aw, ah = area(3)
    b = header(3, 'Warm-up', TEAL, 'Get ready to cut!', 'Thumbs up! Open, close, open, close.')
    b += box(ax + 4, ay, aw - 8, 200, '#FFF8EC', '#EFE4D6', 2.5, 18) + scissor_icon(ax + aw / 2 - 60, ay + 100, 1.4)
    for j, (t1, c) in enumerate((('1. Thumb on top', BLUE), ('2. Open wide', YEL), ('3. Snip closed', LPINK))):
        b += box(ax + aw / 2 + 50, ay + 30 + j * 52, 190, 40, c, INK, 2.5, 20) + T(ax + aw / 2 + 145, ay + 56 + j * 52, t1, 15, fill='#FFFFFF')
    for j, kind in enumerate(('straight', 'straight', 'zig')):
        y = ay + 260 + j * 80
        b += scissor_icon(ax + 46, y) + f'<path d="{trace_path(kind, ax + 90, ax + aw - 80, y)}" fill="none" stroke="#B9AEB2" stroke-width="5" stroke-dasharray="11 8" stroke-linecap="round"/>' + GOALS[j](ax + aw - 44, y)
    bodies.append(b + footer(3, 'Practice opening and closing safety scissors in the air before cutting paper.', 'excited', 'happy', say='Thumbs up!', b_pose='cheer'))
    pg = 4
    for k, pr in enumerate(PROJECTS):
        bodies.append(page_build(pg, pr, k))
        pc, placed = page_pieces(pg + 1, pr, k); bodies.append(pc)
        bodies.append(page_backs(pg + 2, pr, placed))
        bodies.append(page_practice(pg + 3, pr, k))
        pg += 4
    assert pg == 68, pg
    # p68 design your own robot
    b = header(68, 'Your turn!', TEAL, 'Design your own robot!', 'Draw it, then build it from paper at home.')
    x0, y0, cw, ch = frame(68)
    b += box(x0 + 10, y0 + 108, cw - 20, 470, '#FFFDF6', '#C9BFB3', 3, 22, '9 7')
    for j, (sp) in enumerate((S('rect', BL, w=70, h=56), S('tri', RD, w=70, h=60), S('circ', YE, r=30), S('ell', PK, w=80, h=50))):
        b += shape(sp, 'outline', x0 + 70 + j * 120, y0 + 540)
    bodies.append(b + footer(68, 'Shapes from the book make great robot parts: squares, triangles, circles, ovals.', 'excited', 'happy', say='Beep boop!'))
    # p69 skills chart
    b = header(69, 'Look what I can do!', LPINK, 'My scissor skills chart', 'Color a star for each skill you learned.')
    x0, y0, cw, ch = frame(69)
    for j, (sk, desc) in enumerate((('Snip a strip', 'Level 1 projects'), ('Cut a straight line', 'House, rocket, robot'), ('Cut a zig-zag', 'Practice paths'), ('Cut a triangle', 'Roofs, fins, sails'), ('Cut a curve', 'Fish, owl'), ('Cut a circle', 'Snowman, caterpillar, wheels'))):
        y = y0 + 120 + j * 76
        b += box(x0 + 10, y, cw - 20, 64, '#FFFDF6', '#EFE4D6', 2.5, 18) + T(x0 + 34, y + 30, sk, 18, anchor='start') + T(x0 + 34, y + 51, desc, 12.5, fill=GREY, anchor='start', weight='normal')
        b += ''.join(f'<path transform="translate({x0 + cw - 150 + s * 44},{y + 32}) scale(1.4)" d="M0,-12 L3.5,-3.5 L12,0 L3.5,3.5 L0,12 L-3.5,3.5 L-12,0 L-3.5,-3.5 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>' for s in range(3))
    bodies.append(b + footer(69, 'Celebrate progress, not perfection. Every snip builds strong hands.', 'proud', 'excited', say='I can do it!', b_pose='cheer'))
    # p70 gallery
    b = header(70, 'My gallery', PURP, 'My favorite build!', 'Draw the project you loved most.')
    x0, y0, cw, ch = frame(70)
    b += f'<rect x="{x0 + 40}" y="{y0 + 110}" width="{cw - 80}" height="430" rx="10" fill="#FFFFFF" stroke="#C98A3E" stroke-width="18"/>' + box(x0 + 60, y0 + 130, cw - 120, 390, '#FFFDF6', '#E4D9CC', 2, 6)
    b += f'<rect x="{x0 + cw / 2 - 110}" y="{y0 + 555}" width="220" height="34" rx="8" fill="#F5D27A" stroke="{INK}" stroke-width="2.5"/>' + T(x0 + cw / 2, y0 + 578, 'by: ____________', 15)
    bodies.append(b + footer(70, 'Hang the gallery page on the fridge. Builders love an audience!', 'happy', 'proud', say='Wow!'))
    bodies.append(certificate(71, 'Super Builder!', 'For snipping, cutting, gluing and building like a pro!', '#9B7FE0'))
    bodies.append(more_books(72))
    return bodies

if __name__ == '__main__':
    bodies = build()
    pdf = export(bodies, OUT, 'cut_and_build')
    contact(OUT, 'cut_and_build')
    print(pdf, len(bodies))
