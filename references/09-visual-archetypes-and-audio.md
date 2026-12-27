# Universal Video Skill v2.0 — Master Router, Viral Visual Archetypes & Zero-Cost Audio/SFX Engine

> **Repository:** `ashukumar-tech/universal-video-skill`  
> **Maintainer:** ARNZO™ (Ashu Kumar)  
> **Compatible Agents:** Claude Code, Gemini, Antigravity, Cursor, Codex  
> **Architecture:** Modular Router Pattern (`SKILL.md` detects intent → loads only matching Visual Archetype \+ Audio/SFX Module \+ Format Rules)

---

## 1\. Smart Router Architecture (`SKILL.md` v2.0)

Instead of dumping every rule into one prompt, the agent inspects the user's request and loads **only** the required modules:

| User Intent / Topic | Auto-Selected Visual Archetype | Subtitle Style | Default Pacing |
| :---- | :---- | :---- | :---- |
| Personal Brand / Editorial / Raw Authentic | `01-papercut-collage` | Mixed Serif+Sans / Torn Label | 25–45s (7.5fps wiggle \+ 30fps slam) |
| Prompt Engineering / Before vs After | `02-scanner-wipe-upgrade` | Clean Bottom Pill \+ `1/N` Counter | 25–45s (3–4s per upgrade) |
| GitHub Repo / Dev Tool / AI Agent Launch | `03-github-dev-motion` | Bold Sans \+ Italic Serif \+ Star Counter | 30–40s (1.8–2.5s beats) |
| AI Product / Architecture / Security Explainer | `04-3d-metaphor-figma-box` | **Figma Blue Bounding-Box** word highlight | 45–60s (metaphor-driven) |
| Step-by-Step App / Workflow Tutorial | `05-saas-deck-walkthrough` | Highlighted Pill \+ Top `01–04` Progress Tabs | 35–60s (cursor clicks \+ toggles) |
| Quick Tool Tip / App Install Guide | `06-mascot-phone-guide` | Yellow-Highlight Captions \+ Step Pills | 25–35s (3 numbered steps) |
| Ultra-Fast Tech News / Free AI Drop | `07-fast-desk-popout` | Minimal Punchy Cards | 14–18s (loopable high energy) |
| 3D Code-to-Output / Blender / Three.js | `08-render-reveal-code` | Clean Blue-Accent Word Highlight | 20–30s (`Wireframe → Clay → Final`) |
| Science / News / Fact / Curiosity Story | `09-editorial-explainer-doc` | Yellow Highlight \+ X-Ray / Globe / Poll | 20–75s (story arc) |
| Game Creation / Interactive 3D Games | `10-games-skill-plugin` *(Reserved)* | HUD Speedometer / Score Overlay | Dedicated plugin (coming soon) |

---

## 2\. The 10 Viral Visual Archetypes (Remotion Blueprints)

### Archetype 1: Paper-Cut Collage & Editorial Kinetic (`02-PAPERCUT-STYLE-SKILL-AND-KIT.md`)

- Real cardstock textures (`obsidian`, `cream`, `crimson`, `kraft`), torn paper edges, masking tape, die-cut stickers, hand-drawn SVG marker strokes, 7.5fps stop-motion jitter \+ 30fps spring slams, torn-paper wipe transitions, halftone/grain overlay.

### Archetype 2: Progressive Layer-by-Layer Scanner Wipe

- **Hook (0–2s):** Show the cinematic final result for 0.8s, then wipe backward to the ugly/flat baseline ("You asked AI for THIS, and got THIS").  
- **Body:** Glowing vertical or diagonal light-beam wipe line (`1/7` → `7/7` or `1/10` → `10/10`) with a live prompt bar typing each keyword (`PBR Materials`, `Soft Shadows`, `Planar Reflection`, `Volumetric Fog`, `Bloom`, `Color Grading`).  
- **Payoff:** 50/50 split screen (`0 Words` vs `7 Words`) \+ animated `SAVE → SAVED` bookmark button.

### Archetype 3: Dark-Mode GitHub & Dev Motion Graphics (Star-Magnet Format)

- **Hook:** Tweet-style header \+ red arrow pointing to repo \+ bold claim.  
- **Core Components:**  
  - Animated **GitHub Star Counter** (`0 → 31.5k` / `100,000` with yellow Starred click).  
  - **Org-Chart Hierarchy** (CEO → CTO/CMO → Engineers) with live green `running` / `idle` status dots.  
  - **Hub-and-Spoke Ecosystem Diagram** (central repo connecting to 8–12 frameworks/engines).  
  - **Router File-Tree Visualizer** (detects project file → highlights matching loaded sub-skills).  
  - **Benchmark Table** with yellow cell highlight \+ **Dot-Matrix Accuracy Ring** (`98.7%`).  
  - **Series Branding Outro:** `"Day X of Finding/Building GitHub repos you will actually use"` \+ Comment keyword CTA.

### Archetype 4: 3D Product Metaphor & Figma Bounding-Box Subtitles

- **Metaphor First:** Never just read specs — turn abstract tech into physical objects (e.g., sandbox \= locked metal cage; API keys \= physical metal keys plugging into an external router; hidden audio watermark \= UV torch on invisible ink \+ magnet pulling golden dots into a slot-machine matcher).  
- **Signature Subtitle Component (`<FigmaBoxCaption />`):** Active spoken word is wrapped in a crisp blue selection rectangle (`1.5px solid #3B82F6`) with 4 tiny white square corner handles (`4x4px`).

### Archetype 5: SaaS UI Walkthrough & Social Proof Deck

- **Hook (0–5s):** Social proof grid (e.g., `64M`, `30M`, `17M` → `126M+ Combined Views`).  
- **Structure:** Top segmented progress tabs (`01` `02` `03` `04`) so viewers stay until the end.  
- **Micro-Interactions:** Animated mouse cursor clicking buttons, live typing in prompt inputs, animated audio waveform, `ACTIVE: ON` toggle switches, and a dramatic **Light → Dark Mode "Final Boss" flip** on the final item.

### Archetype 6: Mascot \+ Tilted Phone 3-Step Guide

- Expressive character/avatar reacting to every beat (shocked → thinking → celebrating → pointing → thumbs-up) beside a tilted 3D dark-mode phone mockup.  
- Top pill badge (`STEP 1`, `STEP 2`, `STEP 3`) \+ floating sticker badges (`OPEN-SOURCE`, `AUTO UPDATE`, `NOTIFICATION`).

### Archetype 7: Ultra-Fast 15–18s Desk Character \+ Pop-Out UI

- Loopable 14–18s format for breaking AI/free-tool drops.  
- Fast camera pans across a virtual laptop, floating UI cards (`0% used`, `Free • No Credit Card`, flying token pills) popping off-screen, ending with a phone DM comment preview.

### Archetype 8: 3D Render Reveal & Code-to-Output

- **Hook:** Dramatic 2s clip of final output.  
- **3-Stage Reveal:** `Wireframe` → `Clay/Untextured` → `Final Render` via glowing vertical wipe.  
- **Proof:** Dark-glass prompt box → syntax-highlighted code scroll → `Scripting → Run` cursor click.

### Archetype 9: Editorial 3D Explainer / News / Curiosity Documentary

- Stylized visuals with glowing X-ray scanner rings for callouts, spinning 3D globe with location pins, battery-drain metaphors, real headline/article clippings with animated yellow highlighter sweep, and an interactive `YES / NO` comment poll card at the outro.

### Archetype 10: Games & Interactive Video Plugin (`plugins/gamedev-video-skill/`) — *Placeholder*

- **Status:** Reserved for dedicated Games & Interactive Video Skill (will be built and linked as a separate modular skill repo).  
- **Planned Scope:** Browser 3D/2D game capture & HUD overlays (live `km/h`, FPS, score counters), multi-engine showcase (`Three.js`, `Phaser`, `Godot`, `Unity`), and automated game-trailer Remotion templates.

---

## 3\. Zero-Cost Local Voice (TTS) \+ Auto-Sync \+ Auto-SFX Engine

To eliminate paid API friction (no ElevenLabs subscription required), v2.0 ships with a **3-Tier Local Audio Pipeline**:

### A. Free Local TTS (`scripts/audio_engine.py`)

1. **Tier 1 — Zero-GPU / Instant CPU (Default on any laptop):**  
   - **English:** `Kokoro-82M` (Apache 2.0, \~300MB, runs fast on CPU with near-commercial narration quality).  
   - **Hindi / Hinglish / Multilingual:** `edge-tts` (free Python package, no API key, neural voices such as `hi-IN-MadhurNeural`, `hi-IN-SwaraNeural`, `en-IN-PrabhatNeural`).  
2. **Tier 2 — Real-Life Voice Cloning & Expressive Delivery (4GB–6GB+ VRAM GPU):**  
   - **`IndicF5`** (MIT license) — native quality across Hindi and 10 other Indian languages.  
   - **`Chatterbox Multilingual`** (MIT license) — 23+ languages, 5–10s zero-shot voice cloning, expressive delivery.  
   - **`Qwen3-TTS`** (Apache 2.0) — 3s voice cloning and natural-language voice design across 10 global languages.

### B. Automatic Word-Level Caption & Beat Sync (`faster-whisper`)

- Immediately after TTS outputs `public/voiceover.mp3`, run `faster-whisper` locally to export `public/captions.json` with millisecond `start`/`end` timestamps for every word.  
- Remotion reads `captions.json` to drive:  
  - Frame-accurate word-highlight subtitles (`<FigmaBoxCaption />` or `<SubtitleBar />`).  
  - Automatic scene transitions aligned to exact sentences.  
  - Zero manual frame-counting.

### C. Built-In Procedural SFX Engine (`scripts/generate_sfx.py`) \+ `<SfxCue />`

- Generates 100% copyright-free WAV sound effects locally in \<1 second using Python (`numpy` \+ `scipy` / `ffmpeg`) — keeps the GitHub repo lightweight with zero licensing issues:  
  - `whoosh.wav` (filtered pink noise sweep for scene wipes)  
  - `pop.wav` (sine pitch-drop for badges, stickers, cards)  
  - `click.wav` (crisp transient impulse for UI buttons & toggles)  
  - `typing.wav` (staggered mechanical keystrokes for prompt/terminal boxes)  
  - `ding.wav` (harmonic bell chime for checkmarks, `SAVED`, `FOLLOWING`)  
  - `bass_drop.wav` (80Hz → 32Hz sub-drop for hook slams & Final Boss reveal)  
  - `riser.wav` (upward tension sweep before reveals)  
  - `paper_rip.wav` (bandpass granular burst for Paper-Cut transitions)  
- **Remotion `<SfxCue type="whoosh" atFrame={...} volume={0.35} />`:** Every visual component triggers its own synced SFX while auto-ducking background music to `-18dB` under voiceover.  
- **Optional Pro Ambient SFX:** Documented hook for **Meta AudioCraft (AudioGen)** for custom local ambient audio (rain, thunder, street noise, sci-fi hum).

---

## 4\. Non-Negotiable Retention & Safe-Zone Rules

- **0–2.5s Visual Hook:** Immediate visual contrast, movement, or shock claim on Frame 1\. Never start with a static title card.  
- **2–3s Micro-Beat Rule:** Something visual must change (wipe, counter tick, card pop, highlight, camera zoom, or SFX) every 2–3 seconds.  
- **9:16 Safe Zones:** Keep all text, logos, and CTAs clear of `top: 180px`, `bottom: 320px`, `right: 140px`, `left: 70px`.  
- **Follow-Gated CTA Standard:** Animate Comment Keyword typing \+ `FOLLOW → FOLLOWING` toggle \+ DM preview card in the final 4–6 seconds.