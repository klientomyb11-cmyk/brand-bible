"""Front-cover options (3 per book) for: Before, Now and Next / Cut and Build / My Body, My Rules."""
import sys, os, math, subprocess
sys.path.insert(0, '/home/claude/bibo/book_kitchen'); sys.path.insert(1, '/home/claude/bibo/book_mazes')
from build import char, T, INK
from cover import starburst, top_band, bottom_strip, FW, FH, svg_front
from props import egg, cracked_egg, sparkle, apple
OUT = '/home/claude/bibo/books3'

def chunky(lines, y, size=64, col='#FFFFFF', gap=None):
    gap = gap or size * 1.05; o = ''
    for i, w in enumerate(lines):
        c = col[i] if isinstance(col, (list, tuple)) else col
        o += (f'<text x="306" y="{y + i * gap:.0f}" text-anchor="middle" font-family="Poppins" font-weight="bold" font-size="{size}" '
              f'fill="{c}" stroke="{INK}" stroke-width="12" stroke-linejoin="round" paint-order="stroke">{w}</text>')
    return o
def sub(y, text, col='#F28DA6', w=440):
    return (f'<rect x="{306 - w / 2}" y="{y}" width="{w}" height="44" rx="22" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            + T(306, y + 30, text, 19, fill='#FFFFFF'))
def panel(x, y, w, h, n, col, inner=''):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="{x + 22}" cy="{y + 22}" r="17" fill="{col}" stroke="{INK}" stroke-width="3"/>' + T(x + 22, y + 29, str(n), 19, fill='#FFFFFF') + inner)
def arrow(x, y, col='#C9BFB3'):
    return f'<path d="M{x - 12},{y} l18,0 m-8,-9 l9,9 l-9,9" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
def pot(cx, cy, s=1):
    return (f'<g transform="translate({cx},{cy}) scale({s})"><path d="M-30,0 L30,0 L22,40 L-22,40 Z" fill="#E8875A" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<rect x="-34" y="-10" width="68" height="14" rx="4" fill="#F09A6E" stroke="{INK}" stroke-width="3.5"/></g>')
def sprout(cx, cy, s=1, stage=1):
    o = f'<g transform="translate({cx},{cy}) scale({s})">'
    if stage == 0:
        o += f'<ellipse cx="0" cy="-14" rx="7" ry="5" fill="#8B5A2B" stroke="{INK}" stroke-width="2.5"/>'
    if stage >= 1:
        h = 34 if stage == 1 else 62
        o += f'<path d="M0,-10 C0,-{h * .5} 0,-{h * .8} 0,-{h}" stroke="#3FA34D" stroke-width="5" fill="none" stroke-linecap="round"/>'
        o += f'<path d="M0,-{h * .55} C-20,-{h * .7} -26,-{h * .45} -6,-{h * .4} Z" fill="#6DBE6A" stroke="{INK}" stroke-width="2.5"/>'
        o += f'<path d="M0,-{h * .65} C20,-{h * .85} 26,-{h * .6} 6,-{h * .5} Z" fill="#6DBE6A" stroke="{INK}" stroke-width="2.5"/>'
    if stage == 2:
        for i in range(6):
            a = i * math.pi / 3
            o += f'<circle cx="{15 * math.cos(a):.1f}" cy="{-70 + 15 * math.sin(a):.1f}" r="11" fill="#F28DA6" stroke="{INK}" stroke-width="2.5"/>'
        o += f'<circle cx="0" cy="-70" r="9" fill="#FFD23F" stroke="{INK}" stroke-width="2.5"/>'
    return o + '</g>'
def chick(cx, cy, s=1):
    return (f'<g transform="translate({cx},{cy}) scale({s})"><ellipse cx="0" cy="0" rx="26" ry="24" fill="#FFD84D" stroke="{INK}" stroke-width="3.5"/>'
            f'<circle cx="-8" cy="-6" r="3.5" fill="{INK}"/><circle cx="8" cy="-6" r="3.5" fill="{INK}"/><path d="M-5,2 L5,2 L0,9 Z" fill="#F5A13B" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M-26,24 Q0,40 26,24 L20,14 L10,22 L0,12 L-10,22 L-20,14 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>')
def snowball(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{INK}" stroke-width="3.5"/>'
def snowman(cx, by, s=1, n=3):
    o = snowball(cx, by - 26 * s, 26 * s)
    if n >= 2: o += snowball(cx, by - 70 * s, 19 * s)
    if n >= 3:
        o += snowball(cx, by - 102 * s, 14 * s)
        o += f'<circle cx="{cx - 5 * s}" cy="{by - 105 * s}" r="{2.2 * s}" fill="{INK}"/><circle cx="{cx + 5 * s}" cy="{by - 105 * s}" r="{2.2 * s}" fill="{INK}"/>'
        o += f'<path d="M{cx},{by - 100 * s} l{12 * s},{3 * s} l-{12 * s},{3 * s} Z" fill="#F5A13B"/>'
        o += f'<rect x="{cx - 14 * s}" y="{by - 92 * s}" width="{28 * s}" height="{7 * s}" rx="3" fill="#F0556B" stroke="{INK}" stroke-width="2"/>'
    return o
def scissors(cx, cy, s=1, rot=0, open_=24):
    return (f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})">'
            f'<g transform="rotate({-open_ / 2})"><path d="M0,0 L70,-4 L70,4 Z" fill="#DCE3EA" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<ellipse cx="-24" cy="0" rx="20" ry="13" fill="none" stroke="#F0556B" stroke-width="9"/></g>'
            f'<g transform="rotate({open_ / 2})"><path d="M0,0 L70,-4 L70,4 Z" fill="#EEF2F6" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<ellipse cx="-24" cy="0" rx="20" ry="13" fill="none" stroke="#F0556B" stroke-width="9"/></g>'
            f'<circle cx="0" cy="0" r="5" fill="{INK}"/></g>')
def dash_shape(d, fill, rot=0, cx=0, cy=0):
    return (f'<g transform="rotate({rot} {cx} {cy})"><path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-dasharray="7 6" transform="translate(0,0)"/></g>')
def cutline(d):
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3.5" stroke-dasharray="10 8" stroke-linecap="round"/>'
def heart(cx, cy, s=1, col='#F28DA6'):
    return (f'<path transform="translate({cx},{cy}) scale({s})" d="M0,30 C-50,-5 -40,-45 -12,-40 C-4,-39 0,-32 0,-26 C0,-32 4,-39 12,-40 C40,-45 50,-5 0,30 Z" '
            f'fill="{col}" stroke="{INK}" stroke-width="{4 / s:.1f}" stroke-linejoin="round"/>')
def bubble(x, y, w, text, size=20, col='#FFFFFF', tail='left'):
    h = size * 1.9; o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{col}" stroke="{INK}" stroke-width="3"/>'
    tx = x + 26 if tail == 'left' else x + w - 26
    o += f'<path d="M{tx - 8},{y + h - 2} l{(-10 if tail == "left" else 10)},14 l{(18 if tail == "left" else -2)},-14" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    o += f'<rect x="{tx - 10}" y="{y + h - 6}" width="22" height="6" fill="{col}"/>'
    return o + T(x + w / 2, y + h * .66, text, size)
def hand(cx, cy, s=1, col='#FFE0C2', labels=None):
    o = f'<g transform="translate({cx},{cy}) scale({s})">'
    fingers = [(-58, -20, -38), (-30, -88, -10), (0, -100, 0), (30, -90, 10), (56, -64, 24)]
    for i, (fx, fy, r) in enumerate(fingers):
        o += f'<rect x="{fx - 15}" y="{fy}" width="30" height="{110 if i else 70}" rx="15" fill="{col}" stroke="{INK}" stroke-width="3.5" transform="rotate({r} {fx} {fy + 60})"/>'
    o += f'<rect x="-62" y="-10" width="124" height="120" rx="48" fill="{col}" stroke="{INK}" stroke-width="3.5"/>'
    o += f'<rect x="-58" y="-6" width="116" height="40" fill="{col}"/>'
    if labels:
        for (fx, fy, r), lab in zip(fingers, labels):
            o += f'<circle cx="{fx}" cy="{fy + 10}" r="11" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>' + f'<text x="{fx}" y="{fy + 16}" text-anchor="middle" font-family="Poppins" font-weight="bold" font-size="14" fill="{INK}">{lab}</text>'
    return o + '</g>'

# ---------------- Book 1: Before, Now and Next ----------------
T1 = ['Before, Now', 'and Next!']
def b1_A():
    """seed -> sprout -> flower in 3 numbered panels"""
    b = f'<rect width="{FW}" height="{FH}" fill="#FFF8EC"/><rect x="0" y="610" width="{FW}" height="182" fill="#BFE3B4"/>'
    b += top_band() + chunky(T1, 168, 54, ['#FFD23F', '#F28DA6']) + sub(262, 'First Sequencing Activity Book', '#2F9E86', 410)
    for i in range(3):
        x = 52 + i * 176
        b += panel(x, 340, 156, 170, i + 1, ['#6FAEE0', '#F5B942', '#F28DA6'][i], pot(x + 78, 470, .9) + sprout(x + 78, 470, .9, i))
        if i < 2: b += arrow(x + 166, 425)
    b += char('bibo', 'excited', 'gardener', 'cheer', 175, 708, 190) + char('mimi', 'happy', 'none', 'wave', 450, 708, 150)
    b += sparkle(520, 560, 11) + sparkle(90, 580, 9)
    b += starburst(530, 104, 54, 'AGES', '3-5')
    b += bottom_strip('What happens first? What comes next?', '#F5B942')
    return b
def b1_B():
    """egg -> crack -> chick"""
    b = f'<rect width="{FW}" height="{FH}" fill="#EAF3FB"/><rect x="0" y="600" width="{FW}" height="192" fill="#FFE7A8"/>'
    b += top_band() + chunky(T1, 168, 54, ['#FFFFFF', '#FFD23F']) + sub(262, 'First Sequencing Activity Book', '#F28DA6', 410)
    xs = [120, 306, 492]
    b += f'<ellipse cx="306" cy="560" rx="250" ry="26" fill="#F5D27A"/>'
    b += egg(xs[0], 470, 2.2) + egg(xs[1], 470, 2.2) + f'<path d="M{xs[1]-30},462 l12,-12 l10,14 l12,-16 l10,14 l12,-12" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + chick(xs[2], 470, 2.0)
    for i, x in enumerate(xs):
        b += f'<circle cx="{x}" cy="370" r="22" fill="{["#6FAEE0", "#F5B942", "#F28DA6"][i]}" stroke="{INK}" stroke-width="3"/>' + T(x, 379, str(i + 1), 24, fill='#FFFFFF')
    b += arrow(213, 470) + arrow(399, 470)
    b += char('bibo', 'surprised', 'none', 'stand', 160, 708, 175) + char('mimi', 'excited', 'none', 'cheer', 455, 708, 150)
    b += starburst(530, 104, 54, 'AGES', '3-5')
    b += bottom_strip('Put the pictures in order!', '#6FAEE0')
    return b
def b1_C():
    """build a snowman in 3 steps"""
    b = f'<rect width="{FW}" height="{FH}" fill="#E4F1FB"/><path d="M0,560 Q306,520 612,560 L612,792 L0,792 Z" fill="#FFFFFF"/>'
    for i in range(40):
        x = (i * 97) % 600 + 6; y = (i * 53) % 330 + 300
        b += f'<circle cx="{x}" cy="{y}" r="4" fill="#FFFFFF" opacity=".9"/>'
    b += top_band() + chunky(T1, 168, 54, ['#FFFFFF', '#6FAEE0']) + sub(262, 'First Sequencing Activity Book', '#F28DA6', 410)
    for i in range(3):
        x = 52 + i * 176
        b += panel(x, 340, 156, 180, i + 1, ['#6FAEE0', '#F5B942', '#F28DA6'][i], snowman(x + 78, 500, .95, i + 1))
        if i < 2: b += arrow(x + 166, 430)
    b += char('bibo', 'happy', 'winter', 'wave', 170, 708, 180) + char('mimi', 'excited', 'winter', 'cheer', 450, 708, 150)
    b += starburst(530, 104, 54, 'AGES', '3-5')
    b += bottom_strip('What happens first? What comes next?', '#9B7FE0')
    return b

# ---------------- Book 2: Cut and Build ----------------
T2 = ['Cut and', 'Build!']
def rocket_parts(dx=0, dy=0, apart=0.):
    o = ''
    o += dash_shape(f'M{306 + dx - 46},{560 + dy} L{306 + dx + 46},{560 + dy} L{306 + dx + 46},{430 + dy} L{306 + dx - 46},{430 + dy} Z', '#6FAEE0')
    o += dash_shape(f'M{306 + dx - 46},{430 + dy - apart * 40} L{306 + dx + 46},{430 + dy - apart * 40} L{306 + dx},{370 + dy - apart * 40} Z', '#F0556B', -12 * apart, 306 + dx, 400 + dy)
    o += dash_shape(f'M{306 + dx - 46 - apart * 50},{560 + dy} L{306 + dx - 86 - apart * 50},{590 + dy} L{306 + dx - 46 - apart * 50},{500 + dy} Z', '#F5B942', 15 * apart, 260 + dx, 560 + dy)
    o += dash_shape(f'M{306 + dx + 46 + apart * 50},{560 + dy} L{306 + dx + 86 + apart * 50},{590 + dy} L{306 + dx + 46 + apart * 50},{500 + dy} Z', '#F5B942', -15 * apart, 352 + dx, 560 + dy)
    o += f'<circle cx="{306 + dx}" cy="{480 + dy}" r="20" fill="#FFFFFF" stroke="{INK}" stroke-width="3.5"/><circle cx="{306 + dx}" cy="{480 + dy}" r="12" fill="#BDE3F5"/>'
    return o
def b2_A():
    """a rocket built from cut-out shapes, scissors mid-cut"""
    b = f'<rect width="{FW}" height="{FH}" fill="#2B3A67"/>'
    for i in range(36):
        x = (i * 89) % 600 + 6; y = (i * 47) % 560 + 120
        b += f'<circle cx="{x}" cy="{y}" r="{1.5 + (i % 3)}" fill="#FFFFFF" opacity=".8"/>'
    b += f'<rect x="0" y="0" width="{FW}" height="320" fill="#FFF8EC"/><path d="M0,320 Q306,350 612,320" fill="#FFF8EC"/>'
    b += top_band() + chunky(T2, 170, 64, ['#FFD23F', '#F28DA6']) + sub(262, 'Scissor Skills: Cut, Paste &amp; Make!', '#2F9E86', 430)
    b += rocket_parts(dy=30)
    b += f'<path d="M290,620 q16,40 32,0" fill="#FFB347" stroke="{INK}" stroke-width="3"/>'
    b += cutline('M440,640 L540,600') + scissors(440, 640, 1.0, -22)
    b += char('bibo', 'excited', 'superhero', 'jump', 130, 708, 170) + char('mimi', 'happy', 'none', 'cheer', 505, 708, 140)
    b += starburst(530, 104, 54, 'AGES', '3-5')
    b += bottom_strip('Big pieces, gentle steps, real projects!', '#F5B942')
    return b
def b2_B():
    """pieces flying into place to build a house"""
    b = f'<rect width="{FW}" height="{FH}" fill="#FFF3E6"/><rect x="0" y="640" width="{FW}" height="152" fill="#BFE3B4"/>'
    b += top_band() + chunky(T2, 170, 64, ['#FFFFFF', '#6FAEE0']) + sub(262, 'Scissor Skills: Cut, Paste &amp; Make!', '#F28DA6', 430)
    b += dash_shape('M220,640 L392,640 L392,520 L220,520 Z', '#F5B942')
    b += dash_shape('M200,505 L412,505 L306,395 Z', '#F0556B', -5, 306, 450)
    b += dash_shape('M290,640 L330,640 L330,580 L290,580 Z', '#6FAEE0', 14, 310, 610)
    b += dash_shape('M240,570 L272,570 L272,546 L240,546 Z', '#BDE3F5')
    b += dash_shape('M345,570 L377,570 L377,546 L345,546 Z', '#BDE3F5', -18, 361, 558)
    b += f'<path d="M420,450 q30,-20 50,10" fill="none" stroke="#C9BFB3" stroke-width="4" stroke-dasharray="6 6"/><path d="M190,470 q-30,-20 -50,10" fill="none" stroke="#C9BFB3" stroke-width="4" stroke-dasharray="6 6"/>'
    b += scissors(500, 400, .9, 30) + f'<rect x="72" y="372" width="34" height="58" rx="6" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/><rect x="72" y="360" width="34" height="18" rx="5" fill="#F28DA6" stroke="{INK}" stroke-width="3"/>' + T(89, 410, 'GLUE', 9)
    b += char('bibo', 'proud', 'none', 'cheer', 120, 708, 160) + char('mimi', 'excited', 'none', 'wave', 500, 708, 140)
    b += starburst(530, 104, 54, 'AGES', '3-5')
    b += bottom_strip('Big pieces, gentle steps, real projects!', '#6FAEE0')
    return b
def b2_C():
    """robot made of shapes, Bibo holds scissors"""
    b = f'<rect width="{FW}" height="{FH}" fill="#F1ECFB"/>'
    for i in range(0, 13):
        b += f'<rect x="{i * 47}" y="600" width="47" height="192" fill="{"#E3D9F8" if i % 2 else "#F1ECFB"}"/>'
    b += top_band() + chunky(T2, 170, 64, ['#FFD23F', '#9B7FE0']) + sub(262, 'Scissor Skills: Cut, Paste &amp; Make!', '#2F9E86', 430)
    b += dash_shape('M256,470 L356,470 L356,400 L256,400 Z', '#6FAEE0')
    b += dash_shape('M236,600 L376,600 L376,480 L236,480 Z', '#F5B942')
    b += dash_shape('M190,500 L226,500 L226,580 L190,580 Z', '#F28DA6', -20, 208, 540)
    b += dash_shape('M386,500 L422,500 L422,580 L386,580 Z', '#F28DA6', 20, 404, 540)
    b += f'<circle cx="285" cy="432" r="10" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/><circle cx="327" cy="432" r="10" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/><path d="M290,455 q16,10 32,0" fill="none" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="306" y1="400" x2="306" y2="380" stroke="{INK}" stroke-width="3"/><circle cx="306" cy="374" r="8" fill="#F0556B" stroke="{INK}" stroke-width="3"/>'
    b += f'<circle cx="306" cy="540" r="18" fill="#BDE35F" stroke="{INK}" stroke-width="3"/>'
    b += scissors(470, 450, .85, 150)
    b += char('bibo', 'happy', 'none', 'wave', 120, 708, 165) + char('mimi', 'surprised', 'none', 'stand', 500, 708, 140)
    b += starburst(530, 104, 54, 'AGES', '3-5')
    b += bottom_strip('Cut it out. Stick it down. Make it!', '#9B7FE0')
    return b

# ---------------- Book 3: My Body, My Rules ----------------
T3 = ['My Body,', 'My Rules']
def b3_A():
    """big heart: 'My body belongs to me'"""
    b = f'<rect width="{FW}" height="{FH}" fill="#FFF1F4"/>'
    b += f'<circle cx="306" cy="560" r="240" fill="#FFE3EA"/>'
    b += top_band() + chunky(T3, 170, 60, ['#FFFFFF', '#F28DA6']) + sub(262, 'A Gentle Body Safety Activity Book', '#2F9E86', 440)
    b += heart(306, 470, 3.3)
    b += T(306, 440, 'My body', 30, fill='#FFFFFF') + T(306, 474, 'belongs', 26, fill='#FFFFFF') + T(306, 504, 'to me!', 26, fill='#FFFFFF')
    b += char('bibo', 'proud', 'none', 'cheer', 160, 708, 185) + char('mimi', 'happy', 'none', 'cheer', 452, 708, 160)
    b += sparkle(110, 400, 11) + sparkle(500, 380, 10, '#F28DA6') + sparkle(530, 600, 8)
    b += starburst(530, 104, 54, 'AGES', '3-5')
    b += bottom_strip('Kind words for big talks, made for little ones', '#F28DA6')
    return b
def b3_B():
    """my safety hand: 5 trusted grown-ups"""
    b = f'<rect width="{FW}" height="{FH}" fill="#EEF7F1"/>'
    b += top_band() + chunky(T3, 170, 60, ['#FFFFFF', '#2F9E86']) + sub(262, 'A Gentle Body Safety Activity Book', '#F28DA6', 440)
    b += hand(306, 470, 1.25, labels=['1', '2', '3', '4', '5'])
    b += heart(306, 560, .7, '#F28DA6')
    b += bubble(380, 338, 200, 'My helpers!', 20)
    b += char('bibo', 'happy', 'doctor', 'wave', 120, 708, 165) + char('mimi', 'proud', 'doctor', 'cheer', 495, 708, 145)
    b += starburst(530, 104, 54, 'AGES', '3-5')
    b += bottom_strip('Kind words for big talks, made for little ones', '#2F9E86')
    return b
def b3_C():
    """ask first: hug? high five? wave?"""
    b = f'<rect width="{FW}" height="{FH}" fill="#FFF8EC"/><rect x="0" y="620" width="{FW}" height="172" fill="#FDE2C4"/>'
    b += top_band() + chunky(T3, 170, 60, ['#FFD23F', '#F28DA6']) + sub(262, 'A Gentle Body Safety Activity Book', '#6FAEE0', 440)
    b += bubble(70, 350, 150, 'Hug?', 24, '#FFFFFF') + bubble(230, 330, 160, 'High five?', 22, '#FFFFFF') + bubble(400, 350, 150, 'Wave?', 24, '#FFFFFF')
    b += T(306, 440, 'I get to choose!', 26, fill='#2F9E86')
    b += char('bibo', 'happy', 'none', 'wave', 200, 690, 200) + char('mimi', 'shy', 'none', 'wave', 420, 690, 170, flip=True)
    b += heart(306, 520, .55)
    b += starburst(530, 104, 54, 'AGES', '3-5')
    b += bottom_strip('Kind words for big talks, made for little ones', '#F5B942')
    return b

BOOKS = {'b1': (b1_A, b1_B, b1_C), 'b2': (b2_A, b2_B, b2_C), 'b3': (b3_A, b3_B, b3_C)}
if __name__ == '__main__':
    os.makedirs(f'{OUT}/covers', exist_ok=True); os.chdir(f'{OUT}/covers')
    for bk, fs in BOOKS.items():
        names = []
        for n, f in zip('ABC', fs):
            open(f'{bk}_{n}.svg', 'w').write(svg_front(f()))
            subprocess.run(['rsvg-convert', '-w', '1224', f'{bk}_{n}.svg', '-o', f'{bk}_{n}.png'], check=True); names.append(f'{bk}_{n}.png')
        subprocess.run(f'convert {" ".join(names)} -resize 600x +append -bordercolor white -border 20 {bk}_options.png', shell=True, check=True)
        subprocess.run(f'convert {" ".join(names)} -resize 160x +append -bordercolor "#EEEEEE" -border 10 {bk}_thumbs.png', shell=True, check=True)
    print('ok')
