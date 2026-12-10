"""Builds the 2D face decal atlases for the 3D characters, straight from the original 2D template.
Runs on the cloud side (Python + rsvg-convert), not in Blender.

Out (per character, in studio/lib/textures/):
  <char>_upper.png   eyes(non-3D)/brows/lashes/blush/tears per FACE  (4x4 grid)
  <char>_mouth.png   mood mouths + talk visemes                    (4x4 grid)
  face_index.json    cell index for every face / mouth name + which 3D eyes show
The 3D glossy eyes are NOT in the atlas when a face uses open eyes; Blender shows the 3D eyes instead.
"""
import sys, os, re, json, subprocess, io
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
TK = os.path.join(HERE, '..', '..', 'toolkit'); sys.path.insert(0, TK)
import render as R
OUT = os.path.join(HERE, '..', 'lib', 'textures'); os.makedirs(OUT, exist_ok=True)

# face region of the 400x380 template that the decal covers
X0, Y0, X1, Y1 = 100, 150, 300, 300
CW, CH = 800, 600            # cell pixels (4x the template)
COLS = ROWS = 4

TPL = open(os.path.join(TK, 'bibo_mimi_original.svg.tpl')).read()
a = TPL.index('<g fill="#1a1a2e">\n<path opacity="{{brMad}}"')
b = TPL.index('\n', TPL.index('{{sweat}}'))
FACE = TPL[a:b]
UPPER, MOUTH = FACE.split('<path opacity="{{tongueOut}}"')[0], '<path opacity="{{tongueOut}}"' + FACE.split('<path opacity="{{tongueOut}}"')[1]
# 3D eyes replace the template's open eyes, so drop those two groups from the decal
UPPER_NO_OPEN = re.sub(r'<g opacity="\{\{eOpen[LR]\}\}">.*?</g>\n', '', UPPER, flags=re.S)
MOUTH_ONLY = MOUTH.replace('<path opacity="{{sweat}}"', '<path opacity="0"')

FACES = ['happy', 'excited', 'proud', 'surprised', 'confused', 'shy', 'sad', 'mad', 'scared', 'calm', 'sleepy', 'silly', 'blink']
VISEMES = {'talk_rest': 'M190 252 Q200 256 210 252', 'talk_mid': 'M188 246 Q200 268 212 246 Z',
           'talk_open': 'M182 242 Q200 284 218 242 Z', 'talk_o': 'M200 244 C210 244 210 266 200 266 C190 266 190 244 200 244 Z'}

def fill(tpl, v):
    return re.sub(r'\{\{([\w.]+)\}\}', lambda m: str(v.get(m.group(1), 0)), tpl)

def svg_doc(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0} {Y0} {X1 - X0} {Y1 - Y0}" width="{CW}" height="{CH}">{body}</svg>')

def raster(svg):
    png = subprocess.run(['rsvg-convert', '-w', str(CW), '-h', str(CH)], input=svg.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert('RGBA')

def build(who):
    up = Image.new('RGBA', (CW * COLS, CH * ROWS), (0, 0, 0, 0)); mo = up.copy()
    index = {'cols': COLS, 'rows': ROWS, 'faces': {}, 'mouths': {}}
    for i, f in enumerate(FACES):
        mood = 'sleepy' if f == 'blink' else f
        v = R.values(who, mood, 'none')
        if f == 'blink':
            for k in ('brMad', 'brWorried', 'brRaisedL', 'brRaisedR', 'tear', 'sweat'): v[k] = 0
            v['blush'] = 0.6
        eyes = R.MOOD_FACE[mood]['eyes'] if f != 'blink' else 'closed'
        cell = raster(svg_doc(fill(UPPER_NO_OPEN, v)))
        up.paste(cell, ((i % COLS) * CW, (i // COLS) * CH), cell)
        index['faces'][f] = {'cell': i, 'eye3d_L': eyes in ('open', 'wink'), 'eye3d_R': eyes == 'open'}
    names = FACES[:-1] + list(VISEMES)
    for i, m in enumerate(names):
        if m in VISEMES:
            v = R.values(who, 'happy', 'none'); v.update(mouth=VISEMES[m], mouthFill='#1a1a2e' if m != 'talk_rest' else 'none', tongue=0, tongueOut=0)
        else:
            v = R.values(who, m, 'none')
        for k in ('tear', 'sweat', 'blush'): v[k] = 0
        cell = raster(svg_doc(fill(MOUTH_ONLY, v)))
        mo.paste(cell, ((i % COLS) * CW, (i // COLS) * CH), cell)
        index['mouths'][m] = i
    up.save(os.path.join(OUT, f'{who}_upper.png')); mo.save(os.path.join(OUT, f'{who}_mouth.png'))
    return index

if __name__ == '__main__':
    idx = {w: build(w) for w in ('bibo', 'mimi')}
    idx['region_svg'] = [X0, Y0, X1, Y1]
    json.dump(idx, open(os.path.join(OUT, 'face_index.json'), 'w'), indent=1)
    print('ok', os.listdir(OUT))
