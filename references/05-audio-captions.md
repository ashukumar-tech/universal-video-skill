# 05 — Audio, Voiceover & Captions

Back to [SKILL.md](../SKILL.md)

Use this guide when the user provides a voiceover, background music, or asks for animated captions.

---

## 1. Adding Audio Tracks

Place audio files in `public/` (e.g., `voiceover.mp3`, `bgm.mp3`) and use Remotion's `<Audio>`:

```tsx
import { Audio, staticFile } from 'remotion';

<Audio src={staticFile('voiceover.mp3')} volume={1} />
<Audio src={staticFile('bgm.mp3')} volume={0.12} />
```

- Keep **background music quiet** (`0.08–0.16`) so voiceover stays crisp.
- Fade out BGM over the last **20–30 frames** using a clamped `interpolate()` function passed to `volume`.

## 2. Syncing Video Duration to Voiceover

- Match `durationInFrames` of the composition to the audio length (plus ~0.5–1.0s padding on the CTA outro).
- Never cut off the final spoken word abruptly.

## 3. High-Readability Animated Captions

- Show **3–5 words max** per caption line for 9:16 Reels.
- Place captions in the lower-middle safe zone (above `bottom: 340px`).
- Highlight the **active spoken keyword** using the theme accent color or a subtle rounded pill background.
- Keep caption background subtly translucent (`rgba(0,0,0,0.55)`) or use a crisp text shadow so it stays readable over bright screenshots.

---

Related: [02 — 9:16 Reels Layout](02-reels-9x16.md) · [06 — Preview, Render & Debug](06-render-debug.md)
