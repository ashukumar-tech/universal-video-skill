# Universal Video Skill

> **Create studio-grade animated 9:16 Instagram Reels, YouTube Shorts, TikToks, and 16:9 product demos using code (Remotion + React/TypeScript)** — powered by a single modular **Agent Skill** that works across **Claude Code, Gemini CLI / Work Mode, Cursor, OpenAI Codex, and Antigravity**.

<p align="center">
  <a href="https://github.com/ashukumar-tech/universal-video-skill/stargazers"><img src="https://img.shields.io/github/stars/ashukumar-tech/universal-video-skill?style=for-the-badge&color=EF4444" alt="GitHub Stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="MIT License" /></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Format-SKILL.md%20%2B%20AGENTS.md-111827?style=for-the-badge" alt="Agent Skill Format" /></a>
  <a href="llms.txt"><img src="https://img.shields.io/badge/GEO-llms.txt%20Ready-22C55E?style=for-the-badge" alt="llms.txt Ready" /></a>
</p>

<p align="center">
  <a href="#quick-start">Quick Start</a> •
  <a href="#how-it-works">How It Works</a> •
  <a href="#comparison">Comparison</a> •
  <a href="#reusable-templates">Templates</a> •
  <a href="#faq">FAQ</a> •
  <a href="examples/arnzo-reel-prompt.md">Reel Prompt Recipe</a>
</p>

---

## What is Universal Video Skill?

**Universal Video Skill** is an open-source, agent-agnostic `SKILL.md` package built with **Progressive Disclosure** for programmatic video generation in [Remotion](https://www.remotion.dev/).

Instead of stuffing every animation rule into one massive prompt that confuses AI coding agents, it splits motion physics, vertical safe zones, brand themes, screenshot framing, audio captions, and rendering fixes into **focused, interlinked Markdown modules** — plus **6 drop-in React/TypeScript components**.

- **Zero camera or manual timeline editing required**
- **Bring your own brand logo, real screenshots, and transparent presenter avatar**
- **Works with any AI coding agent:** Claude Code, Gemini, Cursor, Codex, Antigravity
- **LLM & AI-Search Ready (GEO):** Includes [`llms.txt`](llms.txt) and [`llms-full.txt`](llms-full.txt)

---

## Quick Start

### 1. Create a Remotion project (with official skills)

```bash
npx create-video@latest --yes --blank my-video
cd my-video
npx remotion skills add
```

### 2. Install `universal-video-skill`

```bash
git clone https://github.com/ashukumar-tech/universal-video-skill.git .skills/universal-video-skill
```

Pick your AI coding agent adapter:

| AI Tool | Setup Guide | Discovery Method |
| --- | --- | --- |
| **Claude Code / Desktop** | [adapters/claude.md](adapters/claude.md) | `.claude/skills/universal-video-skill/SKILL.md` |
| **Gemini CLI / Work Mode** | [adapters/gemini.md](adapters/gemini.md) | `GEMINI.md` pointer or direct prompt |
| **Cursor** | [adapters/cursor.md](adapters/cursor.md) | `.cursor/rules/universal-video-skill.mdc` |
| **OpenAI Codex** | [adapters/codex.md](adapters/codex.md) | Root `AGENTS.md` |
| **Antigravity** | [adapters/antigravity.md](adapters/antigravity.md) | `.skills/` or global skills directory |

### 3. Add your assets to `public/`

```text
public/
├── logo-dark.jpg      # Brand logo for dark mode Reels / outro
├── avatar.png         # Optional faceless presenter avatar (PNG)
├── screenshot-1.png   # Real app, dashboard, or GitHub repo screenshot
└── voiceover.mp3      # Optional voiceover track
```

### 4. Prompt your agent & render

> *"Using `.skills/universal-video-skill/SKILL.md`, create a 28-second 9:16 Instagram Reel (`1080x1920`, `30fps`) using `public/logo-dark.jpg` and `public/screenshot-1.png`. Apply the Crimson Obsidian theme, smooth spring animations, safe-zone captions, and end with `Comment SKILL`."*

Preview live with `npm run dev`, then export MP4:

```bash
npx remotion render MainReel out/main-reel.mp4
```

---

## How It Works

```text
universal-video-skill/
├── SKILL.md                    # Lightweight router read by AI agents first
├── AGENTS.md                   # Universal multi-agent working agreement
├── llms.txt                    # Concise GEO index for AI search & LLMs
├── llms-full.txt               # Single-file context snapshot for AI ingestion
├── CREDITS.md                  # Attribution to upstream open-source skills
├── CONTRIBUTING.md             # Contribution guidelines
├── CHANGELOG.md                # Release history
├── references/                 # Interlinked focused Markdown guides
│   ├── 01-motion-rules.md      # Spring physics, safe interpolate(), pacing
│   ├── 02-reels-9x16.md        # 1080x1920 safe zones & retention structure
│   ├── 03-typography-theme.md  # Midnight Dev, Light, Green & ARNZO palettes
│   ├── 04-assets-framing.md    # Logos, real screenshots, staticFile(), <Img>
│   ├── 05-audio-captions.md    # Voiceover sync, BGM ducking, caption bars
│   ├── 06-render-debug.md      # Root.tsx, preview, MP4 export, bug fixes
│   ├── 07-landscape-16x9.md    # 1920x1080 YouTube & GitHub README demos
│   ├── 08-papercut-collage-style.md      # Tactile Paper-Cut collage & stop-motion kit
│   ├── 09-visual-archetypes-and-audio.md # 10 viral archetypes + local TTS/SFX engine
│   ├── 10-viral-hooks-vault.md           # 8 proven viral hooks & daily Reel engine
│   └── 11-premium-product-showcase.md    # iPhone-framed 3D product showcase spec
├── templates/                  # 7 drop-in Remotion React/TypeScript components
│   ├── BackgroundGrid.tsx      # Drifting subtle grid + ambient radial glow
│   ├── KineticTitle.tsx        # Staggered badge + hero headline + subtitle
│   ├── PhoneMockup.tsx         # Vertical mobile frame with Ken Burns zoom
│   ├── BrowserMockup.tsx       # Chrome-style browser frame with URL bar
│   ├── SubtitleBar.tsx         # Safe-zone caption bar with keyword highlight
│   ├── CtaOutro.tsx            # Brand logo + "Comment KEYWORD" Auto-DM outro
│   └── PaperCutKit.tsx         # Torn paper cards, masking tape, SVG doodles & wipes
├── adapters/                   # 1-minute setup guides per AI tool
└── examples/
    ├── sample-prompts.md       # Copy-paste prompt recipes
    └── arnzo-reel-prompt.md    # Complete faceless Reel script + Gemini prompt
```

---

## Comparison

| Approach | Deterministic Code | Works Across Agents | Safe-Zone Rules | Reusable Templates | Custom Logos & Screenshots |
| --- | :---: | :---: | :---: | :---: | :---: |
| Random AI prompts | ❌ | ⚠️ Inconsistent | ❌ | ❌ | ⚠️ Often broken |
| Single giant prompt | ⚠️ Bloated | ⚠️ Hits limits | ⚠️ Partial | ❌ | ⚠️ Manual fixes |
| Single-agent `SKILL.md` | ✅ | ❌ Locked to 1 tool | ⚠️ Varies | ⚠️ Varies | ⚠️ Varies |
| **`universal-video-skill`** | **✅** | **✅ 5+ Agents** | **✅ Built-in** | **✅ 6 Components** | **✅ `staticFile()` Rules** |

---

## Reusable Templates

Copy any component from `templates/` directly into your Remotion project's `src/components/`:

- **[`BackgroundGrid.tsx`](templates/BackgroundGrid.tsx)** — Drifting grid with pulsing radial brand glow and edge vignette.
- **[`KineticTitle.tsx`](templates/KineticTitle.tsx)** — Snappy badge pill + staggered hero headline + subtitle.
- **[`PhoneMockup.tsx`](templates/PhoneMockup.tsx)** — Sleek 9:16 mobile mockup with subtle zoom motion.
- **[`BrowserMockup.tsx`](templates/BrowserMockup.tsx)** — Desktop/GitHub repo frame with traffic-light bar and URL pill.
- **[`SubtitleBar.tsx`](templates/SubtitleBar.tsx)** — High-contrast safe-zone captions with automatic keyword highlight.
- **[`CtaOutro.tsx`](templates/CtaOutro.tsx)** — Brand logo + glowing **`Comment KEYWORD`** outro built for Auto-DM funnels.

---

## FAQ

### How do I make Instagram Reels with Remotion and AI?
Initialize a Remotion project, install `universal-video-skill`, drop your logo and screenshots into `public/`, and ask your AI coding agent (Claude Code, Gemini, Cursor, Codex, or Antigravity) to follow `SKILL.md` and output a `1080×1920` `30fps` composition.

### Does this work with Gemini CLI / Work Mode as well as Claude Code?
Yes. While many video skills target Claude only, `universal-video-skill` uses portable Markdown instructions (`SKILL.md` + `AGENTS.md`) and includes dedicated adapters for [Gemini](adapters/gemini.md), [Claude](adapters/claude.md), [Cursor](adapters/cursor.md), [Codex](adapters/codex.md), and [Antigravity](adapters/antigravity.md).

### Can I make faceless Reels with my own avatar, logo, and real screenshots?
Yes. Put your transparent PNG avatar, logo, and screenshots in `public/` and reference them with Remotion's `<Img src={staticFile('...')} />`. See the full [faceless Reel script & Gemini prompt](examples/arnzo-reel-prompt.md) for a ready-to-run example.

### Does it support both vertical 9:16 Reels and horizontal 16:9 YouTube/README demos?
Yes. Use [references/02-reels-9x16.md](references/02-reels-9x16.md) for vertical social formats and [references/07-landscape-16x9.md](references/07-landscape-16x9.md) for `1920×1080` product demos.

### Is `universal-video-skill` free and open source?
Yes — released under the [MIT License](LICENSE). Note that Remotion itself has its own upstream license for commercial companies; check [remotion.dev](https://www.remotion.dev/) for details.

---

## Credits & Contributing

- Inspired by the open-source Remotion and Agent Skills ecosystem — see full attribution in [CREDITS.md](CREDITS.md).
- PRs welcome for new templates, adapters, or prompt recipes — read [CONTRIBUTING.md](CONTRIBUTING.md).
- Release history in [CHANGELOG.md](CHANGELOG.md).

---

<p align="center">
  Built by <strong><a href="https://github.com/ashukumar-tech">Ashu Kumar</a></strong> • <a href="https://arnzo.com">ARNZO</a><br />
  Part of the ARNZO Open-Source Agent Skills Suite:
  <a href="https://github.com/ashukumar-tech/universal-horror-reel-skill">universal-horror-reel-skill</a> •
  <a href="https://github.com/ashukumar-tech/universal-game-skill">universal-game-skill</a> •
  <a href="https://github.com/ashukumar-tech/antigravity-unlimited-kit">antigravity-unlimited-kit</a> •
  <a href="https://github.com/ashukumar-tech/universal-seo-skill">universal-seo-skill</a> •
  <a href="https://github.com/ashukumar-tech/premium-site-audit-skill">premium-site-audit-skill</a><br />
  <sub>If this repo helped you ship better videos or level up your AI workflow, drop a ⭐ <strong>Star</strong>!</sub>
</p>
