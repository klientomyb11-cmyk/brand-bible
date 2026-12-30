"""Bibo & Mimi 2D puppet rig v2 (EP001, Dec 29 2026). puppet.py (v1) is kept unchanged.

v2 adds, all copied unchanged from toolkit/bibo_mimi_original.svg.tpl:
  - Mimi's flower crown (back layer behind the horns + front layer over the body)
  - Bibo's two white tuft-side highlight dots
New controls (on top of every v1 control):
  flip      True = mirror the character (faces the other way)
  crown     Mimi crown wobble in degrees (secondary motion)
  sit       0..1 lowers the body onto the feet (sitting / crouch)
  hide      True = skip drawing (off-screen without branching in shot code)
Also v2: the template's mood FX (confused '?', excited/proud sparkles, mad steam, sleepy z's) are drawn; v1 skipped them.
"""
import re, math
import puppet as _P
from puppet import (TPL, INK, BODY, SHINE, TUFT, HORN_L, HORN_R, ARM_L, ARM_R, FOOT_L, FOOT_R,
                    defs, part, face_svg, shade, mood_hex, blend_hsv, hex2rgb, rgb2hex, VISEMES)

def _block(start, end_marker):
    a = TPL.index(start); b = TPL.index(end_marker, a); return TPL[a:b]
LEI_BACK = _block('<g opacity="{{lei}}" stroke="#1a1a2e" stroke-width="3">', '<path opacity="{{op.superhero}}"').replace('{{lei}}', '1')
LEI_FRONT = _block('<g opacity="{{lei}}">\n<g fill="#6cc070"', '<g stroke="#1a1a2e" stroke-width="6" stroke-linejoin="round">').replace('{{lei}}', '1')
_a = TPL.index('<g opacity="{{steam}}"'); _b = TPL.index('\n', TPL.index('{{question}}'))
MOOD_FX = TPL[_a:_b]   # steam / sparkle / zzz / question, exactly as in the template
TUFT_DOTS = _block('<g opacity="{{tuft}}" fill="#ffffff">', '<g opacity="{{lei}}">').replace('{{tuft}}', '1')

def character(who, p, uid='a'):
    if p.get('hide'): return ''
    c = p['color']
    sq = p.get('squash', 1.0); sx, sy = 1 / math.sqrt(sq), math.sqrt(sq)
    sit = p.get('sit', 0.0)
    fl = -1 if p.get('flip') else 1
    out = [f'<defs>{defs(uid, c)}</defs>']
    out.append(f'<g transform="translate({p["x"]:.1f} {p["y"]:.1f}) scale({fl * p.get("scale", 2.2):.3f} {p.get("scale", 2.2):.3f}) translate(-200 -336)">')
    out.append(f'<ellipse cx="200" cy="342" rx="{118 / sx * 0.9 * (1 + .08 * sit):.1f}" ry="11" fill="#000" opacity="{0.13 * p.get("shadow", 1):.3f}"/>')
    # feet stay planted; the body sinks onto them when sitting
    out.append(f'<g transform="translate(0 {-p.get("footL", 0):.1f})">{part(FOOT_L, "pls", uid)}</g>')
    out.append(f'<g transform="translate(0 {-p.get("footR", 0):.1f})">{part(FOOT_R, "pls", uid)}</g>')
    out.append(f'<g transform="translate(0 {14 * sit:.1f}) translate(200 336) rotate({p.get("tilt", 0):.2f}) scale({sx:.4f} {sy * (1 - .05 * sit):.4f}) translate(-200 -336)">')
    if who == 'mimi':
        out.append(f'<g transform="rotate({p.get("crown", 0):.2f} 200 150)">{LEI_BACK}</g>')
    out.append(part(HORN_L, 'pls', uid) + f'<path d="{HORN_L}" fill="#000" opacity="0.15"/>')
    out.append(part(HORN_R, 'pls', uid) + f'<path d="{HORN_R}" fill="#000" opacity="0.15"/>')
    out.append(f'<g transform="rotate({p.get("armL", 0):.2f} 116 236)">{part(ARM_L, "pls", uid)}</g>')
    out.append(f'<g transform="rotate({-p.get("armR", 0):.2f} 284 236)">{part(ARM_R, "pls", uid)}</g>')
    out.append(f'<path d="{BODY}" fill="url(#pl{uid})"/>')
    out.append(f'<g clip-path="url(#cb{uid})"><rect x="100" y="110" width="200" height="220" fill="url(#fab{uid})" opacity="0.10"/><rect x="100" y="110" width="200" height="220" fill="url(#ao{uid})"/>'
               f'<path d="{BODY}" fill="none" stroke="{shade(c, .45)}" stroke-width="14" opacity="0.35" filter="url(#fz{uid})" transform="translate(-4 -5)"/></g>')
    out.append(f'<path d="{BODY}" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>')
    out.append(f'<path d="{SHINE}" fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="0.5"/>')
    if who == 'bibo':
        out.append(f'<path transform="rotate({p.get("tuft", 0):.2f} 200 118)" d="{TUFT}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
        out.append(TUFT_DOTS)
    else:
        out.append(f'<g transform="rotate({p.get("crown", 0):.2f} 200 150)">{LEI_FRONT}</g>')
    out.append(face_svg(who, p))
    out.append(_P.fill(MOOD_FX, _P.R.values(who, p['face'], 'none')))   # v2: mood FX the v1 rig skipped
    if 'sparkle' in p.get('fx', ()):
        for (x, y, s) in ((66, 140, 1), (336, 120, .8), (342, 214, .6), (60, 230, .6)):
            out.append(f'<path transform="translate({x} {y}) scale({s})" d="M0 -16 Q2 -2 16 0 Q2 2 0 16 Q-2 2 -16 0 Q-2 -2 0 -16 Z" fill="#FFD84D" stroke="{INK}" stroke-width="3"/>')
    out.append('</g></g>')
    return '\n'.join(out)
