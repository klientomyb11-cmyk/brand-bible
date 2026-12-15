"""Stage pictures for sequencing. Every draw fn(cx, cy, s) fits ~110x110 pt at s=1, centred on (cx, cy)."""
import math
import props as P
INK = '#3B2E30'
BG = '#FFFFFF'
def G(cx, cy, s, body): return f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s:.3f})">{body}</g>'
def bites(pts, r=12): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BG}"/>' for x, y in pts)
L = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'

# --- egg -> chick
def chick_body(open_=0):
    return (f'<ellipse cx="0" cy="0" rx="26" ry="24" fill="#FFD84D" {L}/>'
            f'<circle cx="-8" cy="-6" r="3.5" fill="{INK}"/><circle cx="8" cy="-6" r="3.5" fill="{INK}"/><path d="M-5,2 L5,2 L0,9 Z" fill="#F5A13B" {L}/>')
def egg1(cx, cy, s=1): return P.egg(cx, cy, 1.6 * s)
def egg2(cx, cy, s=1): return P.egg(cx, cy, 1.6 * s) + G(cx, cy, s * .73, f'<path d="M-24,-6 l9,-10 l8,12 l9,-14 l8,12 l9,-10" fill="none" {L}/>')
def egg3(cx, cy, s=1): return G(cx, cy, s, f'<g transform="translate(0,-22)">{chick_body()}</g><path d="M-30,8 Q0,48 30,8 L22,-2 L12,8 L0,-4 L-12,8 L-22,-2 Z" fill="#FFFFFF" {L}/>' + f'<path d="M-20,-48 l8,-10 l6,8" fill="#FFFFFF" {L}/>')
def egg4(cx, cy, s=1): return G(cx, cy, s, f'<g transform="translate(0,-4) scale(1.25)">{chick_body()}</g><path d="M-14,26 l-4,10 M14,26 l4,10" {L}/><path d="M-44,34 Q-30,22 -16,34 Z M16,34 Q30,22 44,34 Z" fill="#FFFFFF" {L}/>')

# --- seed -> flower
def pot(): return f'<path d="M-30,14 L30,14 L22,52 L-22,52 Z" fill="#E8875A" {L}/><rect x="-34" y="6" width="68" height="13" rx="4" fill="#F09A6E" {L}/>'
def flower1(cx, cy, s=1): return G(cx, cy, s, pot() + f'<ellipse cx="0" cy="-6" rx="9" ry="6" fill="#8B5A2B" {L}/><path d="M-12,-26 l4,6 M0,-30 l0,7 M12,-26 l-4,6" {L}/>')
def flower2(cx, cy, s=1): return G(cx, cy, s, pot() + f'<path d="M0,8 L0,-14" stroke="#3FA34D" stroke-width="5" stroke-linecap="round"/><path d="M0,-10 C-16,-22 -20,-6 -4,-6 Z" fill="#6DBE6A" {L}/>')
def flower3(cx, cy, s=1): return G(cx, cy, s, pot() + f'<path d="M0,8 L0,-38" stroke="#3FA34D" stroke-width="5" stroke-linecap="round"/><path d="M0,-14 C-22,-30 -28,-6 -4,-8 Z M0,-26 C22,-42 28,-18 4,-20 Z" fill="#6DBE6A" {L}/><ellipse cx="0" cy="-44" rx="8" ry="11" fill="#9BD58F" {L}/>')
def flower4(cx, cy, s=1):
    pet = ''.join(f'<circle cx="{14 * math.cos(i * math.pi / 3):.1f}" cy="{-50 + 14 * math.sin(i * math.pi / 3):.1f}" r="11" fill="#F28DA6" {L}/>' for i in range(6))
    return G(cx, cy, s, pot() + f'<path d="M0,8 L0,-40" stroke="#3FA34D" stroke-width="5" stroke-linecap="round"/><path d="M0,-14 C-22,-30 -28,-6 -4,-8 Z M0,-26 C22,-42 28,-18 4,-20 Z" fill="#6DBE6A" {L}/>' + pet + f'<circle cx="0" cy="-50" r="9" fill="#FFD23F" {L}/>')

# --- snowman
def ball(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" {L}/>'
def snow_base(): return f'<ellipse cx="0" cy="50" rx="48" ry="8" fill="#DDEBF7"/>'
def snow1(cx, cy, s=1): return G(cx, cy, s, snow_base() + ball(0, 28, 24))
def snow2(cx, cy, s=1): return G(cx, cy, s, snow_base() + ball(0, 28, 24) + ball(0, -12, 18))
def snow3(cx, cy, s=1): return G(cx, cy, s, snow_base() + ball(0, 28, 24) + ball(0, -12, 18) + ball(0, -40, 13))
def snow4(cx, cy, s=1):
    return G(cx, cy, s, snow_base() + ball(0, 28, 24) + ball(0, -12, 18) + ball(0, -40, 13)
             + f'<circle cx="-4" cy="-43" r="2" fill="{INK}"/><circle cx="5" cy="-43" r="2" fill="{INK}"/><path d="M0,-39 l12,3 l-12,3 Z" fill="#F5A13B"/>'
             + f'<rect x="-14" y="-66" width="28" height="16" rx="3" fill="{INK}"/><rect x="-20" y="-52" width="40" height="5" rx="2" fill="{INK}"/>'
             + f'<path d="M-12,-27 q12,8 24,0" stroke="#F0556B" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-18,-10 l-22,-14 M18,-10 l22,-14" stroke="#8B5A2B" stroke-width="3.5" stroke-linecap="round"/>')

# --- apple eaten
def apple1(cx, cy, s=1): return P.apple(cx, cy, 1.45 * s)
def apple2(cx, cy, s=1): return P.apple(cx, cy, 1.45 * s) + G(cx, cy, s, bites([(32, -4), (32, 10)], 11))
def apple3(cx, cy, s=1): return P.apple(cx, cy, 1.45 * s) + G(cx, cy, s, bites([(32, -4), (32, 10), (-32, 0), (-32, 13)], 12))
def apple4(cx, cy, s=1): return G(cx, cy, s, f'<path d="M-8,-30 Q-18,0 -8,30 L8,30 Q18,0 8,-30 Z" fill="#FFF3D6" {L}/><path d="M-14,-32 Q0,-40 14,-32 L10,-24 L-10,-24 Z" fill="#F0556B" {L}/><path d="M-12,32 Q0,40 12,32 L10,26 L-10,26 Z" fill="#F0556B" {L}/><path d="M0,-36 L2,-46" {L}/><ellipse cx="-2" cy="-2" rx="2.5" ry="4" fill="#5A3A22"/><ellipse cx="3" cy="6" rx="2.5" ry="4" fill="#5A3A22"/>')

# --- ice cream melts
def cone(): return f'<path d="M-20,4 L20,4 L0,52 Z" fill="#E9B26A" {L}/><path d="M-12,14 L8,32 M0,6 L14,20 M-6,30 L10,14" stroke="#C98A3E" stroke-width="2"/>'
def ice1(cx, cy, s=1): return G(cx, cy, s, cone() + f'<circle cx="0" cy="-14" r="24" fill="#F7A8C4" {L}/><circle cx="0" cy="-40" r="18" fill="#FFE7A8" {L}/><circle cx="0" cy="-60" r="6" fill="#F0556B" {L}/>')
def ice2(cx, cy, s=1): return G(cx, cy, s, cone() + f'<circle cx="0" cy="-14" r="24" fill="#F7A8C4" {L}/><path d="M-14,4 q0,12 -4,16 q-4,-4 -2,-14" fill="#F7A8C4" {L}/>')
def ice3(cx, cy, s=1): return G(cx, cy, s, cone() + f'<path d="M-20,4 Q0,-18 20,4 Z" fill="#F7A8C4" {L}/>')
def ice4(cx, cy, s=1): return G(cx, cy, s, f'<path d="M-12,24 L12,24 L0,52 Z" fill="#E9B26A" {L}/>' + f'<circle cx="-24" cy="40" r="3" fill="#E9B26A"/><circle cx="20" cy="44" r="2.5" fill="#E9B26A"/>')

# --- balloon
def blo(r, col='#F0556B'): return f'<path d="M0,{r * .9 + 20} Q-6,{r * .9 + 36} 4,{r * .9 + 52}" fill="none" {L}/><ellipse cx="0" cy="{20 - r * .2}" rx="{r * .82}" ry="{r}" fill="{col}" {L}/><path d="M-4,{r * .8 + 20} l8,0 l-4,-7 Z" fill="{col}" {L}/>'
def bal1(cx, cy, s=1): return G(cx, cy, s, f'<path d="M-8,30 Q0,20 8,30 Q4,44 0,42 Q-4,44 -8,30 Z" fill="#F0556B" {L}/><path d="M0,42 Q-6,52 4,58" fill="none" {L}/>')
def bal2(cx, cy, s=1): return G(cx, cy, s, blo(16))
def bal3(cx, cy, s=1): return G(cx, cy, s, blo(26))
def bal4(cx, cy, s=1): return G(cx, cy, s, blo(38) + f'<ellipse cx="-12" cy="-12" rx="6" ry="10" fill="#FFFFFF" opacity=".6"/>')

# --- blocks tower
BC = ['#6FAEE0', '#F5B942', '#F28DA6', '#6DBE6A']
def blocks(n): return f'<rect x="-46" y="48" width="92" height="6" rx="3" fill="#E4D9CC"/>' + ''.join(f'<rect x="-18" y="{26 - i * 24}" width="36" height="22" rx="4" fill="{BC[i]}" {L}/>' + f'<text x="0" y="{43 - i * 24}" text-anchor="middle" font-family="Poppins" font-weight="bold" font-size="14" fill="#FFFFFF">{"ABCD"[i]}</text>' for i in range(n))
def blk1(cx, cy, s=1): return G(cx, cy, s, blocks(1))
def blk2(cx, cy, s=1): return G(cx, cy, s, blocks(2))
def blk3(cx, cy, s=1): return G(cx, cy, s, blocks(3))
def blk4(cx, cy, s=1): return G(cx, cy, s, blocks(4))

# --- butterfly life
LEAF = f'<path d="M-46,36 Q0,-6 46,36 Q0,52 -46,36 Z" fill="#8BCB4E" {L}/><path d="M-40,36 L40,36" stroke="#5E9E2E" stroke-width="2.5"/>'
def bfy1(cx, cy, s=1): return G(cx, cy, s, LEAF + ''.join(f'<circle cx="{x}" cy="26" r="5" fill="#FFF8D6" {L}/>' for x in (-10, 0, 10)))
def bfy2(cx, cy, s=1): return G(cx, cy, s, LEAF + ''.join(f'<circle cx="{-24 + i * 11}" cy="{20 - (6 if i % 2 else 0)}" r="8" fill="#9BD58F" {L}/>' for i in range(5)) + f'<circle cx="24" cy="10" r="9" fill="#6DBE6A" {L}/><circle cx="27" cy="8" r="2" fill="{INK}"/>')
def bfy3(cx, cy, s=1): return G(cx, cy, s, f'<path d="M-40,-46 L40,-46" stroke="#8B5A2B" stroke-width="6" stroke-linecap="round"/><path d="M0,-46 L0,-36" {L}/><ellipse cx="0" cy="-4" rx="16" ry="32" fill="#C9A66B" {L}/><path d="M-12,-14 q12,6 24,0 M-14,0 q14,6 28,0 M-12,14 q12,6 24,0" fill="none" stroke="#8B6A3A" stroke-width="2.5"/>')
def bfy4(cx, cy, s=1): return G(cx, cy, s, f'<path d="M0,0 C-30,-46 -60,-20 -40,6 C-60,26 -24,40 0,12 Z" fill="#F5B942" {L}/><path d="M0,0 C30,-46 60,-20 40,6 C60,26 24,40 0,12 Z" fill="#F5B942" {L}/><circle cx="-26" cy="-12" r="7" fill="#F28DA6"/><circle cx="26" cy="-12" r="7" fill="#F28DA6"/><ellipse cx="0" cy="6" rx="5" ry="22" fill="{INK}"/><path d="M-2,-14 l-8,-14 M2,-14 l8,-14" {L}/>')

# --- juice fill
def jui1(cx, cy, s=1): return P.juice(cx, cy, 1.9 * s, level=0.0)
def jui2(cx, cy, s=1): return P.juice(cx, cy, 1.9 * s, level=0.35)
def jui3(cx, cy, s=1): return P.juice(cx, cy, 1.9 * s, level=0.7)
def jui4(cx, cy, s=1): return P.juice(cx, cy, 1.9 * s, level=1.0)

# --- pancakes
def pan1(cx, cy, s=1): return P.bowl(cx, cy + 8 * s, .8 * s)
def pan2(cx, cy, s=1): return P.pan(cx, cy, .72 * s)
def pan3(cx, cy, s=1): return P.pancake_stack(cx, cy + 16 * s, .8 * s, n=2)
def pan4(cx, cy, s=1): return P.pancake_stack(cx, cy + 22 * s, .8 * s, n=4)

# --- toast
def tst1(cx, cy, s=1): return P.bread(cx, cy, 1.2 * s)
def tst2(cx, cy, s=1): return P.toast(cx, cy, 1.2 * s)
def tst3(cx, cy, s=1): return P.toast_jam(cx, cy, 1.2 * s)
def tst4(cx, cy, s=1): return P.toast(cx, cy, 1.2 * s, face=True)

# --- day
SKY = ['#FFE3C4', '#CFE9FB', '#FFC9A0', '#3E4C7A']
def sky(i, body): return f'<rect x="-52" y="-48" width="104" height="96" rx="14" fill="{SKY[i]}" {L}/>' + f'<path d="M-52,30 Q0,16 52,30 L52,34 Q52,48 38,48 L-38,48 Q-52,48 -52,34 Z" fill="#8BCB4E" {L}/>' + body
def sun(x, y, r=14): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFD23F" {L}/>' + ''.join(f'<path d="M{x + (r + 4) * math.cos(a):.1f},{y + (r + 4) * math.sin(a):.1f} L{x + (r + 10) * math.cos(a):.1f},{y + (r + 10) * math.sin(a):.1f}" {L}/>' for a in [i * math.pi / 4 for i in range(8)])
def day1(cx, cy, s=1): return G(cx, cy, s, sky(0, sun(-30, 20, 12)))
def day2(cx, cy, s=1): return G(cx, cy, s, sky(1, sun(0, -16, 14)))
def day3(cx, cy, s=1): return G(cx, cy, s, sky(2, sun(30, 20, 12)))
def day4(cx, cy, s=1): return G(cx, cy, s, sky(3, f'<path d="M6,-30 A20,20 0 1,0 18,4 A15,15 0 1,1 6,-30 Z" fill="#FFF2A8" {L}/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#FFFFFF"/>' for x, y in ((-30, -26), (-14, -6), (30, -30), (-36, 4)))))

# --- weather
def cloud(x, y, col='#FFFFFF', k=1): return f'<g transform="translate({x},{y}) scale({k})"><path d="M-30,10 Q-34,-8 -16,-10 Q-12,-28 6,-24 Q22,-30 26,-12 Q40,-8 34,10 Z" fill="{col}" {L}/></g>'
def wx1(cx, cy, s=1): return G(cx, cy, s, sun(0, 0, 22))
def wx2(cx, cy, s=1): return G(cx, cy, s, sun(18, -14, 14) + cloud(-6, 8, '#FFFFFF', 1.1))
def wx3(cx, cy, s=1): return G(cx, cy, s, cloud(0, -10, '#B9C6D6', 1.2) + ''.join(f'<path d="M{x},{14 + (i % 2) * 8} l-4,10" stroke="#6FAEE0" stroke-width="4" stroke-linecap="round"/>' for i, x in enumerate((-22, -10, 2, 14, 26))))
def wx4(cx, cy, s=1): return G(cx, cy, s, ''.join(f'<path d="M-46,30 A46,46 0 0,1 46,30" fill="none" stroke="{c}" stroke-width="7" transform="translate(0,{i * 7})"/>' for i, c in enumerate(('#F0556B', '#F5B942', '#FFE04D', '#6DBE6A', '#6FAEE0', '#9B7FE0'))) + cloud(-38, 34, '#FFFFFF', .6) + cloud(38, 34, '#FFFFFF', .6))

# --- brushing teeth
def brush(paste=False): return (f'<rect x="-46" y="-5" width="70" height="10" rx="5" fill="#6FAEE0" {L}/><rect x="16" y="-14" width="28" height="9" rx="3" fill="#FFFFFF" {L}/>'
                                + ''.join(f'<line x1="{20 + i * 6}" y1="-14" x2="{20 + i * 6}" y2="-20" stroke="{INK}" stroke-width="2"/>' for i in range(5))
                                + (f'<path d="M16,-22 q6,-10 14,-4 q8,-8 14,2 q-14,6 -28,2 Z" fill="#E4F6F2" {L}/>' if paste else ''))
def tooth(sh=False): return f'<path d="M-20,-24 Q0,-34 20,-24 Q28,-4 18,22 Q14,30 10,18 Q4,6 0,10 Q-4,6 -10,18 Q-14,30 -18,22 Q-28,-4 -20,-24 Z" fill="#FFFFFF" {L}/>' + (''.join(P.sparkle(x, y, 7) for x, y in ((-34, -26), (32, -30), (34, 10))) if sh else '')
def tth1(cx, cy, s=1): return G(cx, cy, s, brush())
def tth2(cx, cy, s=1): return G(cx, cy, s, brush(True))
def tth3(cx, cy, s=1): return G(cx, cy, s, tooth() + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E4F6F2" {L}/>' for x, y, r in ((-24, -6, 8), (22, -14, 7), (26, 8, 6), (-20, 16, 6), (0, -30, 7))) + f'<g transform="translate(10,30) rotate(-30)">{brush()}</g>')
def tth4(cx, cy, s=1): return G(cx, cy, s, tooth(True))

# --- washing hands
def mitt(col='#FFE0C2'): return f'<path d="M-22,40 L-22,-10 Q-22,-30 -12,-30 L-12,-34 Q-12,-44 -4,-44 Q4,-44 4,-34 L4,-36 Q4,-46 12,-46 Q20,-46 20,-36 L20,0 L28,-10 Q36,-16 38,-6 L24,30 Q20,40 10,40 Z" fill="{col}" {L}/>'
def hnd1(cx, cy, s=1): return G(cx, cy, s, mitt() + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8B6A3A" opacity=".75"/>' for x, y, r in ((-8, 0, 5), (6, 14, 4), (-10, 22, 3.5), (12, -14, 3))))
def hnd2(cx, cy, s=1): return G(cx, cy, s, f'<rect x="-46" y="8" width="30" height="40" rx="6" fill="#F28DA6" {L}/><rect x="-38" y="0" width="14" height="10" fill="#FFFFFF" {L}/>' + f'<g transform="translate(16,0)">{mitt()}</g>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E4F6F2" {L}/>' for x, y, r in ((10, -10, 7), (24, 10, 6), (6, 20, 5))))
def hnd3(cx, cy, s=1): return G(cx, cy, s, f'<path d="M-40,-46 L-10,-46 L-10,-36 L-20,-36 L-20,-28" fill="none" stroke="#9AA8B6" stroke-width="8" stroke-linecap="round"/>' + ''.join(f'<path d="M{-20 + i * 4},-18 l0,10" stroke="#6FAEE0" stroke-width="3" stroke-linecap="round"/>' for i in range(-2, 3)) + f'<g transform="translate(0,14) scale(.8)">{mitt()}</g>')
def hnd4(cx, cy, s=1): return G(cx, cy, s, f'<rect x="-44" y="-30" width="40" height="70" rx="8" fill="#9BD58F" {L}/><path d="M-44,20 L-4,20" stroke="#FFFFFF" stroke-width="4"/>' + f'<g transform="translate(20,0) scale(.85)">{mitt()}</g>' + P.sparkle(38, -34, 8) + P.sparkle(46, 6, 6))

# --- cake
def cake(frost=False, candle=False):
    o = f'<rect x="-36" y="-4" width="72" height="44" rx="8" fill="#E9B26A" {L}/>'
    if frost: o += f'<path d="M-36,4 Q-36,-10 -24,-10 L24,-10 Q36,-10 36,4 Q30,14 22,4 Q14,16 6,4 Q-2,16 -10,4 Q-18,16 -26,4 Q-32,14 -36,4 Z" fill="#F7A8C4" {L}/>'
    if candle: o += f'<rect x="-4" y="-38" width="8" height="26" rx="2" fill="#6FAEE0" {L}/><path d="M0,-52 Q-7,-42 0,-38 Q7,-42 0,-52 Z" fill="#FFB347" {L}/>'
    return o + f'<ellipse cx="0" cy="44" rx="48" ry="7" fill="#FFFFFF" {L}/>'
def cak1(cx, cy, s=1): return P.bowl(cx, cy + 8 * s, .8 * s)
def cak2(cx, cy, s=1): return G(cx, cy, s, cake())
def cak3(cx, cy, s=1): return G(cx, cy, s, cake(True))
def cak4(cx, cy, s=1): return G(cx, cy, s, cake(True, True))

# --- sandcastle
SAND = f'<path d="M-52,40 Q0,28 52,40 L52,50 L-52,50 Z" fill="#F5D27A" {L}/>'
def bucket(col='#F0556B'): return f'<path d="M-24,-20 L24,-20 L18,30 L-18,30 Z" fill="{col}" {L}/><path d="M-22,-20 Q0,-50 22,-20" fill="none" {L}/>'
def snd1(cx, cy, s=1): return G(cx, cy, s, SAND + f'<g transform="translate(0,6)">{bucket()}</g><path d="M30,10 l18,-40" stroke="#6FAEE0" stroke-width="5" stroke-linecap="round"/><ellipse cx="48" cy="-34" rx="7" ry="10" fill="#6FAEE0" {L}/>')
def snd2(cx, cy, s=1): return G(cx, cy, s, SAND + f'<g transform="translate(0,10)">{bucket()}</g><path d="M-26,-12 q26,-12 52,0" fill="none" stroke="#E9B26A" stroke-width="6"/>')
def snd3(cx, cy, s=1): return G(cx, cy, s, SAND + f'<path d="M-20,40 L-16,-6 L16,-6 L20,40 Z" fill="#F5D27A" {L}/><path d="M-16,-6 l0,-8 l8,0 l0,6 l8,0 l0,-6 l8,0 l0,8" fill="#F5D27A" {L}/>')
def snd4(cx, cy, s=1): return G(cx, cy, s, SAND + f'<path d="M-20,40 L-16,-6 L16,-6 L20,40 Z" fill="#F5D27A" {L}/><path d="M-16,-6 l0,-8 l8,0 l0,6 l8,0 l0,-6 l8,0 l0,8" fill="#F5D27A" {L}/><path d="M0,-14 L0,-46" {L}/><path d="M0,-46 L20,-40 L0,-34 Z" fill="#F0556B" {L}/><rect x="-6" y="22" width="12" height="18" rx="6" fill="#C98A3E"/>' + f'<g transform="translate(36,26) scale(.4)">{bucket("#6FAEE0")}</g>')

# --- cookie eaten
def cok1(cx, cy, s=1): return P.cookie(cx, cy, 1.7 * s)
def cok2(cx, cy, s=1): return P.cookie(cx, cy, 1.7 * s) + G(cx, cy, s, bites([(22, -10), (25, 2)], 9))
_ck = [0]
def cok3(cx, cy, s=1):
    _ck[0] += 1; i = f'ck{_ck[0]}'
    return (f'<clipPath id="{i}"><path d="M{cx - 60 * s},{cy - 60 * s} L{cx + 2 * s},{cy - 60 * s} Q{cx - 8 * s},{cy - 30 * s} {cx + 4 * s},{cy - 14 * s} Q{cx - 10 * s},{cy} {cx + 4 * s},{cy + 12 * s} Q{cx - 6 * s},{cy + 34 * s} {cx + 2 * s},{cy + 60 * s} L{cx - 60 * s},{cy + 60 * s} Z"/></clipPath>'
            f'<g clip-path="url(#{i})">{P.cookie(cx, cy, 1.7 * s)}</g>'
            + G(cx, cy, s, f'<path d="M2,-31 Q-8,-30 4,-14 Q-10,0 4,12 Q-6,34 2,31" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'))
def cok4(cx, cy, s=1): return G(cx, cy, s, ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E9B26A" {L}/>' for x, y, r in ((-14, 10, 6), (4, 18, 5), (16, 6, 4), (-2, 0, 3.5), (22, 22, 3))) + f'<ellipse cx="0" cy="30" rx="40" ry="6" fill="#FFFFFF" {L}/>')

# --- bedtime
def bed(sleep=False): return (f'<rect x="-48" y="0" width="96" height="30" rx="6" fill="#9B7FE0" {L}/><rect x="-48" y="-22" width="10" height="62" rx="3" fill="#8B5A2B" {L}/><rect x="38" y="-6" width="10" height="46" rx="3" fill="#8B5A2B" {L}/>'
                              + f'<rect x="-36" y="-8" width="26" height="14" rx="6" fill="#FFFFFF" {L}/>' + (f'<path d="M-6,-18 l10,0 l-10,10 l10,0 M8,-30 l7,0 l-7,7 l7,0" fill="none" {L}/>' if sleep else ''))
def bd1(cx, cy, s=1): return G(cx, cy, s, f'<path d="M-26,-30 L-10,-36 Q0,-28 10,-36 L26,-30 L36,-10 L22,-4 L22,36 L-22,36 L-22,-4 L-36,-10 Z" fill="#6FAEE0" {L}/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#FFFFFF"/>' for x, y in ((-10, 4), (8, 14), (-6, 24), (12, -6))))
def bd2(cx, cy, s=1): return G(cx, cy, s, f'<path d="M0,-28 Q-24,-36 -46,-28 L-46,30 Q-24,22 0,30 Z" fill="#FFFFFF" {L}/><path d="M0,-28 Q24,-36 46,-28 L46,30 Q24,22 0,30 Z" fill="#FFFFFF" {L}/>' + ''.join(f'<path d="M{a},{y} l{28 if a < 0 else -28},0" stroke="#C9BFB3" stroke-width="3" stroke-linecap="round"/>' for a in (-38, 38) for y in (-14, -4, 6, 16)) + f'<path d="M-48,-30 L-48,32 Q0,24 48,32 L48,-30" fill="none" stroke="#F28DA6" stroke-width="4"/>')
def bd3(cx, cy, s=1): return G(cx, cy, s, bed())
def bd4(cx, cy, s=1): return G(cx, cy, s, bed(True) + f'<path d="M30,-46 A14,14 0 1,0 40,-22 A10,10 0 1,1 30,-46 Z" fill="#FFE04D" {L}/>')

SEQ = {   # key: (label, [stage fns], [stage words])
    'egg': ('An egg hatches', [egg1, egg2, egg3, egg4], ['egg', 'crack', 'hatch', 'chick']),
    'flower': ('A flower grows', [flower1, flower2, flower3, flower4], ['seed', 'sprout', 'bud', 'flower']),
    'snow': ('Build a snowman', [snow1, snow2, snow3, snow4], ['1 ball', '2 balls', '3 balls', 'done!']),
    'apple': ('Munch an apple', [apple1, apple2, apple3, apple4], ['apple', 'one bite', 'more bites', 'core']),
    'ice': ('Ice cream treat', [ice1, ice2, ice3, ice4], ['two scoops', 'one scoop', 'last bite', 'all gone']),
    'balloon': ('Blow up a balloon', [bal1, bal2, bal3, bal4], ['flat', 'small', 'bigger', 'biggest']),
    'blocks': ('Build a tower', [blk1, blk2, blk3, blk4], ['1 block', '2 blocks', '3 blocks', '4 blocks']),
    'butterfly': ('A butterfly is born', [bfy1, bfy2, bfy3, bfy4], ['eggs', 'caterpillar', 'cocoon', 'butterfly']),
    'juice': ('Pour the juice', [jui1, jui2, jui3, jui4], ['empty', 'a little', 'almost', 'full']),
    'pancakes': ('Make pancakes', [pan1, pan2, pan3, pan4], ['mix', 'cook', 'stack', 'big stack']),
    'toast': ('Toast faces', [tst1, tst2, tst3, tst4], ['bread', 'toast', 'jam', 'face']),
    'day': ('One whole day', [day1, day2, day3, day4], ['morning', 'noon', 'evening', 'night']),
    'weather': ('Rain, then rainbow', [wx1, wx2, wx3, wx4], ['sunny', 'cloudy', 'rainy', 'rainbow']),
    'teeth': ('Brush your teeth', [tth1, tth2, tth3, tth4], ['brush', 'paste', 'brush brush', 'sparkle']),
    'hands': ('Wash your hands', [hnd1, hnd2, hnd3, hnd4], ['messy', 'soap', 'rinse', 'dry']),
    'cake': ('Bake a cake', [cak1, cak2, cak3, cak4], ['mix', 'bake', 'frosting', 'candle']),
    'sand': ('Build a sandcastle', [snd1, snd2, snd3, snd4], ['scoop', 'flip', 'castle', 'flag']),
    'cookie': ('Eat a cookie', [cok1, cok2, cok3, cok4], ['cookie', 'one bite', 'half', 'crumbs']),
    'bed': ('Time for bed', [bd1, bd2, bd3, bd4], ['pajamas', 'story', 'into bed', 'sleep']),
}
