# ARNZO™ — Paper-Cut Collage & Editorial Kinetic Typography Skill (`02-PAPERCUT-STYLE-SKILL-AND-KIT.md`)

> **Use this module alongside `00-GEMINI-MASTER-BRIEF.md` and `01-COMPLETE-SKILL-AND-TEMPLATES.md` whenever building tactile, hand-crafted, Vox / After Effects–grade Paper-Cut & Motion Graphics Reels in Remotion (so videos NEVER look like flat, code-generated SaaS UI).**

---

## 1\. Core Paper-Cut Visual DNA (ARNZO Crimson Obsidian Edition)

Instead of flat rounded digital boxes (`border-radius: 24px`, `1px solid rgba(...)`), build every frame like a **physical stop-motion collage desk**:

| Layer | Material / Look | Palette |
| :---- | :---- | :---- |
| **Desk Backdrop** | Textured dark obsidian cardstock (`obsidian-paper.jpg`) \+ faint drifting architectural grid \+ subtle crimson radial glow | `#07070A` \+ `rgba(239,68,68,0.24)` |
| **Primary Cutouts** | Hand-ripped warm cream cardstock (`cream-paper.jpg`) with jagged polygon `clip-path` & deep cast drop-shadow | `#F5EFE3` with `#121216` ink |
| **Hero / Impact Strips** | Textured crimson paper cutouts (`crimson-paper.jpg`) for hook slams, keyword highlights, and CTA strips | `#E11D2E` with `#F5EFE3` text |
| **Accent / Tape / Notes** | Kraft paper cutouts (`kraft-paper.jpg`) \+ translucent jagged **Masking Tape** strips holding cards & Polaroid screenshots | `#E8D0A2` |
| **Presenter / Logos** | Die-cut glossy cream-white paper sticker border around transparent silhouette (`avatar-sticker.png`) & taped circular badge (`logo-dark.jpg`) | `#F5EFE3` die-cut contour |
| **Film Patina** | Faint halftone print dot overlay \+ 15fps shifting grain \+ soft edge vignette (`TactileFilmOverlay`) | `mix-blend-mode: overlay` |

---

## 2\. Editorial Mixed Typography (Zero Generic SaaS Fonts)

Combine **4 contrasting fonts** (bundled locally in `public/fonts/` as `.woff2` via `@font-face` \+ `staticFile()` for 100% offline deterministic rendering):

1. **Poster Display (`Anton`):** All-caps stacked headlines, hook slams (`CONTROL!`, `0% MANUAL EDITING`, `₹0 — BILKUL FREE!`).  
2. **Handwritten Marker (`Caveat`):** Organic tilted annotations (`-2deg`), side notes (`"Ek second bhi timeline edit nahi!"`, `"Must! ✓"`).  
3. **Modern Bold Body (`Space Grotesk`):** Clean subtext and caption words.  
4. **Developer Stamp (`JetBrains Mono`):** Bracketed metadata stamps (`[ 100% REMOTION + AI CODE ]`, `github.com/...`).

---

## 3\. Stop-Motion & Motion Graphics Rules

- **Mix Two Frame Rates:**  
  - **Snappy 30fps Spring Slams** when paper cutouts drop onto the desk (`damping: 11–14, stiffness: 210–250`, scale `1.25 → 1.0`, shadow blur tightening `44px → 22px`).  
  - **7.5fps Stepped Stop-Motion Wiggle** (`step = Math.floor(frame / 4)`) giving every paper cutout and die-cut sticker a subtle organic ±0.8–1.5° tilt and ±1.5px shift.  
- **Hand-Drawn SVG Motion Graphics:**  
  - Animate `strokeDashoffset` frame-by-frame for **red marker underlines** (`MarkerUnderline`), **hand-drawn red X cross-outs**, **curved doodle arrows** (`DoodleArrow`), and **comic burst sparks** (`DoodleSparks`).  
- **Torn Paper Wipe Transitions (`PaperWipeTransition`):**  
  - Between scenes, sweep layered torn cream \+ crimson paper sheets across the frame over 18 frames with crisp directional drop shadows.  
- **Polaroid-Framed Screenshots:**  
  - Never drop raw UI screenshots floating in space. Mount cropped screenshots inside a cream-paper Polaroid frame with angled **Masking Tape** on the top corners, a handwritten bottom caption, and subtle 3D perspective float (`perspective: 1200`, `rotateX`, `rotateY`).  
- **Safe-Zone Paper Captions:**  
  - Keep captions above `bottom: 335px` rendered as a torn cream-paper strip with a tilted crimson paper cutout behind the highlighted keyword.

---

## 4\. Asset Generator Script (Procedural Paper Textures \+ Die-Cut Avatar Sticker)

Run once inside the Remotion project root (`arnzo-reels/`) to generate all 4 tactile cardstock textures and `public/avatar-sticker.png`:

```py
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

rng = np.random.default_rng(42)

def make_paper_texture(w, h, base_rgb, contrast=22, fibers=True, creases=True):
    low = rng.normal(0, 1, (h // 16, w // 16)).astype(np.float32)
    mid = rng.normal(0, 1, (h // 4, w // 4)).astype(np.float32)
    fine = rng.normal(0, 1, (h, w)).astype(np.float32)
    low_img = np.array(Image.fromarray(low).resize((w, h), Image.BICUBIC))
    mid_img = np.array(Image.fromarray(mid).resize((w, h), Image.BICUBIC))
    noise = 0.50 * low_img + 0.30 * mid_img + 0.20 * fine
    noise = (noise - noise.mean()) / (noise.std() + 1e-6)
    arr = np.zeros((h, w, 3), dtype=np.float32)
    for c in range(3):
        arr[:, :, c] = np.clip(base_rgb[c] + noise * contrast, 0, 255)
    img = Image.fromarray(arr.astype(np.uint8), mode='RGB')
    draw = ImageDraw.Draw(img, 'RGBA')
    if creases:
        for _ in range(18):
            x1, y1 = int(rng.integers(0, w)), int(rng.integers(0, h))
            x2, y2 = int(rng.integers(0, w)), int(rng.integers(0, h))
            col = (255, 255, 255, 16) if bool(rng.integers(0, 2)) else (0, 0, 0, 24)
            draw.line([(x1, y1), (x2, y2)], fill=col, width=int(rng.integers(2, 6)))
    if fibers:
        for _ in range(900):
            x, y = int(rng.integers(0, w)), int(rng.integers(0, h))
            dx, dy = int(rng.integers(-18, 19)), int(rng.integers(-18, 19))
            col = (255, 250, 240, 22) if rng.random() > 0.5 else (20, 15, 12, 26)
            draw.line([(x, y), (x + dx, y + dy)], fill=col, width=1)
    return img

make_paper_texture(540, 960, (14, 14, 18), 11).resize((1080, 1920), Image.BICUBIC).save('public/obsidian-paper.jpg', quality=88)
make_paper_texture(600, 600, (244, 238, 226), 12).save('public/cream-paper.jpg', quality=90)
make_paper_texture(600, 600, (215, 38, 38), 14).save('public/crimson-paper.jpg', quality=90)
make_paper_texture(400, 400, (232, 208, 162), 14, creases=False).save('public/kraft-paper.jpg', quality=90)

# Die-cut white paper sticker contour around avatar.png
im = Image.open('public/avatar.png').convert('RGBA')
scale = 900 / max(im.size)
im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
pad = 28
padded = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
padded.paste(im, (pad, pad))
alpha = padded.split()[3].filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(1.2))
alpha = alpha.point(lambda p: 255 if p > 80 else 0)
bg = Image.new('RGBA', padded.size, (245, 239, 227, 255))
bg.putalpha(alpha)
Image.alpha_composite(bg, padded).save('public/avatar-sticker.png')
```

---

## 5\. Drop-In Remotion Template: `src/components/PaperCutKit.tsx`

```
import React from 'react';
import {
  AbsoluteFill,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

export const TORN_CLIPS = [
  'polygon(1% 2%, 8% 0%, 15% 2%, 23% 0.5%, 31% 2%, 40% 0%, 49% 1.8%, 58% 0.4%, 67% 2%, 76% 0%, 85% 1.5%, 93% 0.3%, 99% 2%, 98.5% 18%, 100% 34%, 98.8% 52%, 100% 70%, 98.5% 86%, 99.5% 98%, 91% 100%, 82% 98.2%, 73% 100%, 64% 98.5%, 54% 100%, 44% 98%, 35% 99.8%, 25% 98.2%, 16% 100%, 7% 98.5%, 0.5% 99.5%, 1.5% 82%, 0% 65%, 1.2% 47%, 0% 29%, 1.5% 12%)',
  'polygon(0.5% 1.5%, 10% 0.2%, 19% 2%, 29% 0%, 38% 1.8%, 48% 0.3%, 57% 2%, 68% 0.2%, 78% 1.8%, 88% 0%, 98.5% 1.5%, 100% 22%, 98.6% 42%, 100% 63%, 98.8% 84%, 99% 99%, 89% 98%, 79% 100%, 69% 98.4%, 58% 100%, 47% 98.2%, 37% 100%, 27% 98.5%, 17% 100%, 8% 98%, 0% 99%, 1.2% 77%, 0% 55%, 1.4% 33%, 0.2% 15%)',
  'polygon(2% 0.8%, 12% 2.2%, 22% 0.3%, 33% 2%, 45% 0%, 55% 2%, 66% 0.5%, 77% 2.2%, 88% 0.2%, 99% 1.5%, 98.2% 28%, 100% 50%, 98.4% 74%, 99.5% 98.5%, 86% 99.8%, 74% 98%, 62% 99.8%, 50% 98.2%, 38% 100%, 26% 98%, 14% 99.8%, 1% 98.5%, 0% 72%, 1.6% 48%, 0% 24%)',
];

export type PaperVariant = 'cream' | 'crimson' | 'obsidian' | 'kraft';

const PAPER_BG: Record<PaperVariant, string> = {
  cream: 'cream-paper.jpg',
  crimson: 'crimson-paper.jpg',
  obsidian: 'obsidian-paper.jpg',
  kraft: 'kraft-paper.jpg',
};

export function useStopMotionWiggle(seed = 0, ampRot = 1.1, ampPos = 2) {
  const frame = useCurrentFrame();
  const step = Math.floor(frame / 4);
  const rot = Math.sin(step * 1.7 + seed * 3.1) * ampRot;
  const dx = Math.cos(step * 2.3 + seed * 1.9) * ampPos;
  const dy = Math.sin(step * 1.3 + seed * 2.7) * ampPos;
  return { rot, dx, dy };
}

export const MaskingTape: React.FC<{
  style?: React.CSSProperties;
  rotation?: number;
  width?: number;
  color?: string;
}> = ({ style, rotation = -6, width = 165, color = 'rgba(244, 228, 186, 0.78)' }) => (
  <div
    style={{
      position: 'absolute',
      width,
      height: 44,
      backgroundColor: color,
      backgroundImage: `url(${staticFile('kraft-paper.jpg')})`,
      backgroundSize: 'cover',
      backgroundBlendMode: 'multiply',
      opacity: 0.86,
      clipPath:
        'polygon(2% 0%, 98% 2%, 100% 18%, 97% 36%, 100% 55%, 97% 75%, 100% 96%, 2% 100%, 0% 80%, 3% 60%, 0% 38%, 3% 18%)',
      transform: `rotate(${rotation}deg)`,
      boxShadow: '0 4px 10px rgba(0,0,0,0.28)',
      pointerEvents: 'none',
      zIndex: 20,
      ...style,
    }}
  />
);

export const TornPaperCard: React.FC<{
  variant?: PaperVariant;
  clipIndex?: number;
  rotation?: number;
  delayFrames?: number;
  seed?: number;
  tapeTop?: boolean;
  tapeCorners?: boolean;
  style?: React.CSSProperties;
  children: React.ReactNode;
}> = ({
  variant = 'cream',
  clipIndex = 0,
  rotation = -1.5,
  delayFrames = 0,
  seed = 1,
  tapeTop = false,
  tapeCorners = false,
  style,
  children,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const wiggle = useStopMotionWiggle(seed, 0.75, 1.5);
  const slam = spring({
    frame: frame - delayFrames,
    fps,
    config: { damping: 14, stiffness: 210, mass: 0.75 },
  });

  const scale = interpolate(slam, [0, 1], [1.18, 1]);
  const translateY = interpolate(slam, [0, 1], [70, 0]);
  const opacity = interpolate(slam, [0, 0.35], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const shadowBlur = interpolate(slam, [0, 1], [44, 22], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <div
      style={{
        position: 'relative',
        transform: `translate(${wiggle.dx}px, ${translateY + wiggle.dy}px) rotate(${rotation + wiggle.rot}deg) scale(${scale})`,
        opacity,
        filter: `drop-shadow(0 ${Math.round(shadowBlur * 0.7)}px ${Math.round(shadowBlur)}px rgba(0, 0, 0, 0.72))`,
      }}
    >
      {tapeTop && <MaskingTape rotation={-3} width={170} style={{ top: -20, left: '50%', marginLeft: -85 }} />}
      {tapeCorners && (
        <>
          <MaskingTape rotation={-28} width={130} style={{ top: -12, left: -24 }} />
          <MaskingTape rotation={24} width={130} style={{ top: -12, right: -24 }} />
        </>
      )}
      <div
        style={{
          backgroundImage: `url(${staticFile(PAPER_BG[variant])})`,
          backgroundSize: 'cover',
          backgroundPosition: 'center',
          clipPath: TORN_CLIPS[clipIndex % TORN_CLIPS.length],
          padding: '32px 38px',
          ...style,
        }}
      >
        {children}
      </div>
    </div>
  );
};

export const MarkerUnderline: React.FC<{
  width?: number;
  color?: string;
  delayFrames?: number;
  durationFrames?: number;
  style?: React.CSSProperties;
}> = ({ width = 460, color = '#EF4444', delayFrames = 6, durationFrames = 14, style }) => {
  const frame = useCurrentFrame();
  const progress = interpolate(frame, [delayFrames, delayFrames + durationFrames], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  return (
    <svg width={width} height={26} viewBox="0 0 460 26" fill="none" style={{ overflow: 'visible', display: 'block', ...style }}>
      <path d="M 6 18 Q 120 4, 235 15 T 454 10" stroke={color} strokeWidth={11} strokeLinecap="round" strokeDasharray={480} strokeDashoffset={480 * (1 - progress)} />
      <path d="M 22 22 Q 150 12, 270 19 T 438 16" stroke={color} strokeWidth={5} strokeLinecap="round" opacity={0.75} strokeDasharray={460} strokeDashoffset={460 * (1 - Math.max(0, progress - 0.15) / 0.85)} />
    </svg>
  );
};

export const DoodleSparks: React.FC<{
  delayFrames?: number;
  color?: string;
  size?: number;
  style?: React.CSSProperties;
}> = ({ delayFrames = 0, color = '#EF4444', size = 90, style }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame: frame - delayFrames, fps, config: { damping: 10, stiffness: 260, mass: 0.5 } });
  const wiggle = useStopMotionWiggle(delayFrames, 5, 1);
  return (
    <svg width={size} height={size} viewBox="0 0 100 100" fill="none" style={{ transform: `scale(${pop}) rotate(${wiggle.rot}deg)`, overflow: 'visible', ...style }}>
      <path d="M50 8 L50 28" stroke={color} strokeWidth="7" strokeLinecap="round" />
      <path d="M18 22 L33 36" stroke={color} strokeWidth="7" strokeLinecap="round" />
      <path d="M82 22 L67 36" stroke={color} strokeWidth="7" strokeLinecap="round" />
      <path d="M10 56 L28 54" stroke="#F5EFE3" strokeWidth="6" strokeLinecap="round" />
      <path d="M90 56 L72 54" stroke="#F5EFE3" strokeWidth="6" strokeLinecap="round" />
    </svg>
  );
};

export const DoodleArrow: React.FC<{
  delayFrames?: number;
  color?: string;
  flipX?: boolean;
  style?: React.CSSProperties;
}> = ({ delayFrames = 0, color = '#EF4444', flipX = false, style }) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [delayFrames, delayFrames + 16], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <svg width={110} height={95} viewBox="0 0 110 95" fill="none" style={{ transform: flipX ? 'scaleX(-1)' : undefined, overflow: 'visible', ...style }}>
      <path d="M 14 12 C 48 16, 78 38, 86 80" stroke={color} strokeWidth={6} strokeLinecap="round" strokeDasharray={140} strokeDashoffset={140 * (1 - p)} />
      <path d="M 64 68 L 87 82 L 98 58" stroke={color} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" opacity={p > 0.7 ? 1 : 0} />
    </svg>
  );
};

export const PaperWipeTransition: React.FC<{ startFrame: number; durationFrames?: number }> = ({ startFrame, durationFrames = 18 }) => {
  const frame = useCurrentFrame();
  const local = frame - startFrame;
  if (local < 0 || local > durationFrames) return null;
  const progress = interpolate(local, [0, durationFrames], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const x1 = interpolate(progress, [0, 0.45, 1], [-1250, 0, 1250]);
  const x2 = interpolate(progress, [0, 0.52, 1], [-1450, -60, 1350]);
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 80 }}>
      <div style={{ position: 'absolute', inset: -60, backgroundImage: `url(${staticFile('cream-paper.jpg')})`, backgroundSize: 'cover', clipPath: TORN_CLIPS[1], transform: `translateX(${x2}px) rotate(-2deg)`, filter: 'drop-shadow(18px 0 30px rgba(0,0,0,0.8))' }} />
      <div style={{ position: 'absolute', inset: -60, backgroundImage: `url(${staticFile('crimson-paper.jpg')})`, backgroundSize: 'cover', clipPath: TORN_CLIPS[0], transform: `translateX(${x1}px) rotate(1.5deg)`, filter: 'drop-shadow(18px 0 30px rgba(0,0,0,0.85))' }} />
    </AbsoluteFill>
  );
};

export const TactileFilmOverlay: React.FC = () => {
  const frame = useCurrentFrame();
  const step = Math.floor(frame / 2);
  const offsetX = (step * 37) % 180;
  const offsetY = (step * 53) % 180;
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 90 }}>
      <AbsoluteFill style={{ backgroundImage: 'radial-gradient(rgba(255,255,255,0.06) 1.2px, transparent 1.2px)', backgroundSize: '18px 18px', opacity: 0.42 }} />
      <AbsoluteFill style={{ backgroundImage: `url(${staticFile('obsidian-paper.jpg')})`, backgroundSize: '1200px 2100px', backgroundPosition: `${-offsetX}px ${-offsetY}px`, mixBlendMode: 'overlay', opacity: 0.28 }} />
      <AbsoluteFill style={{ background: 'radial-gradient(circle at 50% 48%, transparent 56%, rgba(0,0,0,0.68) 100%)' }} />
    </AbsoluteFill>
  );
};
```

