"""Add a Speko batch to the shared line library: align -> trim2 (edges only) -> pitch -> tighten. Prints segment vs final duration (QC Q8).
usage: python3 add_lines.py aud/B10.wav B lines.json-list-file"""
import sys, json, hashlib, subprocess, wave, numpy as np
sys.path.insert(0, '/home/claude/bibo'); sys.path.insert(0, '/home/claude/klientomyb11-cmyk/brand-bible/studio/2d/lib')
from align import align, load
from voice_tools import tighten
PITCH = {'B': 1.19, 'M': 1.12}
def trim2(seg, sr):
    win = int(sr * .01); n = len(seg) // win; e = np.sqrt((seg[:n * win].reshape(n, win) ** 2).mean(1)); th = max(.008, e.max() * .05)
    idx = np.where(e > th)[0]; return seg[max(0, idx[0] - 3) * win:min(len(seg), (idx[-1] + 6) * win)]
def add(path, sp, lines, index='/home/claude/bibo/lines_index.json'):
    import os; os.chdir('/home/claude/bibo')
    idx = json.load(open(index)); x, sr = load(path); segs = align(path, lines); out_rows = []
    for t, (s, e) in zip(lines, segs):
        seg = trim2(x[max(0, int((s - .09) * sr)):min(len(x), int((e + .12) * sr))], sr).copy()
        f = int(.012 * sr); r = np.linspace(0, 1, f); seg[:f] *= r; seg[-f:] *= r[::-1]
        h = hashlib.md5((sp + t).encode()).hexdigest()[:10]; raw = f'tmp/{h}.wav'; out = f'lines/{sp}_{h}.wav'
        w = wave.open(raw, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(seg, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
        p = PITCH[sp]; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', f"asetrate={int(sr * p)},aresample=48000,atempo={1 / p:.4f}", '-ac', '1', out], check=True)
        d = tighten(out, out); idx[sp + '|' + t] = dict(f=out, d=round(d, 3)); out_rows.append((round(e - s, 2), round(d, 2), t))
    json.dump(idx, open(index, 'w'), indent=0); return out_rows
if __name__ == '__main__':
    for r in add(sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))): print(*r)

def add_by_words(path, sp, lines, words, index='/home/claude/bibo/lines_index.json'):
    """v2 (Dec 30): cut each line from Speko word timestamps (first word start -> last word end). Replaces silence alignment,
    which drifted on long batches. words = transcribe result 'words' list."""
    import os, re; os.chdir('/home/claude/bibo')
    idx = json.load(open(index)); x, sr = load(path); rows = []; wi = 0
    for t in lines:
        n = len(re.findall(r"[A-Za-z']+", t)); ws = words[wi:wi + n]; wi += n
        s, e = ws[0]['start_ms'] / 1000, ws[-1]['end_ms'] / 1000
        seg = trim2(x[max(0, int((s - .12) * sr)):min(len(x), int((e + .25) * sr))], sr).copy()
        f = int(.012 * sr); r = np.linspace(0, 1, f); seg[:f] *= r; seg[-f:] *= r[::-1]
        h = hashlib.md5((sp + t).encode()).hexdigest()[:10]; raw = f'tmp/{h}.wav'; out = f'lines/{sp}_{h}.wav'
        w = wave.open(raw, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(seg, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
        p = PITCH[sp]; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', f"asetrate={int(sr * p)},aresample=48000,atempo={1 / p:.4f}", '-ac', '1', out], check=True)
        d = tighten(out, out); idx[sp + '|' + t] = dict(f=out, d=round(d, 3)); rows.append((round(e - s, 2), round(d, 2), ' '.join(w['text'] for w in ws)))
    assert wi == len(words), (wi, len(words))
    json.dump(idx, open(index, 'w'), indent=0); return rows
