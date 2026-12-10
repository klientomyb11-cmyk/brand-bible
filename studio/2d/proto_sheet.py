"""Same 12 s timeline as the original-design prototype, but with the Dec 8 character-sheet Bibo,
animated as cut-out sprites taken straight from the sheet (no redraw)."""
import sys, os, math, time, json, subprocess, colorsys
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/home/claude/klientomyb11-cmyk/brand-bible/studio/2d'); sys.path.insert(0, '/home/claude/klientomyb11-cmyk/brand-bible/toolkit')
import render as R
from puppet import blend_hsv, rgb2hex
import proto_bibo as P
W, H, FPS, DUR = 1920, 1080, 24, 12.0
D = '/home/claude/bibo/studio/proto2d_sheet'; os.makedirs(D + '/frames', exist_ok=True)

# background identical to the original-design prototype
bg_svg = P.frame_svg(0).split('<g transform')[0] + '</svg>'
bg = cv2.cvtColor(cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H)], input=bg_svg.encode(), capture_output=True).stdout, np.uint8), cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)

S = {n: np.asarray(Image.open(f'{D}/{n}.png')) for n in ('front', 'side', 'excited', 'surprised', 'silly', 'confused')}
UP = 3.3
S = {n: cv2.resize(v, None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC) for n, v in S.items()}

# sheet base colour, measured from the art
hsv0 = cv2.cvtColor(S['front'][..., :3], cv2.COLOR_RGB2HSV).astype(np.float32)
sel = (S['front'][..., 3] > 200) & (hsv0[..., 1] > 60) & (hsv0[..., 2] > 120)
Hb, Sb, Vb = [float(np.median(hsv0[..., i][sel])) for i in range(3)]
base_hex = rgb2hex(colorsys.hsv_to_rgb(Hb / 180, Sb / 255, Vb / 255))
def mood_hex(m):
    t = R.MOOD_COLOR.get(m)
    return base_hex if t is None else R.mix(base_hex, t, .88)

def recolor(spr, hexcol):
    if hexcol == base_hex: return spr
    r, g, b = [int(hexcol[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    ht, st, vt = colorsys.rgb_to_hsv(r, g, b)
    hsv = cv2.cvtColor(spr[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32)
    dh = np.abs(hsv[..., 0] - Hb); dh = np.minimum(dh, 180 - dh)
    m = (dh < 14) & (hsv[..., 1] > 35)
    hsv[..., 0][m] = ht * 180
    hsv[..., 1][m] = np.clip(hsv[..., 1][m] * (st * 255 / Sb), 0, 255)
    hsv[..., 2][m] = np.clip(hsv[..., 2][m] * (vt * 255 / Vb), 0, 255)
    out = spr.copy(); out[..., :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    return out

def composite(canvas, spr, x, y_feet, sx, sy, tilt):
    h, w = spr.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h), tilt, 1.0); M[0] *= sx; M[1] *= sy
    M[0, 2] += x - w / 2 * sx; M[1, 2] += y_feet - h * sy
    warped = cv2.warpAffine(spr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = warped[..., 3:4].astype(np.float32) / 255
    canvas[:] = (canvas * (1 - a) + warped[..., :3] * a).astype(np.uint8)

def frame(t):
    face, _ = P.mood_at(t)
    col = None
    # same mood track as the original prototype, but on the sheet palette
    cur = P.MOODS[0][1]; col = mood_hex(cur)
    for i, (tk, m) in enumerate(P.MOODS[1:]):
        if t >= tk: col = blend_hsv(mood_hex(P.MOODS[i][1]), mood_hex(m), min(1, (t - tk) / .5))
    p = dict(x=520, y=930, squash=1.0, tilt=0, armL=0, armR=0, footL=0, footR=0, tuft=0, look=(0, 0))
    P.idle(t, p)
    if t >= 2.0: p['x'] = 1400 if t > 4.6 else p['x']
    P.hop_walk(t, p, 2.0, 4.6, 520, 1400, hops=3)
    if face == 'excited': P.jump_cheer(t, p, 6.6)
    P.droop(t, p, 8.3, 10.6)
    # pose choice: only the drawings that exist on the sheet
    pose = {'happy': 'front', 'excited': 'excited', 'sad': 'confused'}.get(face, 'front')
    if 2.0 <= t <= 4.6: pose = 'side'
    if 4.7 <= t <= 6.0: pose = 'surprised'           # no waving or talking drawing on the sheet
    c = bg.copy()
    cv2.ellipse(c, (int(p['x']), 942), (int(110 / math.sqrt(p['squash'])), 11), 0, 0, 360, (215, 185, 165), -1)
    sq = p['squash']
    composite(c, recolor(S[pose], col), p['x'], p['y'], 1 / math.sqrt(sq), math.sqrt(sq), -p['tilt'])
    return c

if __name__ == '__main__':
    t0 = time.time(); N = int(DUR * FPS)
    for n in range(N):
        cv2.imwrite(f'{D}/frames/f_{n:04d}.jpg', cv2.cvtColor(frame(n / FPS), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
    el = time.time() - t0
    json.dump({'frames': N, 'seconds': round(el, 1), 'sec_per_frame': round(el / N, 3), 'base_hex': base_hex}, open(D + '/timing.json', 'w'))
    print(open(D + '/timing.json').read())
