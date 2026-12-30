"""Extra synthesized SFX for 2D episodes (EP001+). Reuses /home/claude/bibo/sound.py (SFX, Mix, music)."""
import sys, numpy as np
sys.path.insert(0, '/home/claude/bibo')
import sound as S
SR = S.SR
def _n(d): return int(d * SR)
def crack():
    out = np.zeros(_n(.45)); r = np.random.RandomState(7)
    for k, t in enumerate((0, .07, .12, .2, .26)):
        n = _n(.04); x = (r.rand(n) * 2 - 1) * np.exp(-np.arange(n) / SR / .006) * (.9 - k * .1)
        s = _n(t); out[s:s + n] += x
    return out * .8
def rattle(d=1.0, rate=14):
    out = np.zeros(_n(d)); r = np.random.RandomState(3)
    for i in range(int(d * rate)):
        n = _n(.03); x = (r.rand(n) * 2 - 1) * np.exp(-np.arange(n) / SR / .008) * .35
        x += np.sin(2 * np.pi * 420 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR / .01) * .2
        s = _n(i / rate); out[s:s + n] += x[:len(out) - s]
    return out
def peep(n=2):
    out = np.zeros(_n(.16 * n + .1))
    for i in range(n):
        m = _n(.11); f = np.linspace(2600, 3600, m) + 200 * np.sin(np.linspace(0, 9, m)); ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.sin(ph) * np.sin(np.linspace(0, np.pi, m)) ** .6 * .4; s = _n(i * .16); out[s:s + m] += x
    return out
def scratch():
    m = _n(.32); f = np.concatenate([np.linspace(900, 200, m // 2), np.linspace(200, 700, m - m // 2)])
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .18 + (np.random.RandomState(2).rand(m) * 2 - 1) * .12
    return x * np.linspace(1, .2, m)
def thud():
    m = _n(.25); t = np.arange(m) / SR; return np.sin(2 * np.pi * (90 - 40 * t) * t) * np.exp(-t / .07) * .7
def giggle():
    out = np.zeros(_n(.7))
    for i, f0 in enumerate((780, 860, 820, 900)):
        m = _n(.1); t = np.arange(m) / SR; x = np.sin(2 * np.pi * (f0 + 60 * np.sin(t * 60)) * t) * np.sin(np.linspace(0, np.pi, m)) * .25
        s = _n(i * .14); out[s:s + m] += x
    return out
def swell(d=2.5):
    t = np.arange(_n(d)) / SR; out = np.zeros_like(t)
    for f in (523.25, 659.25, 783.99, 1046.5): out += np.sin(2 * np.pi * f * t) * .06
    return out * np.sin(np.linspace(0, np.pi, len(t))) ** 2
SFX = dict(S.SFX, crack=crack(), rattle=rattle(), peep=peep(), scratch=scratch(), thud=thud(), giggle=giggle(), swell=swell())
