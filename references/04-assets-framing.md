# 04 — Assets, Logos & Real Screenshots

Back to [SKILL.md](../SKILL.md)

Use this guide whenever adding the user's **brand logo**, **product screenshots**, or **GitHub repo captures**.

---

## 1. Local Asset Loading

- Store assets inside the Remotion project's `public/` directory.
- Always load them using `staticFile()` and Remotion's `<Img>` component (not raw HTML `<img>` — `<Img>` guarantees the frame waits until the image finishes loading).

```tsx
import { Img, staticFile } from 'remotion';

<Img src={staticFile('logo.png')} style={{ width: 96, height: 96, objectFit: 'contain' }} />
```

## 2. Logo Rules

- Always use `objectFit: 'contain'` so logos are never stretched or cropped.
- Keep brand logo placement consistent:
  - **Intro / Hook:** small subtle header pill (`56–72px`)
  - **Outro / CTA:** prominent centered mark (`110–140px`)
- If the logo is dark and placed on a dark theme, place it inside a crisp light rounded container (`background: #FFFFFF`, `padding: 12`, `borderRadius: 20`).

## 3. Framing Real Screenshots

Raw full-screen screenshots look flat. Wrap them in a clean device frame:
- **Mobile UI / Instagram / DM screenshots** → [PhoneMockup.tsx](../templates/PhoneMockup.tsx)
- **Web apps / GitHub repos / dashboards** → [BrowserMockup.tsx](../templates/BrowserMockup.tsx)

### Gentle Ken Burns / Pan Motion
Keep static screenshots alive with a subtle zoom (`1.0 → 1.04`) or slow vertical scroll inside the clipped frame:

```ts
const scale = interpolate(frame, [0, durationInFrames], [1, 1.04], {
  extrapolateLeft: 'clamp',
  extrapolateRight: 'clamp',
});
```

## 4. Missing Assets Protocol

- Before writing code, check what files actually exist in `public/`.
- If a file requested by the user is missing, **do not invent a broken filename silently** — tell the user which filename to place in `public/` or render a clean labeled placeholder card until they provide it.

---

Related: [02 — 9:16 Reels Layout](02-reels-9x16.md) · [03 — Typography & Theme](03-typography-theme.md)
