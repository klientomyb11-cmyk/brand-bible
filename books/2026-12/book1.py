"""Bibo and Mimi: Before, Now and Next! - 72 pages.
p1 title, p2 grown-up guide, p3-22 Level 1 (before & after), p23-44 Level 2 (first, next, last),
p45-67 Level 3 (four steps & stories), p68-69 answers, p70 draw-your-own, p71 certificate, p72 more books."""
import sys, random
sys.path.insert(0, '/home/claude/bibo/books3')
from kit import *
import pics
from pics import SEQ
OUT = '/home/claude/bibo/books3/b1'
random.seed(20261215)
ANS = []
OUTFIT = {'egg': 'none', 'flower': 'gardener', 'snow': 'winter', 'apple': 'school', 'ice': 'beach', 'balloon': 'birthday', 'blocks': 'school',
          'butterfly': 'explorer', 'juice': 'none', 'pancakes': 'chef', 'toast': 'chef', 'day': 'none', 'weather': 'rain', 'teeth': 'pajamas',
          'hands': 'doctor', 'cake': 'chef', 'sand': 'beach', 'cookie': 'none', 'bed': 'pajamas'}
LV = {1: ('Level 1 · Before &amp; After', BLUE), 2: ('Level 2 · First, Next, Last', YEL), 3: ('Level 3 · Four Steps', LPINK)}
SAYS = ['What\'s next?', 'Hmm...', 'First!', 'Then what?', 'I know!', 'Look!', 'Next!', 'Yay!']
BM = ['happy', 'excited', 'confused', 'surprised', 'proud', 'silly', 'happy', 'calm']
MM = ['happy', 'calm', 'excited', 'happy', 'shy', 'proud']
TIPS = {
    'next': 'Ask: "What will happen next?" Let them say it before they circle.',
    'before': 'Ask: "What happened just before this?" Then check the picture.',
    'draw': 'Any drawing is a great answer. Ask them to tell you about it.',
    'size': 'Point and say "small, bigger, biggest" together.',
    'order3': 'Use the words first, next and last. Act the steps out with your hands!',
    'missing': 'Cover the middle box with a finger and guess before looking at the choices.',
    'lines': 'Say "First... next... last..." as they draw each line.',
    'routine': 'Talk about your own day: what do you do in the morning?',
    'order4': 'Find step 1 first, then the last step. The middle is easier after that.',
    'story': 'Tell the story out loud in order, like reading a comic.',
    'pattern': 'Say the pattern like a song: "sun, moon, sun, moon..."',
    'drawlast': 'Ask: "How does the story end?" There is no wrong ending.',
}
def st(k, i, cx, cy, s=1.0): return SEQ[k][1][i](cx, cy, s)
def word(k, i): return SEQ[k][2][i]
def cardbox(x, y, w, h, fill='#FFFFFF', stroke='#E4D9CC', dash=None): return box(x, y, w, h, fill, stroke, 3, 20, dash)
def qbox(x, y, w, h): return cardbox(x, y, w, h, '#FFF8EC', '#E9B26A', '9 7') + T(x + w / 2, y + h / 2 + 30, '?', 90, fill='#E9B26A')
def arrow(x, y, col='#C9BFB3'): return f'<path d="M{x - 16},{y} l26,0 m-11,-12 l12,12 l-12,12" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
def letter(x, y, L_): return circ(x, y, 15, LPINK) + T(x, y + 6, L_, 16, fill='#FFFFFF')

def other_stage(k, i):
    k2 = random.choice([s for s in SEQ if s != k]); return k2, min(i, 3)

# ---------------- activity types ----------------
def a_next(pg, k, i, before=False):
    ax, ay, aw, ah = area(pg); bw, bh = 205, 205; cx = ax + aw / 2
    cur, tgt = (i, i - 1) if before else (i, i + 1)
    b = ''
    xl, xr = cx - bw - 28, cx + 28
    if before: b += qbox(xl, ay + 10, bw, bh) + cardbox(xr, ay + 10, bw, bh) + st(k, cur, xr + bw / 2, ay + 10 + bh / 2 - 4, 1.35)
    else: b += cardbox(xl, ay + 10, bw, bh) + st(k, cur, xl + bw / 2, ay + 10 + bh / 2 - 4, 1.35) + qbox(xr, ay + 10, bw, bh)
    b += arrow(cx, ay + 10 + bh / 2)
    b += T(cx, ay + 250, 'Circle the right picture:', 16, fill=GREY, font='Comic Relief')
    wrong = (k, cur) if random.random() < .45 else other_stage(k, tgt)
    if wrong == (k, tgt): wrong = other_stage(k, tgt)
    opts = [(k, tgt), wrong]; random.shuffle(opts)
    for j, (kk, ii) in enumerate(opts):
        x = xl if j == 0 else xr
        b += cardbox(x, ay + 268, bw, 215) + st(kk, ii, x + bw / 2, ay + 268 + 105, 1.4) + letter(x + 22, ay + 290, 'AB'[j])
    ANS.append(f'Page {pg}: {"AB"[opts.index((k, tgt))]} ({word(k, tgt)})')
    return b
def a_draw(pg, k, i):
    ax, ay, aw, ah = area(pg); cx = ax + aw / 2
    b = cardbox(ax + 20, ay + 20, aw / 2 - 40, 210) + st(k, i, ax + aw / 4, ay + 122, 1.45)
    b += T(ax + aw / 4, ay + 255, 'Now', 18, fill=BLUE)
    b += arrow(cx, ay + 125)
    b += cardbox(cx + 20, ay + 20, aw / 2 - 40, 210, '#FFFDF6', '#C9BFB3', '9 7') + T(cx + aw / 4, ay + 255, 'Next', 18, fill=LPINK)
    b += T(cx + aw / 4, ay + 130, 'draw here', 15, fill='#C9BFB3', font='Comic Relief')
    b += cardbox(ax + 20, ay + 285, aw - 40, 200, '#FFFDF6', '#E4D9CC') + T(cx, ay + 315, 'What came BEFORE? Draw it here too!', 15, fill=GREY, font='Comic Relief')
    ANS.append(f'Page {pg}: any drawing (e.g. {word(k, i + 1) if i < 3 else "the next step"})')
    return b
def a_size(pg, k):
    ax, ay, aw, ah = area(pg); bw = (aw - 40) / 3
    sizes = [.65, .95, 1.3]; order = [0, 1, 2]
    while order == sorted(order): random.shuffle(order)
    b = T(ax + aw / 2, ay + 20, 'Write 1, 2, 3 from smallest to biggest.', 16, fill=GREY, font='Comic Relief')
    for slot, si in enumerate(order):
        x = ax + 10 + slot * (bw + 10)
        b += cardbox(x, ay + 40, bw, 270) + st(k, 3, x + bw / 2, ay + 180, sizes[si] * 1.1) + blank_circle(x + 28, ay + 68, 19)
    b += cardbox(ax + 10, ay + 330, aw - 20, 150, '#FFF8EC', '#EFE4D6') + T(ax + aw / 2, ay + 365, 'Find 3 things at home: small, medium, big!', 15, fill=GREY, font='Comic Relief')
    for j, s in enumerate((.5, .7, .9)): b += st('blocks', 0, ax + aw / 2 - 100 + j * 100, ay + 420, s)
    ANS.append(f'Page {pg}: ' + '-'.join(str(si + 1) for si in order))
    return b
def a_order(pg, k, n):
    ax, ay, aw, ah = area(pg)
    idx = [0, 1, 3] if n == 3 and random.random() < .5 else list(range(n))
    order = list(range(n))
    while order == sorted(order): random.shuffle(order)
    b = ''
    if n == 3:
        bw, bh = (aw - 40) / 3, 270
        pos = [(ax + 10 + j * (bw + 10), ay + 30) for j in range(3)]
        b += T(ax + aw / 2, ay + 14, 'Write 1, 2, 3 in the circles.', 16, fill=GREY, font='Comic Relief')
    else:
        bw, bh = (aw - 30) / 2, 232
        pos = [(ax + 10 + (j % 2) * (bw + 10), ay + 10 + (j // 2) * (bh + 12)) for j in range(4)]
    for slot, si in enumerate(order):
        x, y = pos[slot]; s_i = idx[si]
        b += cardbox(x, y, bw, bh) + st(k, s_i, x + bw / 2, y + bh / 2 - 6, 1.3 if n == 3 else 1.35)
        b += T(x + bw / 2, y + bh - 16, word(k, s_i), 14, fill=GREY) + blank_circle(x + 30, y + 30, 19)
    if n == 3:
        y = ay + 325
        for j, (lab, col) in enumerate((('FIRST', BLUE), ('NEXT', YEL), ('LAST', LPINK))):
            x = ax + 10 + j * (bw + 10)
            b += box(x + 20, y, bw - 40, 40, col, INK, 2.5, 20) + T(x + bw / 2, y + 27, f'{j + 1} = {lab}', 17, fill='#FFFFFF')
            if j < 2: b += arrow(x + bw + 5, y + 20)
        b += cardbox(ax + 10, y + 60, aw - 20, 95, '#FFF8EC', '#EFE4D6') + T(ax + aw / 2, y + 114, 'Tell the story: "First... next... last..."', 15, fill=GREY, font='Comic Relief')
    ANS.append(f'Page {pg}: ' + '-'.join(str(si + 1) for si in order))
    return b
def a_missing(pg, k):
    ax, ay, aw, ah = area(pg); bw = (aw - 40) / 3
    first, mid, last = (0, 1, 2) if random.random() < .5 else (1, 2, 3)
    b = ''
    for j, (kind, s_i) in enumerate((('s', first), ('q', None), ('s', last))):
        x = ax + 10 + j * (bw + 10)
        b += qbox(x, ay + 10, bw, 205) if kind == 'q' else cardbox(x, ay + 10, bw, 205) + st(k, s_i, x + bw / 2, ay + 108, 1.25)
        b += T(x + bw / 2, ay + 240, ['First', 'Next', 'Last'][j], 16, fill=[BLUE, YEL, LPINK][j])
    b += T(ax + aw / 2, ay + 276, 'What goes in the middle? Circle it.', 16, fill=GREY, font='Comic Relief')
    opts = [(k, mid), (k, 3 if mid != 3 else 0), other_stage(k, mid)]
    if opts[1] in ((k, first), (k, last)): opts[1] = other_stage(k, 0)
    random.shuffle(opts)
    for j, (kk, ii) in enumerate(opts):
        x = ax + 10 + j * (bw + 10)
        b += cardbox(x, ay + 292, bw, 190) + st(kk, ii, x + bw / 2, ay + 387, 1.2) + letter(x + 22, ay + 314, 'ABC'[j])
    ANS.append(f'Page {pg}: {"ABC"[opts.index((k, mid))]} ({word(k, mid)})')
    return b
def a_lines(pg, k, routine=False):
    ax, ay, aw, ah = area(pg)
    if routine:
        left = [('day', 0, 'Morning'), ('day', 1, 'Lunchtime'), ('day', 3, 'Night')]
        right = [('teeth', 1, 'brush teeth'), ('toast', 3, 'eat lunch'), ('bed', 3, 'go to sleep')]
    else:
        left = [(k, i, None) for i in (0, 1, 3)]
        right = [(None, None, 'FIRST'), (None, None, 'NEXT'), (None, None, 'LAST')]
    order = [0, 1, 2]
    while order == [0, 1, 2]: random.shuffle(order)
    L_ = [left[o] for o in order] if not routine else left
    R_ = right if not routine else [right[o] for o in order]
    rh = 140
    b = T(ax + aw / 2, ay + 14, 'Draw a line to match.', 16, fill=GREY, font='Comic Relief')
    for j in range(3):
        y = ay + 30 + j * (rh + 8)
        kk, ii, lab = L_[j]
        b += cardbox(ax + 20, y, 170, rh) + st(kk, ii, ax + 105, y + rh / 2 - (8 if lab else 0), 1.0) + (T(ax + 105, y + rh - 10, lab, 14, fill=TEAL) if lab else '') + dot(ax + 205, y + rh / 2)
        kk, ii, lab = R_[j]
        if kk: b += cardbox(ax + aw - 190, y, 170, rh) + st(kk, ii, ax + aw - 105, y + rh / 2 - 8, .95) + T(ax + aw - 105, y + rh - 10, lab, 13, fill=GREY)
        else: b += box(ax + aw - 190, y + rh / 2 - 28, 170, 56, [BLUE, YEL, LPINK][j], INK, 3, 28) + T(ax + aw - 105, y + rh / 2 + 9, lab, 24, fill='#FFFFFF')
        b += dot(ax + aw - 205, y + rh / 2)
    if routine: ANS.append(f'Page {pg}: morning = brush teeth, lunchtime = eat lunch, night = go to sleep')
    else: ANS.append(f'Page {pg}: FIRST = {word(k, 0)}, NEXT = {word(k, 1)}, LAST = {word(k, 3)}')
    return b
STORIES = {'flower': ('bibo', 'gardener'), 'snow': ('mimi', 'winter'), 'cake': ('bibo', 'chef'), 'bed': ('mimi', 'pajamas'),
           'hands': ('bibo', 'doctor'), 'sand': ('mimi', 'beach'), 'weather': ('bibo', 'rain'), 'teeth': ('mimi', 'pajamas'),
           'balloon': ('bibo', 'birthday'), 'blocks': ('mimi', 'school'), 'butterfly': ('bibo', 'explorer')}
def a_story(pg, k):
    ax, ay, aw, ah = area(pg); who, outfit = STORIES[k]
    moods = ['happy', 'surprised', 'excited', 'proud']
    order = [0, 1, 2, 3]
    while order == sorted(order): random.shuffle(order)
    bw, bh = (aw - 30) / 2, 232
    b = ''
    for slot, si in enumerate(order):
        x, y = ax + 10 + (slot % 2) * (bw + 10), ay + 10 + (slot // 2) * (bh + 12)
        b += cardbox(x, y, bw, bh, '#FFFDF6') + f'<rect x="{x + 6}" y="{y + bh - 40}" width="{bw - 12}" height="34" rx="12" fill="#F3EEE6"/>'
        b += char(who, moods[si], outfit, ['stand', 'wave', 'cheer', 'jump'][si], x + 62, y + bh - 14, 96)
        b += st(k, si, x + bw - 75, y + bh / 2 + 6, 1.05) + blank_circle(x + 26, y + 26, 18)
    ANS.append(f'Page {pg}: ' + '-'.join(str(si + 1) for si in order))
    return b
def a_pattern(pg, rows):
    ax, ay, aw, ah = area(pg); rh = 150
    b = T(ax + aw / 2, ay + 14, 'What comes next? Circle it.', 16, fill=GREY, font='Comic Relief')
    ans = []
    for r, (A, B_, kind) in enumerate(rows):
        y = ay + 30 + r * (rh + 10)
        seq = {'AB': [A, B_, A, B_], 'AAB': [A, A, B_, A], 'ABB': [A, B_, B_, A]}[kind]
        nxt = {'AB': A, 'AAB': A, 'ABB': B_}[kind]
        b += box(ax + 4, y, aw - 8, rh, '#FFFDF6', '#EFE4D6', 2.5, 18)
        for j, (kk, ii) in enumerate(seq): b += st(kk, ii, ax + 50 + j * 72, y + 62, .55)
        b += qbox(ax + 300, y + 22, 60, 80).replace('font-size="90"', 'font-size="40"').replace(f'y="{y + 22 + 80 / 2 + 30:.1f}"', f'y="{y + 22 + 54:.1f}"')
        opts = [A, B_] if random.random() < .5 else [B_, A]
        for j, (kk, ii) in enumerate(opts):
            x = ax + 380 + j * 60
            b += circ(x + 18, y + 62, 28, '#FFFFFF', '#E4D9CC', 2.5) + st(kk, ii, x + 18, y + 62, .42)
        b += T(ax + 410 + 18, y + rh - 12, 'or', 12, fill=GREY)
        ans.append(word(*nxt))
    ANS.append(f'Page {pg}: ' + ', '.join(ans))
    return b
def a_drawlast(pg, k):
    ax, ay, aw, ah = area(pg); bw, bh = (aw - 30) / 2, 232
    b = ''
    for j in range(4):
        x, y = ax + 10 + (j % 2) * (bw + 10), ay + 10 + (j // 2) * (bh + 12)
        if j < 3: b += cardbox(x, y, bw, bh) + st(k, j, x + bw / 2, y + bh / 2 - 6, 1.35) + num_circle(x + 28, y + 28, j + 1, 17, [BLUE, YEL, GREEN][j], '#FFFFFF')
        else: b += cardbox(x, y, bw, bh, '#FFFDF6', '#C9BFB3', '9 7') + num_circle(x + 28, y + 28, 4, 17, LPINK, '#FFFFFF') + T(x + bw / 2, y + bh / 2 + 6, 'draw the end!', 16, fill='#C9BFB3', font='Comic Relief')
    ANS.append(f'Page {pg}: any drawing (e.g. {word(k, 3)})')
    return b

# ---------------- page plan ----------------
L1 = ['egg', 'flower', 'snow', 'apple', 'balloon', 'blocks', 'juice', 'toast', 'day', 'cookie', 'ice', 'cake', 'weather', 'pancakes', 'sand', 'butterfly', 'hands', 'bed', 'teeth', 'egg']
def plan():
    P_ = []
    # Level 1: 20 pages
    for j, k in enumerate(L1):
        t = ['next', 'before', 'next', 'draw', 'next', 'size'][j % 6] if j != 19 else 'draw'
        P_.append((1, t, k))
    # Level 2: 22 pages
    l2 = ['egg', 'flower', 'snow', 'cake', 'juice', 'bed', 'teeth', 'apple', 'butterfly', 'ice', 'sand', 'pancakes', 'hands', 'weather', 'toast', 'balloon', 'cookie', 'blocks', 'day', 'flower', 'egg', 'snow']
    t2 = ['order3', 'missing', 'lines', 'order3', 'missing', 'order3', 'lines', 'missing', 'order3', 'routine', 'order3', 'missing']
    for j, k in enumerate(l2): P_.append((2, t2[j % len(t2)], k))
    # Level 3: 23 pages
    l3 = [('order4', 'egg'), ('story', 'flower'), ('order4', 'butterfly'), ('pattern', None), ('story', 'snow'), ('order4', 'cake'), ('drawlast', 'sand'),
          ('story', 'bed'), ('order4', 'day'), ('pattern', None), ('story', 'hands'), ('order4', 'ice'), ('drawlast', 'balloon'), ('story', 'weather'),
          ('order4', 'pancakes'), ('pattern', None), ('story', 'teeth'), ('order4', 'apple'), ('drawlast', 'snow'), ('story', 'blocks'), ('order4', 'cookie'),
          ('story', 'butterfly'), ('order4', 'juice')]
    for t, k in l3: P_.append((3, t, k))
    return P_
TITLES = {'next': 'What comes next?', 'before': 'What came before?', 'draw': 'Draw what happens next!', 'size': 'Small, bigger, biggest!',
          'order3': 'Put the pictures in order!', 'missing': 'What is missing in the middle?', 'lines': 'First, next, last: match them!',
          'routine': 'Morning, lunchtime, night!', 'order4': 'Put the 4 steps in order!', 'story': 'Put the story in order: 1, 2, 3, 4!',
          'pattern': 'Finish the patterns!', 'drawlast': 'Draw how it ends!'}
PATTERNS = [[(('day', 1), ('day', 3), 'AB'), (('egg', 0), ('egg', 3), 'AAB'), (('flower', 3), ('apple', 0), 'ABB')],
            [(('snow', 3), ('weather', 0), 'AB'), (('balloon', 3), ('blocks', 3), 'ABB'), (('cookie', 0), ('juice', 3), 'AAB')],
            [(('weather', 3), ('weather', 2), 'AB'), (('toast', 3), ('ice', 0), 'AAB'), (('butterfly', 3), ('flower', 3), 'ABB')]]

def build():
    bodies = [title_page(1, ['Before, Now', 'and Next!'], 'My First Sequencing Activity Book', '#FFD23F',
                         extra=''.join(st(k, i, 306 + (i - 1) * 120 - 14, 432, .75) for k, i in (('egg', 0), ('egg', 1), ('egg', 2)))),
              guide_page(2, 'Grown-ups: how to use this book', [
                  ('Why order matters', 'Putting things in order (first, next, last) is an early reading and thinking skill. It helps children retell stories, follow steps and plan.'),
                  ('Three gentle levels', 'Level 1 compares just two pictures (before and after). Level 2 uses three steps. Level 3 uses four steps and little Bibo and Mimi stories.'),
                  ('Say it out loud', 'Use the words first, next, then and last. Ask "What happens next?" before your child answers.'),
                  ('Draw and talk', 'Drawing pages have no wrong answers. Ask your child to tell you about the picture.'),
                  ('Answers at the back', 'Check together and cheer for every try. Crayons or colored pencils work best.')],
                  'Bibo and Mimi will be on every page to cheer your little one on!', BLUE)]
    pat_i = 0
    for n, (lv, t, k) in enumerate(plan()):
        pg = n + 3; sec, col = LV[lv]
        line = SEQ[k][0] if k else 'Look for what repeats.'
        if t == 'routine': line = 'What do you do at each time of day?'
        hd = header(pg, sec, col, TITLES[t], line)
        if t == 'next': body = a_next(pg, k, random.choice([0, 1, 2]))
        elif t == 'before': body = a_next(pg, k, random.choice([1, 2, 3]), before=True)
        elif t == 'draw': body = a_draw(pg, k, random.choice([0, 1]))
        elif t == 'size': body = a_size(pg, k)
        elif t == 'order3': body = a_order(pg, k, 3)
        elif t == 'order4': body = a_order(pg, k, 4)
        elif t == 'missing': body = a_missing(pg, k)
        elif t == 'lines': body = a_lines(pg, k)
        elif t == 'routine': body = a_lines(pg, k, True)
        elif t == 'story': body = a_story(pg, k)
        elif t == 'pattern': body = a_pattern(pg, PATTERNS[pat_i % 3]); pat_i += 1
        elif t == 'drawlast': body = a_drawlast(pg, k)
        o = OUTFIT.get(k, 'none') if k else 'none'
        ft = footer(pg, TIPS[t], BM[n % len(BM)], MM[n % len(MM)], o, 'none' if n % 3 else o, SAYS[n % len(SAYS)], ['stand', 'wave', 'cheer'][n % 3])
        bodies.append(hd + body + ft)
    assert len(bodies) == 67, len(bodies)
    # answers p68-69
    half = (len(ANS) + 1) // 2
    for pg, items in ((68, ANS[:half]), (69, ANS[half:])):
        x0, y0, cw, ch = frame(pg)
        b = T(x0 + cw / 2, y0 + 36, 'Answers', 30) + T(x0 + cw / 2, y0 + 60, 'Numbers show the order: 1 = first.', 13, fill=GREY, font='Comic Relief')
        for i, a in enumerate(items):
            p_, rest = a.split(': ', 1)
            b += T(x0 + 10, y0 + 92 + i * 19.5, f'<tspan font-weight="bold">{p_}</tspan>  <tspan font-weight="normal">{rest}</tspan>', 11.5, anchor='start', weight='normal')
        b += char('bibo' if pg == 68 else 'mimi', 'proud', 'none', 'stand', x0 + cw - 50, y0 + ch - 10, 80)
        bodies.append(b + pagenum(pg))
    # p70 draw your own
    x0, y0, cw, ch = frame(70)
    b = header(70, 'Your turn!', TEAL, 'Make your own story!', 'Draw something you do: first, next, last.')
    for j, (lab, col) in enumerate((('First', BLUE), ('Next', YEL), ('Last', LPINK))):
        y = y0 + 110 + j * 165
        b += box(x0 + 20, y, cw - 40, 150, '#FFFDF6', '#C9BFB3', 3, 20, '9 7') + box(x0 + 34, y + 12, 86, 30, col, INK, 2.5, 15) + T(x0 + 77, y + 33, lab, 16, fill='#FFFFFF')
    bodies.append(b + footer(70, 'Ideas: getting dressed, making a sandwich, planting a seed.', 'excited', 'happy', say='Your story!'))
    bodies.append(certificate(71, 'Super Planner!', 'For knowing what comes first, next and last. Great thinking!', '#F5B942'))
    bodies.append(more_books(72))
    return bodies

if __name__ == '__main__':
    bodies = build()
    pdf = export(bodies, OUT, 'before_now_next')
    contact(OUT, 'before_now_next')
    print(pdf, len(bodies))
