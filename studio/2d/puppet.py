"""Bibo & Mimi 2D puppet rig (prototype).
Uses the exact path data of the original published template (toolkit/bibo_mimi_original.svg.tpl):
same body, horns, fins, feet, tuft, eyes, brows, mouths, outline weight. Only adds plush shading on top.

Rig controls per frame (dict "pose"):
  x, y            ground position of the feet centre (scene px)
  scale           overall size
  squash          1 = neutral, >1 tall/thin, <1 short/wide (pivot at feet)
  tilt            body lean in degrees (pivot at feet)
  armL, armR      fin rotation in degrees (positive = up/out)
  footL, footR    foot lift in template px
  tuft            tuft wobble degrees
  face            mood face from the brand set (happy, excited, sad, ...)
  mouth           None = mood mouth, or viseme: talk_rest / talk_mid / talk_open / talk_o
  blink           0 = open .. 1 = closed (open eyes only)
  look            (dx, dy) eye shift in template px
  color           body colour hex (from the mood-colour system)
  fx              extra effects: 'sparkle', 'tear'
"""
import os, re, sys, math, colorsys
TK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'toolkit')
sys.path.insert(0, TK)
import render as R

INK = '#1a1a2e'
FAB = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fabric.b64')).read()  # soft plush fabric grain
TPL = open(os.path.join(TK, 'bibo_mimi_original.svg.tpl')).read()
a = TPL.index('<g fill="#1a1a2e">\n<path opacity="{{brMad}}"')
b = TPL.index('\n', TPL.index('{{sweat}}'))
FACE_TPL = TPL[a:b]

# exact template shapes
HORN_L = 'M140 152 Q98 140 104 90 Q128 120 160 128 Z'
HORN_R = 'M260 152 Q302 140 296 90 Q272 120 240 128 Z'
ARM_L = 'M114 250 Q74 242 76 200 Q98 214 116 220 Z'
ARM_R = 'M286 250 Q326 242 324 200 Q302 214 284 220 Z'
FOOT_L = 'M134 312 Q134 336 158 336 Q182 336 182 312 Z'
FOOT_R = 'M218 312 Q218 336 242 336 Q266 336 266 312 Z'
BODY = 'M112 298 L112 196 Q112 118 200 118 Q288 118 288 196 L288 298 Q288 318 268 318 L132 318 Q112 318 112 298 Z'
SHINE = 'M124 236 Q120 210 126 196'
TUFT = 'M200 118 Q190 94 208 90 Q222 90 217 104'
VISEMES = {'talk_rest': 'M190 252 Q200 256 210 252', 'talk_mid': 'M188 246 Q200 268 212 246 Z',
           'talk_open': 'M182 242 Q200 284 218 242 Z', 'talk_o': 'M200 244 C210 244 210 266 200 266 C190 266 190 244 200 244 Z'}

# ---------- mood colour system (same palette + 88% rule as the 3D system) ----------
def hex2rgb(h): return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
def rgb2hex(c): return '#' + ''.join(f'{max(0, min(255, round(v * 255))):02X}' for v in c)
def mood_hex(who, mood):
    if mood in R.MOOD_COLOR: return R.body_color(who, mood)
    return R.BASE[who]
def blend_hsv(c1, c2, t):
    """colour transition through HSV (no muddy grey), shortest way round the hue wheel"""
    h1, s1, v1 = colorsys.rgb_to_hsv(*hex2rgb(c1)); h2, s2, v2 = colorsys.rgb_to_hsv(*hex2rgb(c2))
    dh = h2 - h1
    if dh > .5: dh -= 1
    if dh < -.5: dh += 1
    return rgb2hex(colorsys.hsv_to_rgb((h1 + dh * t) % 1, s1 + (s2 - s1) * t, v1 + (v2 - v1) * t))
def shade(c, k):
    """k>0 lighter, k<0 darker"""
    r = hex2rgb(c)
    return rgb2hex([v + (1 - v) * k for v in r] if k > 0 else [v * (1 + k) for v in r])

# ---------- plush shading defs (one set per character instance) ----------
def defs(uid, color):
    hi, lo = shade(color, .24), shade(color, -.16)
    return f'''
<radialGradient id="pl{uid}" cx="0.36" cy="0.30" r="0.85">
  <stop offset="0" stop-color="{hi}"/><stop offset="0.55" stop-color="{color}"/><stop offset="1" stop-color="{lo}"/></radialGradient>
<radialGradient id="pls{uid}" cx="0.4" cy="0.3" r="0.9">
  <stop offset="0" stop-color="{shade(color, .2)}"/><stop offset="1" stop-color="{shade(color, -.18)}"/></radialGradient>
<linearGradient id="ao{uid}" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0.62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.16"/></linearGradient>
<pattern id="fab{uid}" patternUnits="userSpaceOnUse" width="64" height="64"><image width="64" height="64" href="data:image/png;base64,{FAB}"/></pattern>
<clipPath id="cb{uid}"><path d="{BODY}"/></clipPath>
<filter id="fz{uid}" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="2.2"/></filter>
'''

def fill(tpl, v): return re.sub(r'\{\{([\w.]+)\}\}', lambda m: str(v.get(m.group(1), 0)), tpl)

def face_svg(who, p):
    v = R.values(who, p['face'], 'none')
    if p.get('mouth') in VISEMES:
        v['mouth'] = VISEMES[p['mouth']]; v['mouthFill'] = 'none' if p['mouth'] == 'talk_rest' else INK; v['tongue'] = 0
    v['tear'] = 1 if 'tear' in p.get('fx', ()) else 0
    v['sweat'] = 0
    s = fill(FACE_TPL, v)
    bl = max(0.06, 1 - p.get('blink', 0)); dx, dy = p.get('look', (0, 0))
    for cx, key in ((160, 'L'), (240, 'R')):
        s = s.replace(f'<g opacity="{v["eOpen" + key]}">\n<circle cx="{cx}" cy="218" r="30"/>',
                      f'<g opacity="{v["eOpen" + key]}" transform="translate({dx} {dy + 218 * (1 - bl)}) scale(1 {bl})">\n<circle cx="{cx}" cy="218" r="30"/>', 1)
    return s

def part(d, fillref, uid, extra=''):
    return (f'<path d="{d}" fill="url(#{fillref}{uid})" stroke="{INK}" stroke-width="7" stroke-linejoin="round" {extra}/>')

def character(who, p, uid='a'):
    c = p['color']
    sq = p.get('squash', 1.0); sx, sy = 1 / math.sqrt(sq), math.sqrt(sq)
    out = [f'<defs>{defs(uid, c)}</defs>']
    # placement: template feet centre (200,336) -> scene (x,y)
    out.append(f'<g transform="translate({p["x"]} {p["y"]}) scale({p.get("scale", 2.2)}) translate(-200 -336)">')
    out.append(f'<ellipse cx="200" cy="342" rx="{118 / sx * 0.9}" ry="11" fill="#000" opacity="0.13"/>')
    out.append(f'<g transform="translate(200 336) rotate({p.get("tilt", 0)}) scale({sx} {sy}) translate(-200 -336)">')
    # feet
    out.append(f'<g transform="translate(0 {-p.get("footL", 0)})">{part(FOOT_L, "pls", uid)}</g>')
    out.append(f'<g transform="translate(0 {-p.get("footR", 0)})">{part(FOOT_R, "pls", uid)}</g>')
    # horns
    out.append(part(HORN_L, 'pls', uid) + f'<path d="{HORN_L}" fill="#000" opacity="0.15"/>')
    out.append(part(HORN_R, 'pls', uid) + f'<path d="{HORN_R}" fill="#000" opacity="0.15"/>')
    # fins (rotate about the shoulder)
    out.append(f'<g transform="rotate({p.get("armL", 0)} 116 236)">{part(ARM_L, "pls", uid)}</g>')
    out.append(f'<g transform="rotate({-p.get("armR", 0)} 284 236)">{part(ARM_R, "pls", uid)}</g>')
    # body + plush shading
    out.append(f'<path d="{BODY}" fill="url(#pl{uid})"/>')
    out.append(f'<g clip-path="url(#cb{uid})"><rect x="100" y="110" width="200" height="220" fill="url(#fab{uid})" opacity="0.10"/><rect x="100" y="110" width="200" height="220" fill="url(#ao{uid})"/>'
               f'<path d="{BODY}" fill="none" stroke="{shade(c, .45)}" stroke-width="14" opacity="0.35" filter="url(#fz{uid})" transform="translate(-4 -5)"/></g>')
    out.append(f'<path d="{BODY}" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>')
    out.append(f'<path d="{SHINE}" fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="0.5"/>')
    if who == 'bibo':
        out.append(f'<path transform="rotate({p.get("tuft", 0)} 200 118)" d="{TUFT}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    out.append(face_svg(who, p))
    if 'sparkle' in p.get('fx', ()):
        for (x, y, s) in ((66, 140, 1), (336, 120, .8), (342, 214, .6), (60, 230, .6)):
            out.append(f'<path transform="translate({x} {y}) scale({s})" d="M0 -16 Q2 -2 16 0 Q2 2 0 16 Q-2 2 -16 0 Q-2 -2 0 -16 Z" fill="#FFD84D" stroke="{INK}" stroke-width="3"/>')
    out.append('</g></g>')
    return '\n'.join(out)
