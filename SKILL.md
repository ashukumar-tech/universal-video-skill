---
name: universal-video-skill
description: Create polished programmatic animated videos (9:16 Reels/Shorts and 16:9 product demos) in Remotion using React/TypeScript, real screenshots, brand logos, kinetic typography, spring physics, and optional voiceover/captions. Works across Claude Code, Gemini, Cursor, Codex, and Antigravity.
---

# Universal Video Skill (Router)

You are building a **deterministic, frame-accurate animated video** using **Remotion** (React + TypeScript).  
Follow this lightweight workflow and read **only** the linked reference modules you need for the current step.

---

## Core Workflow

1. **Clarify target format**
   - Vertical social video (`1080×1920`, `30fps`, 15–45s) → read [references/02-reels-9x16.md](references/02-reels-9x16.md)
   - Horizontal demo / YouTube (`1920×1080`, `30fps`, 30–120s) → read [references/07-landscape-16x9.md](references/07-landscape-16x9.md)

2. **Verify project & assets**
   - Confirm a Remotion project exists (`package.json` with `remotion`).
   - Check `public/` for user-provided logos, screenshots, video clips, or audio.
   - When placing logos or real screenshots → read [references/04-assets-framing.md](references/04-assets-framing.md)

3. **Apply visual & motion standards**
   - Always follow spring/easing/pacing rules → read [references/01-motion-rules.md](references/01-motion-rules.md)
   - Choose color palette, font scale, and contrast → read [references/03-typography-theme.md](references/03-typography-theme.md)

4. **Reuse drop-in templates before writing from scratch**
   - Animated backdrop + grid → [templates/BackgroundGrid.tsx](templates/BackgroundGrid.tsx)
   - Headlines & hook text → [templates/KineticTitle.tsx](templates/KineticTitle.tsx)
   - Mobile UI / Reels screenshot showcase → [templates/PhoneMockup.tsx](templates/PhoneMockup.tsx)
   - Desktop / GitHub / Web app showcase → [templates/BrowserMockup.tsx](templates/BrowserMockup.tsx)
   - Safe-zone highlighted captions → [templates/SubtitleBar.tsx](templates/SubtitleBar.tsx)
   - End screen ("Comment KEYWORD") → [templates/CtaOutro.tsx](templates/CtaOutro.tsx)

5. **Add audio / captions (only if requested or audio exists)**
   - Voiceover sync, SFX cues, animated captions → read [references/05-audio-captions.md](references/05-audio-captions.md)

6. **Preview, validate, and render**
   - Studio check, MP4 export, common fixes → read [references/06-render-debug.md](references/06-render-debug.md)

---

## Non-Negotiable Rules

- **Frame-accurate motion only:** Drive every animation from `useCurrentFrame()` and `useVideoConfig()`. Never rely on CSS transitions or `setTimeout`.
- **Prefer springs over raw linear motion:** Use `spring()` for entrances, scaling, and card flips. Use `interpolate(..., { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })` for controlled fades/pans.
- **No overlapping chaos:** Stagger scene elements clearly. Keep at most 1 focal message per beat.
- **Respect safe zones:** For 9:16 Reels, keep all text, logos, and CTAs clear of platform UI overlays.
- **Always use `staticFile()`** for local assets in `public/` (e.g. `staticFile('logo.png')`).

---

## v2.0 Modules (Visual Archetypes, Paper-Cut & Hooks)

- **10 Viral Visual Archetypes + Zero-Cost Audio/SFX Pipeline** → [references/09-visual-archetypes-and-audio.md](references/09-visual-archetypes-and-audio.md)
- **Paper-Cut Collage & Editorial Kinetic Style (stop-motion wiggle, torn paper, doodles)** → [references/08-papercut-collage-style.md](references/08-papercut-collage-style.md) + [templates/PaperCutKit.tsx](templates/PaperCutKit.tsx)
- **8 Proven Viral Hook Formulas & Daily Repo-to-Reel Engine** → [references/10-viral-hooks-vault.md](references/10-viral-hooks-vault.md)

- **Premium Product Showcase** (iPhone 16 Pro frame, 6 cinematic layers, tilt/zoom, exploded view) → [references/11-premium-product-showcase.md](references/11-premium-product-showcase.md). Web app spec, so the Remotion rules above do not apply.

## Copying a Reference Reel

- Recreate a shared reel, or swap in a new person's photo (Python, no Remotion) → [skills/reel-remix/SKILL.md](skills/reel-remix/SKILL.md)

## Need Examples or Agent Setup?

- Copy-paste prompt recipes → [examples/sample-prompts.md](examples/sample-prompts.md)
- Tool-specific setup → [adapters/](adapters/)
- Upstream credits → [CREDITS.md](CREDITS.md)
