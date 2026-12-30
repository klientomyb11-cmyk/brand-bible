"""Reusable voice helpers for 2D episodes (EP001+).
tighten(): shortens internal pauses in a recorded line without touching speech."""
import numpy as np, wave
def read(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; return x, w.getframerate()
def write(p, x, sr):
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def tighten(p, out, max_gap=.45, keep=.45):
    x, sr = read(p); win = int(sr * .01); n = len(x) // win
    e = np.sqrt((x[:n * win].reshape(n, win) ** 2).mean(1)); on = e > max(.008, e.max() * .05)
    parts, i = [], 0
    while i < n:
        j = i
        while j < n and on[j] == on[i]: j += 1
        a, b = i * win, j * win
        if not on[i] and (j - i) * .01 > max_gap and i > 0 and j < n:
            k = int(keep * sr); f = int(.03 * sr); g = x[a:b]
            parts.append(np.concatenate([g[:k // 2] * np.linspace(1, 0, k // 2) ** .5, g[-(k - k // 2):] * np.linspace(0, 1, k - k // 2) ** .5]))
        else: parts.append(x[a:b])
        i = j
    parts.append(x[n * win:]); y = np.concatenate(parts); write(out, y, sr); return len(y) / sr
