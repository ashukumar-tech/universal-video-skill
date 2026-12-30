# 3D reel template

1080x1920 Three.js reel: depth of field, bloom, soft shadows, camera moves, captions, sound effects.
The example is a 34-second "make a movie ticket site premium" reel with 12 scenes.

## Install once
Python 3.10+, Node 18+ and ffmpeg on PATH, then in this folder:

    pip install playwright numpy
    python -m playwright install chromium
    npm install

## Make a video
    python make.py voice.mp3 --stills     # one frame per scene -> sheet.jpg
    python make.py voice.mp3 --out reel.mp4

The full render takes about 1 second per frame on a 2-core machine without a GPU (about 15 minutes for 34 s).

## Change the video
- `timeline.json`: one entry per spoken line: `say`, `caption` (small, big, small), `chip`, `camera` (start, end as x,y,z,lookY), `lift` (higher moves objects down the frame).
- Scene timing is estimated from the pauses in the audio. To fix it, add `"starts": [0, 3.1, ...]` to timeline.json, one per scene.
- `scenes.html`: the `sc[n]` blocks hold each scene's 3D objects. Helpers: `box`, `seat`, `label`, `decal`, `tex`, `squash`, `back`.

See [GEMINI-PROMPT.md](GEMINI-PROMPT.md) to have Gemini do this for you.
