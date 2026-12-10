"""Same 12 s timeline as proto_bibo.py, with the NEW-design Bibo rig (bibo_v2)."""
import os, sys, time, json, subprocess
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'toolkit'))
import render as R, proto_bibo as P, bibo_v2 as B
from puppet import blend_hsv
W, H, FPS, DUR = 1920, 1080, 24, 12.0
OUT = '/home/claude/bibo/studio/proto2d_v2'; os.makedirs(OUT + '/frames', exist_ok=True)
BG = P.frame_svg(0).split('<defs>\n<radialGradient')[0]
def mhex(m):
    t = R.MOOD_COLOR.get(m); return B.COL['body'] if t is None else R.mix(B.COL['body'], t, .88)
def frame_svg(t):
    face = 'happy'; col = mhex('happy')
    for i, (tk, m) in enumerate(P.MOODS[1:]):
        if t >= tk:
            k = min(1, (t - tk) / .5); col = blend_hsv(mhex(P.MOODS[i][1]), mhex(m), k); face = m if k > .5 else P.MOODS[i][1]
    p = B.base_pose(x=520, y=930, scale=1.2, face=face, color=col)
    P.idle(t, p)
    for at in (1.2, 5.0, 11.2): P.blink(t, p, at)
    if t >= 2.0: p['x'] = 1400 if t > 4.6 else p['x']
    P.hop_walk(t, p, 2.0, 4.6, 520, 1400, hops=3)
    P.wave(t, p, 4.7, 6.0); P.talk(t, p, 4.8, 5.9)
    if face == 'excited': P.jump_cheer(t, p, 6.6)
    P.droop(t, p, 8.3, 10.6)
    return BG + B.character(p) + '</svg>'
def one(n):
    subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H), '-o', f'{OUT}/frames/f_{n:04d}.png'], input=frame_svg(n / FPS).encode(), check=True)
if __name__ == '__main__':
    t0 = time.time(); N = int(DUR * FPS)
    with Pool(2) as pool: pool.map(one, range(N), chunksize=8)
    el = time.time() - t0
    json.dump({'frames': N, 'seconds': round(el, 1), 'sec_per_frame': round(el / N, 3)}, open(OUT + '/timing.json', 'w')); print(open(OUT + '/timing.json').read())
