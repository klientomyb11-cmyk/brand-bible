"""Build the Bibo and Mimi reference library from the original template.

Writes transparent 1024x1024 PNGs to characters/bibo-and-mimi/ plus labeled contact sheets.
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import render as R

OUT = Path(__file__).resolve().parent.parent / "characters" / "bibo-and-mimi"
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
TITLE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
NAVY = "#1A1A2E"

BOOK_MOODS = {  # 3 looks per book: a neutral one plus moods that fit the book
    "tracing-time": [("happy", "stand"), ("proud", "cheer"), ("calm", "walk")],
    "how-do-you-feel": [("happy", "wave"), ("sad", "stand"), ("mad", "stand")],
    "color-mix-up": [("happy", "stand"), ("surprised", "jump"), ("excited", "cheer")],
    "cute-cutting": [("happy", "wave"), ("excited", "jump"), ("proud", "cheer")],
    "my-body-my-rules": [("calm", "stand"), ("proud", "cheer"), ("shy", "lean-left")],
    "hide-and-seek": [("excited", "walk"), ("scared", "lean-left"), ("silly", "jump")],
}


def png(path, who, mood="happy", outfit="none", pose="stand"):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as f:
        f.write(R.render(who, mood, outfit, pose))
    subprocess.run(["rsvg-convert", f.name, "-o", str(path)], check=True)
    return path


def sheet(name, title, items, cols):
    cell, pad, top = 300, 34, 80
    rows = (len(items) + cols - 1) // cols
    img = Image.new("RGB", (cols * cell, top + rows * (cell + pad)), "white")
    d = ImageDraw.Draw(img)
    d.text((24, 20), title, font=TITLE, fill=NAVY)
    for i, (path, label) in enumerate(items):
        x, y = (i % cols) * cell, top + (i // cols) * (cell + pad)
        im = Image.open(path).convert("RGBA").resize((cell, cell))
        img.paste(im, (x, y), im)
        w = d.textlength(label, font=FONT)
        d.text((x + (cell - w) / 2, y + cell - 6), label, font=FONT, fill=NAVY)
    img.save(OUT / f"sheet_{name}.png", optimize=True)


def main():
    who_all = ["bibo", "mimi"]
    items = []
    for who in who_all:
        for mood in R.MOODS:
            items.append((png(OUT / "moods" / f"{who}_{mood}.png", who, mood), f"{who.title()} {mood}"))
    sheet("moods", "Moods (body color changes with the feeling)", items, 6)

    items = []
    for who in who_all:
        for outfit in R.OUTFITS:
            items.append((png(OUT / "outfits" / f"{who}_{outfit}.png", who, "happy", outfit), f"{who.title()} {outfit}"))
    sheet("outfits", "Outfits", items, 6)

    items = []
    for who in who_all:
        for pose in R.POSES:
            items.append((png(OUT / "poses" / f"{who}_{pose}.png", who, "happy", "none", pose), f"{who.title()} {pose}"))
    sheet("poses", "Poses", items, 7)

    for book, looks in BOOK_MOODS.items():
        outfit = R.BOOK_OUTFIT[book]
        items = []
        for who in who_all:
            for mood, pose in looks:
                p = png(OUT / "books" / book / f"{who}_{mood}_{pose}.png", who, mood, outfit, pose)
                items.append((p, f"{who.title()} {mood} {pose}"))
        name = "Bibo and Mimi: " + book.replace("-", " ").title()
        sheet(f"book_{book}", f"{name}  (outfit: {outfit})", items, 6)


if __name__ == "__main__":
    main()
