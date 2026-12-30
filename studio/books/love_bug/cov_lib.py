"""Shared drawing helpers for the Love Bug Valentine's Day cover concepts (units: pt, front cover 612x792)."""
import sys, math, random, subprocess
sys.path.insert(0, '/home/claude/bibo/book_mazes')
from build import char  # official brand renderer (never redraw Bibo/Mimi)
from PIL import ImageFont

W, H = 612, 792
INK = '#3B2430'
FONTS = {'Archivo Black': '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf',
         'Poppins': '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',
         'Anton': '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'}
_f = {}
def adv(ch, font, size):
    k = (font, size)
    if k not in _f: _f[k] = ImageFont.truetype(FONTS[font], 200)
    return _f[k].getlength(ch) * size / 200
def width(s, font, size, track=0): return sum(adv(c, font, size) for c in s) + track * (len(s) - 1)

def L(sw=3, col=INK): return f'stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'
def G(x, y, s=1, r=0, body=''): return f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})">{body}</g>'

HEART = 'M0,-6 C-8,-20 -30,-16 -28,2 C-26,16 -10,24 0,34 C10,24 26,16 28,2 C30,-16 8,-20 0,-6Z'
def heart(x, y, s=1, fill='#E8394F', r=0, sw=3, stroke=INK, shine=True, op=1):
    b = f'<path d="{HEART}" fill="{fill}" {L(sw / max(s, .2), stroke)} opacity="{op}"/>'
    if shine: b += f'<path d="M-17,-6 C-17,-12 -11,-14 -7,-10" fill="none" stroke="#FFFFFF" stroke-width="{4 / max(s, .3) * .6:.1f}" stroke-linecap="round" opacity=".75"/>'
    return G(x, y, s, r, b)
def flat_heart(x, y, s=1, fill='#E8394F', r=0, op=1): return G(x, y, s, r, f'<path d="{HEART}" fill="{fill}" opacity="{op}"/>')
def sparkle(x, y, s=1, col='#FFFFFF', op=1):
    return G(x, y, s, 0, f'<path d="M0,-12 Q2,-2 12,0 Q2,2 0,12 Q-2,2 -12,0 Q-2,-2 0,-12Z" fill="{col}" opacity="{op}"/>')
def shadow(x, y, rx, ry, op=.22, col='#5A1E35'): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{op}" filter="url(#blur6)"/>'

def envelope(x, y, w=60, r=0, col='#FFF4E6', seal='#E8394F', s=1):
    h = w * .66
    b = (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="4" fill="{col}" {L(2.5)}/>'
         f'<path d="M{-w / 2},{-h / 2 + 2} L0,{h * .12} L{w / 2},{-h / 2 + 2}" fill="none" {L(2.5)}/>'
         f'<path d="M{-w / 2 + 3},{h / 2 - 3} L{-w * .14},{-h * .02} M{w / 2 - 3},{h / 2 - 3} L{w * .14},{-h * .02}" fill="none" stroke="#D9C3B0" stroke-width="2"/>'
         + G(0, h * .08, w / 160, 0, f'<path d="{HEART}" fill="{seal}" {L(5)}/>'))
    return G(x, y, s, r, b)

def lovebug(x, y, s=1, r=0, flip=False, wings=False, body='#E8394F', head='#3B2430', spot='#3B2430', tip='#FF7A9A'):
    """an original friendly ladybug with heart spots"""
    fx = -1 if flip else 1
    b = (f'<g transform="scale({fx},1)">'
         + (f'<ellipse cx="-30" cy="-46" rx="34" ry="20" fill="#E9F6FF" opacity=".85" {L(3)} transform="rotate(-30 -30 -46)"/><ellipse cx="6" cy="-52" rx="30" ry="18" fill="#E9F6FF" opacity=".85" {L(3)} transform="rotate(20 6 -52)"/>' if wings else '')
         + ''.join(f'<path d="M{dx},{14} q{dx * .5},16 {dx * .9},20" fill="none" {L(4)}/>' for dx in (-30, -8, 16))
         + f'<ellipse cx="0" cy="0" rx="56" ry="40" fill="{body}" {L(4)}/>'
         f'<path d="M0,-40 L0,40" {L(3.5)}/>'
         + ''.join(f'<path d="{HEART}" transform="translate({px},{py}) scale(.33)" fill="{spot}" {L(6)}/>' for px, py in ((-28, -14), (-22, 12), (22, -16), (30, 8), (6, 22)))
         + f'<ellipse cx="-14" cy="-24" rx="14" ry="6" fill="#FFFFFF" opacity=".45" transform="rotate(-18 -14 -24)"/>'
         f'<circle cx="62" cy="-8" r="24" fill="{head}" {L(4)}/>'
         f'<circle cx="68" cy="-14" r="7.5" fill="#FFFFFF"/><circle cx="70" cy="-14" r="4" fill="#1B1015"/><circle cx="71.5" cy="-16" r="1.5" fill="#FFFFFF"/>'
         f'<circle cx="52" cy="-15" r="6.5" fill="#FFFFFF"/><circle cx="53.5" cy="-15" r="3.5" fill="#1B1015"/>'
         f'<path d="M58,2 Q66,9 74,0" fill="none" stroke="{"#FFFFFF" if head != "#FFFFFF" else INK}" stroke-width="3" stroke-linecap="round"/>'
         f'<circle cx="76" cy="-2" r="4" fill="#F7A0B5" opacity=".8"/>'
         f'<path d="M56,-30 Q50,-52 40,-60 M70,-30 Q78,-52 90,-58" fill="none" {L(3.5)}/>'
         + G(40, -62, .32, -10, f'<path d="{HEART}" fill="{tip}" {L(9)}/>') + G(91, -60, .32, 10, f'<path d="{HEART}" fill="{tip}" {L(9)}/>')
         + '</g>')
    return G(x, y, s, r, b)

def tulip(x, y, h=90, col='#F05A7E', s=1, r=0, leaf='#57B36A'):
    b = (f'<path d="M0,0 Q4,{-h * .5} 0,{-h}" fill="none" stroke="#3F8F52" stroke-width="5" stroke-linecap="round"/>'
         f'<path d="M0,-8 Q-30,{-h * .3} -22,{-h * .62} Q-6,{-h * .42} 0,-12Z" fill="{leaf}" {L(2.5)}/>'
         f'<path d="M0,-14 Q28,{-h * .36} 24,{-h * .55} Q8,{-h * .4} 0,-18Z" fill="{leaf}" {L(2.5)}/>'
         f'<path d="M-16,{-h} Q-20,{-h - 34} -10,{-h - 40} L-4,{-h - 24} L0,{-h - 42} L5,{-h - 24} L11,{-h - 40} Q20,{-h - 34} 16,{-h} Q0,{-h + 10} -16,{-h}Z" fill="{col}" {L(3)}/>'
         f'<path d="M-9,{-h - 6} Q-11,{-h - 22} -6,{-h - 28}" fill="none" stroke="#FFFFFF" stroke-width="2.5" opacity=".6" stroke-linecap="round"/>')
    return G(x, y, s, r, b)

def daisy(x, y, s=1, petal='#FFFFFF', mid='#F5B942'):
    b = ''.join(f'<ellipse cx="0" cy="-13" rx="6" ry="12" fill="{petal}" {L(2)} transform="rotate({a})"/>' for a in range(0, 360, 40))
    return G(x, y, s, 0, b + f'<circle r="7" fill="{mid}" {L(2)}/>')

def garland(x1, y1, x2, y2, sag, n, cols, size=.38):
    b = f'<path d="M{x1},{y1} Q{(x1 + x2) / 2},{(y1 + y2) / 2 + sag * 2} {x2},{y2}" fill="none" stroke="#7A4A55" stroke-width="2"/>'
    for i in range(1, n + 1):
        t = i / (n + 1); xx = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * (x1 + x2) / 2 + t * t * x2
        yy = (1 - t) ** 2 * y1 + 2 * t * (1 - t) * ((y1 + y2) / 2 + sag * 2) + t * t * y2
        b += heart(xx, yy + 10, size, cols[i % len(cols)], r=math.sin(i * 1.7) * 12, sw=2.5)
    return b

def candy(x, y, word, col, r=0, s=1):
    b = f'<path d="{HEART}" fill="{col}" {L(2.5)}/>' + f'<text x="0" y="10" text-anchor="middle" font-family="Archivo Black" font-size="9.5" fill="#B23A5A" opacity=".8">{word}</text>'
    return G(x, y, s, r, b)

def bouncy(text, cx, base, size, fills, outline=INK, ow=10, font='Archivo Black', track=0, amp=5, rot=5, cream='#FFF6EA', cw=0, seed=3):
    """chunky hand-lettered look: per-letter bounce + tilt, colored fill, ink outline, optional cream halo"""
    rnd = random.Random(seed)
    w = width(text, font, size, track); x = cx - w / 2; out = []
    for i, c in enumerate(text):
        a = adv(c, font, size)
        if c != ' ':
            dy = math.sin(i * 1.3) * amp; rt = (rnd.random() - .5) * 2 * rot
            f = fills[i % len(fills)]
            t = f'<text x="0" y="0" text-anchor="middle" font-family="{font}" font-size="{size}"'
            g = ''
            if cw: g += f'{t} fill="{cream}" stroke="{cream}" stroke-width="{ow + cw}" stroke-linejoin="round">{c}</text>'
            g += f'{t} fill="{f}" stroke="{outline}" stroke-width="{ow}" stroke-linejoin="round" paint-order="stroke">{c}</text>'
            out.append(G(x + a / 2, base + dy, 1, rt, g))
        x += a + track
    return ''.join(out)

def label(text, x, y, size, fill=INK, font='Poppins', anchor='middle', weight='bold', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{fill}" {extra}>{text}</text>'

DEFS = '''<defs>
<filter id="blur6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="blur14" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .35  0 0 0 0 .2  0 0 0 0 .25  0 0 0 .09 0"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="4" seed="3"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 .95  0 0 0 0 .9  0 0 0 .16 0"/></filter>
</defs>'''
TEXTURE = f'<rect width="{W}" height="{H}" filter="url(#grain)"/><rect width="{W}" height="{H}" filter="url(#paper)"/>'

def svg(body, extra_defs=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            + DEFS.replace('</defs>', extra_defs + '</defs>') + body + '</svg>')

def render(body, path, extra_defs='', px=1700):
    open(path.replace('.png', '.svg'), 'w').write(svg(body, extra_defs))
    subprocess.run(['rsvg-convert', '-w', str(px), path.replace('.png', '.svg'), '-o', path], check=True)
    return path
