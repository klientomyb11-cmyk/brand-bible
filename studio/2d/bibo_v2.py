"""Bibo, NEW official design (Dec 10, 2026 reference sheet), as a 2D cut-out rig.
Parts traced from the sheet's front view (frame 555x495, feet on y~468). Same control dict as puppet.py.
STATUS: prototype, awaiting owner approval of the traced front view."""
import math, os, sys, colorsys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from puppet import hex2rgb, rgb2hex, shade, blend_hsv, FAB

INK = '#3A2A2C'
COL = dict(body='#97D9CE', belly='#DEEEDF', horn='#F6EBD6', blush='#F7AEB4', eye='#33242A', tongue='#E07F8A')
PIV = (275, 468)          # feet centre (rig root)

BODY = 'M52 300 C44 172 134 82 272 80 C412 78 504 170 498 292 C496 384 456 444 378 446 L172 446 C92 446 58 392 52 300 Z'
BELLY = 'M196 448 C194 384 232 352 278 352 C324 352 362 384 360 448 Z'
TUFT_FILL = 'M212 96 C200 58 244 30 282 44 C304 54 302 82 284 88 C270 92 258 82 264 70 C268 62 280 64 280 72'
HORN_L = 'M100 152 C84 124 76 96 82 68 C110 76 138 94 154 110 Z'
HORN_R = 'M392 104 C412 90 432 72 452 62 C458 90 452 120 442 148 Z'
EYES = {'L': (172, 258), 'R': (360, 250)}

# ---------- faces (eyes / brows / mouth / extras) ----------
def eye_open(c, bl, look):
    x, y = c; dx, dy = look
    ry = 45 * bl
    s = f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="42" ry="{ry:.1f}" fill="{COL["eye"]}"/>'
    if bl > .35:
        s += (f'<circle cx="{x + dx + 4}" cy="{y + dy - 18 * bl}" r="13" fill="#fff"/>'
              f'<circle cx="{x + dx - 20}" cy="{y + dy + 22 * bl}" r="5.5" fill="#fff"/>')
    return s
def eye_arc(c, up=True):      # ^ closed happy eye  /  sleepy line
    x, y = c
    return (f'<path d="M{x - 34} {y + 10} Q{x} {y - 26} {x + 34} {y + 10}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>' if up else
            f'<path d="M{x - 34} {y} Q{x} {y + 22} {x + 34} {y}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
def brows(kind):
    if kind == 'angry':
        return (f'<path d="M128 202 L206 224 M404 194 L326 218" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
    if kind == 'worried':
        return (f'<path d="M132 214 L200 194 M400 206 L332 188" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    if kind == 'raised':
        return (f'<path d="M136 196 Q170 176 206 192 M326 186 Q360 168 396 186" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')
    return ''
NOSE = f'<path d="M258 268 Q266 276 268 270 Q270 276 278 268" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
def mouth(kind):
    t = COL['tongue']
    M = {
        'smile':  f'<path d="M244 284 Q256 294 268 286 Q280 294 292 284 Q290 316 268 316 Q246 316 244 284 Z" fill="#5A2630" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M252 306 Q268 296 284 306 Q276 316 268 316 Q258 316 252 306 Z" fill="{t}"/>',
        'big':    f'<path d="M232 280 Q268 300 304 280 Q302 336 268 336 Q234 336 232 280 Z" fill="#5A2630" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M246 320 Q268 306 290 320 Q280 336 268 336 Q256 336 246 320 Z" fill="{t}"/>',
        'o':      f'<ellipse cx="268" cy="302" rx="14" ry="18" fill="#5A2630" stroke="{INK}" stroke-width="5"/>',
        'frown':  f'<path d="M246 312 Q268 290 290 312" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>',
        'flat':   f'<path d="M252 302 L284 302" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>',
        'smirk':  f'<path d="M246 292 Q272 312 296 286" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>',
        'tiny':   f'<ellipse cx="268" cy="300" rx="7" ry="8" fill="#5A2630" stroke="{INK}" stroke-width="4"/>',
        # talk visemes
        'talk_rest': f'<path d="M250 292 Q268 302 286 292" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>',
        'talk_mid':  None, 'talk_open': None, 'talk_o': None,
    }
    M['talk_mid'], M['talk_open'], M['talk_o'] = M['smile'], M['big'], M['o']
    return M[kind]
FACES = {   # eyes L/R: open | arc | sleep | closed-wink ; brows ; mouth ; extras
    'happy':      dict(eyes=('open', 'open'), brow='', mouth='smile'),
    'laughing':   dict(eyes=('arc', 'arc'), brow='', mouth='big'),
    'excited':    dict(eyes=('open', 'open'), brow='raised', mouth='big', fx=('sparkle',)),
    'surprised':  dict(eyes=('open', 'open'), brow='raised', mouth='o', fx=('bang',)),
    'mischievous': dict(eyes=('open', 'arc'), brow='', mouth='smirk'),
    'angry':      dict(eyes=('open', 'open'), brow='angry', mouth='frown', fx=('vein',)),
    'sad':        dict(eyes=('open', 'open'), brow='worried', mouth='frown', fx=('tear',)),
    'sleepy':     dict(eyes=('sleep', 'sleep'), brow='', mouth='tiny', fx=('zzz',)),
}

def face_svg(p):
    f = FACES[p['face']]; bl = max(.06, 1 - p.get('blink', 0)); look = p.get('look', (0, 0))
    s = [brows(f['brow'])]
    for side, kind in zip('LR', f['eyes']):
        if kind == 'open': s.append(eye_open(EYES[side], bl, look))
        elif kind == 'arc': s.append(eye_arc(EYES[side], True))
        else: s.append(eye_arc(EYES[side], False))
    s.append(f'<ellipse cx="132" cy="318" rx="30" ry="17" fill="{COL["blush"]}" opacity="{.95 if p["face"] in ("laughing",) else .75}"/>'
             f'<ellipse cx="416" cy="296" rx="30" ry="17" fill="{COL["blush"]}" opacity="{.95 if p["face"] in ("laughing",) else .75}"/>')
    s.append(NOSE)
    s.append(mouth(p.get('mouth') or f['mouth']))
    fx = set(f.get('fx', ())) | set(p.get('fx', ()))
    if 'tear' in fx: s.append(f'<path d="M150 300 Q136 326 150 338 Q164 326 150 300 Z" fill="#BFE6FF" stroke="{INK}" stroke-width="4"/>')
    if 'zzz' in fx: s.append(f'<text x="430" y="70" font-family="Poppins" font-weight="bold" font-size="46" fill="#9B86D8">z z</text>')
    if 'bang' in fx: s.append(f'<path d="M470 40 L462 96 M482 112 L482 116" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    if 'vein' in fx: s.append(f'<path d="M462 60 q12 0 12 -12 M490 60 q-12 0 -12 -12 M462 72 q12 0 12 12 M490 72 q-12 0 -12 12" fill="none" stroke="#E8505B" stroke-width="7" stroke-linecap="round"/>')
    if 'sparkle' in fx:
        for (x, y, k) in ((40, 120, 1), (520, 160, .8), (30, 420, .6), (530, 420, .7)):
            s.append(f'<path transform="translate({x} {y}) scale({k * 1.4})" d="M0 -16 Q2 -2 16 0 Q2 2 0 16 Q-2 2 -16 0 Q-2 -2 0 -16 Z" fill="#FFD84D" stroke="{INK}" stroke-width="3"/>')
    return ''.join(s)

def defs(uid, body):
    hi, lo = shade(body, .30), shade(body, -.14)
    belly = blend_belly(body)
    return (f'<radialGradient id="b2{uid}" cx="0.38" cy="0.30" r="0.80"><stop offset="0" stop-color="{hi}"/><stop offset="0.6" stop-color="{body}"/><stop offset="1" stop-color="{lo}"/></radialGradient>'
            f'<radialGradient id="b2s{uid}" cx="0.4" cy="0.35" r="0.9"><stop offset="0" stop-color="{shade(body, .15)}"/><stop offset="1" stop-color="{shade(body, -.12)}"/></radialGradient>'
            f'<radialGradient id="bel{uid}" cx="0.5" cy="0.2" r="0.9"><stop offset="0" stop-color="{shade(belly, .35)}"/><stop offset="1" stop-color="{belly}"/></radialGradient>'
            f'<radialGradient id="hrn{uid}" cx="0.4" cy="0.3" r="0.9"><stop offset="0" stop-color="#FFF8EC"/><stop offset="1" stop-color="#EBDCC0"/></radialGradient>'
            f'<pattern id="fab2{uid}" patternUnits="userSpaceOnUse" width="64" height="64"><image width="64" height="64" href="data:image/png;base64,{FAB}"/></pattern>'
            f'<clipPath id="cl2{uid}"><path d="{BODY}"/></clipPath>'
            f'<filter id="sf{uid}" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter>')

def blend_belly(body):
    """belly follows the body colour: same hue, much lighter (base: #97D9CE -> #DEEEDF)"""
    return rgb2hex([v + (1 - v) * .62 for v in hex2rgb(body)])

def outlined(d, fill, w=6):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'

def character(p, uid='n'):
    body = p['color']; sq = p.get('squash', 1.0); sx, sy = 1 / math.sqrt(sq), math.sqrt(sq)
    px, py = PIV
    o = [f'<defs>{defs(uid, body)}</defs>',
         f'<g transform="translate({p["x"]} {p["y"]}) scale({p.get("scale", 1.25)}) translate({-px} {-py})">',
         f'<ellipse cx="{px}" cy="{py + 4}" rx="{190 / sx * .95}" ry="14" fill="#7A5A4A" opacity="0.13"/>',
         f'<g transform="translate({px} {py}) rotate({p.get("tilt", 0)}) scale({sx} {sy}) translate({-px} {-py})">']
    # feet (behind body)
    o.append(f'<g transform="translate(0 {-p.get("footL", 0)})"><ellipse cx="178" cy="450" rx="50" ry="24" fill="url(#b2s{uid})" stroke="{INK}" stroke-width="6"/></g>')
    o.append(f'<g transform="translate(0 {-p.get("footR", 0)})"><ellipse cx="372" cy="448" rx="50" ry="24" fill="url(#b2s{uid})" stroke="{INK}" stroke-width="6"/></g>')
    # arms (behind body, rotate at the shoulder)
    armL = f'<g transform="rotate({2 * p.get("armL", 0)} 66 312)"><ellipse cx="50" cy="338" rx="26" ry="38" transform="rotate(18 50 338)" fill="url(#b2s{uid})" stroke="{INK}" stroke-width="6"/></g>'
    armR = f'<g transform="rotate({-2 * p.get("armR", 0)} 482 280)"><ellipse cx="496" cy="304" rx="26" ry="38" transform="rotate(-18 496 304)" fill="url(#b2s{uid})" stroke="{INK}" stroke-width="6"/></g>'
    front = []   # a raised fin is drawn in front of the body so it stays visible
    for a, arm in ((p.get('armL', 0), armL), (p.get('armR', 0), armR)):
        (front if abs(a) > 22 else o).append(arm)
    # horns
    o.append(outlined(HORN_L, f'url(#hrn{uid})') + outlined(HORN_R, f'url(#hrn{uid})'))
    # body + belly + plush shading
    o.append(f'<path d="{BODY}" fill="url(#b2{uid})"/>')
    o.append(f'<g clip-path="url(#cl2{uid})"><ellipse cx="275" cy="470" rx="250" ry="70" fill="#000" opacity="0.05"/><path d="{BELLY}" fill="url(#bel{uid})"/>'
             f'<rect x="40" y="70" width="470" height="390" fill="url(#fab2{uid})" opacity="0.08"/>'
             f'<path d="{BODY}" fill="none" stroke="{shade(body, .5)}" stroke-width="22" opacity="0.30" filter="url(#sf{uid})" transform="translate(-6 -8)"/>'
             '</g>')
    o.append(f'<path d="{BODY}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    # tuft (same colour as body), wobble around its root
    o.append(f'<g transform="rotate({p.get("tuft", 0)} 250 86)"><path d="{TUFT_FILL}" fill="url(#b2s{uid})" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    o.append(face_svg(p))
    o += front
    o.append('</g></g>')
    return ''.join(o)

def svg(p, w=555, h=495, bg='none'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{bg}"/>{character(p)}</svg>'

def base_pose(**k):
    p = dict(x=275, y=468, scale=1.0, squash=1.0, tilt=0, armL=0, armR=0, footL=0, footR=0, tuft=0,
             face='happy', mouth=None, blink=0, look=(0, 0), color=COL['body'], fx=())
    p.update(k); return p
