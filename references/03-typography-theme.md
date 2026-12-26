# 03 — Typography & Color Themes

Back to [SKILL.md](../SKILL.md)

Consistent visual polish beats flashy effects. Pick **one** palette per video and stick to it.

---

## Starter Palettes

### 1. Midnight Dev (Default — Great for AI/GitHub Reels)
- Background: `#0B0F19` with subtle radial glow (`rgba(99, 102, 241, 0.16)`)
- Surface / Card: `#111827` (border: `rgba(255,255,255,0.08)`)
- Primary Text: `#F9FAFB`
- Muted Text: `#9CA3AF`
- Accent: `#818CF8` (indigo) or `#22D3EE` (cyan)

### 2. Clean Editorial Light
- Background: `#FAF8F5`
- Surface / Card: `#FFFFFF` (border: `rgba(17,24,39,0.08)`)
- Primary Text: `#111827`
- Muted Text: `#6B7280`
- Accent: `#0F766E` (deep teal) or `#EA580C` (warm orange)

### 3. Signal Green (Terminal / Coding Tools)
- Background: `#070B09`
- Surface / Card: `#0F1713` (border: `rgba(34,197,94,0.18)`)
- Primary Text: `#F0FDF4`
- Muted Text: `#86EFAC`
- Accent: `#22C55E`

### 4. Crimson Obsidian (ARNZO / High-Contrast Tech Reels)
- Background: `#050507` with subtle red radial glow (`rgba(239, 68, 68, 0.22)`)
- Surface / Card: `#111116` (border: `rgba(255,255,255,0.10)`)
- Primary Text: `#F9FAFB`
- Metallic Secondary: `#D4D4D8`
- Muted Text: `#A1A1AA`
- Accent: `#EF4444` (glowing red ring/pill accent)

## Anti-Patterns to Avoid

- Avoid harsh neon rainbows or low-contrast grey text on dark gradients.
- Never use more than **2 font families** (1 display/sans + optional 1 monospace for code/keywords).
- Never shrink body text below **32px** on `1080×1920` (unreadable on mobile).

## Recommended Font Scale (`1080×1920`)

| Role | Size | Weight | Line Height |
| --- | :---: | :---: | :---: |
| Hook / Hero Headline | `76–96 px` | `800` | `1.05` |
| Section Title | `52–64 px` | `700` | `1.12` |
| Subheading / Caption | `36–44 px` | `500–600` | `1.25` |
| Badge / Keyword Pill | `28–34 px` | `700` | `1.1` |

Use system-safe fallbacks (`Inter, system-ui, -apple-system, sans-serif`) or load Google Fonts via `@remotion/google-fonts` when installed.

---

Related: [01 — Motion Rules](01-motion-rules.md) · [02 — 9:16 Reels Layout](02-reels-9x16.md)
