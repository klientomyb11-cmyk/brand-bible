"""Render Bibo and Mimi from the ORIGINAL character template (never redrawn).

Usage:
    python3 render.py bibo happy none stand out.svg
    python3 render.py mimi sad doctor wave out.svg

The shapes come only from bibo_mimi_original.svg.tpl, copied unchanged from the
original "Bibo character: moods + outfits (reusable)" design file.
This script only fills in its slots (mood, outfit, color) and can move whole
existing parts for a pose (rotate an arm, lift a foot, tilt or lift the body).
"""
import re
import sys
from pathlib import Path

TPL = (Path(__file__).parent / "bibo_mimi_original.svg.tpl").read_text()

BASE = {"bibo": "#4FB39A", "mimi": "#FF9CC8"}

# BRAND_RULES.md (Nov 27, 2026): body = base color mixed 88% toward the mood color.
MOOD_COLOR = {
    "happy": None, "excited": "#FFA94D", "proud": "#FFD84D", "surprised": "#6FD0F5",
    "confused": "#C7B49A", "shy": "#FF8FBF", "sad": "#6C9EE8", "mad": "#F0605A",
    "scared": "#A889E8", "calm": "#7FD6B0", "sleepy": "#B4ADD6", "silly": "#BDE35F",
}
MOODS = list(MOOD_COLOR)

OUTFITS = ["none", "pajamas", "rain", "chef", "doctor", "astronaut", "school", "pirate",
           "scientist", "firefighter", "gardener", "winter", "birthday", "halloween",
           "christmas", "beach", "explorer", "superhero", "graduation"]

POSES = ["stand", "wave", "cheer", "jump", "walk", "lean-left", "lean-right"]

# Book looks: which original outfit each book uses (swap freely; never new character art).
BOOK_OUTFIT = {
    "tracing-time": "school",
    "how-do-you-feel": "none",
    "color-mix-up": "scientist",
    "cute-cutting": "birthday",
    "my-body-my-rules": "doctor",
    "hide-and-seek": "explorer",
}


def mix(a, b, t):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


def body_color(who, mood):
    target = MOOD_COLOR[mood]
    return BASE[who] if target is None else mix(BASE[who], target, 0.88)


D = "M180 242 Q200 276 220 242 Z"
MOOD_FACE = {  # copied from the original component's renderVals()
    "happy": dict(eyes="open", brow="none", mouth=D, fill="#1a1a2e", tongue=1),
    "calm": dict(eyes="open", brow="none", mouth="M186 248 Q200 262 214 248", fill="none"),
    "sad": dict(eyes="open", brow="worried", mouth="M184 264 Q200 248 216 264", fill="none", tear=1),
    "mad": dict(eyes="open", brow="mad", mouth="M182 264 Q200 252 218 264", fill="none", steam=1),
    "scared": dict(eyes="small", brow="worried", mouth="M184 258 Q192 250 200 258 Q208 266 216 258", fill="none", sweat=1),
    "shy": dict(eyes="open", brow="none", mouth="M192 252 Q200 258 208 252", fill="none", blush=1),
    "excited": dict(eyes="arc", brow="none", mouth="M176 240 Q200 288 224 240 Z", fill="#1a1a2e", tongue=1, sparkle=1),
    "proud": dict(eyes="arc", brow="none", mouth="M184 246 Q200 266 216 246", fill="none", sparkle=1),
    "surprised": dict(eyes="small", brow="raised", mouth="M200 242 C214 242 214 270 200 270 C186 270 186 242 200 242 Z", fill="#1a1a2e"),
    "sleepy": dict(eyes="sleepy", brow="none", mouth="M200 252 C206 252 206 262 200 262 C194 262 194 252 200 252 Z", fill="#1a1a2e", zzz=1),
    "silly": dict(eyes="wink", brow="none", mouth="M178 244 Q200 258 222 244", fill="none", tongueOut=1),
    "confused": dict(eyes="open", brow="confused", mouth="M184 254 Q192 248 200 254 Q208 260 216 252", fill="none", question=1),
}


def values(who, mood, outfit):
    m = MOOD_FACE[mood]
    girl = who == "mimi"
    hat = outfit not in ("none", "superhero")
    v = {
        "color": body_color(who, mood),
        "label": f"{'Mimi' if girl else 'Bibo'}, feeling {mood}" + (f", wearing the {outfit} outfit" if outfit != "none" else ""),
        "lei": int(girl and not hat), "tuft": int(not girl and not hat), "lashes": int(girl),
        "eOpenL": int(m["eyes"] in ("open", "wink")), "eOpenR": int(m["eyes"] == "open"),
        "eSmall": int(m["eyes"] == "small"), "eArcL": int(m["eyes"] == "arc"),
        "eArcR": int(m["eyes"] in ("arc", "wink")), "eSleepy": int(m["eyes"] == "sleepy"),
        "brMad": int(m["brow"] == "mad"), "brWorried": int(m["brow"] == "worried"),
        "brRaisedL": int(m["brow"] == "raised"), "brRaisedR": int(m["brow"] in ("raised", "confused")),
        "mouth": m["mouth"], "mouthFill": m["fill"],
        "blush": 1 if m.get("blush") else 0.6,
    }
    for k in ("tongue", "tongueOut", "tear", "sweat", "steam", "sparkle", "zzz", "question"):
        v[k] = m.get(k, 0)
    for n in OUTFITS[1:]:
        v["op." + n] = int(outfit == n)
    return v


# Existing arm and foot shapes in the template (moved for poses, never changed).
ARM_L = '<path d="M114 250 Q74 242 76 200 Q98 214 116 220 Z"'
ARM_R = '<path d="M286 250 Q326 242 324 200 Q302 214 284 220 Z"'
FOOT_L = '<path d="M134 312 Q134 336 158 336 Q182 336 182 312 Z"'
SHADOW = '<ellipse cx="200" cy="345" rx="130" ry="12" fill="#000000" opacity="0.12"/>'


def wrap(svg, start, transform):
    i = svg.index(start)
    j = svg.index("/>", i) + 2
    return svg[:i] + f'<g transform="{transform}">' + svg[i:j] + "</g>" + svg[j:]


def pose_svg(svg, pose):
    arm_l = arm_r = None
    body = ""
    if pose == "wave":
        arm_r = "translate(2 -40) rotate(-20 286 236)"
    elif pose == "cheer":
        arm_l, arm_r = "translate(-2 -40) rotate(20 114 236)", "translate(2 -40) rotate(-20 286 236)"
    elif pose == "jump":
        arm_l, arm_r = "translate(-2 -40) rotate(20 114 236)", "translate(2 -40) rotate(-20 286 236)"
        body = "translate(0 -34)"
    elif pose == "walk":
        svg = wrap(svg, FOOT_L, "translate(-4 -12) rotate(-12 158 324)")
        body = "rotate(-4 200 336)"
    elif pose == "lean-left":
        body = "rotate(-9 200 336)"
    elif pose == "lean-right":
        body = "rotate(9 200 336)"
    if arm_l:
        svg = wrap(svg, ARM_L, arm_l)
    if arm_r:
        svg = wrap(svg, ARM_R, arm_r)
    if pose == "jump":
        svg = svg.replace(SHADOW, '<ellipse cx="200" cy="345" rx="90" ry="9" fill="#000000" opacity="0.10"/>')
    if body:
        # Move everything except the ground shadow as one piece.
        i = svg.index(SHADOW if pose != "jump" else '<ellipse cx="200" cy="345" rx="90"')
        j = svg.index("/>", i) + 2
        end = svg.rindex("</svg>")
        svg = svg[:j] + f'<g transform="{body}">' + svg[j:end] + "</g>" + svg[end:]
    return svg


def render(who, mood="happy", outfit="none", pose="stand"):
    v = values(who, mood, outfit)
    svg = re.sub(r"\{\{([\w.]+)\}\}", lambda m: str(v[m.group(1)]), TPL)
    svg = svg.replace('width="400" height="380"', "")
    svg = pose_svg(svg, pose)
    # Same frame for every image (room for hats, jumps and leans), so size never changes.
    return svg.replace('viewBox="0 0 400 380"', 'viewBox="-10 -40 420 420" width="1024" height="1024"')


if __name__ == "__main__":
    who, mood, outfit, pose, out = sys.argv[1:6]
    Path(out).write_text(render(who, mood, outfit, pose))
