"""Bibo and Mimi: My Body Belongs to Me! - 72 pages, gentle body-safety activity book (ages 3-5).
Aligned with common body-safety teaching (swimsuit/underwear rule, ask first, safe vs uh-oh feelings,
surprises vs secrets, No-Go-Tell, a 5-person safety network). Nothing frightening is ever drawn."""
import sys, math, random
sys.path.insert(0, '/home/claude/bibo/books3'); sys.path.insert(0, '/home/claude/bibo/book_mazes')
from kit import *
import pics
from build import grid_maze, solve, draw_grid
from covers import hand as hand5
OUT = '/home/claude/bibo/books3/b3'
random.seed(20261217)
RED = '#F0556B'; OK = '#6DBE6A'

# ---------------- little drawings ----------------
def heart(cx, cy, s=1, col=LPINK): return f'<path transform="translate({cx},{cy}) scale({s})" d="M0,30 C-50,-5 -40,-45 -12,-40 C-4,-39 0,-32 0,-26 C0,-32 4,-39 12,-40 C40,-45 50,-5 0,30 Z" fill="{col}" stroke="{INK}" stroke-width="{3 / s:.2f}" stroke-linejoin="round"/>'
def star(cx, cy, r=14, fill='#FFFFFF'):
    pts = ' '.join(f'{cx + (r if i % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + i * math.pi / 5):.1f},{cy + (r if i % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + i * math.pi / 5):.1f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{fill}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
def stop_sign(cx, cy, r=34, txt='STOP'):
    pts = ' '.join(f'{cx + r * math.cos(math.pi / 8 + i * math.pi / 4):.1f},{cy + r * math.sin(math.pi / 8 + i * math.pi / 4):.1f}' for i in range(8))
    return f'<polygon points="{pts}" fill="{RED}" stroke="{INK}" stroke-width="3"/>' + T(cx, cy + r * .22, txt, r * .55, fill='#FFFFFF')
def check(cx, cy, r=22): return circ(cx, cy, r, OK) + f'<path d="M{cx - r * .45},{cy} l{r * .3},{r * .32} l{r * .55},{-r * .6}" fill="none" stroke="#FFFFFF" stroke-width="{r * .22:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
def gift(cx, cy, s=1): return (f'<g transform="translate({cx},{cy}) scale({s})"><rect x="-34" y="-18" width="68" height="50" rx="5" fill="{LPINK}" stroke="{INK}" stroke-width="3"/><rect x="-38" y="-30" width="76" height="16" rx="4" fill="#F7A8C4" stroke="{INK}" stroke-width="3"/>'
                               f'<rect x="-7" y="-30" width="14" height="62" fill="{YEL}" stroke="{INK}" stroke-width="2.5"/><path d="M0,-30 q-24,-26 -26,-6 q8,8 26,6 q18,2 26,-6 q-2,-20 -26,6" fill="{YEL}" stroke="{INK}" stroke-width="2.5"/></g>')
def talk(cx, cy, s=1, col='#FFFFFF', txt='...'): return f'<g transform="translate({cx},{cy}) scale({s})"><path d="M-34,-24 h68 a10,10 0 0 1 10,10 v30 a10,10 0 0 1 -10,10 h-40 l-16,14 l2,-14 h-14 a10,10 0 0 1 -10,-10 v-30 a10,10 0 0 1 10,-10 Z" fill="{col}" stroke="{INK}" stroke-width="3"/>' + T(0, 8, txt, 18) + '</g>'
HELP = {'mom': ('#F28DA6', 'Mom'), 'dad': ('#6FAEE0', 'Dad'), 'grandma': ('#9B7FE0', 'Grandma'), 'grandpa': ('#B27A4A', 'Grandpa'),
        'teacher': ('#6DBE6A', 'Teacher'), 'doctor': ('#FFFFFF', 'Doctor'), 'police': ('#2F5D9E', 'Police'), 'aunt': ('#FF9B4A', 'Aunt')}
def helper(kind, cx, by, h=130):
    """friendly grown-up figure (simple, round, no detail): bean body + round head"""
    col, lab = HELP[kind]; s = h / 130
    hair = {'mom': f'<path d="M-24,-96 Q-30,-130 0,-130 Q30,-130 24,-96 Q34,-80 26,-70 L22,-96 Q0,-110 -22,-96 L-26,-70 Q-34,-80 -24,-96 Z" fill="#6B4A3A"/>',
            'dad': f'<path d="M-22,-104 Q0,-128 22,-104 Q12,-112 0,-110 Q-12,-112 -22,-104 Z" fill="#3B2E30"/>',
            'grandma': f'<circle cx="0" cy="-128" r="12" fill="#D8D2DC" stroke="{INK}" stroke-width="2"/><path d="M-24,-100 Q0,-130 24,-100 Q10,-108 0,-108 Q-10,-108 -24,-100 Z" fill="#D8D2DC"/><circle cx="-8" cy="-96" r="6" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="8" cy="-96" r="6" fill="none" stroke="{INK}" stroke-width="2"/>',
            'grandpa': f'<path d="M-24,-96 Q-26,-116 -14,-118 M24,-96 Q26,-116 14,-118" stroke="#D8D2DC" stroke-width="6" fill="none"/><circle cx="-8" cy="-96" r="6" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="8" cy="-96" r="6" fill="none" stroke="{INK}" stroke-width="2"/>',
            'teacher': f'<path d="M-24,-98 Q0,-132 24,-98 Q26,-80 18,-76 Q20,-100 0,-108 Q-20,-100 -18,-76 Q-26,-80 -24,-98 Z" fill="#8B5A2B"/>',
            'doctor': f'<path d="M-22,-104 Q0,-128 22,-104 Q12,-112 0,-110 Q-12,-112 -22,-104 Z" fill="#6B4A3A"/>',
            'police': f'<path d="M-28,-108 L28,-108 L22,-124 L-22,-124 Z" fill="#2F5D9E" stroke="{INK}" stroke-width="2.5"/><rect x="-30" y="-110" width="60" height="7" rx="3" fill="#1F3F70"/><circle cx="0" cy="-116" r="4" fill="#FFD23F"/>',
            'aunt': f'<path d="M-24,-98 Q0,-134 24,-98 L28,-60 Q18,-66 20,-96 Q0,-108 -20,-96 Q-18,-66 -28,-60 Z" fill="#C9763A"/>'}[kind]
    extra = {'doctor': f'<path d="M-14,-52 q0,26 14,26 q14,0 14,-26" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="-24" r="6" fill="#9AA8B6" stroke="{INK}" stroke-width="2"/>',
             'police': f'<path d="M14,-40 l8,-6 l8,6 l-2,10 l-12,0 Z" fill="#FFD23F" stroke="{INK}" stroke-width="2"/>',
             'teacher': f'<rect x="10" y="-40" width="22" height="28" rx="2" fill="{YEL}" stroke="{INK}" stroke-width="2"/>'}.get(kind, '')
    body = (f'<path d="M-36,0 Q-40,-60 -22,-66 L22,-66 Q40,-60 36,0 Z" fill="{col}" stroke="{INK}" stroke-width="3"/>' + extra
            + f'<circle cx="0" cy="-96" r="26" fill="#FFE0C2" stroke="{INK}" stroke-width="3"/>' + hair
            + f'<circle cx="-8" cy="-96" r="3" fill="{INK}"/><circle cx="8" cy="-96" r="3" fill="{INK}"/><path d="M-8,-84 q8,7 16,0" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
            + f'<circle cx="-16" cy="-88" r="4" fill="#F7A8C4"/><circle cx="16" cy="-88" r="4" fill="#F7A8C4"/>')
    return f'<g transform="translate({cx},{by}) scale({s:.3f})">{body}</g>'
def body_outline(cx, cy, h=300, suit=None, fill='#FFFFFF'):
    """friendly gingerbread-style body; suit: None | 'one' | 'trunks' (dashed area to color)"""
    s = h / 300
    p = ('M0,-150 C26,-150 40,-132 40,-110 C40,-92 30,-80 18,-76 L18,-66 C40,-64 76,-56 96,-40 C108,-30 104,-14 90,-16 L40,-30 L42,40 '
         'L56,132 C60,148 34,152 30,138 L8,60 L-8,60 L-30,138 C-34,152 -60,148 -56,132 L-42,40 L-40,-30 L-90,-16 C-104,-14 -108,-30 -96,-40 C-76,-56 -40,-64 -18,-66 L-18,-76 C-30,-80 -40,-92 -40,-110 C-40,-132 -26,-150 0,-150 Z')
    o = f'<g transform="translate({cx},{cy}) scale({s:.3f})"><path d="{p}" fill="{fill}" stroke="{INK}" stroke-width="{3.5 / s:.2f}" stroke-linejoin="round"/>'
    o += f'<circle cx="-12" cy="-112" r="4" fill="{INK}"/><circle cx="12" cy="-112" r="4" fill="{INK}"/><path d="M-12,-96 q12,10 24,0" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    if suit == 'one': o += f'<path d="M-40,-30 L-28,-58 L-14,-30 L14,-30 L28,-58 L40,-30 L42,40 L30,70 L-30,70 L-42,40 Z" fill="none" stroke="{GREY}" stroke-width="{3 / s:.2f}" stroke-dasharray="8 6"/>'
    if suit == 'trunks': o += f'<path d="M-42,22 L42,22 L44,46 L46,76 L10,76 L0,58 L-10,76 L-46,76 L-44,46 Z" fill="none" stroke="{GREY}" stroke-width="{3 / s:.2f}" stroke-dasharray="8 6"/>'
    return o + '</g>'
def trace_words(cx, y, text, size, col='#E6DEE2'):
    return (f'<text x="{cx}" y="{y}" text-anchor="middle" font-family="Poppins" font-weight="bold" font-size="{size}" fill="{col}" '
            f'stroke="#D2C8CD" stroke-width="1.2" stroke-dasharray="3 3">{text}</text>')
def twochars(cx, by, h, bm='happy', mm='happy', bo='none', mo='none', bp='stand', mp='stand', gap=60, mid=''):
    return char('bibo', bm, bo, bp, cx - gap, by, h) + char('mimi', mm, mo, mp, cx + gap, by, h * .9, flip=True) + mid

# ---------------- templates ----------------
def cards(pg, items, cols=3, mode=None, ch_=180, top=20):
    """items: (draw(cx,cy) -> svg, caption). mode: star | circle | check | None"""
    ax, ay, aw, ah = area(pg); rows = math.ceil(len(items) / cols); cw_ = (aw - 10 * (cols - 1)) / cols
    b = ''
    for i, (fn, cap) in enumerate(items):
        x = ax + (i % cols) * (cw_ + 10); y = ay + top + (i // cols) * (ch_ + 12)
        b += box(x, y, cw_, ch_, '#FFFFFF', '#E4D9CC', 3, 18) + fn(x + cw_ / 2, y + ch_ / 2 - 12)
        for j, l in enumerate(wrap(cap, int(cw_ / 7.6))): b += T(x + cw_ / 2, y + ch_ - 16 - (len(wrap(cap, int(cw_ / 7.6))) - 1 - j) * 15, l, 13)
        if mode == 'star': b += star(x + 24, y + 24, 15)
        if mode == 'circle': b += blank_circle(x + 24, y + 24, 15)
    return b
def truefalse(pg, rows):
    ax, ay, aw, ah = area(pg); rh = 96
    b = T(ax + aw / 2, ay + 10, 'Color the thumbs: up for YES, down for NO.', 15, fill=GREY, font='Comic Relief')
    for i, (txt, fn) in enumerate(rows):
        y = ay + 26 + i * (rh + 8)
        b += box(ax + 4, y, aw - 8, rh, '#FFFDF6', '#EFE4D6', 2.5, 18) + fn(ax + 56, y + rh / 2)
        for j, l in enumerate(wrap(txt, 30)): b += T(ax + 112, y + rh / 2 - (len(wrap(txt, 30)) - 1) * 9 + j * 19 + 6, l, 16, anchor='start')
        for k, up in enumerate((True, False)):
            xx = ax + aw - 120 + k * 64
            b += circ(xx, y + rh / 2, 26, '#FFFFFF', INK, 2.5) + thumb(xx, y + rh / 2, up)
    return b
def thumb(cx, cy, up=True):
    t = f'<path d="M-12,2 L-12,16 L10,16 Q16,16 16,10 L18,-2 Q18,-8 12,-8 L2,-8 L4,-18 Q4,-24 -2,-22 L-8,-6 Z M-20,2 L-14,2 L-14,16 L-20,16 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    return f'<g transform="translate({cx},{cy}) {"" if up else "rotate(180)"}">{t}</g>'
def lines_sort(pg, items, targets):
    """items left (draw, caption); targets right (draw, label). draw lines."""
    ax, ay, aw, ah = area(pg); n = len(items); rh = min(104, (470 - 20) / n - 6)
    b = ''
    for i, (fn, cap) in enumerate(items):
        y = ay + 24 + i * (rh + 6)
        b += box(ax + 4, y, 300, rh, '#FFFFFF', '#E4D9CC', 2.5, 16) + f'<g transform="translate({ax + 56},{y + rh / 2}) scale(1.35) translate({-(ax + 56)},{-(y + rh / 2)})">' + fn(ax + 56, y + rh / 2) + '</g>'
        for j, l in enumerate(wrap(cap, 20)): b += T(ax + 112, y + rh / 2 - (len(wrap(cap, 20)) - 1) * 9 + j * 18 + 6, l, 15, anchor='start')
        b += dot(ax + 318, y + rh / 2)
    th = (24 + n * (rh + 6)) / len(targets)
    for k, (fn, lab, col) in enumerate(targets):
        y = ay + 24 + k * th + 10
        b += box(ax + aw - 150, y, 146, th - 20, tint(col), col, 4, 20) + fn(ax + aw - 77, y + (th - 20) / 2 - 14) + T(ax + aw - 77, y + th - 36, lab, 18, fill=INK)
        b += dot(ax + aw - 164, y + (th - 20) / 2)
    return b
def tint(hexc, a=.18):
    r, g, b_ = int(hexc[1:3], 16), int(hexc[3:5], 16), int(hexc[5:7], 16)
    return '#%02X%02X%02X' % tuple(int(255 - (255 - c) * a) for c in (r, g, b_))
def comic(pg, panels, h=215):
    """panels: list of (svg_fn(x,y,w,h), caption)"""
    ax, ay, aw, ah = area(pg); n = len(panels); cols = 2 if n == 4 else n; rows = math.ceil(n / cols)
    pw = (aw - 10 * (cols - 1)) / cols; ph = h if rows > 1 else 300
    b = ''
    for i, (fn, cap) in enumerate(panels):
        x = ax + (i % cols) * (pw + 10); y = ay + 10 + (i // cols) * (ph + 12)
        b += box(x, y, pw, ph, '#FFFDF6', '#E4D9CC', 3, 18) + fn(x, y, pw, ph) + num_circle(x + 20, y + 20, i + 1, 13, [BLUE, YEL, LPINK, GREEN][i % 4], '#FFFFFF')
        if cap: b += T(x + pw / 2, y + ph - 14, cap, 13.5, fill=GREY)
    return b
def drawbox(pg, prompt=None, h=440, extra=''):
    ax, ay, aw, ah = area(pg)
    b = box(ax + 10, ay + 10, aw - 20, h, '#FFFDF6', '#C9BFB3', 3, 22, '9 7')
    if prompt: b += T(ax + aw / 2, ay + 40, prompt, 15, fill='#B9AEB2', font='Comic Relief')
    return b + extra
def simple_maze(pg, start_fn, end_fn, cols=6, rows=5, col='#F3EEFB'):
    ax, ay, aw, ah = area(pg)
    for _ in range(300):
        o = grid_maze(cols, rows)
        if 3 <= sum(1 for r in o for c in r if len(c) == 1) <= 8: break
    mw, mh = aw - 120, 360; mx, my = ax + 60, ay + 70
    b = draw_grid(o, cols, rows, mx, my, mw, mh, col, 9)
    b += start_fn(mx + mw / cols / 2, my - 10) + end_fn(mx + mw - mw / cols / 2, my + mh + 8)
    return b

SEC = {1: ('My Amazing Body', BLUE), 2: ('My Feelings', YEL), 3: ('Ask First', LPINK), 4: ('Private Parts', TEAL),
       5: ('Safe &amp; Uh-Oh', ORNG), 6: ('Surprises &amp; Secrets', PURP), 7: ('No, Go, Tell', RED), 8: ('My Helpers', GREEN)}
def C(who, mood, outfit='none', pose='stand', h=80, flip=False): return lambda x, y: char(who, mood, outfit, pose, x, y + h * .55, h, flip)
def pic(k, i, s=.85): return lambda x, y: pics.SEQ[k][1][i](x, y, s)
def page(pg, ch, title, line, body, tip, bm='happy', mm='happy', say=None, bo='none', mo='none', bp='stand', mp='stand'):
    sec, col = SEC[ch]
    return header(pg, sec, col, title, line) + body + footer(pg, tip, bm, mm, bo, mo, say, bp, mp)

def build():
    B_ = []
    B_.append(title_page(1, ['My Body', 'Belongs to Me!'], 'A Gentle Body Safety Activity Book', LPINK, extra=heart(306, 422, 1.2)))
    B_.append(guide_page(2, 'Grown-ups: please read first', [
        ('Why this book', 'Simple, repeated body-safety messages help young children understand that their body belongs to them and that they can always tell a trusted grown-up.'),
        ('Go gently', 'Do one or two pages at a time, in a calm and happy moment. Nothing in this book is scary. Follow your child\'s lead and keep it light.'),
        ('Use real names', 'The book says "private parts" (the parts covered by a swimsuit). Experts recommend also teaching the correct names for private parts at home.'),
        ('The key messages', 'My body belongs to me. Ask first. Private parts are private. No secrets that feel bad. No, Go, Tell. I have 5 helpers I can always tell.'),
        ('If your child tells you something', 'Stay calm, believe them, thank them for telling, and get help. See the grown-up page near the end of this book.')],
        'This book starts conversations. Keep talking about these ideas often!', LPINK))
    pg = 3
    def add(*a, **k):
        nonlocal pg; B_.append(page(pg, *a, **k)); pg += 1
    ax, ay, aw, ah = area(3)
    # ===== Chapter 1: My Amazing Body (p3-12)
    rows = [(C('bibo', 'excited', pose='jump', h=60), 'jump!'), (C('mimi', 'happy', pose='wave', h=56), 'wave!'), (C('bibo', 'proud', pose='cheer', h=60), 'cheer!'), (C('mimi', 'calm', pose='walk', h=56), 'walk!')]
    add(1, 'My body can do so many things!', 'Draw a line to the body part that helps.', lines_sort(pg, rows, [(lambda x, y: '', 'legs', BLUE), (lambda x, y: '', 'hands', YEL), (lambda x, y: '', 'arms', LPINK), (lambda x, y: '', 'feet', GREEN)]),
        'Answers: jump = legs, wave = hands, cheer = arms, walk = feet. Any sensible answer is great!', 'excited', 'happy', 'Wiggle!')
    b = body_outline(ax + aw / 2, ay + 230, 400)
    for lab, (x, y), (tx, ty) in (('head', (0, -150), (-150, -150)), ('arm', (-80, -40), (-180, -60)), ('hand', (95, -20), (170, -70)), ('tummy', (0, 10), (170, 30)), ('leg', (-40, 120), (-170, 110)), ('foot', (40, 180), (160, 180))):
        b += f'<line x1="{ax + aw / 2 + x}" y1="{ay + 230 + y}" x2="{ax + aw / 2 + tx}" y2="{ay + 230 + ty}" stroke="#C9BFB3" stroke-width="2.5"/>' + box(ax + aw / 2 + tx - 52, ay + 230 + ty - 18, 104, 36, '#FFFFFF', '#E4D9CC', 2.5, 18) + trace_words(ax + aw / 2 + tx, ay + 230 + ty + 9, lab, 24)
    add(1, 'Point and say: my body parts!', 'Trace each word with a crayon.', b, 'Point to each part on your own body too. Make it a game: "Touch your nose!"', 'happy', 'excited', 'Head!')
    b = hand5(ax + aw / 4, ay + 200, 1.15, labels=['1', '2', '3', '4', '5']) + f'<g transform="translate({ax + 3 * aw / 4},0) scale(-1,1) translate({-(ax + 3 * aw / 4)},0)">' + hand5(ax + 3 * aw / 4, ay + 200, 1.15) + '</g>'
    for j, (fx, fy) in enumerate(((-58, -20), (-30, -88), (0, -100), (30, -90), (56, -64))):
        xx = ax + 3 * aw / 4 - fx * 1.15; yy = ay + 200 + (fy + 10) * 1.15
        b += circ(xx, yy, 13, '#FFFFFF', INK, 2) + T(xx, yy + 5, str(10 - j), 13)
    b += box(ax + 10, ay + 330, aw - 20, 110, '#FFF8EC', '#EFE4D6', 2.5, 18) + T(ax + aw / 2, ay + 365, 'I have 10 fingers and 10 toes!', 18) + trace_words(ax + aw / 2, ay + 420, '10', 52)
    add(1, 'Count my fingers!', 'Count each finger. Then wiggle them!', b, 'Count fingers and toes together at bath time. Bodies are amazing!', 'surprised', 'happy', '1, 2, 3...')
    add(1, 'Trace your hand!', 'Put your hand here and trace around it.', drawbox(pg, 'put your hand here', 440, P.sparkle(ax + aw - 40, ay + 40, 12)),
        'Help trace around your child\'s hand. Then decorate the fingers together!', 'happy', 'excited', 'High five!', bp='wave')
    b = f'<ellipse cx="{ax + aw / 2}" cy="{ay + 225}" rx="190" ry="215" fill="#FFFDF6" stroke="#C98A3E" stroke-width="16"/>' + f'<ellipse cx="{ax + aw / 2}" cy="{ay + 225}" rx="170" ry="195" fill="none" stroke="#F3E3C7" stroke-width="4"/>'
    add(1, 'Draw yourself!', 'Look in a mirror. What do you see?', b, 'Name the parts as they draw: eyes, nose, mouth, hair. Every face is special.', 'silly', 'happy', 'Cute!')
    add(1, 'My body is strong and amazing!', 'Color a star for each thing you can do.', cards(pg, [(C('bibo', 'excited', pose='jump'), 'jump high'), (C('mimi', 'silly', pose='cheer'), 'dance'), (C('bibo', 'happy', pose='walk'), 'run fast'),
        (C('mimi', 'sleepy', 'pajamas'), 'sleep'), (C('bibo', 'proud', 'chef'), 'eat yummy food'), (C('mimi', 'happy', pose='wave'), 'say hello')], 3, 'star', 205),
        'Praise what bodies can DO, not how they look.', 'proud', 'excited', 'I can!')
    add(1, 'Keep my body healthy!', 'Color a star for each one you did today.', cards(pg, [(pic('teeth', 3), 'brush teeth'), (pic('hands', 3), 'wash hands'), (pic('bed', 3), 'sleep well'),
        (pic('apple', 0), 'eat fruit'), (pic('juice', 3), 'drink water'), (C('bibo', 'excited', pose='jump'), 'play outside')], 3, 'star', 205),
        'Make it a daily check-in at bedtime: "Which stars did we earn today?"', 'happy', 'calm', 'Healthy!')
    ord_ = [2, 0, 3, 1]; bw, bh = (aw - 30) / 2, 230
    b = ''.join(box(ax + 10 + (j % 2) * (bw + 10), ay + 10 + (j // 2) * (bh + 12), bw, bh, '#FFFFFF', '#E4D9CC', 3, 18) + pics.SEQ['hands'][1][si](ax + 10 + (j % 2) * (bw + 10) + bw / 2, ay + 10 + (j // 2) * (bh + 12) + bh / 2, 1.4) + blank_circle(ax + 40 + (j % 2) * (bw + 10), ay + 40 + (j // 2) * (bh + 12), 18) for j, si in enumerate(ord_))
    add(1, 'Wash your hands: number the steps!', 'Write 1, 2, 3, 4 in the circles.', b, 'Answer: 2, 1, 4, 3 (messy, soap, rinse, dry). Sing a song while you scrub!', 'happy', 'happy', 'Scrub!', bo='doctor')
    b = box(ax + 10, ay + 20, aw - 20, 140, '#FFF1F4', '#F7C6D6', 3, 22) + trace_words(ax + aw / 2, ay + 82, 'My body', 52) + trace_words(ax + aw / 2, ay + 140, 'belongs to me!', 46)
    b += heart(ax + aw / 2, ay + 290, 2.2, '#FFFFFF') + T(ax + aw / 2, ay + 400, 'Color the heart with your favorite color.', 15, fill=GREY, font='Comic Relief')
    add(1, 'Say it and trace it!', 'Say it in a big, proud voice.', b, 'Say this sentence together often. Repetition makes it stick.', 'proud', 'proud', 'Mine!', bp='cheer', mp='cheer')
    b = comic(pg, [(lambda x, y, w, h: char('bibo', 'proud', 'none', 'cheer', x + w / 2, y + h - 40, 150) + T(x + w / 2, y + 50, '"My body is mine!"', 17), None),
                   (lambda x, y, w, h: char('mimi', 'proud', 'none', 'cheer', x + w / 2, y + h - 40, 140) + T(x + w / 2, y + 50, '"Mine is mine!"', 17), None)])
    b += box(ax + 10, ay + 330, aw - 20, 110, '#FFF8EC', '#EFE4D6', 2.5, 18) + T(ax + aw / 2, ay + 370, 'Everybody\'s body belongs to them.', 18) + T(ax + aw / 2, ay + 400, 'Your body belongs to YOU!', 18, fill=PINK)
    add(1, 'Bibo and Mimi say...', 'Read it together, then color the stars.', b + star(ax + 40, ay + 360, 14) + star(ax + aw - 40, ay + 360, 14), 'Ask: "Who does your body belong to?" Answer: "Me!"', 'happy', 'happy', 'Yay!')
    # ===== Chapter 2: Feelings (p13-22)
    moods = [('happy', 'happy'), ('sad', 'sad'), ('mad', 'mad'), ('scared', 'scared'), ('surprised', 'surprised'), ('calm', 'calm'), ('shy', 'shy'), ('excited', 'excited')]
    b = ''.join(box(ax + (i % 4) * (aw / 4) + 4, ay + 10 + (i // 4) * 225, aw / 4 - 8, 215, '#FFFFFF', '#E4D9CC', 3, 18) + char('bibo', m, 'none', 'stand', ax + (i % 4) * (aw / 4) + aw / 8, ay + 170 + (i // 4) * 225, 110) + T(ax + (i % 4) * (aw / 4) + aw / 8, ay + 205 + (i // 4) * 225, w, 15) for i, (m, w) in enumerate(moods))
    add(2, 'All my feelings!', 'Bibo changes color with his feelings. Point and say each one.', b, 'All feelings are OK. Ask: "When do you feel this way?"', 'happy', 'happy', 'Feelings!')
    rows = [(C('mimi', 'sad', h=56), ''), (C('mimi', 'happy', h=56), ''), (C('mimi', 'scared', h=56), ''), (C('mimi', 'mad', h=56), '')]
    add(2, 'Match Mimi\'s feelings!', 'Draw a line to the word.', lines_sort(pg, rows, [(lambda x, y: '', 'happy', YEL), (lambda x, y: '', 'scared', PURP), (lambda x, y: '', 'mad', RED), (lambda x, y: '', 'sad', BLUE)]),
        'Answers: sad, happy, scared, mad (top to bottom on the left).', 'calm', 'shy', 'Hmm...')
    add(2, 'How would Bibo feel?', 'Color the face that fits. There can be more than one answer!', cards(pg, [(lambda x, y: gift(x, y - 10, 1.3), 'a present!'), (lambda x, y: pics.SEQ['weather'][1][2](x, y - 8, 1.0), 'a stormy night'),
        (lambda x, y: pics.SEQ['ice'][1][3](x, y - 8, 1.2), 'ice cream all gone'), (lambda x, y: heart(x, y - 6, 1.1), 'a hug he wanted')], 2, None, 215)
        + ''.join(char('bibo', m, 'none', 'stand', ax + aw / 2 - 30 + (i % 2) * (aw / 2 + 5), ay + 20 + (i // 2) * 227 + 62 + k * 52, 34) for i in range(4) for k, m in enumerate(('happy', 'sad', 'scared'))),
        'Talking about feelings in everyday moments builds the words children need to tell you things.', 'surprised', 'excited', 'Ooh!')
    b = drawbox(pg, None, 440, circ(ax + aw / 2, ay + 210, 150, '#FFFFFF', INK, 4) + T(ax + aw / 2, ay + 410, 'Today I feel ______________', 18, fill=GREY))
    add(2, 'How do you feel today?', 'Draw your face in the circle.', b, 'Do this page again on different days. Feelings change, and that is OK.', 'calm', 'happy', 'And you?')
    rows = [(C('bibo', 'happy', h=50), 'happy'), (C('bibo', 'scared', h=50), 'worried'), (C('bibo', 'calm', h=50), 'calm'), (C('bibo', 'confused', h=50), 'unsure'), (C('bibo', 'excited', h=50), 'excited')]
    add(2, 'Safe feelings and uh-oh feelings', 'Draw a line to the right box.', lines_sort(pg, rows, [(lambda x, y: heart(x, y, .8, OK), 'safe', OK), (lambda x, y: stop_sign(x, y, 26, 'UH-OH'), 'uh-oh', ORNG)]),
        'Safe: happy, calm, excited. Uh-oh: worried, unsure. Uh-oh feelings are a signal to tell a helper.', 'confused', 'calm', 'Uh-oh?')
    b = body_outline(ax + 160, ay + 230, 400)
    for i, (txt) in enumerate(('butterflies in my tummy', 'fast heartbeat', 'sweaty hands', 'wobbly legs', 'want to cry')):
        y = ay + 30 + i * 80
        b += box(ax + 300, y, aw - 310, 64, '#FFF8EC', '#EFE4D6', 2.5, 16) + T(ax + 316, y + 38, txt, 14, anchor='start') + blank_circle(ax + aw - 30, y + 32, 14)
    add(2, 'My uh-oh body signals', 'Color where YOU feel uh-oh feelings.', b, 'These are "early warning signs." Teach: if my body feels uh-oh, I tell a helper.', 'scared', 'calm', 'Uh-oh!')
    pts = ' '.join(f'{ax + aw / 2 + (180 if i % 2 == 0 else 75) * math.cos(-math.pi / 2 + i * math.pi / 5):.1f},{ay + 230 + (180 if i % 2 == 0 else 75) * math.sin(-math.pi / 2 + i * math.pi / 5):.1f}' for i in range(10))
    b = f'<polygon points="{pts}" fill="#FFF8D6" stroke="#C9BFB3" stroke-width="5" stroke-dasharray="11 8" stroke-linejoin="round"/>' + T(ax + aw / 2, ay + 225, 'breathe in...', 18, fill=TEAL) + T(ax + aw / 2, ay + 252, '...and out', 18, fill=PINK)
    add(2, 'Star breathing with Bibo', 'Trace the star slowly: breathe in going up, out going down.', b, 'Calm breathing helps big feelings get smaller. Practice it when everyone is calm.', 'calm', 'calm', 'Breathe...')
    b = comic(pg, [(lambda x, y, w, h: char('bibo', 'scared', 'none', 'stand', x + 80, y + h - 40, 120) + T(x + w / 2 + 40, y + 70, 'I feel uh-oh...', 16), None),
                   (lambda x, y, w, h: char('bibo', 'shy', 'none', 'walk', x + 70, y + h - 40, 110) + helper('mom', x + w - 70, y + h - 40, 170) + T(x + w / 2, y + 50, '"Mom, I need to tell you something."', 13), None)])
    b += box(ax + 10, ay + 330, aw - 20, 110, '#FFF8EC', '#EFE4D6', 2.5, 18) + trace_words(ax + aw / 2, ay + 410, 'I tell!', 60)
    add(2, 'When I feel uh-oh, I tell!', 'Read the story, then trace the words.', b, 'Praise telling every time: "Thank you for telling me. You did the right thing."', 'happy', 'happy', 'I tell!')
    b = char('mimi', 'happy', 'none', 'cheer', ax + aw / 2, ay + 330, 230) + ''.join(heart(ax + aw / 2 + 200 * math.cos(a), ay + 210 + 180 * math.sin(a), .7, '#FFFFFF') for a in [i * math.pi / 4 for i in range(8)])
    add(2, 'All feelings are OK!', 'Color the hearts: one color for each feeling you know.', b, 'Name a feeling for each heart as they color.', 'happy', 'excited', 'Color!')
    b = simple_maze(pg, lambda x, y: char('bibo', 'scared', 'none', 'stand', x, y - 4, 50), lambda x, y: helper('dad', x, y + 70, 80))
    add(2, 'Help Bibo find his helper!', 'Bibo has an uh-oh feeling. Draw his path to Dad.', b, 'Talk about it: "Who would YOU go to?"', 'confused', 'happy', 'This way!')
    # ===== Chapter 3: Ask First (p23-32)
    hug = lambda x, y: char('bibo', 'happy', 'none', 'stand', x - 24, y + 40, 64) + char('mimi', 'happy', 'none', 'stand', x + 24, y + 40, 58, True) + heart(x, y - 34, .4)
    hi5 = lambda x, y: char('bibo', 'excited', 'none', 'cheer', x - 30, y + 40, 62) + char('mimi', 'excited', 'none', 'cheer', x + 30, y + 40, 56, True) + P.sparkle(x, y - 30, 10)
    wav = lambda x, y: char('mimi', 'happy', 'none', 'wave', x, y + 40, 72)
    fist = lambda x, y: char('bibo', 'proud', 'none', 'stand', x - 30, y + 40, 62) + char('mimi', 'proud', 'none', 'stand', x + 30, y + 40, 56, True) + T(x, y - 26, 'bump!', 13, fill=PINK)
    smile = lambda x, y: char('bibo', 'happy', 'none', 'stand', x, y + 40, 72) + T(x + 40, y - 30, ':)', 18, fill=PINK)
    dance = lambda x, y: char('mimi', 'silly', 'none', 'jump', x, y + 40, 72)
    add(3, 'How do YOU like to say hello?', 'Circle your favorites. You get to choose!', cards(pg, [(hug, 'hug'), (hi5, 'high five'), (wav, 'wave'), (fist, 'fist bump'), (smile, 'big smile'), (dance, 'happy dance')], 3, 'circle', 205),
        'Children can choose how to greet people, even family. Offer choices: "Hug, high five or wave?"', 'happy', 'happy', 'Hello!')
    b = comic(pg, [(lambda x, y, w, h: char('bibo', 'happy', 'none', 'wave', x + 70, y + h - 30, 110) + char('mimi', 'calm', 'none', 'stand', x + w - 70, y + h - 30, 100, True) + bubble(x + 14, y + 46, 'Can I hug you?', 14), None),
                   (lambda x, y, w, h: char('bibo', 'happy', 'none', 'stand', x + 70, y + h - 30, 110) + char('mimi', 'shy', 'none', 'wave', x + w - 70, y + h - 30, 100, True) + bubble(x + w - 210, y + 46, 'No thanks! High five?', 13, 'right'), None),
                   (lambda x, y, w, h: char('bibo', 'excited', 'none', 'cheer', x + 70, y + h - 30, 110) + char('mimi', 'excited', 'none', 'cheer', x + w - 70, y + h - 30, 100, True) + bubble(x + 14, y + 46, 'OK! High five!', 14) + P.sparkle(x + w / 2, y + 120, 14), None),
                   (lambda x, y, w, h: char('bibo', 'proud', 'none', 'stand', x + 70, y + h - 30, 110) + char('mimi', 'happy', 'none', 'stand', x + w - 70, y + h - 30, 100, True) + heart(x + w / 2, y + 90, .7) + T(x + w / 2, y + 56, 'Friends!', 16, fill=PINK), None)])
    add(3, 'Bibo asks first!', 'Read the story. Bibo listened to Mimi!', b, 'Point out: Bibo asked, Mimi chose, Bibo listened. Everyone stayed friends!', 'happy', 'happy', 'Ask first!')
    b = box(ax + 10, ay + 20, aw - 20, 160, '#FFF1F4', '#F7C6D6', 3, 22) + trace_words(ax + aw / 2, ay + 120, 'No, thank you!', 60)
    b += char('mimi', 'proud', 'none', 'wave', ax + 120, ay + 420, 160) + bubble(ax + 200, ay + 250, 'I can say no to a hug, and wave instead!', 14)
    add(3, 'It\'s OK to say "No, thank you!"', 'Trace the words. Say them in a kind, strong voice.', b, 'Back your child up when they say no to a hug, even with relatives. Suggest a wave or high five instead.', 'happy', 'proud', 'Good job!')
    rows = []
    b = ''
    for i, (txt, good) in enumerate((('Bibo wants to hug a new friend.', True), ('Mimi wants to hold Bibo\'s hand.', True), ('Bibo wants to pat a puppy.', True))):
        y = ay + 20 + i * 150
        b += box(ax + 4, y, aw - 8, 138, '#FFFDF6', '#EFE4D6', 2.5, 18) + T(ax + 24, y + 30, txt, 16, anchor='start') + T(ax + 24, y + 52, 'What should he or she do first?', 13, fill=GREY, anchor='start', weight='normal')
        b += box(ax + 30, y + 66, 200, 56, '#FFFFFF', OK, 3, 28) + talk(ax + 70, y + 96, .6, '#FFFFFF', 'May I?') + T(ax + 160, y + 102, 'ask first', 16, fill=OK)
        b += box(ax + 260, y + 66, 200, 56, '#FFFFFF', RED, 3, 28) + T(ax + 360, y + 102, 'just grab', 16, fill=RED)
    add(3, 'What should they do?', 'Circle the right choice.', b, 'Answer: always "ask first." Even puppies get asked (their owner)!', 'confused', 'happy', 'Ask!')
    b = twochars(ax + aw / 2, ay + 330, 160, 'happy', 'happy', gap=120) + f'<ellipse cx="{ax + aw / 2 - 120}" cy="{ay + 250}" rx="105" ry="150" fill="none" stroke="#C9BFB3" stroke-width="4" stroke-dasharray="11 8"/>'
    b += T(ax + aw / 2, ay + 440, 'Draw a space bubble around Mimi too!', 15, fill=GREY, font='Comic Relief')
    add(3, 'My space bubble', 'Everyone has a space bubble around them. Trace Bibo\'s!', b, 'Practice: stretch arms out and spin. That is your bubble! We ask before popping into someone\'s bubble.', 'happy', 'happy', 'My bubble!')
    b = comic(pg, [(lambda x, y, w, h: char('bibo', 'silly', 'none', 'cheer', x + 80, y + h - 40, 120) + char('mimi', 'mad', 'none', 'stand', x + w - 80, y + h - 40, 110, True) + bubble(x + w - 120, y + 46, 'Stop!', 18, 'right'), 'Tickle game'),
                   (lambda x, y, w, h: char('bibo', 'calm', 'none', 'stand', x + 80, y + h - 40, 120) + char('mimi', 'happy', 'none', 'stand', x + w - 80, y + h - 40, 110, True) + bubble(x + 20, y + 46, 'OK, I stopped!', 15), 'Bibo stops')])
    b += box(ax + 10, ay + 330, aw - 20, 110, '#FFF8EC', '#EFE4D6', 2.5, 18) + stop_sign(ax + 80, ay + 385, 40) + T(ax + aw / 2 + 40, ay + 378, 'STOP means STOP!', 22) + T(ax + aw / 2 + 40, ay + 404, 'Color the stop sign red.', 14, fill=GREY, font='Comic Relief')
    add(3, 'Stop means stop!', 'When someone says stop, we stop. Every time.', b, 'Model it at home: when your child says "stop" during tickles or play, stop right away.', 'calm', 'happy', 'Stop!')
    b = cards(pg, [(lambda x, y: char('mimi', 'happy', 'none', 'stand', x, y + 40, 80), 'Mimi\'s body belongs to Mimi'), (lambda x, y: char('bibo', 'happy', 'none', 'stand', x, y + 40, 84), 'Bibo\'s body belongs to Bibo'),
               (lambda x, y: body_outline(x, y + 6, 120), 'my body belongs to me'), (lambda x, y: helper('teacher', x, y + 60, 110), 'grown-ups\' bodies belong to them')], 2, 'star', 215)
    add(3, 'Every body belongs to someone!', 'Read each card, then color the star.', b, 'Respect goes both ways: we ask before touching others, too.', 'proud', 'proud', 'Mine!')
    b = simple_maze(pg, lambda x, y: char('bibo', 'happy', 'none', 'stand', x, y - 4, 50), lambda x, y: char('mimi', 'happy', 'none', 'wave', x, y + 64, 56))
    add(3, 'Bibo walks over to ask Mimi!', 'Draw his path. Then say: "Can I give you a high five?"', b, 'Role-play the question at the end of the maze.', 'happy', 'excited', 'Here I come!')
    b = cards(pg, [(lambda x, y: heart(x, y - 4, 1.4, '#FFFFFF'), 'hug'), (lambda x, y: hand5(x, y + 10, .8, '#FFFFFF'), 'high five'), (lambda x, y: star(x, y - 4, 50), 'wave')], 3, None, 300)
    add(3, 'Color your favorite hello!', 'Color all three, or just your favorite.', b, 'Ask which they like best today. Their answer can change, and that is OK.', 'excited', 'happy', 'Color!')
    add(3, 'Ask First: yes or no?', None, truefalse(pg, [('I can choose how to say hello.', C('mimi', 'happy', h=50)), ('I must hug if someone tells me to.', C('bibo', 'confused', h=54)),
        ('Stop means stop.', lambda x, y: stop_sign(x, y, 28)), ('I ask before I hug a friend.', C('bibo', 'happy', h=54))]), 'Answers: yes, no, yes, yes.', 'proud', 'excited', 'You know it!')
    # ===== Chapter 4: Private parts (p33-40)
    b = twochars(ax + aw / 2, ay + 330, 190, 'happy', 'happy', 'beach', 'beach', gap=120) + box(ax + 10, ay + 360, aw - 20, 90, '#EAF6F3', '#BFE5DC', 2.5, 18)
    b += T(ax + aw / 2, ay + 396, 'Private parts are the parts of the body', 17) + T(ax + aw / 2, ay + 422, 'covered by a swimsuit.', 17, fill=TEAL)
    add(4, 'The swimsuit rule', 'Bibo and Mimi are ready for the beach!', b, 'Use the correct names for private parts at home, calmly, like any other body part.', 'happy', 'happy', 'Splash!', 'beach', 'beach')
    b = body_outline(ax + aw / 4, ay + 220, 360, 'one') + body_outline(ax + 3 * aw / 4, ay + 220, 360, 'trunks') + T(ax + aw / 2, ay + 440, 'Color the swimsuits any colors you like!', 15, fill=GREY, font='Comic Relief')
    add(4, 'Color the swimsuits!', 'The swimsuit covers private parts.', b, 'Ask: "What does a swimsuit cover?" (Private parts.)', 'excited', 'happy', 'Stripes!', 'beach')
    b = box(ax + 10, ay + 20, aw - 20, 140, '#EAF6F3', '#BFE5DC', 3, 22) + trace_words(ax + aw / 2, ay + 112, 'Private', 72)
    b += box(ax + 10, ay + 190, aw - 20, 250, '#FFFFFF', '#E4D9CC', 3, 22) + T(ax + aw / 2, ay + 230, '"Private" means just for me.', 18)
    b += T(ax + aw / 2, ay + 262, 'My private parts are private.', 16, fill=GREY) + char('mimi', 'proud', 'none', 'stand', ax + 140, ay + 420, 130) + char('bibo', 'proud', 'none', 'stand', ax + aw - 140, ay + 420, 140)
    add(4, 'Private means just for me', 'Trace the word.', b, 'Also teach the real names: it gives children clear words to tell you if something happens.', 'proud', 'proud', 'Private!')
    b = box(ax + 10, ay + 20, aw - 20, 220, '#FFF8EC', '#EFE4D6', 3, 22)
    for j, l in enumerate(('No one should touch my private parts', 'or ask to see them.', 'No one should ask me to touch', 'their private parts.')): b += T(ax + aw / 2, ay + 64 + j * 32 + (12 if j > 1 else 0), l, 17)
    b += stop_sign(ax + 90, ay + 330, 50) + T(ax + aw / 2 + 50, ay + 312, 'If it happens:', 18) + trace_words(ax + aw / 2 + 50, ay + 372, 'I tell!', 56) + T(ax + aw / 2 + 50, ay + 420, 'It is never my fault.', 16, fill=TEAL)
    add(4, 'My private parts rule', 'Read it together.', b, 'Keep your tone calm and matter-of-fact. This rule is about safety, not shame.', 'calm', 'calm', 'I tell!')
    b = cards(pg, [(lambda x, y: helper('mom', x - 26, y + 50, 100) + pics.SEQ['hands'][1][1](x + 40, y + 10, .55), 'Mom helps me wash when I am little'),
                   (lambda x, y: helper('doctor', x - 30, y + 50, 100) + helper('dad', x + 34, y + 50, 90), 'The doctor checks me with my grown-up there'),
                   (lambda x, y: char('bibo', 'proud', 'none', 'cheer', x, y + 44, 80), 'Soon I can wash myself!')], 3, 'star', 300)
    add(4, 'Who can help with my body?', 'Grown-ups can help keep me clean and healthy.', b, 'Explain: these helpers keep you healthy, your grown-up knows about it, and it is never a secret.', 'happy', 'calm', 'Helpers!')
    b = comic(pg, [(lambda x, y, w, h: helper('doctor', x + 80, y + h - 40, 170) + char('mimi', 'shy', 'none', 'stand', x + w - 70, y + h - 40, 100, True) + bubble(x + 20, y + 46, 'Hello, Mimi!', 15), None),
                   (lambda x, y, w, h: helper('mom', x + 70, y + h - 40, 170) + char('mimi', 'happy', 'none', 'stand', x + w - 70, y + h - 40, 100, True) + bubble(x + 20, y + 46, 'I\'m right here!', 15), None)])
    b += box(ax + 10, ay + 330, aw - 20, 110, '#FFF8EC', '#EFE4D6', 2.5, 18) + T(ax + aw / 2, ay + 372, 'At the doctor, my grown-up stays with me.', 17) + T(ax + aw / 2, ay + 400, 'The doctor explains what they will check.', 15, fill=GREY)
    add(4, 'A visit to the doctor', 'Read the story.', b, 'Before checkups, tell your child what will happen. It builds trust and calm.', 'calm', 'shy', 'Checkup!', 'doctor', 'doctor')
    b = f'<rect x="{ax + aw / 2 - 110}" y="{ay + 30}" width="220" height="380" rx="12" fill="#C98A3E" stroke="{INK}" stroke-width="4"/>' + f'<rect x="{ax + aw / 2 - 90}" y="{ay + 50}" width="180" height="150" rx="8" fill="#E0A55E" stroke="{INK}" stroke-width="3"/><rect x="{ax + aw / 2 - 90}" y="{ay + 220}" width="180" height="170" rx="8" fill="#E0A55E" stroke="{INK}" stroke-width="3"/><circle cx="{ax + aw / 2 + 80}" cy="{ay + 225}" r="10" fill="#FFD23F" stroke="{INK}" stroke-width="3"/>'
    b += talk(ax + aw / 2 - 170, ay + 120, 1.3, '#FFFFFF', 'Knock!') + char('bibo', 'happy', 'none', 'stand', ax + 70, ay + 440, 100) + T(ax + aw / 2, ay + 446, 'Color the door. We knock before we open!', 15, fill=GREY, font='Comic Relief')
    add(4, 'Knock, knock! Privacy at home', 'The bathroom is a private place.', b, 'Model privacy: knock before entering and let your child close the door when ready.', 'happy', 'happy', 'Knock knock!')
    add(4, 'Private parts: yes or no?', None, truefalse(pg, [('A swimsuit covers private parts.', C('mimi', 'happy', 'beach', h=50)), ('I keep secrets about touching.', C('bibo', 'confused', h=54)),
        ('My grown-up can stay with me at the doctor.', lambda x, y: helper('doctor', x, y + 40, 80)), ('If something feels uh-oh, I tell.', C('bibo', 'proud', h=54))]), 'Answers: yes, no (never keep those secrets), yes, yes.', 'proud', 'proud', 'Great!')
    # ===== Chapter 5: Safe & uh-oh (p41-50)
    add(5, 'Safe touches feel good', 'Color a heart on each safe touch.', cards(pg, [(hi5, 'a high five you want'), (hug, 'a hug you like'), (lambda x, y: helper('dad', x - 24, y + 50, 100) + char('bibo', 'happy', 'none', 'stand', x + 34, y + 50, 56, True), 'holding hands to cross the road'),
        (lambda x, y: helper('doctor', x - 24, y + 50, 100) + helper('mom', x + 30, y + 50, 90), 'a checkup with my grown-up there')], 2, None, 215)
        + ''.join(heart(ax + 30 + (i % 2) * (aw / 2 + 5), ay + 44 + (i // 2) * 227, .45, '#FFFFFF') for i in range(4)), 'Safe touches feel OK and are never a secret.', 'happy', 'happy', 'Safe!')
    add(5, 'Uh-oh touches: say NO and tell', 'These are not OK. Color each stop sign red.', cards(pg, [(C('bibo', 'mad', pose='stand', h=84), 'hitting or kicking'), (C('mimi', 'mad', h=80), 'tickling that won\'t stop'),
        (lambda x, y: body_outline(x, y + 4, 110, 'one'), 'touching private parts'), (C('mimi', 'scared', h=80), 'a hug I do not want')], 2, None, 215)
        + ''.join(stop_sign(ax + 34 + (i % 2) * (aw / 2 + 5), ay + 54 + (i // 2) * 227, 22) for i in range(4)), 'Reassure: if an uh-oh touch ever happens, it is never your child\'s fault, and telling is always right.', 'calm', 'calm', 'No!')
    rows = [(hi5, 'a high five'), (C('mimi', 'mad', h=50), 'tickles after "stop"'), (hug, 'a hug I want'), (C('bibo', 'mad', h=50), 'pushing'), (lambda x, y: helper('doctor', x, y + 34, 66), 'checkup with my grown-up')]
    add(5, 'Safe or uh-oh?', 'Draw a line to the right box.', lines_sort(pg, rows, [(lambda x, y: heart(x, y, .8, OK), 'safe', OK), (lambda x, y: stop_sign(x, y, 26), 'uh-oh', RED)]),
        'Answers: safe, uh-oh, safe, uh-oh, safe.', 'confused', 'happy', 'Hmm...')
    b = char('bibo', 'scared', 'none', 'stand', ax + 140, ay + 380, 200) + ''.join(f'<path transform="translate({ax + 140 + dx},{ay + 290 + dy}) scale(.5)" d="M0,0 C-30,-46 -60,-20 -40,6 C-60,26 -24,40 0,12 Z M0,0 C30,-46 60,-20 40,6 C60,26 24,40 0,12 Z" fill="#F5B942" stroke="{INK}" stroke-width="5"/>' for dx, dy in ((-20, 0), (24, 14), (0, 36)))
    b += box(ax + 270, ay + 40, aw - 280, 340, '#FFF8EC', '#EFE4D6', 2.5, 18)
    for j, l in enumerate(('Bibo\'s tummy feels', 'wobbly. That is an', 'uh-oh feeling!', '', 'When my body says', '"uh-oh," I listen.', 'I say NO, and I tell.')):
        b += T(ax + 270 + (aw - 280) / 2, ay + 86 + j * 40, l, 18, fill=TEAL if j > 3 else INK)
    add(5, 'Trust your tummy!', 'Your body gives you clues.', b, 'Children often feel "uh-oh" before they can explain why. Teach them that this feeling is worth telling.', 'scared', 'calm', 'Uh-oh...')
    b = hand5(ax + aw / 4, ay + 200, 1.0, '#FFFFFF') + f'<g transform="translate({ax + 3 * aw / 4},0) scale(-1,1) translate({-(ax + 3 * aw / 4)},0)">' + hand5(ax + 3 * aw / 4, ay + 200, 1.0, '#FFFFFF') + '</g>'
    b += box(ax + 10, ay + 350, aw - 20, 90, '#FFF1F4', '#F7C6D6', 3, 22) + trace_words(ax + aw / 2, ay + 412, 'gentle hands', 48)
    add(5, 'Gentle hands', 'Color the hands. Then trace the words.', b, 'Gentle hands for everyone: we don\'t hit, and others don\'t hit us.', 'calm', 'happy', 'Gentle!')
    add(5, 'Who are safe helpers when I\'m out?', 'Color a star on each helper.', cards(pg, [(lambda x, y: helper('police', x, y + 60, 120), 'police officer'), (lambda x, y: helper('teacher', x, y + 60, 120), 'my teacher'),
        (lambda x, y: helper('doctor', x, y + 60, 120), 'doctor or nurse'), (lambda x, y: helper('mom', x, y + 60, 120), 'a mom with kids')], 2, 'star', 215),
        'If lost in a store: stay put and ask a worker at the counter or a parent with children.', 'happy', 'happy', 'Helpers!')
    rows = [(lambda x, y: heart(x, y, .55), 'Grandma\'s hug I want'), (C('bibo', 'mad', h=50), 'someone pinching'), (lambda x, y: gift(x, y, .7), 'a high five at my party'), (C('mimi', 'scared', h=50), 'a touch that feels uh-oh')]
    add(5, 'Safe or uh-oh? Part 2', 'Draw a line to the right box.', lines_sort(pg, rows, [(lambda x, y: heart(x, y, .8, OK), 'safe', OK), (lambda x, y: stop_sign(x, y, 26), 'uh-oh', RED)]),
        'Answers: safe, uh-oh, safe, uh-oh.', 'happy', 'calm', 'I know!')
    b = simple_maze(pg, lambda x, y: char('mimi', 'scared', 'none', 'stand', x, y - 4, 50), lambda x, y: helper('grandma', x, y + 70, 80))
    add(5, 'Help Mimi go to Grandma!', 'Mimi has an uh-oh feeling. Draw her path.', b, 'Ask: "Who would you go to at Grandma\'s house? At school?"', 'happy', 'scared', 'Go, Mimi!')
    b = heart(ax + aw / 2, ay + 220, 5, '#FFFFFF') + T(ax + aw / 2, ay + 190, 'My body', 34) + T(ax + aw / 2, ay + 236, 'belongs', 34) + T(ax + aw / 2, ay + 282, 'to me!', 34)
    add(5, 'Color the big heart!', 'Use lots of colors.', b, 'Hang this page up as a reminder.', 'excited', 'excited', 'Mine!')
    add(5, 'Safe and uh-oh: yes or no?', None, truefalse(pg, [('A high five I want is a safe touch.', hi5), ('If a touch feels uh-oh, I say NO.', lambda x, y: stop_sign(x, y, 28)),
        ('Uh-oh touches are my fault.', C('bibo', 'sad', h=54)), ('I tell a helper about uh-oh touches.', lambda x, y: helper('mom', x, y + 40, 80))]), 'Answers: yes, yes, NO (never your fault), yes.', 'proud', 'happy', 'Super!')
    # ===== Chapter 6: Surprises & secrets (p51-56)
    b = cards(pg, [(lambda x, y: gift(x, y - 6, 1.6), 'SURPRISE: fun, and soon everyone knows!'), (lambda x, y: talk(x, y - 6, 1.6, '#FFF1F4', 'Shh...'), 'Secrets that feel bad: always TELL!')], 2, None, 300)
    b += box(ax + 10, ay + 340, aw - 20, 100, '#FFF8EC', '#EFE4D6', 2.5, 18) + T(ax + aw / 2, ay + 380, 'We keep surprises. We don\'t keep', 17) + T(ax + aw / 2, ay + 408, 'secrets that make us feel uh-oh.', 17, fill=PURP)
    add(6, 'Surprises and secrets', 'What is the difference?', b, 'Use "surprise" for happy things (presents, parties). Avoid asking children to keep any other kind of secret.', 'happy', 'surprised', 'Surprise!')
    rows = [(lambda x, y: gift(x, y, .7), 'a present for Dad'), (lambda x, y: pics.SEQ['cake'][1][3](x, y, .45), 'a party for Grandma'), (C('bibo', 'scared', h=50), '"Don\'t tell anyone I touched you"'),
            (C('mimi', 'sad', h=50), 'someone hurt me and said "shh"'), (lambda x, y: P.cookie(x, y, 1.2), 'cookies we baked for a friend')]
    add(6, 'Surprise or TELL?', 'Draw a line to the right box.', lines_sort(pg, rows, [(lambda x, y: gift(x, y, .55), 'surprise', PURP), (lambda x, y: talk(x, y, .6, '#FFFFFF', 'tell!'), 'TELL', RED)]),
        'Answers: surprise, surprise, TELL, TELL, surprise. Secrets about touching or hurting are always told.', 'confused', 'happy', 'Hmm!')
    add(6, 'Draw a surprise!', 'Draw a happy surprise for someone you love.', drawbox(pg, 'my surprise for ____________', 440, gift(ax + aw - 60, ay + 400, .8)), 'Happy surprises are for sharing soon. That is what makes them different from secrets.', 'excited', 'excited', 'For you!')
    b = box(ax + 10, ay + 20, aw - 20, 140, '#F1ECFB', '#D7CBF1', 3, 22) + trace_words(ax + aw / 2, ay + 84, 'Surprises are fun.', 40) + trace_words(ax + aw / 2, ay + 140, 'Bad secrets? I tell!', 40)
    b += twochars(ax + aw / 2, ay + 420, 170, 'happy', 'happy', gap=110, mid=gift(ax + aw / 2, ay + 380, .9))
    add(6, 'Trace and say it!', 'Say it together.', b, 'Practice: "If someone says don\'t tell, what do you do?" ("I tell!")', 'proud', 'proud', 'I tell!')
    b = comic(pg, [(lambda x, y, w, h: char('bibo', 'sad', 'none', 'stand', x + 70, y + h - 40, 120) + T(x + w / 2 + 40, y + 70, 'I have a secret', 15) + T(x + w / 2 + 40, y + 92, 'that feels bad...', 15), None),
                   (lambda x, y, w, h: char('bibo', 'shy', 'none', 'stand', x + 70, y + h - 40, 110) + helper('mom', x + w - 70, y + h - 40, 170) + bubble(x + 20, y + 46, 'Thank you for telling me!', 13), None)])
    b += box(ax + 10, ay + 330, aw - 20, 110, '#FFF8EC', '#EFE4D6', 2.5, 18) + T(ax + aw / 2, ay + 372, 'Telling is brave. Bibo feels better now!', 17) + ''.join(heart(ax + 60 + i * 90, ay + 418, .3, '#FFFFFF') for i in range(5))
    add(6, 'Bibo tells Mom', 'Read the story, then color the hearts.', b, 'If your child tells you something, thank them first. Your calm reaction teaches them telling is safe.', 'happy', 'happy', 'Brave!')
    add(6, 'Surprises and secrets: yes or no?', None, truefalse(pg, [('A birthday present is a surprise.', lambda x, y: gift(x, y, .6)), ('I keep secrets that make me feel bad.', C('bibo', 'sad', h=54)),
        ('If someone says "don\'t tell," I still tell.', lambda x, y: talk(x, y, .6, '#FFFFFF', 'tell!')), ('Telling is brave.', C('mimi', 'proud', h=50))]), 'Answers: yes, no, yes, yes.', 'proud', 'happy', 'Yes!')
    # ===== Chapter 7: No, Go, Tell (p57-62)
    b = cards(pg, [(lambda x, y: stop_sign(x, y - 10, 62, 'NO!'), '1. Say NO in a big voice'), (lambda x, y: char('bibo', 'proud', 'none', 'walk', x, y + 50, 110), '2. GO to a safe place'),
                   (lambda x, y: helper('mom', x + 30, y + 60, 120) + char('mimi', 'happy', 'none', 'stand', x - 40, y + 60, 60), '3. TELL a helper')], 3, None, 300)
    b += box(ax + 10, ay + 340, aw - 20, 100, '#FFF1F4', '#F7C6D6', 3, 22) + trace_words(ax + aw / 2, ay + 412, 'No! Go! Tell!', 60)
    add(7, 'No, Go, Tell!', 'Three steps to stay safe.', b, 'Practice the three steps like a game: say "NO!", walk to the kitchen, tell a grown-up.', 'proud', 'proud', 'No, Go, Tell!', bp='cheer', mp='cheer')
    b = stop_sign(ax + aw / 2, ay + 160, 140, '') + trace_words(ax + aw / 2, ay + 205, 'NO!', 130).replace('fill="#E6DEE2"', 'fill="#FFFFFF" fill-opacity=".55"')
    b += char('mimi', 'proud', 'none', 'cheer', ax + 90, ay + 440, 130) + T(ax + aw / 2 + 60, ay + 380, 'Say it in your BIGGEST voice!', 18) + T(ax + aw / 2 + 60, ay + 410, 'Color the sign red. Trace NO in white.', 14, fill=GREY, font='Comic Relief')
    add(7, 'NO in a big strong voice!', 'Stand tall. Hand out. NO!', b, 'Let your child practice a loud "NO!" with a hand out. Cheer them on: big voices are allowed here.', 'proud', 'proud', 'NO!')
    b = simple_maze(pg, lambda x, y: char('bibo', 'proud', 'none', 'stand', x, y - 4, 50), lambda x, y: f'<path transform="translate({x},{y + 40})" d="M-36,0 L0,-30 L36,0 L28,0 L28,36 L-28,36 L-28,0 Z" fill="#F5B942" stroke="{INK}" stroke-width="3"/>' + T(x, y + 70, 'safe!', 12))
    add(7, 'GO to a safe place!', 'Draw Bibo\'s path to the safe house.', b, 'Talk about safe places: home, a teacher\'s classroom, a neighbor you trust.', 'happy', 'happy', 'Go, go!')
    add(7, 'TELL! Draw who you would tell.', 'Keep telling until someone helps.', drawbox(pg, 'I would tell ____________', 440, helper('teacher', ax + aw - 70, ay + 430, 110)),
        'Teach: if the first grown-up doesn\'t help, tell another one, and keep telling.', 'happy', 'calm', 'Tell!')
    b = box(ax + 10, ay + 20, aw - 20, 420, '#FFFFFF', '#E4D9CC', 3, 22)
    for j, (q, a) in enumerate((('What if a friend won\'t stop tickling?', 'Say "Stop!" and tell a grown-up.'), ('What if someone asks to see my private parts?', 'Say NO, go, and tell.'),
                                ('What if someone says "it\'s our secret"?', 'Tell a helper anyway!'), ('What if I feel uh-oh and don\'t know why?', 'Tell a helper. That\'s OK!'))):
        y = ay + 50 + j * 98
        b += char('bibo' if j % 2 == 0 else 'mimi', 'confused', 'none', 'stand', ax + 56, y + 60, 54) + T(ax + 100, y + 24, q, 15, anchor='start') + T(ax + 100, y + 50, a, 15, anchor='start', fill=TEAL) + star(ax + aw - 40, y + 30, 13)
    add(7, '"What if?" game', 'A grown-up reads each question. Color a star for each answer.', b, 'Keep it playful. These questions build a plan before anything ever happens.', 'confused', 'happy', 'What if?')
    b = box(ax + 10, ay + 20, aw - 20, 180, '#EAF6F3', '#BFE5DC', 3, 22) + trace_words(ax + aw / 2, ay + 96, 'It is never', 48) + trace_words(ax + aw / 2, ay + 160, 'my fault.', 48)
    b += box(ax + 10, ay + 220, aw - 20, 140, '#FFF1F4', '#F7C6D6', 3, 22) + trace_words(ax + aw / 2, ay + 310, 'Telling is brave!', 52) + twochars(ax + aw / 2, ay + 455, 90, 'proud', 'proud', gap=170)
    add(7, 'Remember...', 'Trace the words. You are brave!', b, 'Say it often: "You will never be in trouble for telling me."', 'proud', 'proud', 'Brave!')
    # ===== Chapter 8: My helpers (p63-67)
    b = hand5(ax + aw / 2, ay + 250, 1.6, '#FFF1E4')
    for j, (fx, fy) in enumerate(((-58, -20), (-30, -88), (0, -100), (30, -90), (56, -64))):
        r_ = fx, fy
        b += circ(ax + aw / 2 + fx * 1.6, ay + 250 + (fy + 26) * 1.6, 23, '#FFFFFF', INK, 2.5) + T(ax + aw / 2 + fx * 1.6, ay + 250 + (fy + 26) * 1.6 - 28, str(j + 1), 13, fill='#B9AEB2')
    b += T(ax + aw / 2, ay + 455, 'Draw a helper\'s face in each circle.', 15, fill=GREY, font='Comic Relief')
    add(8, 'My helper hand', 'Five grown-ups I can tell anything.', b, 'Choose 5 trusted adults together, inside and outside the family. Let those adults know they are on the hand.', 'happy', 'happy', '5 helpers!')
    add(8, 'Helpers can be...', 'Circle the helpers in YOUR life.', cards(pg, [(lambda x, y, k=k: helper(k, x, y + 62, 120), HELP[k][1]) for k in ('mom', 'dad', 'grandma', 'grandpa', 'teacher', 'aunt')], 3, 'circle', 205),
        'Helpers are grown-ups, not other kids. Include at least one adult outside the home (a teacher, a coach).', 'happy', 'calm', 'Helpers!')
    b = box(ax + 10, ay + 20, aw - 20, 420, '#FFFDF6', '#E4D9CC', 3, 22)
    for j, lab in enumerate(('My name:', 'My grown-up:', 'Phone number:', 'My other helper:', 'Phone number:')):
        y = ay + 80 + j * 76
        b += T(ax + 40, y, lab, 17, anchor='start') + f'<line x1="{ax + 200}" y1="{y + 4}" x2="{ax + aw - 40}" y2="{y + 4}" stroke="#C9BFB3" stroke-width="3"/>'
    add(8, 'Important names and numbers', 'A grown-up helps fill this in.', b, 'Practice saying a grown-up\'s phone number as a little song. In an emergency, call 911 (in the US).', 'happy', 'happy', 'Call me!')
    b = box(ax + 10, ay + 20, aw - 20, 420, '#FFFBEF', '#F5B942', 4, 22)
    for j, l in enumerate(('My body belongs to me.', 'I can choose how to say hello.', 'I ask before I touch others.', 'Private parts are private.', 'I don\'t keep bad secrets.', 'No, Go, Tell!', 'I have 5 helpers.')):
        y = ay + 66 + j * 54
        b += star(ax + 50, y - 6, 16) + T(ax + 84, y, l, 18, anchor='start')
    add(8, 'My Body Safety Promise', 'Read each one. Color the star when you know it!', b, 'Read the promise together at bedtime for a few nights.', 'proud', 'proud', 'Promise!', bp='cheer')
    b = ''
    for j, (l, fn) in enumerate((('My body belongs to me', lambda x, y: heart(x, y, .55)), ('Ask first', lambda x, y: talk(x, y, .55, '#FFFFFF', '?')), ('Swimsuit = private', lambda x, y: body_outline(x, y, 70, 'one')),
                                 ('No bad secrets', lambda x, y: gift(x, y, .5)), ('No, Go, Tell', lambda x, y: stop_sign(x, y, 24, 'NO')), ('5 helpers', lambda x, y: hand5(x, y + 6, .38)))):
        x = ax + (j % 2) * (aw / 2 + 5); y = ay + 10 + (j // 2) * 148
        b += box(x, y, aw / 2 - 5, 138, '#FFFFFF', [LPINK, BLUE, TEAL, PURP, RED, GREEN][j], 4, 20) + fn(x + 56, y + 69) + ''.join(T(x + 106, y + 64 + k * 22, w, 15, anchor='start') for k, w in enumerate(wrap(l, 14)))
    add(8, 'Bibo and Mimi\'s Body Rules', 'A poster to color and hang up!', b, 'Put this poster where your child can see it, like the fridge or bedroom door.', 'happy', 'happy', 'Our rules!')
    assert pg == 68, pg
    # p68 grown-up page
    x0, y0, cw, chh = frame(68)
    b = T(x0 + cw / 2, y0 + 50, 'Grown-ups: if your child tells you', 26) + T(x0 + cw / 2, y0 + 78, 'something worrying, here is what helps.', 16, fill=GREY)
    for j, (t1, t2) in enumerate((('Stay calm', 'Your calm face tells your child it was safe to tell.'), ('Listen and believe', 'Let them use their own words. Don\'t press for details.'),
                                  ('Thank them', '"Thank you for telling me. It is not your fault."'), ('Keep them safe', 'Keep your child away from the person involved.'),
                                  ('Get help', 'Contact your local child protection service or police. In the US you can call or text the Childhelp National Child Abuse Hotline: 1-800-422-4453 (1-800-4-A-CHILD), 24/7. In an emergency, call 911.'))):
        y = y0 + 120 + j * 92
        b += num_circle(x0 + 30, y + 6, j + 1, 17, LPINK, '#FFFFFF') + T(x0 + 60, y + 12, t1, 17, anchor='start')
        for k, l in enumerate(wrap(t2, 70)): b += T(x0 + 60, y + 36 + k * 18, l, 13, anchor='start', weight='normal', fill=GREY)
    b += char('mimi', 'calm', 'none', 'stand', x0 + cw - 60, y0 + chh - 10, 90)
    B_.append(b + pagenum(68))
    # p69 big review
    B_.append(header(69, 'Big review', TEAL, 'What did we learn?') + truefalse(69, [('My body belongs to me.', lambda x, y: heart(x, y, .5)), ('I must hug everyone.', C('bibo', 'confused', h=54)),
        ('Private parts are covered by a swimsuit.', lambda x, y: body_outline(x, y, 66, 'one')), ('I can tell a helper anything.', lambda x, y: helper('teacher', x, y + 38, 76))]) + footer(69, 'Answers: yes, no, yes, yes. Great job!', 'proud', 'excited', 'Woo!'))
    B_.append(header(70, 'My amazing body', BLUE, 'Draw your favorite thing your body can do!', 'Run? Dance? Hug? Jump?') + drawbox(70, None, 440) + footer(70, 'Celebrate everything their body can do.', 'excited', 'excited', 'Show me!', b_pose='jump', m_pose='cheer'))
    B_.append(certificate(71, 'Body Safety Star!', 'For learning that my body belongs to me, and that I can always tell a helper!', LPINK))
    B_.append(more_books(72))
    return B_

if __name__ == '__main__':
    bodies = build()
    pdf = export(bodies, OUT, 'my_body_belongs_to_me')
    contact(OUT, 'my_body_belongs_to_me')
    print(pdf, len(bodies))
