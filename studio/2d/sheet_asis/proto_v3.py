"""Bibo motion test using ONLY the owner's sheet drawings, unchanged.
Allowed operations: move, scale, squash/stretch, tilt, swap between sheet drawings, mood recolour of the body colour."""
import sys, os, math, time, json, subprocess, colorsys
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/home/claude/klientomyb11-cmyk/brand-bible/studio/2d'); sys.path.insert(0, '/home/claude/klientomyb11-cmyk/brand-bible/toolkit')
import render as R, proto_bibo as P
from puppet import blend_hsv, rgb2hex
W, H, FPS, DUR = 1920, 1080, 24, 12.0
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/frames'; os.makedirs(OUT, exist_ok=True)

bg_svg = P.frame_svg(0).split('<defs>\n<radialGradient')[0] + '</svg>'
BG = cv2.cvtColor(cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H)], input=bg_svg.encode(), capture_output=True).stdout, np.uint8), cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)

UP = 3.1
def load(n, up=UP):
    a = np.asarray(Image.open(f'{D}/lib/{n}.png'))
    return cv2.resize(a, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC)
S = {n: load(n) for n in ('bibo_front_happy', 'bibo_side', 'bibo_laughing', 'bibo_excited', 'bibo_angry')}
S['bibo_wave'] = load('bibo_wave', 2.45)

hsv0 = cv2.cvtColor(S['bibo_front_happy'][..., :3], cv2.COLOR_RGB2HSV).astype(np.float32)
sel = (S['bibo_front_happy'][..., 3] > 200) & (hsv0[..., 1] > 60) & (hsv0[..., 2] > 120)
Hb, Sb, Vb = [float(np.median(hsv0[..., i][sel])) for i in range(3)]
BASE = rgb2hex(colorsys.hsv_to_rgb(Hb / 180, Sb / 255, Vb / 255))
def mood_hex(m):
    t = R.MOOD_COLOR.get(m); return BASE if t is None else R.mix(BASE, t, .88)

_rc = {}
def recolor(name, hexcol):
    """only the teal body pixels change hue; light belly follows; horns, eyes, cheeks, outline untouched"""
    key = (name, hexcol)
    if key in _rc: return _rc[key]
    spr = S[name]
    if hexcol == BASE: return spr
    r, g, b = [int(hexcol[i:i + 2], 16) / 255 for i in (1, 3, 5)]; ht, st, vt = colorsys.rgb_to_hsv(r, g, b)
    hsv = cv2.cvtColor(spr[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32)
    dh = np.abs(hsv[..., 0] - Hb); dh = np.minimum(dh, 180 - dh)
    m = ((dh < 18) & (hsv[..., 1] > 9) & (hsv[..., 2] > 60)) | ((dh < 30) & (hsv[..., 1] > 8) & (hsv[..., 1] < 55) & (hsv[..., 2] > 180))   # body + pale belly
    hsv[..., 0][m] = ht * 180
    hsv[..., 1][m] = np.clip(hsv[..., 1][m] * (st * 255 / Sb), 0, 255)
    hsv[..., 2][m] = np.clip(hsv[..., 2][m] * (vt * 255 / Vb), 0, 255)
    out = spr.copy(); out[..., :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    if len(_rc) > 400: _rc.clear()
    _rc[key] = out; return out

def composite(canvas, spr, x, y_feet, sx, sy, tilt):
    h, w = spr.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h), tilt, 1.0); M[0] *= sx; M[1] *= sy
    M[0, 2] += x - w / 2 * sx; M[1, 2] += y_feet - h * sy
    wp = cv2.warpAffine(spr, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    a = wp[..., 3:4].astype(np.float32) / 255
    canvas[:] = (canvas * (1 - a) + wp[..., :3] * a).astype(np.uint8)

MOODS = [(0, 'happy'), (6.0, 'excited'), (8.3, 'mad'), (10.4, 'happy')]
def frame(t):
    col = mood_hex('happy')
    for i, (tk, m) in enumerate(MOODS[1:]):
        if t >= tk: col = blend_hsv(mood_hex(MOODS[i][1]), mood_hex(m), min(1, (t - tk) / .5))
    p = dict(x=520, y=938, squash=1.0, tilt=0, armL=0, armR=0, footL=0, footR=0, tuft=0, look=(0, 0))
    P.idle(t, p)
    if t >= 2.0: p['x'] = 1400 if t > 4.6 else p['x']
    P.hop_walk(t, p, 2.0, 4.6, 520, 1400, hops=3)
    pose = 'bibo_front_happy'
    if 2.0 <= t <= 4.6: pose = 'bibo_side'
    elif 4.6 < t < 6.0: pose = 'bibo_wave'; p['tilt'] += 4 * math.sin((t - 4.6) * 9)       # sway with the sheet's waving drawing
    elif 6.0 <= t < 8.3: pose = 'bibo_excited'; P.jump_cheer(t, p, 6.6)
    elif 8.3 <= t < 10.4: pose = 'bibo_angry'; p['squash'] *= 1 + .03 * math.sin(t * 30) * (t < 9.2)   # angry shake
    elif t >= 10.4: pose = 'bibo_laughing'; p['y'] -= 14 * abs(math.sin(t * 7))
    # pose swaps get a tiny squash "pop" so they read as a cut, not a glitch
    for tk in (2.0, 4.6, 6.0, 8.3, 10.4):
        if 0 <= t - tk < .12: p['squash'] *= .9 + (t - tk) / .12 * .1
    c = BG.copy()
    cv2.ellipse(c, (int(p['x']), 944), (int(150 / math.sqrt(p['squash'])), 13), 0, 0, 360, (222, 190, 168), -1, cv2.LINE_AA)
    sq = p['squash']
    composite(c, recolor(pose, col), p['x'], p['y'], 1 / math.sqrt(sq), math.sqrt(sq), -p['tilt'])
    return c

if __name__ == '__main__':
    t0 = time.time(); N = int(DUR * FPS)
    for n in range(N):
        cv2.imwrite(f'{OUT}/f_{n:04d}.jpg', cv2.cvtColor(frame(n / FPS), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
    el = time.time() - t0
    json.dump({'frames': N, 'seconds': round(el, 1), 'sec_per_frame': round(el / N, 3), 'base': BASE}, open(D + '/timing.json', 'w'))
    print(open(D + '/timing.json').read())
