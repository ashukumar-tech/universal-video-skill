# Universal Video Skill

A modular, agent-agnostic **Agent Skill** for creating crisp, animated videos (9:16 Reels/Shorts and 16:9 product demos) using **code** (Remotion + React/TypeScript) — with your own **logo**, **real screenshots**, kinetic typography, and smooth spring physics.

Works cleanly with **Claude Code**, **Gemini CLI / Work Mode**, **Cursor**, **Codex**, and **Antigravity**.

---

## Why This Repo?

Instead of dumping every animation rule into one massive prompt that confuses AI agents, `universal-video-skill` uses **Progressive Disclosure**:

- **`SKILL.md`** is a lightweight router that defines the workflow.
- **`references/`** holds focused, interlinked `.md` modules — your AI agent reads *only* the guide it needs for the current step.
- **`templates/`** gives ready-to-use Remotion components (phone mockup, browser frame, kinetic title, CTA outro).
- **`adapters/`** gives 1-minute setup instructions for every major coding agent.

---

## Quick Start

### 1. Create or open a Remotion project

```bash
npx create-video@latest --yes --blank my-video
cd my-video
npx remotion skills add
```

### 2. Add this skill to your project

Clone or copy this folder into your project (or install it into your agent's skill directory):

```bash
git clone https://github.com/ashukumar-tech/universal-video-skill.git .skills/universal-video-skill
```

Then follow the adapter for your tool:
- [Claude Code / Desktop](adapters/claude.md)
- [Gemini CLI / Work Mode](adapters/gemini.md)
- [Cursor](adapters/cursor.md)
- [Codex](adapters/codex.md)
- [Antigravity](adapters/antigravity.md)

### 3. Drop your assets in `public/`

```text
public/
├── logo.png
├── screenshot-1.png
├── screenshot-2.png
└── voiceover.mp3   # optional
```

### 4. Prompt your agent

> "Using `universal-video-skill`, create a 25-second 9:16 Instagram Reel (1080x1920, 30fps) showcasing my tool using `public/logo.png`, `public/screenshot-1.png`, and `public/screenshot-2.png`. Use a clean dark theme, spring animations, and end with a CTA screen saying: Comment SKILL for the link."

Preview live with `npm run dev`, then render to MP4.

---

## Repository Map

```text
universal-video-skill/
├── SKILL.md                    # Main router (entry point for all agents)
├── AGENTS.md                   # Universal agent instructions
├── CREDITS.md                  # Attribution to upstream open-source skills
├── references/                 # Interlinked focused guides
│   ├── 01-motion-rules.md
│   ├── 02-reels-9x16.md
│   ├── 03-typography-theme.md
│   ├── 04-assets-framing.md
│   ├── 05-audio-captions.md
│   ├── 06-render-debug.md
│   └── 07-landscape-16x9.md
├── templates/                  # Drop-in Remotion React components
│   ├── KineticTitle.tsx
│   ├── PhoneMockup.tsx
│   ├── BrowserMockup.tsx
│   └── CtaOutro.tsx
├── adapters/                   # Setup guides per AI tool
│   ├── claude.md
│   ├── gemini.md
│   ├── cursor.md
│   ├── codex.md
│   └── antigravity.md
└── examples/
    └── sample-prompts.md
```

---

## Credits & License

- Built as a clean, unified synthesis with full attribution in [CREDITS.md](CREDITS.md).
- Released under the [MIT License](LICENSE).

---

*Built to power creator demos and automated Dev/GitHub Reels workflows. If this helps you ship better videos, give it a ⭐ star!*
