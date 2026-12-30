"""Chore props for Bibo and Mimi: I Can Help! (all centred at x,y; s = scale; 'line' fills = white for coloring)."""
import sys
sys.path.insert(0, '/home/claude/bibo/books4/vday')
from cov_lib import G, L, INK, heart, flat_heart, sparkle, HEART, label, bouncy, shadow, char, W, H, TEXTURE, DEFS, render, width

def broom(x, y, s=1, r=0, col='#F5B942', handle='#B9784A'):
    return G(x, y, s, r, f'<rect x="-4" y="-90" width="8" height="80" rx="4" fill="{handle}" {L(2.5)}/>'
             f'<path d="M-10,-14 L10,-14 L26,34 L-26,34Z" fill="{col}" {L(3)}/><path d="M-14,-4 h28" stroke="#C98A2E" stroke-width="3"/>'
             + ''.join(f'<path d="M{-18 + i * 6},10 L{-22 + i * 7},32" stroke="#C98A2E" stroke-width="1.6"/>' for i in range(7)))
def bucket(x, y, s=1, col='#6FAEE0', water='#BFE6FF'):
    return G(x, y, s, 0, f'<path d="M-26,-30 Q0,-56 26,-30" fill="none" {L(3)}/><path d="M-28,-24 L28,-24 L22,26 L-22,26Z" fill="{col}" {L(3)}/>'
             f'<ellipse cx="0" cy="-24" rx="28" ry="7" fill="{water}" {L(2.5)}/>' + ''.join(f'<circle cx="{-10 + i * 10}" cy="{-34 - i * 5}" r="{4 + i}" fill="#FFFFFF" opacity=".85" {L(1.5)}/>' for i in range(3)))
def sponge(x, y, s=1, col='#FFD84D'):
    return G(x, y, s, -8, f'<rect x="-22" y="-12" width="44" height="24" rx="6" fill="{col}" {L(3)}/><rect x="-22" y="-12" width="44" height="8" rx="4" fill="#6DBE6A" {L(2.5)}/><circle cx="-8" cy="4" r="2" fill="#E3B92C"/><circle cx="8" cy="6" r="2.5" fill="#E3B92C"/>')
def can(x, y, s=1, col='#6DBE6A', r=0):
    return G(x, y, s, r, f'<path d="M-24,-18 L20,-18 L18,24 L-22,24Z" fill="{col}" {L(3)}/><path d="M20,-6 L50,-26 L54,-20 L22,6Z" fill="{col}" {L(3)}/>'
             f'<ellipse cx="54" cy="-24" rx="5" ry="8" fill="{col}" {L(2.5)} transform="rotate(-30 54 -24)"/><path d="M-20,-18 Q-2,-44 16,-18" fill="none" {L(3)}/>'
             + ''.join(f'<path d="M{60 + i * 5},{-18 + i * 9} l6,8" stroke="#6FAEE0" stroke-width="2.5" stroke-linecap="round"/>' for i in range(3)))
def plant(x, y, s=1, pot='#E8875A', leaf='#6DBE6A', bloom='#FF8FAE'):
    b = f'<path d="M-22,0 L22,0 L16,34 L-16,34Z" fill="{pot}" {L(3)}/><rect x="-26" y="-8" width="52" height="12" rx="4" fill="{pot}" {L(3)}/>'
    for ang, ln in ((-30, 40), (0, 54), (30, 40)):
        b += f'<path d="M0,-8 L0,{-ln}" stroke="#3F8F52" stroke-width="4" transform="rotate({ang} 0 -8)"/>'
        b += f'<ellipse cx="0" cy="{-ln}" rx="9" ry="16" fill="{leaf}" {L(2.5)} transform="rotate({ang} 0 -8)"/>'
    b += C_flower(0, -58, .7, bloom)
    return G(x, y, s, 0, b)
def C_flower(x, y, s, col):
    return G(x, y, s, 0, ''.join(f'<ellipse cx="0" cy="-10" rx="7" ry="10" fill="{col}" {L(2)} transform="rotate({a})"/>' for a in range(0, 360, 60)) + f'<circle r="6" fill="#FFD84D" {L(2)}/>')
def basket(x, y, s=1, col='#E2B07A', clothes=('#FF8FAE', '#6FAEE0', '#F5B942')):
    b = ''.join(f'<path d="M{-30 + i * 18},-26 q10,-22 26,-4" fill="{c}" {L(2.5)}/>' for i, c in enumerate(clothes))
    b += f'<path d="M-40,-22 L40,-22 L32,26 L-32,26Z" fill="{col}" {L(3)}/>'
    b += ''.join(f'<path d="M{-34 + i * 10},-14 L{-28 + i * 9},22" stroke="#B9844F" stroke-width="2"/>' for i in range(8))
    b += f'<rect x="-44" y="-26" width="88" height="10" rx="5" fill="{col}" {L(3)}/>'
    return G(x, y, s, 0, b)
def shirt(x, y, s=1, col='#6FAEE0', r=0):
    return G(x, y, s, r, f'<path d="M-14,-24 L-34,-14 L-26,0 L-18,-4 L-18,26 L18,26 L18,-4 L26,0 L34,-14 L14,-24 Q0,-14 -14,-24Z" fill="{col}" {L(3)}/>' + flat_heart(0, 2, .25, '#FFFFFF'))
def sock(x, y, s=1, col='#FF8FAE', stripe='#FFFFFF', r=0):
    return G(x, y, s, r, f'<path d="M-12,-34 L12,-34 L12,8 Q14,20 28,22 Q38,26 34,34 L-8,34 Q-14,30 -12,20Z" fill="{col}" {L(3)}/>'
             f'<rect x="-12" y="-34" width="24" height="10" fill="{stripe}" {L(2)}/><rect x="-12" y="-14" width="24" height="7" fill="{stripe}"/>')
def toybox(x, y, s=1, col='#9B7FE0', lid='#B9A2F0'):
    return G(x, y, s, 0, f'<rect x="-60" y="-34" width="120" height="74" rx="8" fill="{col}" {L(3.5)}/><path d="M-64,-34 L64,-34 L56,-60 L-56,-60Z" fill="{lid}" {L(3.5)}/>'
             f'<text x="0" y="14" text-anchor="middle" font-family="Archivo Black" font-size="22" fill="#FFFFFF" stroke="{INK}" stroke-width="1.5">TOYS</text>'
             + ''.join(f'<circle cx="{-40 + i * 40}" cy="26" r="5" fill="#FFD84D" {L(1.5)}/>' for i in range(3)))
def blocks(x, y, s=1):
    cs = ('#E8394F', '#6FAEE0', '#F5B942')
    return G(x, y, s, 0, ''.join(f'<rect x="{-30 + i * 22 - (8 if i == 2 else 0)}" y="{-14 - (22 if i == 2 else 0)}" width="22" height="22" rx="3" fill="{c}" {L(2.5)}/>'
                                 f'<text x="{-19 + i * 22 - (8 if i == 2 else 0)}" y="{3 - (22 if i == 2 else 0)}" text-anchor="middle" font-family="Archivo Black" font-size="13" fill="#FFFFFF">{"ABC"[i]}</text>' for i, c in enumerate(cs)))
def ball(x, y, s=1, a='#E8394F', b='#FFFFFF'):
    return G(x, y, s, 0, f'<circle r="20" fill="{b}" {L(3)}/><path d="M-20,0 Q0,-14 20,0 Q0,14 -20,0Z" fill="{a}" {L(2.5)}/><circle cx="-7" cy="-9" r="4" fill="#FFFFFF" opacity=".7"/>')
def teddy(x, y, s=1, col='#C8955F'):
    return G(x, y, s, 0, f'<circle cx="-14" cy="-30" r="8" fill="{col}" {L(2.5)}/><circle cx="14" cy="-30" r="8" fill="{col}" {L(2.5)}/><ellipse cx="0" cy="14" rx="20" ry="22" fill="{col}" {L(3)}/>'
             f'<circle cx="0" cy="-18" r="17" fill="{col}" {L(3)}/><ellipse cx="0" cy="-12" rx="8" ry="6" fill="#F2D3A8"/><circle cx="-6" cy="-20" r="2.2" fill="{INK}"/><circle cx="6" cy="-20" r="2.2" fill="{INK}"/><circle cx="0" cy="-14" r="2.4" fill="{INK}"/>' + flat_heart(0, 12, .3, '#FF8FAE'))
def book(x, y, s=1, col='#6DBE6A', r=0):
    return G(x, y, s, r, f'<rect x="-22" y="-28" width="44" height="56" rx="3" fill="{col}" {L(3)}/><rect x="-22" y="-28" width="9" height="56" fill="#000" opacity=".15"/><rect x="-8" y="-16" width="24" height="10" rx="2" fill="#FFFFFF" opacity=".8"/>')
def plate(x, y, s=1, col='#6FAEE0'):
    return G(x, y, s, 0, f'<ellipse rx="30" ry="12" fill="#FFFFFF" {L(3)}/><ellipse rx="18" ry="6" fill="none" stroke="{col}" stroke-width="2.5"/>')
def dishes(x, y, s=1, cols=('#6FAEE0', '#FF8FAE', '#F5B942')):
    return G(x, y, s, 0, ''.join(f'<ellipse cx="0" cy="{-i * 9}" rx="30" ry="10" fill="#FFFFFF" {L(2.5)}/><ellipse cx="0" cy="{-i * 9}" rx="20" ry="5" fill="none" stroke="{c}" stroke-width="2"/>' for i, c in enumerate(cols)))
def spray(x, y, s=1, col='#7FD1B0'):
    return G(x, y, s, 0, f'<path d="M-14,-6 L14,-6 L16,34 L-16,34Z" fill="{col}" {L(3)}/><path d="M-8,-6 L-8,-18 L12,-18 L12,-6" fill="#FFFFFF" {L(2.5)}/><path d="M-8,-18 L-20,-14 L-20,-22 L12,-28 L12,-18" fill="#FF8FAE" {L(2.5)}/>'
             + ''.join(f'<circle cx="{-28 - i * 7}" cy="{-20 + (i - 1) * 6}" r="2" fill="#6FAEE0"/>' for i in range(3)))
def pet(x, y, s=1, col='#F5B942', flip=False):
    """an original round puppy, Pip"""
    fx = -1 if flip else 1
    return G(x, y, s, 0, f'<g transform="scale({fx},1)"><ellipse cx="0" cy="10" rx="34" ry="22" fill="{col}" {L(3)}/><circle cx="26" cy="-12" r="20" fill="{col}" {L(3)}/>'
             f'<path d="M14,-28 Q6,-44 18,-38 M34,-30 Q46,-44 40,-26" fill="{col}" {L(3)}/><ellipse cx="38" cy="-6" rx="8" ry="6" fill="#FFF0D6"/><circle cx="44" cy="-8" r="3" fill="{INK}"/>'
             f'<circle cx="24" cy="-16" r="3" fill="{INK}"/><circle cx="25" cy="-17" r="1" fill="#FFFFFF"/><path d="M-34,6 q-14,-16 -6,-22" fill="none" {L(4)}/>'
             f'<path d="M-22,30 v6 M-6,30 v6 M10,30 v6 M22,30 v6" {L(5)}/><path d="M10,-2 q10,8 20,0" fill="#E8394F" {L(2)}/></g>')
def bowl(x, y, s=1, col='#E8394F'):
    return G(x, y, s, 0, f'<path d="M-26,-4 L26,-4 Q22,18 0,18 Q-22,18 -26,-4Z" fill="{col}" {L(3)}/><ellipse cx="0" cy="-4" rx="26" ry="6" fill="#C98A5A" {L(2.5)}/>' + ''.join(f'<circle cx="{-12 + i * 8}" cy="{-7 + (i % 2) * 2}" r="3" fill="#8B5A2B"/>' for i in range(4)))
def bubbles(x, y, s=1, n=6, seed=1):
    import random; rnd = random.Random(seed)
    return ''.join(f'<circle cx="{x + rnd.uniform(-40, 40) * s:.1f}" cy="{y + rnd.uniform(-40, 40) * s:.1f}" r="{rnd.uniform(5, 14) * s:.1f}" fill="#FFFFFF" fill-opacity=".35" stroke="#9FD8F5" stroke-width="2"/>' for _ in range(n))
def star(x, y, s=1, col='#FFD84D', r=0):
    pts = ' '.join(f'{(20 if i % 2 == 0 else 9) * __import__("math").cos(-1.5708 + i * 3.14159 / 5):.1f},{(20 if i % 2 == 0 else 9) * __import__("math").sin(-1.5708 + i * 3.14159 / 5):.1f}' for i in range(10))
    return G(x, y, s, r, f'<polygon points="{pts}" fill="{col}" {L(2.5)}/>')
