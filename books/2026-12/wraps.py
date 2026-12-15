"""Full-wrap KDP covers (8.5x11, 72 pages, standard color on white paper, 0.125in bleed). No spine text under 80 pages."""
import sys, os, subprocess, math
sys.path.insert(0, '/home/claude/bibo/books3')
import covers_v2 as V
from covers import heart, scissors, dash_shape
from build import char, T, INK
import props as P, pics
PAGES = 72; BLEED = 9.0; SPINE = PAGES * 0.002347 * 72; TW, TH = 612, 792
W = BLEED + TW + SPINE + TW + BLEED; H = TH + 2 * BLEED; FX = BLEED + TW + SPINE
OUT = '/home/claude/bibo/books3/wraps'
def burst(cx, cy, r):
    pts = ' '.join(f'{cx + (r if i % 2 == 0 else r * .84) * math.cos(i * math.pi / 18):.1f},{cy + (r if i % 2 == 0 else r * .84) * math.sin(i * math.pi / 18):.1f}' for i in range(36))
    return f'<polygon points="{pts}" fill="#FFD23F" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + T(cx, cy - r * .18, 'AGES', r * .24) + T(cx, cy + r * .36, '3-5', r * .58)
BOOKS = {
    'before_now_next': dict(front=V.b1, bg='#E6F2FC', strip='#6FAEE0', spine='#FFD23F', head='What happens first? What comes next?',
        blurb=['Eggs hatch, flowers grow and snowmen get built,', 'one step at a time! Bibo and Mimi help little ones', 'learn first, next and last: a big early reading', 'and thinking skill.'],
        pts=['3 gentle levels: 2 steps, 3 steps, then 4', 'Before &amp; after, missing middles, patterns', 'Picture stories with Bibo and Mimi', 'Draw-it pages with no wrong answers', 'Answers + a Super Planner certificate'],
        art=lambda x, y: pics.SEQ['flower'][1][0](x - 70, y, .8) + pics.SEQ['flower'][1][2](x, y, .8) + pics.SEQ['flower'][1][3](x + 70, y, .8),
        mascot=('bibo', 'excited', 'gardener', 'wave'), dark=False),
    'cut_and_build': dict(front=V.b2, bg='#F1ECFB', strip='#9B7FE0', spine='#FFD23F', head='Snip it. Stick it. Build it!',
        blurb=['16 cut-and-paste projects that grow with your', 'child: from simple snips to straight shapes', 'to curves and circles. Build a rocket, a castle,', 'a robot, an owl and more!'],
        pts=['Big pieces made for little hands', 'Build mat and pieces face each other', 'Pretty patterned backs: nothing gets ruined', 'No-cut practice pages for every project', 'Skills chart + a Super Builder certificate'],
        art=lambda x, y: scissors(x - 40, y, .9, -20) + dash_shape(f'M{x + 10},{y + 30} L{x + 80},{y + 30} L{x + 45},{y - 30} Z', '#F28DA6'),
        mascot=('bibo', 'proud', 'none', 'cheer'), dark=False),
    'my_body_belongs_to_me': dict(front=lambda: V.b3(('My Body', 'Belongs to Me!'), 52), bg='#FFF1F4', strip='#F28DA6', spine='#2F9E86', head='Big talks, made gentle for little ones.',
        blurb=['With Bibo and Mimi, children learn that their', 'body belongs to them, how to ask first, and', 'that they can always tell a trusted grown-up.', 'Warm, simple and never scary.'],
        pts=['Swimsuit rule and private parts, kindly', 'Safe and uh-oh feelings and touches', 'Surprises vs. secrets, and No, Go, Tell', 'My 5 helpers hand + promise poster', 'A grown-up guide at the front and back'],
        art=lambda x, y: heart(x, y, 1.1),
        mascot=('mimi', 'happy', 'none', 'wave'), dark=False),
}
def wrap(name, d):
    b = f'<rect width="{W:.2f}" height="{H}" fill="{d["bg"]}"/>'
    b += f'<rect x="0" y="{BLEED + TH - 74}" width="{W:.2f}" height="{74 + BLEED}" fill="{d["strip"]}"/>'
    b += f'<rect x="{BLEED + TW:.2f}" y="0" width="{SPINE:.2f}" height="{H}" fill="{d["spine"]}"/>'
    b += f'<g transform="translate({FX:.2f},{BLEED})">{d["front"]()}</g>'
    # back panel
    x0 = BLEED + 36
    b += T(BLEED + TW / 2, BLEED + 70, 'BIBO BOOKS', 20, fill='#2F9E86') + T(BLEED + TW / 2, BLEED + 112, d['head'], 25)
    for i, l in enumerate(d['blurb']): b += T(BLEED + TW / 2, BLEED + 152 + i * 24, l, 15.5, font='Comic Relief', weight='normal')
    for i, p in enumerate(d['pts']):
        y = BLEED + 290 + i * 34
        b += f'<circle cx="{x0 + 14}" cy="{y - 6}" r="9" fill="#FFD23F" stroke="{INK}" stroke-width="2"/>' + T(x0 + 34, y, p, 15, anchor='start')
    b += f'<rect x="{x0}" y="{BLEED + 470}" width="250" height="180" rx="20" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>' + d['art'](x0 + 125, BLEED + 560)
    who, mood, outfit, pose = d['mascot']
    b += char(who, mood, outfit, pose, x0 + 320, BLEED + 700, 120)
    b += burst(x0 + 450, BLEED + 520, 58) + T(x0 + 450, BLEED + 600, 'No reading needed', 14)
    # barcode zone (bottom right of back panel) is kept clear
    b += T(BLEED + 36, BLEED + TH - 30, 'Bibo and Mimi Little Learners', 16, fill='#FFFFFF', anchor='start')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W / 72:.4f}in" height="{H / 72:.4f}in" viewBox="0 0 {W:.2f} {H:.2f}">{b}</svg>'
    os.makedirs(OUT, exist_ok=True)
    open(f'{OUT}/{name}_wrap.svg', 'w').write(svg)
    subprocess.run(['rsvg-convert', '-f', 'pdf', f'{OUT}/{name}_wrap.svg', '-o', f'{OUT}/{name}_cover.pdf'], check=True)
    subprocess.run(['rsvg-convert', '-w', '2400', f'{OUT}/{name}_wrap.svg', '-o', f'{OUT}/{name}_cover.png'], check=True)
    open(f'{OUT}/{name}_front.svg', 'w').write(V.svg_front(d['front']()))
    subprocess.run(['rsvg-convert', '-w', '1600', f'{OUT}/{name}_front.svg', '-o', f'{OUT}/{name}_front.png'], check=True)
if __name__ == '__main__':
    for n, d in BOOKS.items(): wrap(n, d)
    print('wrap size in:', round(W / 72, 4), 'x', round(H / 72, 4), 'spine', round(SPINE / 72, 4))
