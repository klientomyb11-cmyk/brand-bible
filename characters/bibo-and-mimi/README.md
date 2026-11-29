# Bibo and Mimi reference library

Every image here is rendered from the ORIGINAL character file
(`toolkit/bibo_mimi_original.svg.tpl`, copied unchanged from the Nov 12 "Bibo character: moods + outfits" design,
matching the published Nov 26 – Dec 9 posts). Nothing is redrawn.

| Folder | What | Count |
|---|---|---|
| `moods/` | 12 feelings each, body color changes with the feeling (BRAND_RULES mood colors) | 24 |
| `outfits/` | 18 outfits each, plus no outfit | 38 |
| `poses/` | stand, wave, cheer, jump, walk, lean-left, lean-right | 14 |
| `books/<book>/` | each book's outfit in 3 fitting mood + pose combos | 36 |
| `sheet_*.png` | labeled overview sheets | 9 |

All PNGs are 1024x1024 with a transparent background.

## Book outfits
| Book | Outfit |
|---|---|
| Tracing Time | school |
| How Do You Feel? | none (the mood colors are the star) |
| Color Mix-Up | scientist |
| Cute Cutting | birthday |
| My Body My Rules | doctor |
| Hide and Seek | explorer |

Change these in `toolkit/render.py` (`BOOK_OUTFIT`).

## Make any other combination
```
cd toolkit
python3 render.py bibo proud chef cheer out.svg
rsvg-convert out.svg -o out.png
python3 make_sheets.py   # rebuild this whole folder
```
Poses only move existing parts (arms, a foot, the whole body). They never change a shape.
