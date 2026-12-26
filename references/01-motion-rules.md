# 01 — Motion Rules & Timing

Back to [SKILL.md](../SKILL.md)

Use these motion physics rules across every composition so animations feel crisp and intentional instead of robotic.

---

## 1. Frame-Driven Only

- Compute all movement, opacity, blur, and scale from `useCurrentFrame()` and `useVideoConfig()`.
- **Avoid** CSS `transition`, CSS `@keyframes`, `requestAnimationFrame`, or timers — Remotion renders frames independently and out of order.

## 2. Recommended Spring Presets

| Use Case | `damping` | `stiffness` | `mass` | Feel |
| --- | :---: | :---: | :---: | --- |
| Crisp UI card / mockup enter | `200` | `180` | `0.8` | Smooth, zero overshoot |
| Hook title / badge pop | `14` | `200` | `0.7` | Snappy, subtle bounce |
| Subtle icon / pill reveal | `18` | `160` | `0.6` | Clean & quick |
| Heavy hero browser frame | `24` | `120` | `1.1` | Weighted, premium |

```ts
const progress = spring({
  frame: frame - delayFrames,
  fps,
  config: { damping: 200, stiffness: 180, mass: 0.8 },
});
```

## 3. Safe Interpolation

Always clamp `interpolate()` so values never explode before or after a beat:

```ts
const opacity = interpolate(frame, [0, 12], [0, 1], {
  extrapolateLeft: 'clamp',
  extrapolateRight: 'clamp',
});
```

## 4. Staggered Choreography

- Never reveal 4 elements on the exact same frame.
- Stagger sibling elements by **4–8 frames** (`0.13s–0.26s` at 30fps).
- Leave **at least 0.6s–1.0s** of visual rest on key text or screenshots so viewers can actually read them.

## 5. Scene Transitions

- Wrap scenes in `<Sequence from={start} durationInFrames={len}>` for clean timing.
- Keep transitions snappy: **8–15 frames** (fade + subtle `translateY(24 → 0)` or `scale(0.96 → 1)`).
- Avoid jarring spins or heavy blur flashes unless explicitly asked.

---

Next: [02 — 9:16 Reels Layout](02-reels-9x16.md) · [03 — Typography & Theme](03-typography-theme.md)
