"""Episode framework v1 (Dec 30, 2026), extracted from EP001. Every Bibo & Mimi episode in the EP001 format uses this.

An episode file defines: staging, DLG lines, mood keys, SHOTS [(name, start, end, fn)], SFX events, music plan,
HOOKS {variant: fn} for the first shot (kids / ig / fb) and CHALLENGE (start, end) for the YouTube challenge cut.
Outputs (per episode, in OUT):
  <ep>_yt.mp4  full episode, kids hook        (YouTube Short A, made for kids)
  <ep>_ig.mp4  same episode, parents hook      (Instagram Reel)
  <ep>_fb.mp4  same episode, 30+ hook          (Facebook Reel)
  <ep>_ytB.mp4 challenge cut                   (YouTube Short B)
  covers: <ep>_<variant>_cover.jpg (frame at 1.4 s, hook visible)
"""
import os, sys, math, json, subprocess, time, base64
from multiprocessing import Pool
from ep_lib import *

_EP = None
def _job_fn(args): return _EP._job(args)

class Episode:
    def __init__(self, name, out, end, shots, dlg, bibo, mimi, sfx, music, hooks, challenge, extra_cuts=()):
        self.name, self.out, self.end, self.shots = name, out, end, shots
        self.dlg, self.B, self.M, self.sfx, self.music = dlg, bibo, mimi, sfx, music
        self.hooks, self.challenge = hooks, challenge
        os.makedirs(out, exist_ok=True)
        for t0, a, sp, txt in dlg: a.say(t0, sp, txt)
        cuts = [a for _, a, _, _ in shots] + list(extra_cuts)
        bibo.cuts = mimi.cuts = cuts
        self.variant = 'kids'
    # ---------- frames ----------
    def fn_at(self, t):
        for i, (name, a, b, fn) in enumerate(self.shots):
            if a <= t < b:
                if i == 0 and self.variant in self.hooks: return self.hooks[self.variant]
                return fn
        return self.shots[-1][3]
    def frame_svg(self, t): return svg_doc(self.fn_at(t)(t))
    def still(self, ts, variant='kids'):
        self.variant = variant
        for t in ts:
            subprocess.run(['rsvg-convert', '-o', f'{self.out}/still_{variant}_{t:05.2f}.png'], input=self.frame_svg(t).encode(), check=True)
    # ---------- render ----------
    def _job(self, args):
        n, path, variant = args; self.variant = variant
        r = subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H), '-f', 'png', '-o', path], input=self.frame_svg(n / FPS).encode())
        return n, r.returncode
    def render_shot(self, name, a, b, variant='kids'):
        tag = name if variant == 'kids' else f'{name}_{variant}'
        fr = f'{self.out}/frames/{tag}'; os.makedirs(fr, exist_ok=True)
        n0, n1 = int(round(a * FPS)), int(round(b * FPS))
        global _EP; _EP = self   # fork start: workers inherit the episode, nothing local gets pickled
        with Pool(2) as pool: res = pool.map(_job_fn, [(n, f'{fr}/f_{n - n0:04d}.png', variant) for n in range(n0, n1)], chunksize=4)
        bad = [n for n, rc in res if rc]; assert not bad, f'{tag}: failed frames {bad[:8]}'
        tmp = f'{self.out}/{tag}.tmp.mp4'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', f'{fr}/f_%04d.png', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                        '-pix_fmt', 'yuv420p', tmp], check=True)
        os.replace(tmp, f'{self.out}/{tag}.mp4'); subprocess.run(['rm', '-rf', fr])
        return f'{self.out}/{tag}.mp4'
    def render(self, only=None):
        t0 = time.time()
        for i, (name, a, b, fn) in enumerate(self.shots):
            if only and name not in only: continue
            self.render_shot(name, a, b)
            if i == 0:
                for v in self.hooks:
                    if v != 'kids': self.render_shot(name, a, b, v)
            print(self.name, name, round(time.time() - t0), flush=True)
    # ---------- audio ----------
    def audio(self, path):
        import sfx2; from sfx2 import SFX
        sys.path.insert(0, '/home/claude/bibo'); import sound
        mx = sound.Mix(self.end + 1)
        for t0, a, sp, txt in self.dlg: mx.add(sound.load_wav(line(sp, txt)['f']), t0, 1.0, 'voice')
        for style, a, b, g, seed in self.music: mx.music(style, a, b, g, seed=seed)
        for ev in self.sfx:
            t0, k = ev[0], ev[1]; vol = ev[2] if len(ev) > 2 else .8
            x = sfx2.rattle(ev[3]) if k == 'rattle' and len(ev) > 3 else SFX[k]
            mx.add(x, t0, vol)
        mx.render(path, self.end)
    def _loudnorm(self, wav):
        meas = subprocess.run(['ffmpeg', '-hide_banner', '-i', wav, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
        m = json.loads(meas[meas.rindex('{'):meas.rindex('}') + 1])
        return (f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
                f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    def final(self):
        wav = f'{self.out}/{self.name}_mix.wav'; self.audio(wav); ln = self._loudnorm(wav)
        outs = {}
        for v in ['kids'] + [k for k in self.hooks if k != 'kids']:
            first = self.shots[0][0] + ('' if v == 'kids' else f'_{v}')
            lst = f'{self.out}/{self.name}_{v}.txt'
            open(lst, 'w').write(''.join(f"file '{self.out}/{first if i == 0 else n}.mp4'\n" for i, (n, a, b, f) in enumerate(self.shots)))
            vid = f'{self.out}/{self.name}_{v}_video.mp4'
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
            tag = {'kids': 'yt', 'ig': 'ig', 'fb': 'fb'}[v]; dst = f'{self.out}/{self.name}_{tag}.mp4'
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', ln, '-ar', '48000',
                            '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', dst], check=True)
            os.remove(vid); outs[v] = dst
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '1.4', '-i', dst, '-frames:v', '1', '-q:v', '2', f'{self.out}/{self.name}_{tag}_cover.jpg'], check=True)
        a, b = self.challenge   # YouTube Short B: the challenge game on its own (re-encode for an exact cut)
        dst = f'{self.out}/{self.name}_ytB.mp4'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{a}', '-i', outs['kids'], '-t', f'{b - a}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                        '-pix_fmt', 'yuv420p', '-af', 'afade=t=out:st=%.2f:d=0.4' % (b - a - .4), '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', dst], check=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '1.0', '-i', dst, '-frames:v', '1', '-q:v', '2', f'{self.out}/{self.name}_ytB_cover.jpg'], check=True)
        return outs
    def main(self, argv):
        cmd = argv[1]
        if cmd == 'still': self.still([float(x) for x in argv[3:]], argv[2])
        elif cmd == 'render': self.render(argv[2:] or None)
        elif cmd == 'final': print(self.final())
        elif cmd == 'all': self.render(); print(self.final())

# ---------------- shared segments ----------------
def bg_pastel(t, c1='#FFF1D6', c2='#FFD9EA'):
    dots = ''.join(f'<circle cx="{(i * 173) % 1080}" cy="{(i * 311 + t * 20) % 1920:.0f}" r="{10 + (i % 4) * 6}" fill="#FFFFFF" opacity=".45"/>' for i in range(26))
    return (f'<defs><linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#pg)"/>{dots}')
def card_box(cx, cy, size, inner, k=1., fill='#FFFFFF', dashed=False, rx=34):
    h = size / 2; d = ' stroke-dasharray="26 16"' if dashed else ''
    return f'<g transform="translate({cx:.1f} {cy:.1f}) scale({k:.3f})"><rect x="{-h}" y="{-h}" width="{size}" height="{size}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="9"{d}/>{inner}</g>'

def challenge(t, C, B, M, extra_chars=''):
    """the 5-second challenge segment (EP001 s8, generalised). C keys:
    t0 start, title (list of words, last highlighted), top (list of inner-svg for 0-3 top cards, or None), options: list of
    (inner_svg, label) shown in a row (choice games) or None, answer_svg (mystery card after reveal) or answer index,
    timer0, wrong (t0, t1, svg-in-thought) or None, reveal, like_t, like_text, pose(t, pb, pm) optional"""
    t0 = C['t0']; ui = bg_pastel(t, *C.get('bg', ('#FFF1D6', '#FFD9EA')))
    ui += pop_words(C['title'], 540, 170, C.get('title_size', 96), t, t0 + .15, .22, cols={len(C['title']) - 1: '#FFD84D'})
    reveal = C['reveal']
    if C.get('top'):
        n = len(C['top']); xs = [540 + (i - (n - 1) / 2) * 350 for i in range(n)]
        for i, (x, inner) in enumerate(zip(xs, C['top'])):
            k = back((t - t0 - .3 - i * .15) / .3)
            if k > 0: ui += card_box(x, 520 + 6 * math.sin(t * 2.5 + i), 280, inner, k) + pill(x, 690, str(i + 1), 44, ['#4FB39A', '#FFA94D', '#FF7FB5'][i % 3], k=k)
        k = back((t - t0 - .8) / .35)
        if k > 0:
            fl = abs(math.cos((t - reveal) / .4 * math.pi)) if reveal <= t < reveal + .4 else 1.
            bob = 1 + (.04 * math.sin(t * 6) if t < reveal else 0)
            inner = (text(0, 0, '?', 230, '#FFA94D', sw=22) if t < reveal + .2 else C['answer_svg'])
            ui += f'<g transform="translate(530 1000) scale(.9) scale({k * fl * bob:.3f} {k * bob:.3f})">' + card_box(0, 0, 340, inner, 1, '#FFF7E0' if t < reveal + .2 else '#FFFFFF', t < reveal + .2, 40) + '</g>'
        spot = (530, 1000, 230)
    else:   # choice game: options in a row, the right one gets the spotlight
        opts = C['options']; n = len(opts); xs = [540 + (i - (n - 1) / 2) * 330 for i in range(n)]
        for i, (x, (inner, lab)) in enumerate(zip(xs, opts)):
            k = back((t - t0 - .35 - i * .15) / .3)
            if k > 0:
                ui += card_box(x, 760 + 6 * math.sin(t * 2.5 + i), 300, inner, k)
                if lab: ui += pill(x, 950, lab, 40, ['#4FB39A', '#FFA94D', '#FF7FB5'][i % 3], k=k)
        ai = C['answer']; spot = (xs[ai], 770, 210)
    tt0 = C['timer0']; t1 = tt0 + 5
    if tt0 - .3 <= t < t1 + .4:
        kk = back((t - tt0 + .3) / .3); frac = 1 - clamp((t - tt0) / 5); left = t1 - t
        tx, ty = C.get('timer_xy', (890, 1000) if C.get('top') else (540, 1170))
        ui += f'<g transform="translate({tx} {ty}) scale({kk:.3f})">{ring_timer(0, 0, 92, frac, left if t >= tt0 else 5, t)}</g>'
    pb = B.base(t, 200, 1745, 1.45); pm = M.base(t, 880, 1745, 1.45)
    pm['look'] = (-14, -8); pb['look'] = (10, -8)
    for p in (pb, pm): hop(p, t, reveal + .25, .45, 90)
    if t > C['like_t']: wave_arm(pb, t, C['like_t'], C['like_t'] + 2.3, 'R')
    if C.get('pose'): C['pose'](t, pb, pm)
    ui += B.draw(pb, 'b') + M.draw(pm, 'm') + extra_chars
    if C.get('wrong'):
        w0, w1, svg = C['wrong']
        if w0 <= t <= w1: ui += thought(195, 1000 if C.get('top') else 1250, 190, 150, svg, back((t - w0) / .3) * (1 - seg(t, w1 - .2, w1)))
    if t >= reveal + .1:
        sk = seg(t, reveal + .1, reveal + .4) * (1 - seg(t, C['like_t'] - .2, C['like_t'] + .3)); sx, sy, sr = spot
        ui += f'<path fill-rule="evenodd" d="M0,0 H{W} V{H} H0Z M{sx - sr},{sy} a{sr},{sr} 0 1,0 {2 * sr},0 a{sr},{sr} 0 1,0 {-2 * sr},0Z" fill="#1a1a2e" opacity="{.5 * sk:.2f}"/>'
        ui += sparkles(sx, sy, t, 6, sr - 20, 1.2, 21) if t < C['like_t'] + .7 else ''
    if t > C['like_t']:
        kb = back((t - C['like_t']) / .35)
        ui += pill(540, 1318, C.get('like_text', 'Got it? Give it a like!'), 50, '#FF7FB5', k=kb) + heart(540, 1222 - 10 * abs(math.sin(t * 6)), 1.25 * kb)
    ui += iris(1 - seg(t, t0, t0 + .4))
    return ui

_COV = {}
def cover_href(path, out='/tmp'):
    if path not in _COV:
        tmp = f'{out}/_cov_{abs(hash(path)) % 99999}_{os.getpid()}.jpg'   # per-process: pool workers raced on one file
        subprocess.run(['convert', path, '-resize', '620x', '-quality', '90', tmp], check=True)
        _COV[path] = 'data:image/jpeg;base64,' + base64.b64encode(open(tmp, 'rb').read()).decode()
    return _COV[path]
def book_showcase(t, t0, end, cover, l1, l2, B, M, extra=''):
    lt = t - t0
    rays = ''.join(f'<path d="M0,0 L{1500 * math.cos(math.radians(a - 6)):.0f},{1500 * math.sin(math.radians(a - 6)):.0f} L{1500 * math.cos(math.radians(a + 6)):.0f},{1500 * math.sin(math.radians(a + 6)):.0f}Z" fill="#FFFFFF" opacity=".35"/>' for a in range(0, 360, 24))
    ui = bg_pastel(t, '#FFF3C4', '#FFD9EA') + f'<g transform="translate(540 820) rotate({t * 10:.1f})">{rays}</g>'
    k = back(lt / .45); fy = 820 + 10 * math.sin(t * 2.2)
    ui += (f'<g transform="translate(540 {fy:.1f}) rotate({-2 + 1.5 * math.sin(t * 1.6):.2f}) scale({k:.3f})"><rect x="-322" y="-415" width="644" height="830" rx="18" fill="#1a1a2e" opacity=".25" transform="translate(14 16)"/>'
           f'<image x="-310" y="-401" width="620" height="802" href="{cover_href(cover)}"/><rect x="-310" y="-401" width="620" height="802" rx="6" fill="none" stroke="{INK}" stroke-width="8"/></g>')
    ui += sparkles(540, 820, t, 7, 420, 1.3, 33)
    sz2 = 76 if measure(l2, 76) < 1000 else int(76 * 990 / measure(l2, 76))
    ui += text(540, 170, l1, 64, '#FFFFFF', k=back((lt - .15) / .3)) + text(540, 268, l2, sz2, '#FFD84D', k=back((lt - .3) / .3))
    pb = B.base(t, 205, 1760, 1.3); pm = M.base(t, 875, 1760, 1.3)
    wave_arm(pb, t, t0 + .2, end - .2, 'R'); wave_arm(pm, t, t0 + .5, end - .2, 'L'); pm['look'] = (-6, -6); pb['look'] = (6, -6)
    ui += B.draw(pb, 'b') + M.draw(pm, 'm') + extra
    ui += flash(seg(t, end - .5, end), '#FFF6E8')
    return ui

COVERS = dict(
    before_now_next='/home/claude/bibo/pkg/BIBO & MIMI/BOOKS/2026-12 next 3 books/before_now_next_front.png',
    cut_and_build='/home/claude/bibo/pkg/BIBO & MIMI/BOOKS/2026-12 next 3 books/cut_and_build_front.png',
)
def hook_banner(t, s, col='#FF7FB5', y=560, size=54):
    """platform hook line (IG parents / FB 30+) over the kids title, on screen from frame 0"""
    k = 1   # on screen from frame 0 (hook rule)
    size = min(size, int(size * 900 / max(1, measure(s, size))))
    return pill(540, y, s, size, col, k=k)
