"""2D prototype: 12 s of Bibo built from reusable clips (idle, blink, hop-walk, wave+talk, mood change, droop).
Renders 1920x1080 @ 24 fps on the cloud side. Timing is logged for the 2D vs 3D comparison."""
import os, sys, math, time, subprocess, json
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from puppet import character, mood_hex, blend_hsv
W, H, FPS, DUR = 1920, 1080, 24, 12.0
OUT = '/home/claude/bibo/studio/proto2d'; os.makedirs(OUT + '/frames', exist_ok=True)

def ease(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def seg(t, a, b): return ease((t - a) / (b - a))

# ---------- reusable clip functions (the "animation library") ----------
def idle(t, p):             # breathing + tuft sway
    p['squash'] *= 1 + .018 * math.sin(t * 2 * math.pi / 2.2); p['tuft'] += 6 * math.sin(t * 2.6)
def blink(t, p, at):        # 0.18 s blink
    x = (t - at) / .18
    if 0 <= x <= 1: p['blink'] = math.sin(x * math.pi)
def hop_walk(t, p, t0, t1, x0, x1, hops=3):
    if not (t0 <= t <= t1): return
    u = (t - t0) / (t1 - t0); ph = (u * hops) % 1
    p['x'] = x0 + (x1 - x0) * u
    p['y'] -= 70 * math.sin(ph * math.pi)                       # arc
    p['squash'] *= 1 + .12 * math.cos(ph * 2 * math.pi)         # stretch in air, squash on landing
    p['footL'] = 10 * max(0, math.sin(ph * 2 * math.pi)); p['footR'] = 10 * max(0, -math.sin(ph * 2 * math.pi))
    p['armL'] = p['armR'] = 18 * math.sin(ph * math.pi)
    p['tilt'] = 4 * math.sin(ph * 2 * math.pi)
def wave(t, p, t0, t1):
    if t0 <= t <= t1:
        k = seg(t, t0, t0 + .25) * (1 - seg(t, t1 - .25, t1))
        p['armR'] = k * (55 + 22 * math.sin((t - t0) * 14))
def talk(t, p, t0, t1):     # stand-in for audio-driven lip-sync
    if t0 <= t <= t1:
        seq = ['talk_mid', 'talk_open', 'talk_o', 'talk_mid', 'talk_rest', 'talk_open', 'talk_mid', 'talk_rest']
        p['mouth'] = seq[int((t - t0) * 9) % len(seq)]
def jump_cheer(t, p, t0):
    u = (t - t0) / .7
    if 0 <= u <= 1:
        p['y'] -= 160 * math.sin(u * math.pi); p['squash'] *= 1 + .15 * math.sin(u * math.pi)
        p['armL'] = p['armR'] = 70 * math.sin(u * math.pi)
def droop(t, p, t0, t1):
    k = seg(t, t0, t0 + .5) * (1 - seg(t, t1 - .4, t1))
    p['squash'] *= 1 - .07 * k; p['armL'] -= 25 * k; p['armR'] -= 25 * k; p['look'] = (0, 6 * k); p['tilt'] += -3 * k

# mood track: (time, mood) keys; colour blends through HSV over 0.5 s, face switches at the blend midpoint
MOODS = [(0, 'happy'), (6.0, 'excited'), (8.3, 'sad'), (10.4, 'happy')]
def mood_at(t, who='bibo'):
    cur = MOODS[0][1]; col = mood_hex(who, cur)
    for i, (tk, m) in enumerate(MOODS[1:]):
        prev = MOODS[i][1]
        if t >= tk:
            k = min(1, (t - tk) / .5)
            col = blend_hsv(mood_hex(who, prev), mood_hex(who, m), k)
            cur = m if k > .5 else prev
    return cur, col

def frame_svg(t):
    face, col = mood_at(t)
    p = dict(x=520, y=930, scale=2.3, squash=1.0, tilt=0, armL=0, armR=0, footL=0, footR=0, tuft=0,
             face=face, mouth=None, blink=0, look=(0, 0), color=col, fx=())
    idle(t, p)
    for at in (1.2, 5.0, 11.2): blink(t, p, at)
    if t >= 2.0: p['x'] = 1400 if t > 4.6 else p['x']
    hop_walk(t, p, 2.0, 4.6, 520, 1400, hops=3)
    wave(t, p, 4.7, 6.0); talk(t, p, 4.8, 5.9)
    if face == 'excited': p['fx'] = ('sparkle',); jump_cheer(t, p, 6.6)
    if face == 'sad': p['fx'] = ('tear',)
    droop(t, p, 8.3, 10.6)
    bg = (f'<defs><linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4EA"/><stop offset="1" stop-color="#FFE3D3"/></linearGradient></defs>'
          f'<rect width="{W}" height="{H}" fill="url(#wall)"/><rect y="930" width="{W}" height="150" fill="#F6CFAE"/>'
          f'<rect y="926" width="{W}" height="8" fill="#E9B78F"/>'
          f'<circle cx="1600" cy="240" r="120" fill="#FFE8A8" opacity=".6"/><rect x="160" y="200" width="300" height="230" rx="20" fill="#CDEBFF" stroke="#E9B78F" stroke-width="10"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{bg}{character("bibo", p)}</svg>'

def render_one(n):
    svg = frame_svg(n / FPS)
    subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H), '-o', f'{OUT}/frames/f_{n:04d}.png'], input=svg.encode(), check=True)

if __name__ == '__main__':
    N = int(DUR * FPS); t0 = time.time()
    with Pool(2) as pool: pool.map(render_one, range(N), chunksize=8)
    el = time.time() - t0
    json.dump({'frames': N, 'seconds': round(el, 1), 'sec_per_frame': round(el / N, 3), 'machine': 'cloud workspace, 2 CPU, no GPU'},
              open(OUT + '/timing.json', 'w'), indent=1)
    print(open(OUT + '/timing.json').read())
