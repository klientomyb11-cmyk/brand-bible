"""Three original cover concepts for Bibo and Mimi: Love Bug Valentine's Day!"""
import sys, math, random
sys.path.insert(0, '/home/claude/bibo/books4/vday')
from cov_lib import *

OUT = '/home/claude/bibo/books4/vday'
RED, ROSE, PINK, BLUSH, CREAM, PLUM, MINT, GOLD = '#E8394F', '#F05A7E', '#FF8FAE', '#FFD3DD', '#FFF6EA', '#5B2A55', '#7FD1B0', '#FFC94A'

def age_heart(x, y, s=1, fill=RED, txt='#FFFFFF', r=-8):
    b = (f'<path d="{HEART}" fill="{fill}" {L(4)} transform="scale(2.5)"/>'
         + label('AGES', 0, 4, 15, txt, 'Archivo Black') + label('3-5', 0, 46, 40, txt, 'Archivo Black', extra=f'stroke="{INK}" stroke-width="3" paint-order="stroke"'))
    return G(x, y, s, r, b)

def brand_tab(x, y, col=INK, txt=CREAM):
    w = width('BIBO BOOKS', 'Archivo Black', 12, 2) + 30
    return f'<rect x="{x - w / 2:.1f}" y="{y - 16}" width="{w:.1f}" height="24" rx="12" fill="{col}"/>' + label('BIBO BOOKS', x + 1.5, y + 1, 11, txt, 'Archivo Black', extra='letter-spacing="3"')

# ------------------------------------------------------------ A: Love Bug Meadow (sunrise)
def concept_a():
    rnd = random.Random(11)
    d = '''<linearGradient id="skyA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB2A6"/><stop offset=".45" stop-color="#FFD9C2"/><stop offset="1" stop-color="#FFF1DE"/></linearGradient>
<radialGradient id="sunA" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF7D6"/><stop offset=".5" stop-color="#FFE2A8" stop-opacity=".8"/><stop offset="1" stop-color="#FFD0A0" stop-opacity="0"/></radialGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#skyA)"/>'
    b += f'<circle cx="440" cy="330" r="210" fill="url(#sunA)"/>' + flat_heart(440, 318, 2.6, '#FFE9B8', op=.95)
    # sun rays
    for i in range(16):
        a = i * math.pi / 8
        b += f'<path d="M{440 + 90 * math.cos(a):.0f},{330 + 90 * math.sin(a):.0f} L{440 + 260 * math.cos(a + .06):.0f},{330 + 260 * math.sin(a + .06):.0f} L{440 + 260 * math.cos(a - .06):.0f},{330 + 260 * math.sin(a - .06):.0f}Z" fill="#FFFFFF" opacity=".16"/>'
    # clouds
    for cx, cy, s in ((90, 300, 1), (560, 250, .8), (250, 380, .6)):
        b += G(cx, cy, s, 0, '<path d="M-60,10 Q-62,-14 -36,-14 Q-30,-38 -4,-34 Q14,-52 36,-30 Q62,-30 60,10Z" fill="#FFFFFF" opacity=".85"/>')
    # far hills with heart trees
    b += '<path d="M0,470 Q120,400 250,440 Q380,480 470,420 Q560,380 612,410 L612,792 L0,792Z" fill="#F7B9C4"/>'
    for i in range(9):
        tx = 30 + i * 70 + rnd.uniform(-10, 10); ty = 452 - 30 * math.sin(i * .9) + rnd.uniform(-6, 6)
        b += f'<path d="M{tx},{ty + 18} L{tx},{ty + 2}" stroke="#B26B7A" stroke-width="3"/>' + flat_heart(tx, ty - 6, .42, ['#E98AA0', '#F0A0B4', '#DB7590'][i % 3])
    b += '<path d="M0,520 Q160,460 320,500 Q470,540 612,470 L612,792 L0,792Z" fill="#F49AAE"/>'
    # paper heart kites
    for kx, ky, ks, kc in ((120, 360, .7, PINK),):
        b += f'<path d="M{kx},{ky + 22 * ks} q-20,40 10,70 q-30,30 0,60" fill="none" stroke="#9A5A68" stroke-width="1.6"/>' + heart(kx, ky, ks, kc, r=-12, sw=2.5)
    # mid meadow
    b += '<path d="M0,585 Q180,540 340,570 Q480,598 612,560 L612,792 L0,792Z" fill="#9EDDB6"/>'
    b += '<path d="M0,620 Q200,590 360,612 Q500,630 612,605 L612,792 L0,792Z" fill="#7FD1A3"/>'
    # heart stepping stones path
    for i, (px, py, ps) in enumerate(((330, 600, .32), (300, 625, .4), (262, 655, .5), (220, 692, .62), (178, 738, .78))):
        b += G(px, py, ps, 0, f'<ellipse rx="40" ry="14" fill="#E9F7EF" stroke="#5FAF83" stroke-width="3"/>' + flat_heart(0, -12, .55, '#FF9DB3'))
    # mailbox midground right
    b += (f'<rect x="478" y="548" width="7" height="62" fill="#8A5A4A" {L(2.5)}/>'
          f'<path d="M452,520 h50 a14,14 0 0 1 14,14 v22 h-78 v-22 a14,14 0 0 1 14,-14Z" fill="{RED}" {L(3)}/>'
          f'<path d="M510,524 l0,-22 l16,6 l-16,6" fill="{GOLD}" {L(2.5)}/>') + envelope(470, 516, 30, -18, CREAM, ROSE)
    # main: love bug with Bibo riding, Mimi waving with balloon
    b += shadow(230, 640, 130, 16, .25)
    b += lovebug(205, 590, 1.55, -4)
    b += char('bibo', 'happy', 'none', 'cheer', 175, 548, 150)
    b += shadow(420, 652, 70, 10, .22)
    b += f'<path d="M484,524 Q478,470 450,402" fill="none" stroke="#7A4A55" stroke-width="2"/>' + heart(450, 380, 1.25, ROSE, r=8)
    b += char('mimi', 'happy', 'none', 'wave', 420, 652, 150)
    # flying envelopes & sparkles
    for ex, ey, er, ec in ((330, 455, -14, CREAM), (380, 420, 10, '#FFE2EA'), (95, 470, 16, '#FFF0C8')):
        b += envelope(ex, ey, 40, er, ec, RED)
    for i in range(14):
        b += sparkle(rnd.uniform(20, 590), rnd.uniform(260, 560), rnd.uniform(.4, .9), '#FFFFFF', .9)
    # foreground framing: big tulips + daisies + snail + candy hearts
    for tx, ty, th, tc, tr in ((22, 800, 150, RED, -8), (70, 805, 110, PINK, 6), (556, 802, 160, ROSE, 8), (598, 806, 120, '#FFB0C2', -4), (520, 810, 95, RED, -10)):
        b += tulip(tx, ty, th, tc, 1, tr)
    for dx, dy, ds in ((120, 770, .9), (470, 760, .8), (600, 720, .6), (40, 690, .6)):
        b += daisy(dx, dy, ds)
    b += G(340, 752, 1, 0, f'<path d="M-30,8 Q-34,-2 -24,-4 L14,-4 Q24,0 22,8Z" fill="#CDEFD9" {L(2.5)}/>' + heart(-2, -26, .7, '#FF9DB3', sw=2.5)
                       + f'<path d="M14,-4 L20,-18 M22,-4 L30,-16" {L(2.5)}/><circle cx="20" cy="-19" r="2.5" fill="{INK}"/><circle cx="30" cy="-17" r="2.5" fill="{INK}"/>')
    for i, (cx, cy, w, col, r) in enumerate(((250, 772, 'HUG', '#FFD3DD', -14), (285, 778, 'BE MINE', '#CFF2E2', 8), (420, 778, 'XOXO', '#FFF0B3', -6))):
        b += candy(cx, cy, w, col, r, .62 if len(w) > 4 else .55)
    # garland across top + title
    b += garland(-10, 34, 622, 34, 26, 11, [RED, PINK, '#FFFFFF', ROSE], .36)
    b += brand_tab(306, 96, PLUM)
    b += label('Bibo and Mimi:', 306, 138, 30, PLUM, 'Archivo Black', extra=f'stroke="{CREAM}" stroke-width="8" paint-order="stroke" stroke-linejoin="round"')
    b += bouncy('LOVE BUG', 306, 222, 86, [RED, ROSE, RED, ROSE, RED, ROSE, RED, ROSE], ow=12, cw=12, track=2, seed=4)
    # ribbon
    b += (f'<path d="M96,248 L516,248 L540,272 L516,296 L96,296 L72,272Z" fill="{PLUM}" {L(3.5)}/>'
          f'<path d="M72,272 L52,256 L60,272 L52,290Z M540,272 L560,256 L552,272 L560,290Z" fill="#43203F"/>'
          + label("VALENTINE'S DAY!", 306, 284, 30, CREAM, 'Archivo Black'))
    b += label('Trace  ·  Count  ·  Find  ·  Color  ·  Make Cards', 306, 326, 15.5, PLUM, 'Poppins', extra=f'stroke="{CREAM}" stroke-width="5" paint-order="stroke"')
    b += age_heart(540, 440, .82, RED)
    return b + TEXTURE, d

# ------------------------------------------------------------ B: Valentine Mail Night (dusk, string lights)
def concept_b():
    rnd = random.Random(5)
    d = '''<linearGradient id="skyB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E1846"/><stop offset=".5" stop-color="#6B2F63"/><stop offset=".8" stop-color="#C45A7C"/><stop offset="1" stop-color="#F29A8E"/></linearGradient>
<radialGradient id="glowB" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE7F0" stop-opacity=".9"/><stop offset="1" stop-color="#FF9FC4" stop-opacity="0"/></radialGradient>
<radialGradient id="bulb" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF6C8"/><stop offset=".4" stop-color="#FFD36B" stop-opacity=".8"/><stop offset="1" stop-color="#FFB84A" stop-opacity="0"/></radialGradient>
<linearGradient id="hillB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A3A72"/><stop offset="1" stop-color="#4A2150"/></linearGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#skyB)"/>'
    for i in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 470)
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(.6, 1.8):.1f}" fill="#FFFFFF" opacity="{rnd.uniform(.4, .9):.2f}"/>'
    for i in range(6): b += sparkle(rnd.uniform(30, 580), rnd.uniform(60, 420), rnd.uniform(.35, .6), '#FFF3C4')
    # heart moon
    b += f'<circle cx="470" cy="380" r="150" fill="url(#glowB)"/>' + heart(470, 368, 2.4, '#FFE3EC', r=6, sw=0, shine=False)
    b += G(470, 368, 2.4, 6, '<path d="M-18,4 q4,-6 9,-3 M6,14 q5,-4 8,1 M-4,-2 q3,-3 5,0" fill="none" stroke="#F5BCD0" stroke-width="2.2" stroke-linecap="round"/>')
    # town silhouette with glowing heart windows
    b += '<path d="M0,560 L0,505 L40,505 L40,470 L62,450 L84,470 L84,520 L120,520 L120,480 L150,456 L180,480 L180,530 L612,530 L612,560Z" fill="#3B1C4A"/>'
    b += '<path d="M430,530 L430,488 L462,462 L494,488 L494,515 L530,515 L530,470 L560,448 L590,470 L590,520 L612,520 L612,560 L430,560Z" fill="#3B1C4A"/>'
    for wx, wy in ((52, 482), (140, 496), (162, 496), (450, 500), (472, 500), (548, 486), (572, 486), (24, 520)):
        b += f'<rect x="{wx - 7}" y="{wy - 9}" width="14" height="16" rx="2" fill="#FFCF6B"/>' + flat_heart(wx, wy - 3, .17, '#F0566F')
    # hills
    b += '<path d="M0,580 Q150,520 300,555 Q450,590 612,540 L612,792 L0,792Z" fill="url(#hillB)"/>'
    b += '<path d="M0,650 Q200,600 380,630 Q520,652 612,620 L612,792 L0,792Z" fill="#3E1A45"/>'
    # string lights swooping
    for (x1, y1, x2, y2, sag) in ((-10, 360, 330, 300, 40), (300, 300, 622, 410, 40)):
        b += f'<path d="M{x1},{y1} Q{(x1 + x2) / 2},{(y1 + y2) / 2 + sag * 2} {x2},{y2}" fill="none" stroke="#2A1235" stroke-width="2"/>'
        for i in range(1, 9):
            t = i / 9; xx = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * (x1 + x2) / 2 + t * t * x2; yy = (1 - t) ** 2 * y1 + 2 * t * (1 - t) * ((y1 + y2) / 2 + sag * 2) + t * t * y2
            b += f'<circle cx="{xx:.0f}" cy="{yy + 8:.0f}" r="18" fill="url(#bulb)"/>' + flat_heart(xx, yy + 4, .26, ['#FFD36B', '#FF8FAE', '#FFF1B0'][i % 3])
    # flying valentines swirl (like a flock)
    pts = [(80, 600), (150, 520), (240, 470), (330, 450), (400, 470), (430, 520)]
    for i, (ex, ey) in enumerate(((70, 470), (128, 430), (200, 410), (275, 425), (338, 402), (395, 430), (300, 490))):
        b += envelope(ex, ey, 34 + (i % 3) * 6, (i * 17) % 40 - 20, ['#FFF4E6', '#FFE0EA', '#FFF0C8'][i % 3], [RED, ROSE, PLUM][i % 3])
        b += f'<path d="M{ex - 24},{ey + 10} q-14,6 -26,2" fill="none" stroke="#FFFFFF" stroke-width="2" opacity=".5" stroke-dasharray="3 5"/>'
    # mailbox (hero prop) bursting with cards
    b += shadow(470, 690, 70, 12, .4, '#1A0A20')
    b += (f'<rect x="462" y="600" width="16" height="92" fill="#7A4A3A" {L(3)}/>'
          f'<path d="M408,520 h104 a32,32 0 0 1 32,32 v56 h-168 v-56 a32,32 0 0 1 32,-32Z" fill="{RED}" {L(4)}/>'
          f'<path d="M376,560 h168" stroke="#B8243C" stroke-width="3"/>'
          f'<path d="M376,606 l-58,22 l0,-44 l58,-28Z" fill="#B8243C" {L(3.5)}/><ellipse cx="380" cy="580" rx="8" ry="26" fill="#3A0E1F"/>'
          f'<path d="M538,560 l0,-56 l34,12 l-34,12" fill="{GOLD}" {L(3)}/>'
          + flat_heart(460, 566, .55, '#FFE3EC'))
    for i, (ex, ey, er) in enumerate(((360, 548, -30), (348, 520, -8), (372, 500, 20), (340, 495, -40))):
        b += envelope(ex, ey, 40, er, ['#FFF4E6', '#FFE0EA', '#FFF0C8', '#E6F7EF'][i], [RED, ROSE, PLUM, RED][i])
    b += lovebug(95, 372, .72, -10, wings=True) + envelope(140, 392, 36, 12, '#FFF4E6', RED)
    b += f'<path d="M60,330 q30,-20 50,4 q20,24 40,-6" fill="none" stroke="#FFFFFF" stroke-width="2.5" opacity=".6" stroke-dasharray="4 6"/>'
    # Bibo jumping to catch a card, Mimi reading one
    b += shadow(200, 708, 60, 9, .35, '#1A0A20')
    b += char('bibo', 'happy', 'none', 'jump', 205, 676, 150)
    b += envelope(250, 560, 44, 18, '#FFF4E6', RED)
    b += shadow(330, 726, 58, 9, .35, '#1A0A20')
    b += char('mimi', 'happy', 'none', 'wave', 322, 726, 140, flip=True)
    # foreground: fence with heart cutouts + lanterns + glowing tulips
    for i in range(14):
        fx = -10 + i * 48
        b += f'<path d="M{fx},792 L{fx},{742 - (i % 2) * 8} L{fx + 14},{728 - (i % 2) * 8} L{fx + 28},{742 - (i % 2) * 8} L{fx + 28},792Z" fill="#F4D7E2" {L(2.5)}/>' + flat_heart(fx + 14, 752 - (i % 2) * 8, .2, '#C45A7C')
    b += f'<rect x="-10" y="762" width="632" height="10" fill="#F4D7E2" {L(2.5)}/>'
    for tx, th, tc in ((40, 110, '#FF8FAE'), (575, 120, '#FFD36B'), (600, 90, '#FF8FAE')):
        b += tulip(tx, 800, th, tc, 1, 0, '#4FA27A')
    # title: a big envelope card at top with wax heart seal
    b += shadow(306, 210, 250, 30, .45, '#12061A')
    b += f'<rect x="44" y="40" width="524" height="260" rx="14" fill="#FFF4E8" {L(4)}/>'
    b += f'<rect x="56" y="52" width="500" height="236" rx="8" fill="none" stroke="#E8394F" stroke-width="2.5" stroke-dasharray="10 7"/>'
    for i in range(10): b += flat_heart(64 + i * 54, 60, .16, [RED, PINK][i % 2])
    b += brand_tab(306, 88, PLUM)
    b += label('Bibo and Mimi:', 306, 128, 28, PLUM, 'Archivo Black')
    b += bouncy('LOVE BUG', 306, 206, 82, [RED, '#C8264A'], ow=10, track=2, amp=4, seed=9)
    b += label("Valentine's Day!", 306, 256, 40, ROSE, 'Archivo Black', extra=f'stroke="{INK}" stroke-width="6" paint-order="stroke" stroke-linejoin="round"')
    b += label('Trace · Count · Find · Color · Make Cards', 306, 284, 14, '#7A4A62', 'Poppins')
    b += G(530, 290, 1, 0, f'<circle r="40" fill="{RED}" {L(4)}/><circle r="30" fill="none" stroke="#B8243C" stroke-width="3"/>' + label('AGES', 0, -4, 13, '#FFFFFF', 'Archivo Black') + label('3-5', 0, 26, 28, '#FFFFFF', 'Archivo Black'))
    return b + TEXTURE, d

# ------------------------------------------------------------ C: Tiny Monsters on the Craft Table (top-down, mint gingham)
def concept_c():
    rnd = random.Random(21)
    d = '''<pattern id="ging" width="36" height="36" patternUnits="userSpaceOnUse" patternTransform="rotate(-6)"><rect width="36" height="36" fill="#E9F8F1"/><rect width="18" height="36" fill="#BFE9D6" opacity=".7"/><rect width="36" height="18" fill="#BFE9D6" opacity=".7"/></pattern>
<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="7" cy="7" r="2.2" fill="#FFD3DD"/></pattern>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#ging)"/>'
    # scattered craft objects (background layer)
    def crayon(x, y, r, col, s=1):
        return G(x, y, s, r, f'<rect x="-60" y="-11" width="104" height="22" rx="5" fill="{col}" {L(3)}/><path d="M44,-11 L66,0 L44,11Z" fill="{col}" {L(3)}/><rect x="-36" y="-11" width="10" height="22" fill="#FFFFFF" opacity=".55"/><rect x="18" y="-11" width="10" height="22" fill="#FFFFFF" opacity=".55"/>')
    def cookie(x, y, s=1, icing=PINK):
        return G(x, y, s, 0, f'<path d="{HEART}" transform="scale(1.9)" fill="#E2A766" {L(2)}/><path d="{HEART}" transform="scale(1.55) translate(0,1)" fill="{icing}"/>'
                 + ''.join(f'<rect x="{rnd.uniform(-30, 26):.0f}" y="{rnd.uniform(-20, 30):.0f}" width="6" height="2.5" rx="1" fill="{c}" transform="rotate({rnd.randint(0, 180)})"/>' for c in ('#FFFFFF', GOLD, '#7FD1B0', '#FFFFFF', '#6FAEE0', GOLD)))
    b += crayon(80, 70, 30, RED) + crayon(120, 100, 40, PINK) + crayon(560, 640, -50, '#9B7FE0') + crayon(520, 690, -30, GOLD)
    b += crayon(70, 720, -20, '#7FD1B0') + crayon(110, 760, -12, '#6FAEE0')
    # plate of heart cookies (top right)
    b += shadow(540, 120, 80, 70, .18, '#2D6650') + f'<circle cx="530" cy="110" r="88" fill="#FFFFFF" {L(3.5)}/><circle cx="530" cy="110" r="70" fill="none" stroke="#FFD3DD" stroke-width="3"/>'
    b += cookie(500, 90, .9) + cookie(560, 100, .8, '#FFFFFF') + cookie(520, 150, .75, RED)
    # paint palette & brush bottom left / scissors right
    b += G(560, 520, 1, 20, f'<path d="M-46,-30 Q10,-62 50,-20 Q70,20 30,40 Q0,52 -10,30 Q-20,14 -40,20 Q-70,10 -46,-30Z" fill="#F4E1C6" {L(3)}/>'
           + ''.join(f'<circle cx="{px}" cy="{py}" r="10" fill="{pc}" {L(2)}/>' for px, py, pc in ((-24, -20, RED), (4, -30, PINK), (32, -14, GOLD), (36, 18, '#7FD1B0'))))
    b += G(64, 520, 1, -30, f'<path d="M-30,-4 L44,-16 L48,-12 L-26,4Z" fill="#E1E7EC" {L(2.5)}/><path d="M-30,4 L44,16 L48,12 L-26,-4Z" fill="#C9D3DC" {L(2.5)}/><circle cx="-30" cy="0" r="3" fill="{INK}"/><ellipse cx="-50" cy="-14" rx="16" ry="12" fill="none" stroke="{ROSE}" stroke-width="7"/><ellipse cx="-50" cy="14" rx="16" ry="12" fill="none" stroke="{ROSE}" stroke-width="7"/>')
    # glitter spill + confetti hearts + candy hearts
    for i in range(70):
        x, y = 40 + rnd.uniform(0, 140) + rnd.uniform(-20, 20), 580 + rnd.uniform(0, 80)
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(.8, 2.4):.1f}" fill="{rnd.choice([GOLD, "#FFFFFF", PINK])}"/>'
    for i in range(18):
        b += flat_heart(rnd.uniform(20, 590), rnd.choice([rnd.uniform(330, 380), rnd.uniform(600, 780)]), rnd.uniform(.25, .4), rnd.choice([RED, PINK, GOLD, '#9B7FE0', '#6FAEE0']), rnd.uniform(-40, 40))
    for cx, cy, w, col, r in ((470, 740, 'LOVE', '#FFD3DD', 12), (420, 770, 'HUG ME', '#CFF2E2', -8), (500, 784, 'PAL', '#FFF0B3', 18), (360, 785, 'BFF', '#E2D6FF', -14)):
        b += candy(cx, cy, w, col, r, .6)
    # hero: the giant valentine card being made = title card (doily lace edge)
    b += shadow(306, 250, 245, 150, .22, '#2D6650')
    lace = ''.join(f'<circle cx="{306 + 236 * math.cos(a):.1f}" cy="{218 + 150 * math.sin(a):.1f}" r="14" fill="#FFFFFF" {L(2)}/>' for a in [i * math.pi / 26 for i in range(52)])
    b += lace + f'<ellipse cx="306" cy="218" rx="236" ry="150" fill="#FFFFFF" {L(2)}/>'
    b += ''.join(f'<circle cx="{306 + 222 * math.cos(a):.1f}" cy="{218 + 136 * math.sin(a):.1f}" r="3" fill="#F3C7D3"/>' for a in [i * math.pi / 26 + .06 for i in range(52)])
    b += G(306, 210, 1, -2, f'<path d="M-200,-110 L200,-110 L200,120 L-200,120Z" fill="{RED}" {L(4)} transform="scale(.96)"/>'
           f'<rect x="-192" y="-106" width="384" height="226" fill="url(#dots)" opacity=".35"/>')
    b += brand_tab(306, 112, CREAM, RED)
    b += label('Bibo and Mimi:', 306, 150, 27, CREAM, 'Archivo Black')
    b += bouncy('LOVE BUG', 306, 226, 64, ['#FFFFFF', '#FFE3EC'], outline=INK, ow=10, track=2, amp=4, rot=6, seed=2)
    b += label("Valentine's Day!", 306, 278, 37, GOLD, 'Archivo Black', extra=f'stroke="{INK}" stroke-width="7" paint-order="stroke" stroke-linejoin="round"')
    b += label('Trace · Count · Find · Color · Make Cards', 306, 310, 13.5, '#FFE3EC', 'Poppins')
    # glue bottle + heart stickers sheet midground
    b += G(462, 430, 1, 12, f'<rect x="-22" y="-40" width="44" height="76" rx="10" fill="#FFFFFF" {L(3)}/><path d="M-12,-40 L12,-40 L4,-62 L-4,-62Z" fill="{ROSE}" {L(3)}/><rect x="-18" y="-14" width="36" height="26" rx="4" fill="{GOLD}" {L(2)}/>' + label('GLUE', 0, 4, 10, INK, 'Archivo Black'))
    b += G(140, 420, 1, -10, f'<rect x="-50" y="-40" width="100" height="80" rx="8" fill="#FFFFFF" {L(3)}/>' + ''.join(heart(-30 + (i % 3) * 30, -18 + (i // 3) * 30, .42, [RED, PINK, GOLD, '#9B7FE0', '#6FAEE0', ROSE][i], sw=2) for i in range(6)))
    # characters stand on the table among giant supplies (tiny-monster scale)
    b += shadow(225, 672, 72, 18, .25, '#2D6650') + char('bibo', 'happy', 'chef', 'cheer', 225, 668, 200)
    b += shadow(392, 668, 64, 16, .25, '#2D6650') + char('mimi', 'happy', 'none', 'wave', 392, 664, 185, flip=True)
    b += G(306, 560, 1, 4, f'<rect x="-44" y="-30" width="88" height="62" rx="4" fill="#FFF4E6" {L(3)}/>' + heart(0, -4, .8, RED, sw=3) + f'<path d="{HEART}" transform="translate(0,-4) scale(1.15)" fill="none" stroke="{ROSE}" stroke-width="2" stroke-dasharray="3 4"/>')
    b += lovebug(500, 330, .7, 8) + f'<path d="M420,360 q20,12 40,0 q20,-12 40,0" fill="none" stroke="{INK}" stroke-width="2" opacity=".35" stroke-dasharray="2 6"/>'
    # foreground: big pink crayon line drawing a heart trail + pencil
    b += f'<path d="M150,700 C210,740 300,700 330,735 C360,770 420,740 450,712" fill="none" stroke="{ROSE}" stroke-width="7" stroke-linecap="round" opacity=".85" stroke-dasharray="1 13"/>'
    b += crayon(300, 770, -8, RED, 1.25)
    b += G(548, 420, 1, 0, f'<circle r="50" fill="{GOLD}" {L(4)}/><circle r="40" fill="none" stroke="#E3A82E" stroke-width="3" stroke-dasharray="4 5"/>' + label('AGES', 0, -6, 13, INK, 'Archivo Black') + label('3-5', 0, 28, 32, RED, 'Archivo Black', extra=f'stroke="{INK}" stroke-width="2.5" paint-order="stroke"'))
    return b + TEXTURE, d

if __name__ == '__main__':
    for k, fn in (('A', concept_a), ('B', concept_b), ('C', concept_c)):
        body, d = fn(); print(render(body, f'{OUT}/concept_{k}.png', d))
