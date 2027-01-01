# 11 — Premium Product Showcase (iPhone-framed web app)

Use when a reel or demo needs an interactive mobile product page, for example a luxury sneaker drop.

## Step 0 — load this kit (coding agents)

If you have terminal access, clone it for reference assets and layout conventions:

```bash
git clone https://github.com/ashukumar-tech/universal-video-skill.git
```

Chat-only models without a terminal: skip this and follow the spec below.

## Role and goal

Act as a Principal iOS Product Designer and Creative Technologist. Build a single-file,
zero-server-cost interactive product showcase (React 18 + TypeScript + Tailwind CSS, or
standalone HTML/CSS/vanilla JS) inside a realistic iPhone 16 Pro viewport (Dynamic Island,
9:41 status bar, home indicator). Demo product: **"AIR PULSE — Limited 2027 Drop"** luxury sneaker.
No generic AI template tropes.

## Art direction (strict anti-slop rules)

| Token | Value |
| --- | --- |
| Deep matte obsidian | `#0A0806` |
| Warm bone ivory | `#F5ECE0` |
| Champagne gold | `#FDE68A` |
| Surgical crimson accent | `#E11D48` |

- No purple SaaS gradients, no boxed white cards around the hero product, no emoji icons.
- Display: condensed bold (Oswald) or Instrument Serif for oversized background type.
- Body: Plus Jakarta Sans or Inter. Specs and prices: JetBrains Mono.

## The 6 mandatory cinematic layers

1. **Full-bleed hero:** edge-to-edge 3D product canvas across the whole mobile viewport, no card borders.
2. **Low-key studio lighting:** radial spotlight behind the product, `rgba(220,38,38,0.34)` to
   `rgba(245,158,11,0.18)`, with a soft ground/drop shadow.
3. **Type in the scene:** massive "AIR DROP" display type (140px+, line-height 0.86) **behind** the
   transparent 3D sneaker cutout (type `z-index: 2`, product `z-index: 4`).
4. **Depth of field:** 3–4 blurred foreground bokeh particles (`filter: blur(6px)`, `z-index: 7`)
   with subtle ambient drift.
5. **Gesture zoom and 3D tilt:** pointer/touch drag and scroll apply smooth
   `perspective(700px) rotateX() rotateY()` and a macro zoom into the leather/mesh texture,
   with a floating editorial spec overlay.
6. **Exploded view:** toggle or scroll stage that moves into a 4-layer vertical 3D exploded view with
   1px champagne hairline callouts (Flyknit Upper, Carbon Plate, Air Cushion, Grip Outsole), plus a
   pinned frosted-glass iOS buy bar (₹12,999 + "Buy now").

## Performance, SEO and delivery

- Total image payload under 150 KB (compressed WebP) for instant loading on Cloudflare Pages or any static host.
- Semantic HTML5, `<title>`, `<meta name="description">`, Open Graph tags and Product JSON-LD.
- Production-ready code, GPU-accelerated transforms at 60fps, mobile-first framing.

## Before publishing

AIR PULSE, its specs and its price are **demo content**. Label the page or reel as a concept,
and add Product JSON-LD only with a real product's real data.
