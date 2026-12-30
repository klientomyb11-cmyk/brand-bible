"""Bibo and Mimi: Love Bug Valentine's Day! - final cover (concept B 'Valentine Mail Night', enriched) + KDP full wrap."""
import sys, math, random, subprocess
sys.path.insert(0, '/home/claude/bibo/books4/vday')
from cov_lib import *
from concepts import RED, ROSE, PINK, BLUSH, CREAM, PLUM, MINT, GOLD, brand_tab

OUT = '/home/claude/bibo/books4/vday'
DEFS_B = '''<linearGradient id="skyB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#25123F"/><stop offset=".42" stop-color="#5E2A63"/><stop offset=".72" stop-color="#B9527A"/><stop offset="1" stop-color="#F59C8C"/></linearGradient>
<radialGradient id="glowB" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE7F0" stop-opacity=".95"/><stop offset="1" stop-color="#FF9FC4" stop-opacity="0"/></radialGradient>
<radialGradient id="bulb" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF6C8"/><stop offset=".4" stop-color="#FFD36B" stop-opacity=".8"/><stop offset="1" stop-color="#FFB84A" stop-opacity="0"/></radialGradient>
<radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFC6DA" stop-opacity=".55"/><stop offset="1" stop-color="#FFC6DA" stop-opacity="0"/></radialGradient>
<radialGradient id="lamp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE9A8" stop-opacity=".9"/><stop offset="1" stop-color="#FFC75A" stop-opacity="0"/></radialGradient>
<linearGradient id="hillB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7E3D76"/><stop offset="1" stop-color="#4A2150"/></linearGradient>
<linearGradient id="hillC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4E2253"/><stop offset="1" stop-color="#2F1338"/></linearGradient>
<linearGradient id="foil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE7A0"/><stop offset=".5" stop-color="#F2B640"/><stop offset="1" stop-color="#D98E22"/></linearGradient>
<linearGradient id="cardG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF9F1"/><stop offset="1" stop-color="#FDEBDD"/></linearGradient>
<linearGradient id="redG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F24A62"/><stop offset="1" stop-color="#C92A45"/></linearGradient>'''

def stars(rnd, n, ymax, x0=0, x1=W):
    b = ''
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(0, ymax)
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(.6, 1.9):.1f}" fill="#FFFFFF" opacity="{rnd.uniform(.35, .95):.2f}"/>'
    for _ in range(n // 10): b += sparkle(rnd.uniform(x0 + 20, x1 - 20), rnd.uniform(40, ymax), rnd.uniform(.3, .6), '#FFF3C4')
    return b

def house(x, base, w, h, roof, body='#3B1C4A', chimney=True, rnd=None, lit=('#FFCF6B',)):
    b = f'<path d="M{x},{base} L{x},{base - h} L{x + w / 2},{base - h - roof} L{x + w},{base - h} L{x + w},{base}Z" fill="{body}"/>'
    b += f'<path d="M{x - 5},{base - h + 2} L{x + w / 2},{base - h - roof - 4} L{x + w + 5},{base - h + 2}" fill="none" stroke="#5A2C5E" stroke-width="4" stroke-linejoin="round"/>'
    if chimney:
        cx = x + w * .72
        b += f'<rect x="{cx}" y="{base - h - roof * .8}" width="10" height="{roof * .6}" fill="{body}"/>'
        for i in range(3): b += flat_heart(cx + 5 + i * 7 + math.sin(i) * 4, base - h - roof * .8 - 10 - i * 13, .12 + i * .04, '#F7B7CF', op=.7 - i * .18)
    cols = max(1, int(w // 26))
    for i in range(cols):
        wx = x + (i + .5) * w / cols; wy = base - h * .55
        b += f'<rect x="{wx - 7}" y="{wy - 9}" width="14" height="17" rx="2" fill="{lit[i % len(lit)]}"/><path d="M{wx},{wy - 9} v17 M{wx - 7},{wy} h14" stroke="#C98A3E" stroke-width="1.2"/>' + flat_heart(wx, wy - 4, .12, '#F0566F')
    b += f'<rect x="{x + w / 2 - 7}" y="{base - 22}" width="14" height="22" rx="7" fill="#2A1235"/>'
    return b

def stamp(x, y, r=0):
    perf = ''.join(f'<circle cx="{-30 + i * 7.5}" cy="-38" r="3.3" fill="#FFF4E8"/><circle cx="{-30 + i * 7.5}" cy="38" r="3.3" fill="#FFF4E8"/>' for i in range(9))
    perf += ''.join(f'<circle cx="-34" cy="{-30 + i * 7.5}" r="3.3" fill="#FFF4E8"/><circle cx="34" cy="{-30 + i * 7.5}" r="3.3" fill="#FFF4E8"/>' for i in range(9))
    b = f'<rect x="-34" y="-38" width="68" height="76" fill="#FFE3EC" stroke="#C98AA0" stroke-width="1"/>' + perf
    b += f'<rect x="-26" y="-30" width="52" height="60" fill="#FF9FB9" {L(1.5)}/>' + lovebug(-2, 6, .3, -6) + label('LOVE', 0, 26, 8.5, '#FFFFFF', 'Archivo Black')
    return G(x, y, 1, r, b)

def postmark(x, y, r=0):
    b = f'<circle r="34" fill="none" stroke="#7A3A62" stroke-width="2.5" opacity=".6"/><circle r="25" fill="none" stroke="#7A3A62" stroke-width="1.5" opacity=".6"/>'
    b += label('FEB', 0, -3, 10, '#7A3A62', 'Archivo Black', extra='opacity=".7"') + label('14', 0, 13, 15, '#7A3A62', 'Archivo Black', extra='opacity=".7"')
    b += ''.join(f'<path d="M40,{-12 + i * 8} q12,-6 24,0 t24,0 t24,0" fill="none" stroke="#7A3A62" stroke-width="2" opacity=".5"/>' for i in range(4))
    return G(x, y, 1, r, b)

def lamppost(x, base, h=170):
    return (f'<circle cx="{x}" cy="{base - h}" r="60" fill="url(#lamp)"/>'
            f'<rect x="{x - 4}" y="{base - h}" width="8" height="{h}" fill="#2A1235"/><path d="M{x - 14},{base} h28 l-6,-12 h-16Z" fill="#2A1235"/>'
            f'<path d="M{x - 15},{base - h + 4} h30 l-6,-30 h-18Z" fill="#FFE29A" stroke="#2A1235" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M{x - 18},{base - h - 26} h36 l-18,-14Z" fill="#2A1235"/>' + flat_heart(x, base - h - 16, .22, '#F0566F'))

def heart_tree(x, base, s=1, col='#8E3E7A'):
    b = f'<path d="M0,0 L0,-50 M0,-30 L-14,-44 M0,-36 L12,-50" stroke="#3B1C4A" stroke-width="5" stroke-linecap="round"/>'
    b += flat_heart(0, -70, 1.25, col) + flat_heart(-18, -58, .6, '#A9548E') + flat_heart(18, -80, .5, '#C1639F')
    return G(x, base, s, 0, b)

def front(rnd_seed=5):
    rnd = random.Random(rnd_seed)
    b = f'<rect width="{W}" height="{H}" fill="url(#skyB)"/>' + stars(rnd, 90, 520)
    # soft cloud bands
    for cy, op, col in ((330, .22, '#FF9EC2'), (420, .18, '#FFC2A8')):
        b += f'<path d="M-20,{cy} Q120,{cy - 30} 260,{cy - 6} T560,{cy - 12} T700,{cy} L700,{cy + 40} Q500,{cy + 20} 300,{cy + 36} T-20,{cy + 30}Z" fill="{col}" opacity="{op}" filter="url(#blur6)"/>'
    # shooting-heart trail
    b += f'<path d="M560,330 Q500,300 440,318" fill="none" stroke="#FFE3EC" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="1 6" opacity=".8"/>' + flat_heart(436, 320, .22, '#FFE3EC')
    # heart moon
    b += f'<circle cx="470" cy="388" r="160" fill="url(#glowB)"/>' + heart(470, 376, 2.4, '#FFE3EC', r=6, sw=0, shine=False)
    b += G(470, 376, 2.4, 6, '<path d="M-18,4 q4,-6 9,-3 M6,14 q5,-4 8,1 M-4,-2 q3,-3 5,0" fill="none" stroke="#F5BCD0" stroke-width="2.2" stroke-linecap="round"/>'
           '<path d="M-14,-6 q3,-3 6,0 M8,-8 q3,-3 6,0" fill="none" stroke="#C9809E" stroke-width="1.6" stroke-linecap="round"/>')
    # far town
    b += '<path d="M0,535 L612,535 L612,570 L0,570Z" fill="#3B1C4A"/>'
    for hx, hw, hh, hr, lit in ((-8, 58, 56, 30, ('#FFCF6B',)), (46, 46, 84, 26, ('#FFB2C8', '#FFCF6B')), (96, 64, 48, 34, ('#FFCF6B',)),
                                (418, 52, 60, 30, ('#FFCF6B',)), (466, 70, 44, 36, ('#FFB2C8',)), (540, 46, 88, 24, ('#FFCF6B', '#FFB2C8')), (584, 50, 54, 28, ('#FFCF6B',))):
        b += house(hx, 540, hw, hh, hr, lit=lit)
    b += heart_tree(178, 548, .8) + heart_tree(398, 546, .7, '#A9548E')
    # string lights (two swoops)
    for (x1, y1, x2, y2, sag) in ((-10, 366, 330, 306, 40), (300, 306, 622, 412, 40)):
        b += f'<path d="M{x1},{y1} Q{(x1 + x2) / 2},{(y1 + y2) / 2 + sag * 2} {x2},{y2}" fill="none" stroke="#2A1235" stroke-width="2"/>'
        for i in range(1, 9):
            t = i / 9; xx = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * (x1 + x2) / 2 + t * t * x2; yy = (1 - t) ** 2 * y1 + 2 * t * (1 - t) * ((y1 + y2) / 2 + sag * 2) + t * t * y2
            b += f'<circle cx="{xx:.0f}" cy="{yy + 8:.0f}" r="19" fill="url(#bulb)"/>' + flat_heart(xx, yy + 4, .26, ['#FFD36B', '#FF8FAE', '#FFF1B0'][i % 3])
    # hills with path and blossom bushes
    b += '<path d="M0,590 Q150,530 300,562 Q450,596 612,546 L612,792 L0,792Z" fill="url(#hillB)"/>'
    b += '<path d="M300,792 C310,720 250,680 290,640 C320,610 380,600 410,572" fill="none" stroke="#9A5288" stroke-width="34" stroke-linecap="round" opacity=".55"/>'
    b += '<path d="M300,792 C310,720 250,680 290,640 C320,610 380,600 410,572" fill="none" stroke="#F4C3D6" stroke-width="3" stroke-dasharray="2 12" stroke-linecap="round" opacity=".7"/>'
    for i in range(22):
        hx = rnd.uniform(10, 600); hy = 600 + rnd.uniform(0, 50)
        b += flat_heart(hx, hy, rnd.uniform(.12, .2), rnd.choice(['#C86A9E', '#E48AB4', '#B5578C']), rnd.uniform(-20, 20), op=.8)
    b += '<path d="M0,662 Q200,612 380,642 Q520,664 612,630 L612,792 L0,792Z" fill="url(#hillC)"/>'
    for bx, by, bs in ((70, 670, 1), (560, 650, .9), (150, 690, .7)):
        b += G(bx, by, bs, 0, '<path d="M-40,10 Q-44,-14 -20,-16 Q-12,-36 10,-28 Q34,-34 38,-10 Q50,2 40,10Z" fill="#5E2E63"/>'
               + ''.join(daisy(-26 + k * 17, -10 - (k % 2) * 12, .45, ['#FF9FC4', '#FFD36B', '#FFFFFF'][k % 3], '#E8394F') for k in range(4)))
    # lamppost left with glow
    b += lamppost(36, 700, 150)
    # flying love bug mail carrier with trail + flock of valentines
    b += f'<path d="M30,352 q30,-22 52,4 q20,24 40,-6" fill="none" stroke="#FFFFFF" stroke-width="2.5" opacity=".55" stroke-dasharray="4 6"/>'
    b += lovebug(110, 380, .72, -10, wings=True) + envelope(152, 400, 36, 12, '#FFF4E6', RED)
    for i, (ex, ey) in enumerate(((200, 420), (268, 440), (330, 414), (392, 444), (300, 492), (230, 486))):
        b += envelope(ex, ey, 32 + (i % 3) * 6, (i * 17) % 40 - 20, ['#FFF4E6', '#FFE0EA', '#FFF0C8'][i % 3], [RED, ROSE, PLUM][i % 3])
        b += f'<path d="M{ex - 22},{ey + 10} q-14,6 -26,2" fill="none" stroke="#FFFFFF" stroke-width="2" opacity=".45" stroke-dasharray="3 5"/>'
    # mailbox (hero prop) with open door, letters bursting
    b += shadow(470, 700, 80, 12, .45, '#1A0A20') + f'<circle cx="470" cy="600" r="130" fill="url(#warm)"/>'
    b += (f'<rect x="462" y="604" width="16" height="96" fill="#7A4A3A" {L(3)}/><path d="M458,700 h24" {L(5)}/>'
          f'<path d="M408,520 h104 a32,32 0 0 1 32,32 v56 h-168 v-56 a32,32 0 0 1 32,-32Z" fill="url(#redG)" {L(4)}/>'
          f'<path d="M386,532 Q440,518 520,524" fill="none" stroke="#FFFFFF" stroke-width="4" opacity=".35" stroke-linecap="round"/>'
          f'<path d="M376,566 h168" stroke="#B8243C" stroke-width="3"/>'
          f'<ellipse cx="380" cy="580" rx="9" ry="27" fill="#3A0E1F"/>'
          f'<path d="M376,606 l-58,22 l0,-44 l58,-28Z" fill="#B8243C" {L(3.5)}/>'
          f'<path d="M538,566 l0,-58 l36,13 l-36,13" fill="url(#foil)" {L(3)}/>'
          + flat_heart(462, 570, .48, '#FFE3EC') + label('LOVE MAIL', 462, 600, 9, '#FFE3EC', 'Archivo Black', extra='letter-spacing="1"'))
    for i, (ex, ey, er) in enumerate(((350, 556, -30), (338, 528, -8), (364, 506, 20), (332, 498, -40), (378, 478, 34))):
        b += envelope(ex, ey, 38, er, ['#FFF4E6', '#FFE0EA', '#FFF0C8', '#E6F7EF', '#FFF4E6'][i], [RED, ROSE, PLUM, RED, ROSE][i])
    for i in range(10): b += sparkle(rnd.uniform(320, 420), rnd.uniform(470, 580), rnd.uniform(.3, .55), '#FFF3C4')
    # Bibo jumps to catch a card; Mimi with an open letter and a fallen mailbag
    b += f'<circle cx="208" cy="640" r="95" fill="url(#warm)"/>'
    b += shadow(205, 712, 60, 9, .4, '#1A0A20') + char('bibo', 'happy', 'none', 'jump', 205, 680, 150)
    b += envelope(250, 566, 44, 18, '#FFF4E6', RED)
    b += shadow(330, 728, 58, 9, .4, '#1A0A20') + char('mimi', 'happy', 'none', 'wave', 322, 728, 140, flip=True)
    b += G(262, 716, 1, -6, f'<path d="M-26,0 Q-30,-30 -6,-34 L22,-34 Q34,-30 30,0Z" fill="#C8955F" {L(3)}/><path d="M-20,-30 Q2,-48 24,-30" fill="none" stroke="#8A5E35" stroke-width="5" stroke-linecap="round"/>'
           + envelope(-4, -38, 28, -16, '#FFF0C8', ROSE) + envelope(14, -42, 26, 18, '#FFE0EA', RED) + flat_heart(2, -14, .3, RED))
    # open letter at Mimi's side
    b += G(392, 696, 1, 10, f'<rect x="-22" y="-28" width="44" height="54" rx="3" fill="#FFFDF6" {L(2.5)}/>' + heart(0, -12, .36, RED, sw=2) + ''.join(f'<path d="M-14,{4 + k * 7} h28" stroke="#E5B9C6" stroke-width="2"/>' for k in range(3)))
    # fireflies
    for i in range(16):
        fx, fy = rnd.choice([rnd.uniform(20, 130), rnd.uniform(420, 600)]), rnd.uniform(600, 740)
        b += f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="6" fill="url(#bulb)"/><circle cx="{fx:.0f}" cy="{fy:.0f}" r="1.6" fill="#FFF6C8"/>'
    # foreground: heart fence, tulips, lantern, candy hearts on posts
    for i in range(14):
        fx = -10 + i * 48; dy = (i % 2) * 8
        b += f'<path d="M{fx},792 L{fx},{746 - dy} L{fx + 14},{732 - dy} L{fx + 28},{746 - dy} L{fx + 28},792Z" fill="#F4D7E2" {L(2.5)}/>' + flat_heart(fx + 14, 756 - dy, .2, '#C45A7C')
    b += f'<rect x="-10" y="764" width="632" height="10" fill="#F4D7E2" {L(2.5)}/>'
    b += garland(-10, 742, 300, 736, 10, 6, [RED, PINK, GOLD], .26)
    for tx, th, tc in ((18, 120, '#FF8FAE'), (575, 126, '#FFD36B'), (602, 92, '#FF8FAE'), (548, 96, RED)):
        b += tulip(tx, 800, th, tc, 1, 0, '#4FA27A')
    b += candy(470, 772, 'BE MINE', '#FFD3DD', -8, .58) + candy(505, 782, 'HUG', '#CFF2E2', 10, .5)
    # title: envelope card with stamp, postmark, lace hearts, foil
    b += shadow(306, 218, 252, 32, .5, '#12061A')
    b += f'<rect x="44" y="40" width="524" height="262" rx="14" fill="url(#cardG)" {L(4)}/>'
    b += f'<rect x="56" y="52" width="500" height="238" rx="8" fill="none" stroke="#E8394F" stroke-width="2.5" stroke-dasharray="10 7"/>'
    b += ''.join(flat_heart(78 + i * 50, 64, .15, [RED, PINK, GOLD][i % 3]) for i in range(10))
    b += stamp(510, 100, 6) + postmark(98, 104, -10)
    b += brand_tab(306, 88, PLUM)
    b += label('Bibo and Mimi:', 306, 130, 28, 'url(#foil)', 'Archivo Black', extra=f'stroke="{PLUM}" stroke-width="7" paint-order="stroke" stroke-linejoin="round"')
    b += bouncy('LOVE BUG', 306, 208, 82, ['url(#redG)'], ow=10, track=2, amp=4, seed=9)
    b += flat_heart(64, 196, .4, PINK, -20) + flat_heart(548, 168, .32, GOLD, 18)
    b += label("Valentine's Day!", 306, 256, 40, ROSE, 'Archivo Black', extra=f'stroke="{INK}" stroke-width="6" paint-order="stroke" stroke-linejoin="round"')
    b += label('Trace · Count · Find · Color · Make Cards', 306, 284, 14, '#7A4A62', 'Poppins')
    # wax seal age badge
    b += G(518, 292, 1, -8, ''.join(f'<circle cx="{44 * math.cos(a):.1f}" cy="{44 * math.sin(a):.1f}" r="8" fill="#C92A45"/>' for a in [k * math.pi / 8 for k in range(16)])
           + f'<circle r="44" fill="url(#redG)" {L(4)}/><circle r="33" fill="none" stroke="#9E1B34" stroke-width="3"/>' + label('AGES', 0, -4, 13, '#FFFFFF', 'Archivo Black') + label('3-5', 0, 26, 29, '#FFFFFF', 'Archivo Black'))
    return b + TEXTURE

if __name__ == '__main__':
    print(render(front(), f'{OUT}/front_B.png', DEFS_B))

# ---------------------------------------------------------------- back cover + KDP wrap
PAGES = 72
SPINE = PAGES * 0.002347 * 72          # pt
WW = (0.125 * 2 + 8.5 * 2) * 72 + SPINE
HH = 11.25 * 72

def back(rnd_seed=8):
    rnd = random.Random(rnd_seed)
    b = f'<rect x="-20" y="-20" width="{W + 40}" height="{H + 40}" fill="url(#skyB)"/>' + stars(rnd, 80, 560, -10, W + 10)
    b += f'<circle cx="120" cy="140" r="110" fill="url(#glowB)" opacity=".55"/>'
    x1, y1, x2, y2, sag = -20, 120, 632, 150, 30
    b += f'<path d="M{x1},{y1} Q{(x1 + x2) / 2},{(y1 + y2) / 2 + sag * 2} {x2},{y2}" fill="none" stroke="#2A1235" stroke-width="2"/>'
    for i in range(1, 14):
        t = i / 14; xx = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * (x1 + x2) / 2 + t * t * x2; yy = (1 - t) ** 2 * y1 + 2 * t * (1 - t) * ((y1 + y2) / 2 + sag * 2) + t * t * y2
        b += f'<circle cx="{xx:.0f}" cy="{yy + 8:.0f}" r="18" fill="url(#bulb)"/>' + flat_heart(xx, yy + 4, .24, ['#FFD36B', '#FF8FAE', '#FFF1B0'][i % 3])
    b += '<path d="M-20,620 L632,620 L632,650 L-20,650Z" fill="#3B1C4A"/>'
    for hx, hw, hh, hr in ((-20, 60, 60, 30), (36, 48, 90, 26), (88, 66, 50, 34), (470, 56, 66, 30), (524, 44, 92, 24), (566, 66, 52, 32)):
        b += house(hx, 625, hw, hh, hr)
    b += heart_tree(190, 630, .75) + heart_tree(430, 628, .7, '#A9548E')
    b += f'<path d="M-20,680 Q150,630 300,656 Q450,680 632,640 L632,{H + 20} L-20,{H + 20}Z" fill="url(#hillB)"/>'
    b += f'<path d="M-20,730 Q200,700 380,716 Q520,730 632,705 L632,{H + 20} L-20,{H + 20}Z" fill="url(#hillC)"/>'
    for i in range(14):
        fx, fy = rnd.uniform(20, 590), rnd.uniform(680, 770)
        b += f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="6" fill="url(#bulb)"/><circle cx="{fx:.0f}" cy="{fy:.0f}" r="1.6" fill="#FFF6C8"/>'
    # love bug flying in with a letter
    b += f'<path d="M560,212 q-30,-20 -54,4 q-22,22 -44,-4" fill="none" stroke="#FFFFFF" stroke-width="2.5" opacity=".55" stroke-dasharray="4 6"/>'
    b += lovebug(430, 228, .62, 8, wings=True, flip=True) + envelope(392, 250, 32, -10, '#FFF4E6', RED)
    # the letter (back copy) - "Dear grown-ups"
    b += shadow(306, 470, 230, 30, .5, '#12061A')
    b += G(306, 452, 1, -1.5, f'<rect x="-230" y="-185" width="460" height="370" rx="10" fill="url(#cardG)" {L(4)}/>'
           f'<rect x="-218" y="-173" width="436" height="346" rx="6" fill="none" stroke="#E8394F" stroke-width="2" stroke-dasharray="9 6"/>'
           + ''.join(f'<path d="M-196,{-96 + k * 26} h392" stroke="#F3DCE3" stroke-width="1.2"/>' for k in range(11)))
    tx = 110
    b += label('Spread the love,', 306, 316, 27, RED, 'Archivo Black', extra=f'stroke="{INK}" stroke-width="4" paint-order="stroke"')
    b += label('one little page at a time!', 306, 345, 21, PLUM, 'Archivo Black')
    pts = [('Trace hearts, lines and letters', 'for steady little hands'),
           ('Count candy hearts 1 to 10', 'and solve sweet mazes'),
           ('Play I Spy and spot the difference', 'in cozy Valentine scenes'),
           ('Color and cut out cards to give', 'to friends, family and teachers'),
           ('72 pages for ages 3 to 5', 'with no reading needed')]
    for i, (a, s) in enumerate(pts):
        y = 386 + i * 40
        b += heart(tx, y - 5, .34, [RED, ROSE, GOLD, PINK, RED][i], sw=2)
        b += label(a, tx + 20, y, 14.5, INK, 'Poppins', 'start') + label(s, tx + 20, y + 16, 11.5, '#7A4A62', 'Poppins', 'start', 'normal')
    b += label('With love, Bibo and Mimi', 306, 604, 13, '#7A4A62', 'Poppins', extra='font-style="italic"')
    # characters waving goodbye at the bottom left, mailbag
    b += shadow(110, 760, 50, 7, .4, '#1A0A20') + char('bibo', 'happy', 'none', 'wave', 110, 760, 118)
    b += shadow(200, 762, 46, 7, .4, '#1A0A20') + char('mimi', 'happy', 'none', 'cheer', 200, 762, 108, flip=True)
    b += G(270, 756, .8, 6, f'<path d="M-26,0 Q-30,-30 -6,-34 L22,-34 Q34,-30 30,0Z" fill="#C8955F" {L(3)}/>' + envelope(2, -40, 28, 12, '#FFF0C8', ROSE) + flat_heart(2, -14, .3, RED))
    b += brand_tab(306, 700, CREAM, PLUM)
    # (barcode area bottom-right kept clear: x 444..588, y 690..774)
    return b + f'<rect x="-20" y="-20" width="{W + 40}" height="{H + 40}" filter="url(#grain)"/>'

def spine():
    b = f'<rect x="0" y="0" width="{SPINE:.2f}" height="{HH}" fill="#2E1846"/>'
    for i in range(16): b += flat_heart(SPINE / 2, 30 + i * 50, .14, [RED, PINK, GOLD][i % 3])
    return b

def wrap():
    s = 810 / 792
    xf = 9 + 612 + SPINE
    body = G(9, 9, 1, 0, back())
    body += G(xf - (612 * s - 621) / 2, 0, s, 0, front())
    body += G(9 + 612, 0, 1, 0, spine())
    svgtxt = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{WW:.2f}pt" height="{HH:.2f}pt" viewBox="0 0 {WW:.2f} {HH:.2f}">'
              + DEFS.replace('</defs>', DEFS_B + '</defs>') + body + '</svg>')
    p = f'{OUT}/love_bug_cover'
    open(p + '.svg', 'w').write(svgtxt)
    subprocess.run(['rsvg-convert', '-f', 'pdf', p + '.svg', '-o', p + '.pdf'], check=True)
    subprocess.run(['rsvg-convert', '-w', '2600', p + '.svg', '-o', p + '_preview.png'], check=True)
    return p

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'wrap':
    print(wrap(), WW / 72, HH / 72)
