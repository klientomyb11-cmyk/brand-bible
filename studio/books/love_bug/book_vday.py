"""Bibo and Mimi: Love Bug Valentine's Day! - 72-page interior (8.5x11, standard color, no bleed).
p1 title, p2 grown-up guide, p3-16 Trace, p17-28 Count, p29-38 Match the Pairs, p39-46 I Spy, p47-52 Spot the Difference,
p53-56 Color, p57-66 Cut-out Valentine cards (front odd / back even, mirrored), p67 draw your own, p68-69 answers,
p70 certificate, p71 my valentine list, p72 more books."""
import sys, random, math
sys.path.insert(0, '/home/claude/bibo/books3'); sys.path.insert(0, '/home/claude/bibo/books4/vday')
from kit import *
import cov_lib as C
from cov_lib import HEART

OUT = '/home/claude/bibo/books4/vday/interior'
random.seed(20261230)
ANS = []
RED, ROSE, PK, CRM, PLM = '#E8394F', '#F05A7E', '#FF8FAE', '#FFF6EA', '#5B2A55'
COLS = [RED, PK, '#F5B942', '#6FAEE0', '#6DBE6A', '#9B7FE0', '#FF8A65']
WH = '#FFFFFF'

# ---------------- item library (all centred at x,y; s = scale) ----------------
def heart(x, y, s=1, col=RED, r=0): return C.heart(x, y, s, col, r=r, sw=3)
def dheart(x, y, s=1, col='#B9AAB0', sw=3):  # dashed heart to trace
    return f'<path d="{HEART}" transform="translate({x:.1f},{y:.1f}) scale({s:.3f})" fill="none" stroke="{col}" stroke-width="{sw / s:.2f}" stroke-dasharray="{6 / s:.2f} {5 / s:.2f}" stroke-linecap="round"/>'
def env(x, y, s=1, col='#FFF4E6', seal=RED, r=0): return C.envelope(x, y, 60 * s, r, col, seal)
def bug(x, y, s=1, body=RED, r=0, wings=False, line=False):
    if line: return C.lovebug(x, y, s * .6, r, wings=wings, body=WH, head=WH, spot=WH, tip=WH)
    return C.lovebug(x, y, s * .6, r, wings=wings, body=body)
def balloon(x, y, s=1, col=PK):
    return C.G(x, y, s, 0, f'<path d="M0,30 q-8,14 4,28" fill="none" stroke="{INK}" stroke-width="{2 / s:.2f}"/><ellipse cx="0" cy="0" rx="22" ry="27" fill="{col}" {C.L(3)}/>'
               f'<path d="M-5,27 l10,0 l-5,-6Z" fill="{col}" {C.L(2.5)}/><ellipse cx="-9" cy="-11" rx="4" ry="8" fill="#FFFFFF" opacity=".6"/>')
def gift(x, y, s=1, col=PK, bow=RED):
    return C.G(x, y, s, 0, f'<rect x="-24" y="-16" width="48" height="40" rx="4" fill="{col}" {C.L(3)}/><rect x="-28" y="-26" width="56" height="14" rx="3" fill="{col}" {C.L(3)}/>'
               f'<rect x="-5" y="-26" width="10" height="50" fill="{bow}" {C.L(2)}/><path d="M0,-26 C-20,-46 -30,-28 0,-26 C30,-28 20,-46 0,-26Z" fill="{bow}" {C.L(3)}/>')
def cupcake(x, y, s=1, col=PK, cherry=RED):
    return C.G(x, y, s, 0, f'<path d="M-22,0 L22,0 L16,30 L-16,30Z" fill="#F5D08A" {C.L(3)}/><path d="M-12,2 L-9,28 M0,2 L0,28 M12,2 L9,28" stroke="#D9A85A" stroke-width="2"/>'
               f'<path d="M-26,2 Q-30,-14 -14,-16 Q-12,-32 4,-28 Q22,-30 22,-14 Q32,-8 26,2Z" fill="{col}" {C.L(3)}/>' + C.heart(0, -32, .3, cherry, sw=2.5, shine=False))
def sock(x, y, s=1, col=PK, stripe=WH):
    return C.G(x, y, s, 0, f'<path d="M-12,-34 L12,-34 L12,8 Q14,20 28,22 Q38,26 34,34 L-8,34 Q-14,30 -12,20Z" fill="{col}" {C.L(3)}/>'
               f'<rect x="-12" y="-34" width="24" height="10" fill="{stripe}" {C.L(2)}/><rect x="-12" y="-14" width="24" height="7" fill="{stripe}"/>')
def mitten(x, y, s=1, col=ROSE, dot=WH):
    return C.G(x, y, s, 0, f'<path d="M-18,30 L-18,-10 Q-18,-34 4,-34 Q24,-34 22,-8 L22,30Z" fill="{col}" {C.L(3)}/><path d="M-18,-2 Q-36,-8 -30,-24 Q-24,-34 -14,-20" fill="{col}" {C.L(3)}/>'
               f'<rect x="-20" y="22" width="44" height="12" rx="3" fill="{WH}" {C.L(2.5)}/>' + C.flat_heart(2, -10, .3, dot))
def candy(x, y, s=1, col='#FFD3DD', word='HUG'): return C.candy(x, y, word, col, 0, s)
def cookie(x, y, s=1, icing=PK):
    return C.G(x, y, s, 0, f'<path d="{HEART}" transform="scale(1.25)" fill="#E2A766" {C.L(2.4)}/><path d="{HEART}" transform="translate(0,1) scale(1)" fill="{icing}"/>'
               '<circle cx="-8" cy="4" r="2" fill="#FFFFFF"/><circle cx="8" cy="10" r="2" fill="#F5B942"/><circle cx="2" cy="18" r="2" fill="#6FAEE0"/>')
def tulip(x, y, s=1, col=ROSE): return C.tulip(x, y + 40 * s, 70, col, s)
def flower(x, y, s=1, col=WH): return C.daisy(x, y, s * 1.6, col)

ITEMS = {'heart': lambda x, y, s, c: heart(x, y, s * .9, c), 'envelope': lambda x, y, s, c: env(x, y, s, '#FFF4E6', c),
         'love bug': lambda x, y, s, c: bug(x, y, s, c), 'balloon': lambda x, y, s, c: balloon(x, y - 8 * s, s * .8, c),
         'gift': lambda x, y, s, c: gift(x, y, s * .9, c), 'cupcake': lambda x, y, s, c: cupcake(x, y, s * .9, c),
         'sock': lambda x, y, s, c: sock(x, y, s * .85, c), 'mitten': lambda x, y, s, c: mitten(x, y, s * .85, c),
         'cookie': lambda x, y, s, c: cookie(x, y, s, c), 'tulip': lambda x, y, s, c: C.tulip(x, y + 34 * s, 42, c, s * .75)}
PLURAL = {'heart': 'hearts', 'envelope': 'letters', 'love bug': 'love bugs', 'balloon': 'balloons', 'gift': 'gifts', 'cupcake': 'cupcakes',
          'sock': 'socks', 'mitten': 'mittens', 'cookie': 'cookies', 'tulip': 'tulips'}

BM = ['happy', 'excited', 'proud', 'silly', 'happy', 'surprised', 'calm', 'excited']
MM = ['happy', 'shy', 'excited', 'happy', 'calm', 'proud']
SAYS = ['Love it!', 'You can!', 'Hugs!', 'So sweet!', 'Yay!', 'Look!', 'Nice!', 'Xoxo!']
def foot(pg, n, tip, say=None, mimi=True):
    return footer(pg, tip, BM[n % 8], MM[n % 6], 'none', 'none', say or SAYS[n % 8], ['stand', 'wave', 'cheer'][n % 3], mimi=mimi)

SEC = {'trace': ('Trace with Love', ROSE), 'count': ('Count the Sweets', '#F5B942'), 'match': ('Match the Pairs', '#6FAEE0'),
       'spy': ('Love Bug I Spy', '#9B7FE0'), 'diff': ('Spot the Difference', '#6DBE6A'), 'color': ('Color the Love', PK),
       'cards': ('Cards to Give', RED)}

# ---------------- TRACE ----------------
def path_of(kind, x1, x2, y):
    n = 6; w = (x2 - x1)
    if kind == 'straight': return f'M{x1},{y} L{x2},{y}'
    if kind == 'wavy': return f'M{x1},{y} ' + ' '.join(f'q{w / n / 2:.1f},{-22 if i % 2 == 0 else 22} {w / n:.1f},0' for i in range(n))
    if kind == 'zigzag': return f'M{x1},{y} ' + ' '.join(f'l{w / n / 2:.1f},{-20 if i % 2 == 0 else 20}' for i in range(n * 2))
    if kind == 'bumps': return f'M{x1},{y} ' + ' '.join(f'q{w / n / 2:.1f},-40 {w / n:.1f},0' for i in range(n))
    if kind == 'loops':
        k = w / (n * 2 * math.pi); r_ = k * 2.2; pts = []
        for i in range(0, 361):
            t = i / 360 * n * 2 * math.pi
            pts.append((x1 + k * t - r_ * math.sin(t), y - r_ * (1 - math.cos(t)) * .8 + r_ * .8))
        return 'M' + ' L'.join(f'{a:.1f},{b_:.1f}' for a, b_ in pts)
LINE_T = {'straight': ('Fly straight to the hearts!', 'Help the love bugs zoom across.', 'Go slowly from the dot to the heart. Say "zoom!" at the end.'),
          'wavy': ('Wiggle to the letters!', 'Follow the wavy line.', 'Wavy lines build smooth hand movements. Trace with a finger first.'),
          'zigzag': ('Zig and zag to the gifts!', 'Up, down, up, down!', 'Say "up, down" for each point. Stop and turn at the corners.'),
          'bumps': ('Hop over the hills!', 'Bounce to each cupcake.', 'Bumpy lines are the start of letters like m and n.'),
          'loops': ('Loop-de-loop to the balloons!', 'Little loops, all the way.', 'Loops are tricky! Any try is a good try. Praise the effort.')}
def p_lines(pg, n, kind):
    x0, ay, aw, ah = area(pg)
    t = LINE_T[kind]; b = header(pg, *SEC['trace'], t[0], t[1])
    ends = {'straight': 'heart', 'wavy': 'envelope', 'zigzag': 'gift', 'bumps': 'cupcake', 'loops': 'balloon'}[kind]
    for i in range(4):
        y = ay + 60 + i * 118
        b += bug(x0 + 36, y + 6, .75, COLS[i])
        b += f'<circle cx="{x0 + 82}" cy="{y}" r="7" fill="{C.RED if False else "#6DBE6A"}"/>'
        b += f'<path d="{path_of(kind, x0 + 82, x0 + aw - 70, y)}" fill="none" stroke="#B9AAB0" stroke-width="5" stroke-dasharray="8 8" stroke-linecap="round"/>'
        b += ITEMS[ends](x0 + aw - 34, y, 1, COLS[(i + 2) % 7])
    return b + foot(pg, n, t[2])
def p_hearts(pg, n, big):
    x0, ay, aw, ah = area(pg)
    if big:
        b = header(pg, *SEC['trace'], 'Trace the big heart!', 'Then color it your favorite color.')
        b += dheart(x0 + aw / 2, ay + 190, 6.2, '#B9AAB0', 5) + f'<circle cx="{x0 + aw / 2}" cy="{ay + 190 - 6 * 6.2:.1f}" r="8" fill="#6DBE6A"/>'
        b += ''.join(dheart(x0 + 40 + i * (aw - 80) / 4, ay + 440, 1.3) for i in range(5))
        tip = 'Start at the green dot. Go down one side, then the other.'
    else:
        b = header(pg, *SEC['trace'], 'A garden of hearts!', 'Trace every heart. Big, middle and small.')
        for r_, (sc, cnt) in enumerate(((2.3, 3), (1.6, 4), (1.1, 6))):
            for i in range(cnt):
                x = x0 + aw / (cnt * 2) * (2 * i + 1); y = ay + 50 + r_ * 150 + 30
                b += dheart(x, y, sc) + f'<circle cx="{x}" cy="{y - 6 * sc:.1f}" r="5" fill="#6DBE6A"/>'
        tip = 'Bigger shapes are easier. Let your child pick the order.'
    return b + foot(pg, n, tip)
LETTERS = [('L', 'is for Love bug', lambda x, y: bug(x, y, 1.3)), ('O', 'is for Open the letter', lambda x, y: env(x, y, 1.4)),
           ('V', 'is for Valentine', lambda x, y: heart(x, y, 1.5, RED)), ('E', 'is for Envelope', lambda x, y: env(x, y, 1.4, '#FFE0EA', ROSE)),
           ('H', 'is for Hug', lambda x, y: heart(x, y, 1.4, PK) + heart(x + 26, y + 10, .8, RED)), ('U', 'is for Up, up, up!', lambda x, y: balloon(x, y - 14, 1.1, '#9B7FE0')),
           ('G', 'is for Gift', lambda x, y: gift(x, y, 1.4))]
def dletter(ch, x, y, size, col='#B9AAB0', sw=3):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-family="Poppins" font-weight="bold" font-size="{size}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-dasharray="{size / 28:.1f} {size / 34:.1f}" stroke-linecap="round">{ch}</text>'
def p_letter(pg, n, k):
    ch, word, pic = LETTERS[k]; x0, ay, aw, ah = area(pg)
    b = header(pg, *SEC['trace'], f'{ch} {word}', 'Trace the big letter, then the small ones.')
    b += box(x0 + 10, ay + 6, aw - 20, 250, '#FFF8FA', '#F3D5DE', 3, 22)
    b += f'<text x="{x0 + aw * .36:.1f}" y="{ay + 222}" text-anchor="middle" font-family="Poppins" font-weight="bold" font-size="250" fill="#FFE3EC">{ch}</text>'
    b += dletter(ch, x0 + aw * .36, ay + 222, 250, '#9A8A90', 4) + pic(x0 + aw * .78, ay + 130)
    for r_ in range(2):
        y = ay + 340 + r_ * 104
        b += f'<line x1="{x0 + 10}" y1="{y}" x2="{x0 + aw - 10}" y2="{y}" stroke="#E4D9CC" stroke-width="2"/><line x1="{x0 + 10}" y1="{y - 66}" x2="{x0 + aw - 10}" y2="{y - 66}" stroke="#E4D9CC" stroke-width="2" stroke-dasharray="4 6"/>'
        for i in range(6): b += dletter(ch, x0 + 46 + i * (aw - 70) / 5.6, y, 88, '#B9AAB0', 2.5)
    return b + foot(pg, n, f'Say the sound of {ch} together. What else starts with {ch}?')

# ---------------- COUNT ----------------
def jar(x, y, w, h):
    return (f'<rect x="{x - w / 2 + 14}" y="{y - h / 2 - 18}" width="{w - 28}" height="22" rx="8" fill="#F28DA6" {C.L(3)}/>'
            f'<path d="M{x - w / 2 + 8},{y - h / 2 + 4} Q{x - w / 2 - 10},{y + h / 2} {x - w / 2 + 30},{y + h / 2} L{x + w / 2 - 30},{y + h / 2} Q{x + w / 2 + 10},{y + h / 2} {x + w / 2 - 8},{y - h / 2 + 4}Z" fill="#F3FBFF" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x - w / 2 + 22},{y - h / 2 + 20} Q{x - w / 2 + 12},{y} {x - w / 2 + 26},{y + h / 2 - 24}" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>')
WORDS = ['HUG', 'XOXO', 'BFF', 'LOVE', 'YAY', 'PAL', 'HI!', 'WOW', 'SMILE', 'CUTE']
CC = ['#FFD3DD', '#CFF2E2', '#FFF0B3', '#E2D6FF', '#D3ECFF', '#FFDCC8']
def p_count(pg, n, num):
    x0, ay, aw, ah = area(pg)
    b = header(pg, *SEC['count'], f'How many candy hearts?', 'Count them, then circle the number.')
    jx, jy = x0 + aw / 2, ay + 150; b += jar(jx, jy, 300, 230)
    spots = [(c, r) for r in range(3) for c in range(4)]; random.shuffle(spots)
    for i in range(num):
        c, r = spots[i]
        b += candy(jx - 99 + c * 66 + random.uniform(-4, 4), jy - 62 + r * 64 + random.uniform(-4, 4), 1.3, CC[i % 6], WORDS[i % 10])
    opts = sorted({num, max(1, num - 1 if num > 1 else num + 2), min(10, num + 1) if num < 10 else num - 2}); opts = (opts + [num + 2])[:3]
    for i, o in enumerate(opts):
        b += circ(x0 + aw / 2 + (i - 1) * 110, ay + 330, 36, '#FFFFFF', INK, 3) + T(x0 + aw / 2 + (i - 1) * 110, ay + 346, str(o), 42)
    b += T(x0 + 80, ay + 440, 'Trace:', 16, fill=GREY, anchor='start')
    reps = 4 if num < 10 else 3; sp = 80 if num < 10 else 120
    for i in range(reps): b += dletter(str(num), x0 + 200 + i * sp, ay + 466, 80, '#B9AAB0', 2.5)
    ANS.append(f'Page {pg}: {num}')
    return b + foot(pg, n, 'Touch each candy as you count out loud. The last number is how many!')
def p_countmatch(pg, n, nums):
    x0, ay, aw, ah = area(pg)
    b = header(pg, *SEC['count'], 'Count and match!', 'Draw a line from each group to its number.')
    right = nums[:]; random.shuffle(right)
    for i, num in enumerate(nums):
        y = ay + 50 + i * 118
        b += box(x0 + 6, y - 44, 250, 92, '#FFFFFF', '#EFE4D6', 3, 18)
        kind = ['heart', 'cookie', 'love bug', 'cupcake'][i]
        for j in range(num):
            per = 5 if num <= 5 else 4; sc = .7 if num <= 5 else .5
            b += ITEMS[kind](x0 + 34 + (j % per) * (45 if num <= 5 else 56), y + (0 if num <= 5 else -20 + (j // per) * 40), sc, COLS[(i + j) % 7])
        b += circ(x0 + 270, y, 7, INK)
        ry = ay + 50 + right.index(num) * 118
        b += circ(x0 + aw - 110, ry, 7, INK) + circ(x0 + aw - 60, ry, 32, '#FFF8EC', INK, 3) + T(x0 + aw - 60, ry + 13, str(num), 36)
    ANS.append(f'Page {pg}: ' + ', '.join(f'{["hearts", "cookies", "bugs", "cupcakes"][i]} {v}' for i, v in enumerate(nums)))
    return b + foot(pg, n, 'Count each group twice to check. Then find the matching number.', mimi=True)

# ---------------- MATCH THE PAIRS ----------------
def rand_item(kinds):
    k = random.choice(kinds); return (k, random.choice(COLS))
def p_pairs(pg, n, npairs, kinds):
    x0, ay, aw, ah = area(pg)
    b = header(pg, *SEC['match'], 'Find the twins!', 'Draw a line between the two that are the same.')
    used = set(); items = []
    while len(items) < npairs:
        it = rand_item(kinds)
        if it not in used: used.add(it); items.append(it)
    right = items[:]; random.shuffle(right)
    gap = 460 / npairs
    for i, it in enumerate(items):
        y = ay + 40 + i * gap + gap / 2 - 30
        bh = min(84, gap - 12); sc = min(1.1, bh / 78)
        b += box(x0 + 30, y - bh / 2, 110, bh, '#FFFFFF', '#E4EEF8', 3, 16) + ITEMS[it[0]](x0 + 85, y, sc, it[1]) + circ(x0 + 152, y, 7, INK)
        yr = ay + 40 + right.index(it) * gap + gap / 2 - 30
        b += box(x0 + aw - 140, yr - bh / 2, 110, bh, '#FFFFFF', '#E4EEF8', 3, 16) + ITEMS[it[0]](x0 + aw - 85, yr, sc, it[1]) + circ(x0 + aw - 152, yr, 7, INK)
    ANS.append(f'Page {pg}: left 1-{npairs} go to right ' + ', '.join(str(right.index(it) + 1) for it in items))
    return b + foot(pg, n, 'Look at the color AND the shape. Both must be the same!')
def p_twin(pg, n, kind):
    x0, ay, aw, ah = area(pg)
    b = header(pg, *SEC['match'], 'Which one is the twin?', 'Circle the one that matches the big one.')
    col = random.choice(COLS)
    b += box(x0 + aw / 2 - 90, ay + 10, 180, 170, '#FFF8EC', '#E9B26A', 3, 22, '9 7') + ITEMS[kind](x0 + aw / 2, ay + 95, 1.9, col)
    others = [c for c in COLS if c != col]; random.shuffle(others)
    choices = [col] + others[:3]; random.shuffle(choices)
    for i, c in enumerate(choices):
        x = x0 + 60 + i * (aw - 120) / 3
        b += box(x - 54, ay + 250, 108, 130, '#FFFFFF', '#E4EEF8', 3, 18) + ITEMS[kind](x, ay + 318, 1.15, c) + letter_tag(x - 40, ay + 268, 'ABCD'[i])
    ANS.append(f'Page {pg}: {"ABCD"[choices.index(col)]}')
    return b + foot(pg, n, 'Point at the big picture, then check each choice: same color?')
def letter_tag(x, y, L_): return circ(x, y, 13, '#6FAEE0') + T(x, y + 5, L_, 14, fill='#FFFFFF')

# ---------------- I SPY ----------------
def scatter(x, y, w, h, kinds_counts, cell=70, sc=.85):
    cols, rows = int(w // cell), int(h // cell)
    cells = [(c, r) for c in range(cols) for r in range(rows)]; random.shuffle(cells)
    out = ''; k = 0
    for kind, cnt in kinds_counts:
        for _ in range(cnt):
            c, r = cells[k]; k += 1
            out += ITEMS[kind](x + (c + .5) * w / cols + random.uniform(-6, 6), y + (r + .5) * h / rows + random.uniform(-5, 5), sc * random.uniform(.85, 1.1), random.choice(COLS))
    return out
def p_spy(pg, n, kinds):
    x0, ay, aw, ah = area(pg)
    b = header(pg, *SEC['spy'], 'I spy with my little eye...', 'Count each thing and write the number.')
    targets = kinds[:3]; counts = [random.randint(2, 6) for _ in targets]
    fill = [k for k in ITEMS if k not in targets and not ('heart' in targets and k == 'cookie')]; random.shuffle(fill)
    left = 27 - sum(counts); extras = []
    for k in fill[:4]:
        m = min(left, random.randint(3, 6)); extras.append((k, m)); left -= m
    b += box(x0 + 4, ay, aw - 8, 370, '#FBF7FF', '#D9CCF2', 3, 22)
    b += f'<path d="M{x0 + 6},{ay + 260} Q{x0 + aw * .4},{ay + 220} {x0 + aw - 6},{ay + 250} L{x0 + aw - 6},{ay + 350} Q{x0 + aw - 6},{ay + 368} {x0 + aw - 24},{ay + 368} L{x0 + 24},{ay + 368} Q{x0 + 6},{ay + 368} {x0 + 6},{ay + 350}Z" fill="#E8F6EC"/>'
    b += ''.join(C.flat_heart(x0 + 30 + i * (aw - 60) / 9, ay + 18, .18, '#E9DDF7') for i in range(10))
    b += scatter(x0 + 14, ay + 10, aw - 28, 350, list(zip(targets, counts)) + extras)
    for i, t in enumerate(targets):
        x = x0 + 20 + i * (aw - 20) / 3
        b += box(x, ay + 392, (aw - 20) / 3 - 16, 74, '#FFFFFF', '#D9CCF2', 3, 16) + ITEMS[t](x + 40, ay + 428, .7, '#FFFFFF' if t == 'envelope' else PK)
        b += box(x + 80, ay + 404, 54, 50, '#FFFDF6', '#C9BFB3', 3, 12, '6 5')
    ANS.append(f'Page {pg}: ' + ', '.join(f'{PLURAL[t]} {c}' for t, c in zip(targets, counts)))
    return b + foot(pg, n, 'Cross off each one as you count it so you don\'t count it twice.')

# ---------------- SPOT THE DIFFERENCE ----------------
def p_diff(pg, n, ndiff):
    x0, ay, aw, ah = area(pg)
    b = header(pg, *SEC['diff'], f'Find {ndiff} differences!', 'Look at the top picture, then the bottom one.')
    kinds = list(ITEMS); random.shuffle(kinds)
    slots = [(c, r) for c in range(5) for r in range(2)]; random.shuffle(slots)
    objs = [(kinds[i % len(kinds)], random.choice(COLS), slots[i]) for i in range(8)]
    pw, ph = aw - 20, 228
    def scene(yy, objs_):
        s = box(x0 + 10, yy, pw, ph, '#F4FBF6', '#BFE3C8', 3, 20) + f'<path d="M{x0 + 12},{yy + ph - 40} Q{x0 + pw / 2},{yy + ph - 70} {x0 + pw + 8},{yy + ph - 46} L{x0 + pw + 8},{yy + ph - 4} L{x0 + 12},{yy + ph - 4}Z" fill="#D9F1E0"/>'
        for k, col, (c, r) in objs_: s += ITEMS[k](x0 + 10 + (c + .5) * pw / 5, yy + 28 + (r + .5) * (ph - 50) / 2, 1.05, col)
        return s
    b += scene(ay, objs)
    changed = objs[:]; notes = []
    idx = random.sample(range(8), ndiff)
    for j, i in enumerate(idx):
        k, col, sl = changed[i]
        if j % 3 == 0: changed[i] = (k, [c for c in COLS if c != col][0], sl); notes.append(f'{k} color')
        elif j % 3 == 1: changed[i] = None; notes.append(f'{k} missing')
        else:
            nk = [q for q in ITEMS if q != k][random.randint(0, 8)]; changed[i] = (nk, col, sl); notes.append(f'{k} became a {nk}')
    b += scene(ay + ph + 24, [c for c in changed if c])
    ANS.append(f'Page {pg}: ' + ', '.join(notes))
    return b + foot(pg, n, 'Check one picture at a time, top then bottom. Look at colors too!')

# ---------------- COLOR ----------------
def p_color(pg, n, k):
    x0, ay, aw, ah = area(pg); cx = x0 + aw / 2
    titles = ['The Love Bug delivers the mail!', 'A mailbox full of love', 'Heart balloons, up, up, up!', 'A sweet Valentine party']
    b = header(pg, *SEC['color'], titles[k], 'Color it any way you like!')
    if k == 0:
        b += bug(cx, ay + 200, 3.0, line=True, wings=True)
        for i in range(5): b += env(x0 + 60 + i * 95, ay + 410 - (i % 2) * 40, 1.1, WH, WH, (i * 13) % 30 - 15)
    elif k == 1:
        b += (f'<rect x="{cx - 10}" y="{ay + 240}" width="20" height="210" fill="{WH}" {C.L(3)}/>'
              f'<path d="M{cx - 130},{ay + 110} h220 a50,50 0 0 1 50,50 v90 h-320 v-90 a50,50 0 0 1 50,-50Z" fill="{WH}" {C.L(4)}/>'
              f'<path d="M{cx + 160},{ay + 160} l0,-80 l50,18 l-50,18" fill="{WH}" {C.L(3)}/>' + heart(cx, ay + 180, 1.4, WH))
        for i in range(3): b += env(cx - 120 + i * 60, ay + 90 - i * 30, 1.1, WH, WH, -20 + i * 18)
        for i, xx in enumerate((x0 + 40, x0 + 110, x0 + aw - 110, x0 + aw - 40)): b += tulip(xx, ay + 400, 1.3, WH)
    elif k == 2:
        for i, (dx, dy, s) in enumerate(((-120, 120, 1.9), (0, 70, 2.3), (120, 130, 1.8), (-60, 230, 1.5), (70, 240, 1.6))):
            b += f'<path d="M{cx + dx},{ay + dy + 60 * s / 2} Q{cx + dx * .3},{ay + 360} {cx},{ay + 430}" fill="none" {C.L(2.5)}/>' + C.heart(cx + dx, ay + dy, s, WH, sw=3)
        b += C.G(cx, ay + 440, 1, 0, f'<path d="M-30,-14 h60 l-10,30 h-40Z" fill="{WH}" {C.L(3)}/>')
    else:
        b += f'<rect x="{x0 + 20}" y="{ay + 330}" width="{aw - 40}" height="22" rx="6" fill="{WH}" {C.L(3)}/>'
        b += cupcake(x0 + 110, ay + 290, 2.0, WH, WH) + gift(cx, ay + 282, 2.0, WH, WH) + cookie(x0 + aw - 100, ay + 300, 2.2, WH)
        b += C.garland(x0 + 10, ay + 40, x0 + aw - 10, ay + 40, 30, 8, [WH], .8)
        for i in range(4): b += candy(x0 + 90 + i * 110, ay + 410, 1.4, WH, ['BE MINE', 'HUG', 'XOXO', 'LOVE'][i])
    return b + foot(pg, n, 'Talk about colors: "What color will the hearts be?" There is no wrong choice.')

# ---------------- CARDS (front odd / back even, mirrored positions) ----------------
CARDS = ['Be Mine!', "You're Sweet!", 'Love Bug!', 'Big Hugs!', 'Happy Heart Day!', 'Friends Forever!', 'You Make Me Smile!', 'Thank You, Teacher!',
         'I Love You, Mom!', 'I Love You, Dad!', 'Grandma, You\'re Sweet!', 'Grandpa, Big Hugs!', 'Best Buddies!', 'XOXO!', 'You Rock!', 'Love You Lots!',
         "You're Special!", 'Sending Love!', 'Hug Me!', 'Happy Valentine\'s Day!']
CW, CH_ = 220, 236; CXS = (76, 316); CYS = (138, 386)
CPIC = [lambda x, y: bug(x, y, 1.4, line=True), lambda x, y: cupcake(x, y, 1.6, WH, WH), lambda x, y: heart(x, y, 2.1, WH),
        lambda x, y: heart(x - 26, y, 1.3, WH) + heart(x + 26, y + 6, 1.3, WH), lambda x, y: balloon(x, y - 10, 1.5, WH), lambda x, y: flower(x, y, 1.4),
        lambda x, y: gift(x, y, 1.6, WH, WH), lambda x, y: env(x, y, 1.7, WH, WH), lambda x, y: tulip(x - 30, y, 1.1, WH) + tulip(x + 30, y, 1.1, WH),
        lambda x, y: cookie(x, y, 1.9, WH)]
def G_s(svg, cx, cy, s): return f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s}) translate({-cx:.1f},{-cy:.1f})">{svg}</g>'
def cut_box(x, y):
    return (f'<rect x="{x}" y="{y}" width="{CW}" height="{CH_}" rx="14" fill="#FFFFFF" stroke="#9A8A90" stroke-width="2" stroke-dasharray="7 6"/>'
            f'<rect x="{x + 10}" y="{y + 10}" width="{CW - 20}" height="{CH_ - 20}" rx="10" fill="none" stroke="#F3C7D3" stroke-width="2"/>')
def p_cards_front(pg, n, start):
    b = header(pg, *SEC['cards'], 'Color, cut and give!', 'Cut on the dashed lines.')
    for i in range(4):
        x, y = CXS[i % 2], CYS[i // 2]; msg = CARDS[start + i]
        b += cut_box(x, y) + G_s(CPIC[(start + i) % 10](x + CW / 2, y + 86), x + CW / 2, y + 86, .8)
        lines = wrap(msg, 13)
        for j, l in enumerate(lines):
            b += (f'<text x="{x + CW / 2}" y="{y + 176 + j * 26 - (len(lines) - 1) * 4}" text-anchor="middle" font-family="Archivo Black" font-size="{24 if len(l) < 12 else 20}" '
                  f'fill="#FFFFFF" stroke="{INK}" stroke-width="2.2">{l}</text>')
    b += f'<g transform="translate(60,{CYS[1] - 6})"><circle cx="0" cy="-5" r="6" fill="none" stroke="{GREY}" stroke-width="2.5"/><circle cx="0" cy="7" r="6" fill="none" stroke="{GREY}" stroke-width="2.5"/><path d="M4,-2 L22,8 M4,4 L22,-6" stroke="{GREY}" stroke-width="2.5"/></g>'
    return b + foot(pg, n, 'Grown-ups do the cutting. The back of each card has a To and From space.', 'Give one!')
def p_cards_back(pg, n, start):
    b = header(pg, *SEC['cards'], 'Write who it\'s for!', 'This is the back of your cards.')
    for i in range(4):
        c, r = i % 2, i // 2; x, y = CXS[1 - c], CYS[r]          # mirrored to sit behind its front
        b += cut_box(x, y) + C.flat_heart(x + CW / 2, y + 40, .7, '#FFD3DD')
        b += T(x + 22, y + 104, 'To:', 18, anchor='start') + f'<line x1="{x + 62}" y1="{y + 106}" x2="{x + CW - 22}" y2="{y + 106}" stroke="#C9BFB3" stroke-width="2.5"/>'
        b += T(x + 22, y + 160, 'From:', 18, anchor='start') + f'<line x1="{x + 82}" y1="{y + 162}" x2="{x + CW - 22}" y2="{y + 162}" stroke="#C9BFB3" stroke-width="2.5"/>'
        b += T(x + CW / 2, y + 212, 'Made with love by a little Love Bug', 9.5, fill=GREY, weight='normal')
    return b + foot(pg, n, 'Help your child write or trace their name. Scribbles count too!', 'For you!')

# ---------------- build ----------------
def build():
    x0, y0, cw, ch = frame(1)
    bodies = [title_page(1, ['Love Bug', "Valentine's Day!"], 'Trace · Count · Match · Find · Color', RED,
                         extra=bug(x0 + cw / 2 - 150, y0 + 400, 1.0, wings=True) + env(x0 + cw / 2 + 150, y0 + 405, 1.0) + heart(x0 + cw / 2, y0 + 392, 1.0, PK)),
              guide_page(2, 'Grown-ups: how to use this book', [
                  ('Little steps, big love', 'Each section starts easy and gets a little harder. Pages can be done in any order. Five to ten minutes at a time is plenty.'),
                  ('Seven kinds of fun', 'Tracing, counting 1 to 10, matching pairs, I Spy, spot the difference, coloring and real cards to cut out and give.'),
                  ('Talk while you play', 'Name colors, count out loud, and ask "Who will you give this card to?" Talking builds words and kindness.'),
                  ('Cards to give', 'Pages 57 to 66 are cards. Each card has a To and From back. Grown-ups please do the cutting.'),
                  ('Answers at the back', 'Check together and cheer for every try. Crayons or colored pencils work best.')],
                  'Bibo and Mimi are on every page to cheer your little Love Bug on!', ROSE)]
    n = 0
    seq = [('lines', k) for k in ('straight', 'wavy', 'zigzag', 'bumps', 'loops')] + [('hearts', True), ('hearts', False)] + [('letter', k) for k in range(7)]
    seq += [('count', k) for k in range(1, 11)] + [('cmatch', [2, 4, 1, 3]), ('cmatch', [5, 7, 6, 8])]
    seq += [('pairs', (3, ['heart', 'balloon', 'gift'])), ('pairs', (3, ['sock', 'mitten'])), ('pairs', (4, ['cupcake', 'cookie', 'heart'])), ('pairs', (4, ['sock', 'mitten', 'gift'])), ('pairs', (5, list(ITEMS)))]
    seq += [('twin', k) for k in ('sock', 'love bug', 'mitten', 'cupcake', 'gift')]
    seq += [('spy', ks) for ks in (['heart', 'envelope', 'love bug', 'tulip'], ['cupcake', 'gift', 'balloon', 'heart'], ['sock', 'mitten', 'cookie', 'tulip'],
                                   ['love bug', 'balloon', 'cookie', 'gift'], ['envelope', 'tulip', 'cupcake', 'sock'], ['heart', 'mitten', 'gift', 'balloon'],
                                   ['cookie', 'love bug', 'envelope', 'cupcake'], ['tulip', 'sock', 'heart', 'love bug'])]
    seq += [('diff', 3)] * 3 + [('diff', 4)] * 3 + [('color', k) for k in range(4)]
    for t, a in seq:
        pg = len(bodies) + 1
        f = {'lines': p_lines, 'hearts': p_hearts, 'letter': p_letter, 'count': p_count, 'cmatch': p_countmatch, 'twin': p_twin, 'spy': p_spy, 'diff': p_diff, 'color': p_color}.get(t)
        if t == 'pairs': bodies.append(p_pairs(pg, n, *a))
        else: bodies.append(f(pg, n, a))
        n += 1
    assert len(bodies) == 56, len(bodies)
    for s in range(5):
        bodies.append(p_cards_front(len(bodies) + 1, n, s * 4)); bodies.append(p_cards_back(len(bodies) + 1, n + 1, s * 4)); n += 2
    # p67 draw your own
    x0, y0, cw, ch = frame(67)
    b = header(67, 'Your turn!', ROSE, 'Make your very own valentine!', 'Draw a picture for someone you love.')
    b += box(x0 + 30, y0 + 120, cw - 60, 470, '#FFFDF6', '#F28DA6', 4, 26, '10 8') + ''.join(C.flat_heart(x0 + 60 + i * (cw - 120) / 7, y0 + 140, .3, [RED, PK, '#F5B942'][i % 3]) for i in range(8))
    bodies.append(b + foot(67, n, 'Ask: "Who is this for? What do you love about them?"', 'Draw!'))
    half = (len(ANS) + 1) // 2
    for pg, items in ((68, ANS[:half]), (69, ANS[half:])):
        x0, y0, cw, ch = frame(pg)
        b = T(x0 + cw / 2, y0 + 36, 'Answers', 30)
        for i, a in enumerate(items):
            p_, rest = a.split(': ', 1)
            b += T(x0 + 4, y0 + 74 + i * 18, f'<tspan font-weight="bold">{p_}</tspan>  <tspan font-weight="normal">{rest}</tspan>', 10.5, anchor='start', weight='normal')
        b += char('bibo' if pg == 68 else 'mimi', 'proud', 'none', 'stand', x0 + cw - 40, y0 + ch - 6, 76)
        bodies.append(b + pagenum(pg))
    bodies.append(certificate(70, 'Super Love Bug!', 'For tracing, counting, matching and sharing so much love. Hugs!', RED))
    x0, y0, cw, ch = frame(71)
    b = header(71, 'My Valentines', ROSE, 'Who gets my cards?', 'Draw or write the people you love.')
    for i in range(6):
        x = x0 + 10 + (i % 2) * cw / 2; y = y0 + 110 + (i // 2) * 170
        b += box(x, y, cw / 2 - 20, 150, '#FFFFFF', '#F3C7D3', 3, 18) + C.flat_heart(x + 26, y + 26, .4, [RED, PK, '#F5B942'][i % 3]) + f'<line x1="{x + 20}" y1="{y + 132}" x2="{x + cw / 2 - 40}" y2="{y + 132}" stroke="#C9BFB3" stroke-width="2.5"/>'
    bodies.append(b + foot(71, n + 1, 'Family, friends, teachers, pets... everyone counts!', 'So many!'))
    bodies.append(more_books(72))
    return bodies

if __name__ == '__main__':
    bodies = build()
    assert len(bodies) == 72, len(bodies)
    pdf = export(bodies, OUT, 'love_bug')
    contact(OUT, 'love_bug')
    print(pdf, len(bodies), len(ANS))
