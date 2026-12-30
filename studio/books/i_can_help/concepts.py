"""Bibo and Mimi: I Can Help! - three cover concepts (each a different world, composition and palette)."""
import sys, math, random
sys.path.insert(0, '/home/claude/bibo/books4/chores')
from props import *

OUT = '/home/claude/bibo/books4/chores'
TEAL, CORAL, SUN, SKY, MINT, NAVY, CREAM = '#2F9E86', '#FF6F61', '#FFC93C', '#7EC8F2', '#8FE0BF', '#243B6B', '#FFF8EC'

def tab(x, y, bg, fg):
    w = width('BIBO BOOKS', 'Archivo Black', 11) + 46
    return f'<rect x="{x - w / 2:.1f}" y="{y - 16}" width="{w:.1f}" height="24" rx="12" fill="{bg}"/>' + label('BIBO BOOKS', x + 1.5, y + 1, 11, fg, 'Archivo Black', extra='letter-spacing="3"')
def badge(x, y, fill, txt='#FFFFFF', r=-8, s=1):
    rays = ''.join(f'<path d="M0,0 L{52 * math.cos(a - .12):.1f},{52 * math.sin(a - .12):.1f} L{52 * math.cos(a + .12):.1f},{52 * math.sin(a + .12):.1f}Z" fill="{fill}"/>' for a in [k * math.pi / 9 for k in range(18)])
    return G(x, y, s, r, rays + f'<circle r="42" fill="{fill}" {L(4)}/><circle r="34" fill="none" stroke="#FFFFFF" stroke-width="2.5" stroke-dasharray="4 4"/>'
             + label('AGES', 0, -4, 13, txt, 'Archivo Black') + label('3-5', 0, 26, 30, txt, 'Archivo Black', extra=f'stroke="{INK}" stroke-width="2.5" paint-order="stroke"'))

# ---------------------------------------------- A: Cutaway House (dollhouse cross-section, sunny day)
def concept_a():
    d = '''<linearGradient id="skyA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD3F7"/><stop offset="1" stop-color="#DFF4FF"/></linearGradient>
<pattern id="wallp1" width="18" height="18" patternUnits="userSpaceOnUse"><rect width="18" height="18" fill="#FFF1D6"/><circle cx="9" cy="9" r="2" fill="#FFD98A"/></pattern>
<pattern id="wallp2" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#E6F7EF"/><rect width="8" height="16" fill="#D3F0E2"/></pattern>
<pattern id="wallp3" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#FDE7EC"/><path d="M10,4 l2,4 l4,0 l-3,3 l1,4 l-4,-2 l-4,2 l1,-4 l-3,-3 l4,0Z" fill="#F9C9D5"/></pattern>
<pattern id="floor" width="30" height="10" patternUnits="userSpaceOnUse"><rect width="30" height="10" fill="#D9A46A"/><path d="M0,9.5 h30 M15,0 v10" stroke="#B9844F" stroke-width="1"/></pattern>'''
    rnd = random.Random(3)
    b = f'<rect width="{W}" height="{H}" fill="url(#skyA)"/>'
    for cx, cy, s in ((70, 330, 1), (560, 300, .8)):
        b += G(cx, cy, s, 0, '<path d="M-60,10 Q-62,-14 -36,-14 Q-30,-38 -4,-34 Q14,-52 36,-30 Q62,-30 60,10Z" fill="#FFFFFF"/>')
    b += f'<circle cx="560" cy="250" r="34" fill="#FFE27A"/>' + ''.join(f'<path d="M{560 + 44 * math.cos(a):.0f},{250 + 44 * math.sin(a):.0f} L{560 + 60 * math.cos(a):.0f},{250 + 60 * math.sin(a):.0f}" stroke="#FFD24A" stroke-width="5" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
    b += '<path d="M0,700 Q160,660 306,676 Q460,690 612,660 L612,792 L0,792Z" fill="#8ED081"/><path d="M0,740 Q200,712 360,728 Q500,740 612,718 L612,792 L0,792Z" fill="#6DBE6A"/>'
    # house: roof + 2 floors x 2 rooms
    hx, hy, hw = 96, 330, 420
    b += shadow(306, 712, 230, 14, .2, '#2D5A2D')
    b += f'<path d="M{hx - 26},{hy + 10} L306,{hy - 120} L{hx + hw + 26},{hy + 10}Z" fill="{CORAL}" {L(4)}/>'
    b += ''.join(f'<path d="M{hx - 6 + i * 30},{hy + 4 - (i * 30 if i < 8 else (14 - i) * 30) * .0},0" fill="none"/>' for i in range(1))
    for i in range(6): b += f'<path d="M{hx - 10 + i * 8},{hy + 2 - i * 22} L{hx + hw + 10 - i * 8},{hy + 2 - i * 22}" stroke="#E2554A" stroke-width="2" opacity=".6" clip-path="none"/>' if False else ''
    b += f'<rect x="{hx + hw - 90}" y="{hy - 96}" width="30" height="60" fill="#B9784A" {L(3)}/>'
    for i in range(3): b += f'<circle cx="{hx + hw - 70 + i * 12}" cy="{hy - 112 - i * 18}" r="{9 + i * 4}" fill="#FFFFFF" opacity=".9"/>'
    rooms = [(hx, hy + 10, hw / 2, 170, 'url(#wallp3)'), (hx + hw / 2, hy + 10, hw / 2, 170, 'url(#wallp2)'),
             (hx, hy + 180, hw / 2, 190, 'url(#wallp1)'), (hx + hw / 2, hy + 180, hw / 2, 190, 'url(#wallp2)')]
    for x, y, w, h, f in rooms:
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {L(4)}/><rect x="{x + 2}" y="{y + h - 16}" width="{w - 4}" height="14" fill="url(#floor)"/>'
    b += f'<rect x="{hx - 8}" y="{hy + 180 - 6}" width="{hw + 16}" height="12" fill="#F4D7B0" {L(3)}/>' + f'<rect x="{hx - 8}" y="{hy + 370 - 4}" width="{hw + 16}" height="12" fill="#F4D7B0" {L(3)}/>'
    # room 1 (bedroom, top left): window, bed made, teddy, Mimi folding/putting shirt
    x, y = hx, hy + 10
    b += f'<rect x="{x + 20}" y="{y + 24}" width="58" height="48" rx="4" fill="#BFE6FF" {L(3)}/><path d="M{x + 49},{y + 24} v48 M{x + 20},{y + 48} h58" {L(2.5)}/>'
    b += f'<path d="M{x + 14},{y + 20} q15,30 0,60 M{x + 84},{y + 20} q-15,30 0,60" fill="#FF8FAE" opacity=".8"/>'
    b += f'<rect x="{x + 110}" y="{y + 108}" width="90" height="40" rx="6" fill="#9B7FE0" {L(3)}/><rect x="{x + 110}" y="{y + 96}" width="34" height="18" rx="8" fill="#FFFFFF" {L(2.5)}/><rect x="{x + 196}" y="{y + 82}" width="10" height="66" fill="#B9784A" {L(2.5)}/>'
    b += teddy(x + 168, y + 92, .6) + basket(x + 52, y + 138, .55)
    # room 2 (bathroom/laundry top right): Bibo? -> plants + watering can floating near shelf; sock line
    x, y = hx + hw / 2, hy + 10
    b += f'<path d="M{x + 10},{y + 30} L{x + hw / 2 - 10},{y + 30}" stroke="#8B5A2B" stroke-width="2.5"/>'
    for i, (c, k) in enumerate((('#FF8FAE', 'sock'), ('#6FAEE0', 'shirt'), ('#F5B942', 'sock'), ('#6DBE6A', 'shirt'))):
        px = x + 34 + i * 46
        b += f'<rect x="{px - 3}" y="{y + 26}" width="6" height="10" fill="#E8C07A" {L(1.5)}/>' + (sock(px, y + 64, .55, c) if k == 'sock' else shirt(px, y + 62, .7, c))
    b += plant(x + 40, y + 126, .65) + plant(x + 170, y + 126, .6, '#6FAEE0', '#57B36A', '#F5B942')
    # room 3 kitchen (bottom left): table, dishes, Bibo washing with bubbles
    x, y = hx, hy + 180
    b += f'<rect x="{x + 12}" y="{y + 100}" width="96" height="74" rx="4" fill="#FFFFFF" {L(3)}/><rect x="{x + 22}" y="{y + 92}" width="76" height="14" rx="4" fill="#BFE6FF" {L(2.5)}/>'
    b += f'<path d="M{x + 60},{y + 92} v-22 q0,-8 10,-8 h8" fill="none" {L(4)}/>' + dishes(x + 60, y + 88, .7) + bubbles(x + 70, y + 66, .8, 8, 4)
    b += char('bibo', 'happy', 'chef', 'cheer', x + 160, y + 178, 118)
    # room 4 living room (bottom right): toy box, toys, Mimi tidying, puppy
    x, y = hx + hw / 2, hy + 180
    b += f'<rect x="{x + 18}" y="{y + 26}" width="70" height="52" rx="4" fill="#FFFFFF" {L(3)}/>' + G(x + 53, y + 52, 1, 0, f'<path d="M-24,14 L-6,-6 L6,6 L14,-2 L26,14Z" fill="#8ED081"/><circle cx="14" cy="-10" r="6" fill="#FFD84D"/>')
    b += toybox(x + 60, y + 152, .62) + blocks(x + 130, y + 168, .7) + ball(x + 30, y + 168, .55)
    b += char('mimi', 'happy', 'none', 'wave', x + 160, y + 178, 112, flip=True)
    b += pet(x + 118, y + 162, .45, '#F5B942')
    # garden foreground: path, flowers, bucket, broom leaning on house
    b += f'<path d="M286,792 Q300,740 306,712 L316,712 Q330,750 346,792Z" fill="#F2DDB8"/>'
    b += broom(hx - 30, 720, .9, -12) + bucket(hx + hw + 36, 726, .8) + can(hx + hw + 66, 670, .55, '#6FAEE0', 10)
    for i in range(10):
        fx = rnd.choice([rnd.uniform(10, 260), rnd.uniform(360, 600)]); fy = rnd.uniform(730, 780)
        b += C_flower(fx, fy, .7, rnd.choice(['#FF8FAE', '#F5B942', '#FFFFFF', '#9B7FE0']))
    for i in range(8): b += sparkle(rnd.uniform(40, 580), rnd.uniform(300, 700), .6, '#FFFFFF')
    # title on a hanging wooden sign + bunting from the roof
    b += f'<path d="M40,210 Q306,250 572,210" fill="none" stroke="#7A5A3A" stroke-width="2"/>'
    for i in range(13):
        t = i / 12; xx = 40 + 532 * t; yy = 210 + 4 * 40 * t * (1 - t)
        b += f'<path d="M{xx - 13:.0f},{yy:.0f} L{xx + 13:.0f},{yy:.0f} L{xx:.0f},{yy + 22:.0f}Z" fill="{[CORAL, SUN, SKY, MINT][i % 4]}" {L(2)}/>'
    b += tab(306, 34, NAVY, '#FFFFFF')
    b += label('Bibo and Mimi:', 306, 76, 28, NAVY, 'Archivo Black', extra=f'stroke="#FFFFFF" stroke-width="7" paint-order="stroke" stroke-linejoin="round"')
    b += bouncy('I CAN HELP!', 306, 158, 80, [CORAL, SUN, TEAL, SKY], ow=11, cw=11, cream='#FFFFFF', track=1, amp=5, seed=7)
    b += label('A Little Helper Activity Book', 306, 194, 18, NAVY, 'Poppins', extra=f'stroke="#FFFFFF" stroke-width="5" paint-order="stroke"')
    b += badge(86, 270, CORAL, s=.8, r=8)
    return b + TEXTURE, d

# ---------------------------------------------- B: The Big Tidy-Up Whirlwind (dynamic diagonal, bubbles)
def concept_b():
    d = '''<radialGradient id="bgB" cx=".5" cy=".55" r=".75"><stop offset="0" stop-color="#E8FBFF"/><stop offset=".6" stop-color="#8FDCEB"/><stop offset="1" stop-color="#3FA7C4"/></radialGradient>
<linearGradient id="swirl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".9"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
<linearGradient id="rug" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF8F7E"/><stop offset="1" stop-color="#F0604F"/></linearGradient>'''
    rnd = random.Random(9)
    b = f'<rect width="{W}" height="{H}" fill="url(#bgB)"/>'
    # radiating burst
    for i in range(24):
        a = i * math.pi / 12
        b += f'<path d="M306,470 L{306 + 700 * math.cos(a - .07):.0f},{470 + 700 * math.sin(a - .07):.0f} L{306 + 700 * math.cos(a + .07):.0f},{470 + 700 * math.sin(a + .07):.0f}Z" fill="#FFFFFF" opacity=".12"/>'
    # floor rug ellipse
    b += f'<ellipse cx="306" cy="720" rx="330" ry="90" fill="url(#rug)" {L(4)}/><ellipse cx="306" cy="720" rx="290" ry="68" fill="none" stroke="#FFD3C8" stroke-width="4" stroke-dasharray="12 10"/>'
    # swirl arcs (the whirlwind)
    for k, (rx, ry, rot, op) in enumerate(((230, 120, -18, .8), (190, 90, -10, .6), (260, 150, -26, .5))):
        b += f'<ellipse cx="300" cy="430" rx="{rx}" ry="{ry}" fill="none" stroke="url(#swirl)" stroke-width="{10 - k * 2}" stroke-linecap="round" stroke-dasharray="{rx * 2.4:.0f} {rx * 1.2:.0f}" transform="rotate({rot} 300 430)" opacity="{op}"/>'
    # flying toys & laundry in an arc into the toy box
    items = [teddy(120, 390, 1.5), ball(210, 320, 1.5), blocks(300, 300, 1.6), book(400, 330, 1.4, '#6DBE6A', 20), sock(480, 400, 1.3, '#FF8FAE', r=40),
             shirt(130, 520, 1.5, '#F5B942', -20), sock(470, 520, 1.2, '#6FAEE0', r=-30), book(180, 450, 1.1, '#9B7FE0', -30), ball(390, 450, 1.1, '#6FAEE0'),
             teddy(300, 430, 1.0, '#E2A766'), plate(230, 560, 1.2, '#FF8FAE'), blocks(400, 560, 1.0)]
    for i, it in enumerate(items):
        b += it
    for i in range(16):
        b += f'<path d="M{rnd.uniform(80, 530):.0f},{rnd.uniform(240, 520):.0f} q16,-8 30,0" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
    b += bubbles(306, 470, 2.0, 14, 11)
    # toy box catching everything, Bibo with broom, Mimi with laundry basket, puppy
    b += shadow(306, 690, 110, 14, .25, '#1E5A6A') + toybox(306, 640, 1.25)
    b += shadow(140, 716, 60, 10, .25, '#1E5A6A') + char('bibo', 'happy', 'none', 'cheer', 140, 712, 165) + broom(206, 708, 1.0, 18)
    b += shadow(476, 716, 56, 10, .25, '#1E5A6A') + char('mimi', 'happy', 'none', 'cheer', 476, 712, 150, flip=True) + basket(540, 700, .75)
    b += pet(306, 752, .7, '#F5B942')
    for i in range(8): b += star(rnd.uniform(30, 580), rnd.uniform(230, 560), rnd.uniform(.4, .7), rnd.choice([SUN, '#FFFFFF', '#FF8FAE']), rnd.uniform(0, 40))
    # title: bubble-letter title in a soap-foam cloud
    foam = ''.join(f'<circle cx="{306 + 230 * math.cos(a):.0f}" cy="{122 + 78 * math.sin(a):.0f}" r="{rnd.uniform(26, 40):.0f}" fill="#FFFFFF" {L(3)}/>' for a in [k * math.pi / 11 for k in range(22)])
    b += foam + f'<ellipse cx="306" cy="122" rx="236" ry="84" fill="#FFFFFF"/>'
    b += ''.join(f'<circle cx="{306 + 236 * math.cos(a):.0f}" cy="{122 + 84 * math.sin(a):.0f}" r="{rnd.uniform(14, 24):.0f}" fill="#FFFFFF"/>' for a in [k * math.pi / 11 + .15 for k in range(22)])
    b += tab(306, 64, TEAL, '#FFFFFF')
    b += label('Bibo and Mimi:', 306, 100, 26, NAVY, 'Archivo Black')
    b += bouncy('I CAN HELP!', 306, 172, 76, ['#2FB5D8', '#FF6F61', '#FFC93C', '#2F9E86'], ow=10, track=1, amp=6, rot=7, seed=5)
    b += f'<rect x="146" y="226" width="320" height="34" rx="17" fill="{NAVY}" {L(3)}/>' + label('Tidy · Sort · Match · Trace · Color', 306, 249, 15, '#FFFFFF', 'Poppins')
    b += badge(70, 290, '#FF6F61', s=.8, r=-10)
    return b + TEXTURE, d

# ---------------------------------------------- C: Helper Chart Board (cork board, pinned polaroids, award ribbon)
def concept_c():
    d = '''<pattern id="cork" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#D9A86C"/>
<circle cx="6" cy="8" r="1.6" fill="#B9844F"/><circle cx="22" cy="18" r="1.2" fill="#C99558"/><circle cx="34" cy="6" r="1.8" fill="#B07A44"/><circle cx="14" cy="32" r="1.4" fill="#B9844F"/><circle cx="30" cy="30" r="1" fill="#E8C08A"/></pattern>
<linearGradient id="frameC" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C8834A"/><stop offset="1" stop-color="#9A5F30"/></linearGradient>'''
    rnd = random.Random(4)
    b = f'<rect width="{W}" height="{H}" fill="url(#frameC)"/><rect x="18" y="18" width="{W - 36}" height="{H - 36}" rx="10" fill="url(#cork)" stroke="#7A4A22" stroke-width="4"/>'
    def pin(x, y, col): return f'<circle cx="{x}" cy="{y}" r="7" fill="{col}" {L(2)}/><circle cx="{x - 2}" cy="{y - 2}" r="2" fill="#FFFFFF" opacity=".7"/>'
    def tape(x, y, r): return G(x, y, 1, r, '<rect x="-26" y="-9" width="52" height="18" fill="#FFF4C2" opacity=".85"/>')
    def polaroid(x, y, r, bg, inner, cap):
        return G(x, y, 1, r, f'<rect x="-84" y="-92" width="168" height="196" fill="#FFFFFF" {L(3)}/><rect x="-72" y="-80" width="144" height="140" fill="{bg}"/>' + inner
                 + label(cap, 0, 88, 15, INK, 'Archivo Black'))
    # chore chart paper (left)
    b += G(178, 520, 1, -3, f'<rect x="-150" y="-170" width="300" height="340" fill="#FFFFFF" {L(3)}/>' + label('MY HELPER CHART', 0, -138, 18, NAVY, 'Archivo Black')
           + ''.join(f'<text x="{-60 + i * 38}" y="-108" text-anchor="middle" font-family="Archivo Black" font-size="11" fill="{INK}">{d_}</text>' for i, d_ in enumerate('MTWTFSS'))
           + ''.join(f'<line x1="-140" y1="{-96 + j * 44}" x2="140" y2="{-96 + j * 44}" stroke="#D9E6F2" stroke-width="2"/>' for j in range(7))
           + ''.join(G(-118, -74 + j * 44, .4, 0, it) for j, it in enumerate([broom(0, 30, 1), can(-8, 0, 1), sock(0, 0, 1), dishes(0, 10, 1), toybox(0, 10, .6), bowl(0, 0, 1)]))
           + ''.join(star(-60 + i * 38, -74 + j * 44, .6, rnd.choice([SUN, '#FF8FAE', '#7EC8F2', '#8FE0BF'])) if rnd.random() < .55 else f'<rect x="{-70 + i * 38}" y="{-84 + j * 44}" width="20" height="20" rx="4" fill="none" stroke="#C9D6E2" stroke-width="2"/>' for i in range(7) for j in range(6)))
    b += pin(178, 352, '#E8394F') + tape(70, 360, -20) + tape(290, 690, 15)
    # polaroids (right): Bibo washing dishes, Mimi watering plants
    b += polaroid(462, 420, 6, '#DFF4FF', char('bibo', 'happy', 'chef', 'cheer', 0, 56, 118) + dishes(46, 40, .6) + bubbles(40, 10, .7, 6, 2), 'Dish Hero!')
    b += polaroid(452, 640, -5, '#E6F7EF', char('mimi', 'happy', 'gardener', 'wave', -10, 56, 112) + plant(50, 38, .6) + can(42, -30, .5, '#6FAEE0', 20), 'Plant Pal!')
    b += pin(462, 334, '#2FB5D8') + pin(452, 552, '#F5B942')
    # sticky notes + stickers + crayons on the frame
    b += G(86, 280, 1, -10, f'<rect x="-40" y="-36" width="80" height="72" fill="#FFB3C7" {L(2)}/>' + label('Make', 0, -6, 14, INK, 'Archivo Black') + label('my bed', 0, 14, 14, INK, 'Archivo Black'))
    for i in range(10): b += star(rnd.uniform(40, 570), rnd.choice([rnd.uniform(250, 300), rnd.uniform(720, 760)]), rnd.uniform(.5, .9), rnd.choice([SUN, '#FF8FAE', '#7EC8F2', '#8FE0BF', '#B9A2F0']), rnd.uniform(0, 40))
    b += G(306, 770, 1, -2, ''.join(f'<rect x="{-150 + i * 60}" y="-8" width="54" height="14" rx="3" fill="{c}" {L(2)}/><path d="M{-96 + i * 60},-8 l10,7 l-10,7Z" fill="{c}" {L(2)}/>' for i, c in enumerate(('#E8394F', '#F5B942', '#6DBE6A', '#2FB5D8', '#9B7FE0'))))
    # title: big award ribbon banner at top
    b += shadow(306, 150, 260, 26, .35, '#4A2A10')
    b += f'<path d="M40,60 L572,60 L552,120 L572,180 L40,180 L60,120Z" fill="{NAVY}" {L(4)}/><path d="M56,70 L556,70 L540,120 L556,170 L56,170 L72,120Z" fill="none" stroke="#FFD84D" stroke-width="2.5" stroke-dasharray="6 5"/>'
    b += label('Bibo and Mimi:', 306, 104, 24, '#FFD84D', 'Archivo Black')
    b += bouncy('I CAN HELP!', 306, 160, 60, ['#FFFFFF'], outline=INK, ow=8, track=2, amp=3, rot=4, seed=1)
    b += f'<rect x="150" y="196" width="312" height="32" rx="16" fill="#FFFFFF" {L(3)}/>' + label('A Little Helper Activity Book', 306, 218, 15, NAVY, 'Poppins')
    b += tab(306, 44, '#FFD84D', NAVY)
    # rosette age badge
    b += G(528, 290, .9, 0, f'<path d="M-20,30 L-34,90 L-14,80 L-4,98 L6,36Z M20,30 L34,90 L14,80 L4,98 L-6,36Z" fill="#E8394F" {L(2.5)}/>') + badge(528, 290, '#E8394F', s=.8, r=0)
    return b + TEXTURE, d

if __name__ == '__main__':
    for k, fn in (('A', concept_a), ('B', concept_b), ('C', concept_c)):
        body, d = fn(); print(render(body, f'{OUT}/concept_{k}.png', d))
