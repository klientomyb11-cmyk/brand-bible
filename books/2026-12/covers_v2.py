"""v2 of the 3 picked covers, rebuilt after the competitor-cover study:
- age pill bigger (the highest-converting element) + a second corner callout (levels / pages)
- mascots ~35% bigger, faces in the upper half of their zone, nothing behind the bottom strip
- max 3 main colors per cover (no 'candy chaos')
- a few small 'what's inside' shapes so the cover reads as hands-on activity
"""
import sys, os, subprocess
sys.path.insert(0, '/home/claude/bibo/books3')
from covers import *
from props import sparkle, egg

def top_band():
    return (T(292, 50, 'BIBO BOOKS', 30, fill='#2F9E86') +
            T(292, 100, 'Bibo and Mimi', 39, fill=INK, font='Comic Relief'))
def ribbon(x, y, text, col, w=150):
    return (f'<path d="M{x},{y} h{w} l-14,20 l14,20 h-{w} Z" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            + T(x + w / 2 - 8, y + 27, text, 17, fill='#FFFFFF'))
def badge(cx, cy, r, lines, col, fg='#FFFFFF'):
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="3.5"/>'
    n = len(lines)
    for i, (t, s) in enumerate(lines):
        o += T(cx, cy + (i - (n - 1) / 2) * s * 1.05 + s * .35, t, s, fill=fg)
    return o
def age(cx=526, cy=90, r=70):
    import math
    pts = []
    for i in range(32):
        a = i * math.pi / 16; rr = r if i % 2 == 0 else r * .84
        pts.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}')
    return (f'<polygon points="{" ".join(pts)}" fill="#FFD23F" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            + T(cx, cy - 18, 'AGES', 17) + T(cx, cy + 26, '3-5', 46))

# ---------- Before, Now and Next (B: egg -> crack -> chick) ----------
def b1():
    Y, P, B = '#FFD23F', '#F28DA6', '#6FAEE0'
    b = f'<rect width="{FW}" height="{FH}" fill="#E6F2FC"/><path d="M0,590 Q306,560 612,590 L612,792 L0,792 Z" fill="#FFF0B8"/>'
    b += top_band() + chunky(['Before, Now', 'and Next!'], 190, 50, ['#FFFFFF', Y], 56) + sub(260, 'My First Sequencing Activity Book', P, 400)
    xs = [118, 306, 494]
    for i, x in enumerate(xs):
        b += f'<circle cx="{x}" cy="352" r="24" fill="{[B, Y, P][i]}" stroke="{INK}" stroke-width="3.5"/>' + T(x, 361, str(i + 1), 26, fill=INK if i == 1 else '#FFFFFF')
    b += f'<ellipse cx="306" cy="530" rx="260" ry="22" fill="#F5D27A"/>'
    b += egg(xs[0], 455, 2.9)
    b += egg(xs[1], 455, 2.9) + f'<path d="M{xs[1] - 40},445 l15,-16 l13,18 l15,-20 l13,18 l15,-16" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    b += chick(xs[2], 458, 2.6) + sparkle(540, 395, 12) + sparkle(450, 405, 8)
    b += arrow(212, 455) + arrow(400, 455)
    b += char('bibo', 'surprised', 'none', 'stand', 150, 708, 205) + char('mimi', 'excited', 'none', 'cheer', 462, 708, 180)
    b += badge(306, 640, 46, [('72', 26), ('pages', 15)], B)
    b += age()
    b += bottom_strip('What happens first? What comes next?', B)
    return b

# ---------- Cut and Build (C: robot) ----------
def b2():
    Pu, Y, Te = '#9B7FE0', '#FFD23F', '#2F9E86'
    b = f'<rect width="{FW}" height="{FH}" fill="#F1ECFB"/><rect x="0" y="600" width="{FW}" height="192" fill="#E3D9F8"/>'
    b += top_band() + chunky(['Cut and', 'Build!'], 186, 60, [Y, Pu], 62) + sub(262, 'Scissor Skills: Cut, Paste &amp; Make!', Te, 420)
    cx, s = 306, 1.18
    def S(x, y): return f'{cx + (x - 306) * s:.0f},{y}'
    b += dash_shape(f'M{cx - 60},440 L{cx + 60},440 L{cx + 60},355 L{cx - 60},355 Z', '#6FAEE0')
    b += dash_shape(f'M{cx - 82},590 L{cx + 82},590 L{cx + 82},452 L{cx - 82},452 Z', Y)
    b += dash_shape(f'M{cx - 135},470 L{cx - 92},470 L{cx - 92},565 L{cx - 135},565 Z', '#F28DA6', -18, cx - 113, 517)
    b += dash_shape(f'M{cx + 92},470 L{cx + 135},470 L{cx + 135},565 L{cx + 92},565 Z', '#F28DA6', 18, cx + 113, 517)
    b += (f'<circle cx="{cx - 25}" cy="392" r="13" fill="#FFFFFF" stroke="{INK}" stroke-width="3.5"/><circle cx="{cx + 25}" cy="392" r="13" fill="#FFFFFF" stroke="{INK}" stroke-width="3.5"/>'
          f'<circle cx="{cx - 25}" cy="393" r="6" fill="{INK}"/><circle cx="{cx + 25}" cy="393" r="6" fill="{INK}"/><path d="M{cx - 20},418 q20,13 40,0" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
          f'<line x1="{cx}" y1="355" x2="{cx}" y2="333" stroke="{INK}" stroke-width="4"/><circle cx="{cx}" cy="326" r="10" fill="#F0556B" stroke="{INK}" stroke-width="3.5"/>'
          f'<circle cx="{cx}" cy="520" r="22" fill="#BDE35F" stroke="{INK}" stroke-width="3.5"/>')
    # a strip being cut: shows Level-1 snipping and the action
    b += f'<rect x="232" y="628" width="150" height="34" rx="4" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>' + cutline('M247,645 L367,645') + scissors(244, 645, .8, 0, 30)
    b += ribbon(0, 322, 'BIG PIECES', Te, 128)
    b += char('bibo', 'excited', 'none', 'cheer', 112, 708, 190) + char('mimi', 'happy', 'none', 'wave', 500, 708, 165)
    b += age()
    b += bottom_strip('Snip, cut, glue... and build a robot!', Pu)
    return b

# ---------- Body safety (A: heart) ----------
def b3(title=('My Body,', 'My Rules'), size=60):
    P, Te = '#F28DA6', '#2F9E86'
    b = f'<rect width="{FW}" height="{FH}" fill="#FFF1F4"/><circle cx="306" cy="500" r="215" fill="#FFE1E9"/>'
    b += top_band() + chunky(list(title), 186, size - 4, ['#FFFFFF', P], size) + sub(262, 'A Gentle Body Safety Activity Book', Te, 420)
    b += heart(306, 455, 3.1)
    b += T(306, 425, 'My body', 30, fill='#FFFFFF') + T(306, 459, 'belongs', 26, fill='#FFFFFF') + T(306, 489, 'to me!', 26, fill='#FFFFFF')
    for (x, y, t1, t2, col) in ((92, 415, 'Ask', 'first', '#6FAEE0'), (520, 395, 'Say', 'NO', '#F5B942'), (520, 520, 'Tell a', 'helper', Te)):
        b += badge(x, y, 42, [(t1, 15), (t2, 17)], col)
    b += ribbon(0, 322, 'GENTLE', Te, 104)
    b += char('bibo', 'proud', 'none', 'cheer', 140, 708, 200) + char('mimi', 'happy', 'none', 'wave', 470, 708, 175, flip=True)
    b += sparkle(110, 500, 11) + sparkle(470, 330, 9, P)
    b += age()
    b += bottom_strip('Kind words for big talks, made for little ones', P)
    return b

if __name__ == '__main__':
    os.chdir('/home/claude/bibo/books3/covers')
    out = []
    for name, body in (('v2_b1', b1()), ('v2_b2', b2()), ('v2_b3', b3()), ('v2_b3_alt', b3(('My Body', 'Belongs to Me!'), 52))):
        open(f'{name}.svg', 'w').write(svg_front(body))
        subprocess.run(['rsvg-convert', '-w', '1224', f'{name}.svg', '-o', f'{name}.png'], check=True); out.append(f'{name}.png')
    subprocess.run(f'convert {" ".join(out)} -resize 560x +append -bordercolor white -border 16 v2_all.png', shell=True, check=True)
    subprocess.run(f'convert {" ".join(out)} -resize 120x +append -bordercolor "#EEEEEE" -border 8 v2_thumbs.png', shell=True, check=True)
    print('ok')
