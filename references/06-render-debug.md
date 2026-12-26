# 06 — Preview, Render & Debug

Back to [SKILL.md](../SKILL.md)

Final verification and MP4 export checklist.

---

## 1. Registering the Composition

Make sure `src/Root.tsx` registers your composition with explicit dimensions and FPS:

```tsx
import { Composition } from 'remotion';
import { MainReel } from './MainReel';

export const RemotionRoot: React.FC = () => (
  <Composition
    id="MainReel"
    component={MainReel}
    durationInFrames={750} // 25s @ 30fps
    fps={30}
    width={1080}
    height={1920}
  />
);
```

## 2. Live Preview

```bash
npm run dev
```

Open Remotion Studio in the browser and scrub through:
- `frame 0` (hook clarity — no blank frame)
- Midpoint screenshot beat (alignment & legibility)
- Final CTA outro (safe zones + logo crispness)

## 3. Render MP4

```bash
npx remotion render MainReel out/main-reel.mp4
```

Optional quick still-frame check (fast debugging without full render):

```bash
npx remotion still MainReel out/check-hook.png --frame=20
```

## 4. Common Fixes

| Issue | Fix |
| --- | --- |
| Image doesn't appear or flickers | Switch `<img>` to `<Img>` and wrap path in `staticFile('...')` |
| Animation jumps/resets abruptly | Verify `extrapolateLeft: 'clamp', extrapolateRight: 'clamp'` on `interpolate()` |
| Text clipped on mobile | Check 9:16 safe zones in [02-reels-9x16.md](02-reels-9x16.md) |
| TypeScript error on props | Run `npx tsc --noEmit` and fix prop types before rendering |
| Video too long / dead air | Trim idle `durationInFrames` — aim for 3–5s per visual beat |

---

Back to [SKILL.md](../SKILL.md)
