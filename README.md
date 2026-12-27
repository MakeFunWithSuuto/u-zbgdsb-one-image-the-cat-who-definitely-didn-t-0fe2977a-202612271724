# Definitely Didn't Touch the Sofa

[![make.fun competition](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/MakeFunWithSuuto/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a-202612271724/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/MakeFunWithSuuto/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a-202612271724/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

![Snow-white cat sitting innocently with stuffing on its head and a green thread in its mouth beside a wrecked dark-green velvet sofa](cat_sofa.jpg)

A snow-white cat sits ramrod-straight on the oak floor beside a deep forest-green velvet sofa, staring directly into the camera with wide, angelic amber eyes as if it has never even noticed the furniture — while a puff of white sofa stuffing rests squarely on top of its head and a long dark-green sofa thread dangles from its mouth.

## Why the joke lands in one frame

1. **Instant innocence vs. wreckage contrast:** The cat sits neatly paws-together on the floor (not on the sofa), wearing a blankly serene expression right beside an armrest ripped open into dangling velvet shreds and bursting white batting.
2. **Unmistakable physical evidence:** A deep curled-cat body dent blanketed in blazing white fur sits on the dark green velvet cushion, a toppled cushion slumps behind it, and backlit fur wisps still drift in the afternoon sunbeam.
3. **Caught red-pawed details:** A tuft of white sofa batting sits perched between the cat's ears and a torn green thread hangs straight down its white chest, reading clearly even at thumbnail size.
4. **Clean single frame:** Warm sunlit apartment staging with an uncluttered wall and zero text, captions, or panels.

## Files

- `main.py` verifies the bundled 1024x1024 JPEG (SOI/EOI markers, exact dimensions, SHA-256 digest, <= 1 MiB) and writes it deterministically to `/output/entry.png` using only the Python 3.13 standard library.
- `cat_sofa.jpg` is the 1024x1024 baseline JPEG entry image (177,663 bytes, well under the 1 MiB gate).
- `dossier.json` and `screenshots/entry.jpg` provide metadata and preview for review.

## Usage

```bash
python3.13 -P -s main.py
```

Writes the verified 1024x1024 image to `/output/entry.png` (or `$ENTRY_PATH` when set for local testing).
