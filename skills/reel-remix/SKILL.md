---
name: reel-remix
description: Recreate a reference vertical reel (Hinglish kinetic captions, gloved-hand stickers, numbered badges, comment CTA) with the user's own photos and audio. Use when the user shares a reel to copy, asks to swap the person in a reel, or says "ideas" for this style of reel.
---

# Reel Remix

Python + Playwright + ffmpeg. No Remotion needed.

## Setup

```bash
pip install playwright opencv-python-headless numpy && playwright install chromium
npm pack @fontsource/instrument-serif   # italic serif; Anton comes from Google Fonts
```

Put `Anton-Regular.ttf` and the italic `.woff2` next to the config (see `fonts`).
The example config also expects `reel.mp4`, `me.png` and the five cut-outs from step 3.
Its numbers fit one 720x1280 reference; re-measure them for any other reel.

## 1. Collect

| Need | Notes |
| --- | --- |
| Reference reel (MP4) | Defines style, timing, audio |
| Photos of the new person | Their own, or with permission. Adults only |
| Audio | Reference audio is reused by default (stream copy) |
| Brand name | Replace any third-party brand in the header |

No image or voice generator is assumed. If a scene needs a photo that does not exist, ask for it.

## 2. Analyse

```bash
python scripts/analyze.py reel.mp4 work/            # timestamped contact sheets
python scripts/analyze.py reel.mp4 work/ --from 20 --fps 5
```

Read every sheet. Write down, per scene: start, end, caption words, caption style
(`a` = bold caps, `s` = italic serif), stickers, badges, cards, transitions.

## 3. Cut out stickers (from the reference)

```bash
python scripts/cutout.py reel.mp4 22.4 270,0,480,260 work/hand_top.png
```

Keys on saturated orange (gloves). For other colours change `--hue` and `--sat`.
Look at each PNG before using it.

## 4. Configure and render

Copy `examples/config.example.json` into the work folder and edit it.

```bash
python scripts/render.py work/config.json --stills 21,23.5,26.5,31   # check first
python scripts/render.py work/config.json                            # full MP4
```

- `segments`: ranges redrawn completely with the new photo.
- `patches`: ranges where the original frame stays and one region is replaced
  (end cards). `keep` pastes original rectangles (cards, buttons) back on top;
  `keepColor` pastes back only the orange pixels in a box (gloves).
- `face` is the face centre in photo pixels; `to` is where it lands in the frame.

## 5. Check before delivering

1. Make a contact sheet of the output and read it.
2. No leftover pieces of the old person at card edges or during transitions.
3. Face not covered by captions; nothing important in the bottom 300 px at 1080x1920.
4. Duration and audio match the reference.
5. Say plainly what differs from the reference, and that audio sync was judged from frames.

## Rebuilding from a weak draft

If the user's own draft looks poor: pull clean frames of its photos (moments with no
overlays, crop away badges and captions), keep its audio and timings, and redraw with
captions in a separate lower panel so they never cover faces.

## When the user says "ideas"

Search current reel trends, then give 5 ideas. Each: hook line, short Hinglish script,
photos needed. Build the one they pick. Use only sourced facts.

## Rules

- Do not alter a real person's face or body, or place them into a realistic scene they were not in.
- Do not commit photos, reels, or cut-outs to a public repo.
- Ask for permission to reuse another creator's reel; do not imply an official brand post.
