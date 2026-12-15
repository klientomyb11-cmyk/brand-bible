"""Shared page kit for the Dec 2026 books (8.5x11, standard color, no bleed). Units: pt."""
import sys, os, math, random, subprocess
sys.path.insert(0, '/home/claude/bibo/book_mazes'); sys.path.insert(1, '/home/claude/bibo/book_kitchen')
from build import char, T, frame, page_svg, W, H, BOT, IN_M, OUT_M, TOP
import props as P
INK = '#3B2E30'; GREY = '#6A5A60'; PINK = '#E9668A'
TEAL = '#2F9E86'; BLUE = '#6FAEE0'; YEL = '#F5B942'; LPINK = '#F28DA6'; PURP = '#9B7FE0'; GREEN = '#6DBE6A'; ORNG = '#FF8A65'

def pagenum(pg):
    x0, y0, cw, ch = frame(pg)
    x = x0 + cw - 4 if pg % 2 == 1 else x0 + 4
    return T(x, H - 14, str(pg), 11, fill='#8A7A80', anchor='end' if pg % 2 == 1 else 'start', weight='normal')

def box(x, y, w, h, fill='#FFFFFF', stroke='#E4D9CC', sw=3, rx=18, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def circ(x, y, r, fill='#FFFFFF', stroke=INK, sw=3, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def blank_circle(x, y, r=20): return circ(x, y, r, dash='5 4')
def num_circle(x, y, n, r=20, fill='#FFFFFF', fg=INK): return circ(x, y, r, fill) + T(x, y + r * .38, str(n), r * 1.05, fill=fg)
def dot(x, y, r=6): return circ(x, y, r)
def wrap(text, n):
    out, line = [], ''
    for w in text.split():
        if len(line) + len(w) + 1 > n and line: out.append(line); line = w
        else: line = (line + ' ' + w).strip()
    return out + [line]
def bubble(x, y, text, size=14, tail='left', fill='#FFFFFF'):
    w = len(text) * size * .56 + 26; h = size * 2
    o = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
    tx = x + 14 if tail == 'left' else x + w - 14
    o += f'<path d="M{tx - 4},{y + h - 2} l{-8 if tail == "left" else 8},12 l{16 if tail == "left" else -4},-12" fill="{fill}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    o += f'<rect x="{tx - 7}" y="{y + h - 5}" width="16" height="5" fill="{fill}"/>'
    return o + T(x + w / 2, y + h * .68, text, size)

# ---------- header / footer ----------
def header(pg, section, col, title, line=None):
    x0, y0, cw, ch = frame(pg)
    b = f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{len(section) * 7.4 + 40:.1f}" height="26" rx="13" fill="{col}"/>' + T(x0 + 14, y0 + 18, section.upper().replace('&AMP;', '&amp;'), 11.5, fill='#FFFFFF', anchor='start')
    lines = wrap(title, 42)
    for i, l in enumerate(lines): b += T(x0 + cw / 2, y0 + 62 + i * 27, l, 23)
    if line: b += T(x0 + cw / 2, y0 + 62 + len(lines) * 27 - 1, line, 15, fill=GREY, font='Comic Relief')
    return b
def footer(pg, tip, b_mood='happy', m_mood='happy', b_out='none', m_out='none', say=None, b_pose='stand', m_pose='stand', mimi=True):
    x0, y0, cw, ch = frame(pg); yb = y0 + ch - 26
    o = char('bibo', b_mood, b_out, b_pose, x0 + 50, yb, 92)
    if say: o += bubble(x0 + 100, yb - 92, say)
    if mimi: o += char('mimi', m_mood, m_out, m_pose, x0 + cw - 50, yb, 88)
    o += T(x0 + cw / 2 + 10, H - BOT - 4, f'<tspan font-weight="bold">Grown-up:</tspan> <tspan font-weight="normal">{tip}</tspan>', 9.5, fill=GREY, weight='normal')
    return o + pagenum(pg)
def area(pg, top=108, h=490):
    x0, y0, cw, ch = frame(pg)
    return x0, y0 + top, cw, h

# ---------- special pages ----------
def title_page(pg, title, sub, col, b_out='none', m_out='none', extra=''):
    x0, y0, cw, ch = frame(pg)
    b = T(x0 + cw / 2, y0 + 70, 'BIBO BOOKS', 22, fill=TEAL) + T(x0 + cw / 2, y0 + 110, 'Bibo and Mimi', 30, font='Comic Relief')
    for i, l in enumerate(title):
        b += (f'<text x="{x0 + cw / 2:.1f}" y="{y0 + 190 + i * 62:.1f}" text-anchor="middle" font-family="Poppins" font-weight="bold" font-size="54" '
              f'fill="{col}" stroke="{INK}" stroke-width="10" stroke-linejoin="round" paint-order="stroke">{l}</text>')
    yy = y0 + 190 + len(title) * 62
    b += box(x0 + cw / 2 - 200, yy - 22, 400, 40, LPINK, INK, 3, 20) + T(x0 + cw / 2, yy + 5, sub, 17, fill='#FFFFFF')
    b += extra
    b += char('bibo', 'excited', b_out, 'cheer', x0 + cw / 2 - 110, y0 + ch - 140, 170) + char('mimi', 'happy', m_out, 'wave', x0 + cw / 2 + 110, y0 + ch - 140, 150)
    b += box(x0 + 40, y0 + ch - 120, cw - 80, 70, '#FFF8EC', '#EFE4D6', 2.5, 16)
    b += T(x0 + cw / 2, y0 + ch - 92, 'This book belongs to:', 16, fill=GREY)
    b += f'<line x1="{x0 + cw / 2 - 150}" y1="{y0 + ch - 64}" x2="{x0 + cw / 2 + 150}" y2="{y0 + ch - 64}" stroke="#C9BFB3" stroke-width="2.5"/>'
    return b + pagenum(pg)
def guide_page(pg, heading, points, closing, col, b_out='none', m_out='none'):
    """grown-up 'how to use this book' page"""
    x0, y0, cw, ch = frame(pg)
    b = T(x0 + cw / 2, y0 + 50, heading, 30)
    y = y0 + 95
    for i, (ttl, txt) in enumerate(points):
        b += num_circle(x0 + 30, y + 6, i + 1, 17, col, '#FFFFFF')
        b += T(x0 + 60, y + 12, ttl, 16, anchor='start')
        for j, l in enumerate(wrap(txt, 72)): b += T(x0 + 60, y + 34 + j * 18, l, 12.5, anchor='start', weight='normal', fill=GREY)
        y += 40 + len(wrap(txt, 72)) * 18 + 8
    for j, l in enumerate(wrap(closing, 70)): b += T(x0 + cw / 2, y + 16 + j * 19, l, 13.5, fill=TEAL)
    b += char('bibo', 'happy', b_out, 'wave', x0 + 60, y0 + ch - 20, 110) + char('mimi', 'happy', m_out, 'stand', x0 + cw - 60, y0 + ch - 20, 100)
    return b + pagenum(pg)
def certificate(pg, title, line, col, b_out='none', m_out='none'):
    x0, y0, cw, ch = frame(pg)
    b = box(x0 + 6, y0 + 6, cw - 12, ch - 40, '#FFFBEF', col, 8, 26) + box(x0 + 22, y0 + 22, cw - 44, ch - 72, 'none', col, 2.5, 18, '8 6')
    b += T(x0 + cw / 2, y0 + 110, 'Certificate of', 26, fill=GREY, font='Comic Relief')
    b += (f'<text x="{x0 + cw / 2:.1f}" y="{y0 + 175:.1f}" text-anchor="middle" font-family="Poppins" font-weight="bold" font-size="48" '
          f'fill="{col}" stroke="{INK}" stroke-width="9" stroke-linejoin="round" paint-order="stroke">{title}</text>')
    b += T(x0 + cw / 2, y0 + 240, 'This certificate is proudly given to', 16, fill=GREY)
    b += f'<line x1="{x0 + 90}" y1="{y0 + 300}" x2="{x0 + cw - 90}" y2="{y0 + 300}" stroke="#C9BFB3" stroke-width="3"/>'
    for i, l in enumerate(wrap(line, 56)): b += T(x0 + cw / 2, y0 + 345 + i * 22, l, 15)
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        b += P.sparkle(x0 + cw / 2 + 200 * math.cos(a) * .0 + (i - 2) * 70, y0 + 420, 13, ['#FFD23F', LPINK, BLUE, GREEN, PURP][i])
    b += char('bibo', 'proud', b_out, 'cheer', x0 + cw / 2 - 120, y0 + ch - 110, 170) + char('mimi', 'excited', m_out, 'cheer', x0 + cw / 2 + 120, y0 + ch - 110, 150)
    b += T(x0 + 110, y0 + ch - 70, 'Date: ____________', 13, fill=GREY, anchor='start', weight='normal')
    return b + pagenum(pg)
MORE = [('Help Me Get Home!', '64 mazes, easy to tricky', BLUE, 'explorer'), ("Bibo's Little Kitchen Disaster", 'A silly story + puzzles', YEL, 'chef'),
        ('Tracing Time', 'Lines, shapes &amp; pictures', GREEN, 'school'), ('Color Mix-Up', 'Mix colors like magic', '#F5B942', 'scientist'),
        ('How Do You Feel?', 'Name big feelings', LPINK, 'none'), ('Hide-and-Seek', 'Look-and-find puzzles', PURP, 'explorer')]
def more_books(pg, skip=None):
    x0, y0, cw, ch = frame(pg)
    b = T(x0 + cw / 2, y0 + 60, 'More Bibo and Mimi fun!', 32) + T(x0 + cw / 2, y0 + 90, 'Collect them all', 16, fill=GREY, font='Comic Relief')
    books = [m for m in MORE if m[0] != skip][:6]
    for i, (t, sub, col, outfit) in enumerate(books):
        bx = x0 + 10 + (i % 2) * (cw / 2); by = y0 + 120 + (i // 2) * 175
        b += f'<rect x="{bx}" y="{by}" width="{cw / 2 - 20}" height="155" rx="18" fill="#FFFFFF" stroke="{col}" stroke-width="3"/>'
        b += f'<rect x="{bx}" y="{by}" width="{cw / 2 - 20}" height="34" rx="16" fill="{col}"/>' + T(bx + (cw / 2 - 20) / 2, by + 23, t, 13.5 if len(t) > 22 else 15, fill='#FFFFFF')
        b += T(bx + 16, by + 70, sub, 12.5, anchor='start', font='Comic Relief', fill=GREY)
        b += char('bibo' if i % 2 == 0 else 'mimi', 'happy', outfit, 'stand', bx + cw / 2 - 80, by + 148, 92)
    b += T(x0 + cw / 2, y0 + ch - 20, 'Also: My Little Bilingual Spanish-English books  ·  Ages 3-5', 13, fill=GREY)
    return b + pagenum(pg)

# ---------- export ----------
def export(bodies, out_dir, name):
    os.makedirs(f'{out_dir}/pages', exist_ok=True)
    pdfs = []
    for i, s in enumerate(bodies, 1):
        svg = f'{out_dir}/pages/p{i:02d}.svg'; open(svg, 'w').write(page_svg(s))
        pdf = f'{out_dir}/pages/p{i:02d}.pdf'; pdfs.append(pdf)
    procs = []
    for i in range(len(bodies)):
        svg = f'{out_dir}/pages/p{i + 1:02d}.svg'
        procs.append(subprocess.Popen(['rsvg-convert', '-f', 'pdf', svg, '-o', pdfs[i]]))
        if len(procs) >= 4: assert procs.pop(0).wait() == 0, svg
    for p in procs: assert p.wait() == 0
    subprocess.run(['pdfunite', *pdfs, f'{out_dir}/{name}_interior.pdf'], check=True)
    return f'{out_dir}/{name}_interior.pdf'
def contact(out_dir, name, pages=None):
    """render page PNG thumbnails and contact sheets for review"""
    os.makedirs(f'{out_dir}/png', exist_ok=True)
    pdf = f'{out_dir}/{name}_interior.pdf'
    subprocess.run(['pdftoppm', '-r', '40', '-png', pdf, f'{out_dir}/png/t'], check=True)
    ims = sorted(f for f in os.listdir(f'{out_dir}/png') if f.startswith('t'))
    for k in range(0, len(ims), 24):
        subprocess.run(f'cd {out_dir}/png && montage {" ".join(ims[k:k + 24])} -tile 8x3 -geometry +4+4 ../sheet{k // 24 + 1}.png', shell=True, check=True)
