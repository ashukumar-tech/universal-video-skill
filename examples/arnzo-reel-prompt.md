# Faceless Brand Reel Recipe (Script + Gemini Prompt)

Back to [SKILL.md](../SKILL.md)

This recipe creates a high-retention **28-second 9:16 Instagram Reel (`1080×1920`, `30fps`)** introducing `universal-video-skill` using:
- A masked presenter avatar (`public/avatar.png` — transparent PNG)
- A dark-mode circular glowing logo (`public/logo-dark.jpg`)
- A light/clean full wordmark logo (`public/logo-light.png`)

---

## Voiceover Script (Hinglish — ~28 seconds)

- **0–3s (Hook):**  
  *"ब्रो, अब Reels बनाने के लिए कैमरा या वीडियो एडिटर की ज़रूरत नहीं है।"*
- **3–8s (Problem):**  
  *"लोग Claude और Gemini से कोड लिखवाकर एनिमेटेड वीडियो बनवा रहे हैं — लेकिन हर बार प्रॉम्प्ट देने में आउटपुट खराब हो जाता है।"*
- **8–18s (Solution + Reveal):**  
  *"इसलिए मैंने बना दिया **Universal Video Skill** — एक ओपन-सोर्स GitHub रेपो जिसमें मोशन रूल्स, सेफ़ ज़ोन्स, और रेडी Remotion टेम्पलेट्स सब एक जगह हैं। अपना लोगो और स्क्रीनशॉट डालो, और सीधा 9:16 Reel रेंडर कर लो!"*
- **18–23s (Compatibility):**  
  *"सबसे अच्छी बात? ये Claude Code, Gemini, Cursor, Codex, और Antigravity — सबके साथ काम करता है।"*
- **23–28s (CTA — Auto-DM Funnel):**  
  *"चाहिए? कमेंट में लिखो **SKILL** — मैं GitHub लिंक सीधा तुम्हारे DM में भेज दूंगा!"*

---

## Copy-Paste Gemini Prompt

Attach your 3 assets (`avatar.png`, `logo-light.png`, `logo-dark.jpg`) or place them in `public/` and paste this prompt into Gemini:

```text
Using the Remotion skill and https://github.com/ashukumar-tech/universal-video-skill (read SKILL.md and templates/), build a crisp 28-second 9:16 vertical Instagram Reel (1080x1920, 30fps, 840 frames).

BRAND THEME (Crimson Obsidian — ARNZO style):
- Background: #050507 with a subtle drifting grid (rgba(255,255,255,0.045)) and animated glowing red ambient radial light (rgba(239,68,68,0.22))
- Cards/Surfaces: #111116 with thin border rgba(255,255,255,0.10)
- Primary Text: #F9FAFB, Metallic Secondary: #D4D4D8, Accent: #EF4444

ASSETS (all inside public/):
- public/avatar.png (transparent anime presenter wearing glowing red circular ARNZO mask)
- public/logo-dark.jpg (glowing red ring ARNZO logo on pure black)
- public/logo-light.png (full ARNZO wordmark on white background)

SCENE-BY-SCENE CHOREOGRAPHY (frame-accurate using useCurrentFrame, spring, and clamped interpolate):

1. Scene 1 — HOOK (0s–3s, frames 0–90):
   - Frame 0 must already be visually compelling (never blank black).
   - Slide public/avatar.png smoothly up from the bottom-center (spring damping: 200, stiffness: 160).
   - Top badge pill: "FREE OPEN-SOURCE SKILL" in red (#EF4444).
   - Big KineticTitle headline: "No Camera. No Editor."
   - SubtitleBar (above bottom 340px): "Just Code → Reels" highlighting "Reels".

2. Scene 2 — PROBLEM (3s–8s, frames 90–240):
   - Show two clean staggered cards sliding in (6 frames apart):
     Card A (muted red X): "Random AI Prompts → Broken Layout"
     Card B (glowing red check): "Structured SKILL.md → Studio Quality"
   - Subtle floating logo-dark.jpg badge in top-left safe zone (top: 190px).

3. Scene 3 — SOLUTION REVEAL (8s–18s, frames 240–540):
   - Display a sleek BrowserMockup frame with URL bar: "github.com/ashukumar-tech/universal-video-skill"
   - Inside it, animate a clean file tree revealing line-by-line:
     SKILL.md
     references/ (7 guides)
     templates/ (6 React components)
     adapters/ (5 AI tools)
     llms.txt (GEO/AI ready)
   - Keep subtle zoom 1.0 -> 1.04 inside the frame.

4. Scene 4 — WORKS EVERYWHERE (18s–23s, frames 540–690):
   - Staggered glowing pills popping in (4 frames apart):
     "Claude Code" | "Gemini" | "Cursor" | "Codex" | "Antigravity"
   - Headline above: "One Skill. Every Agent."

5. Scene 5 — CTA OUTRO (23s–28s, frames 690–840):
   - Bring public/logo-dark.jpg prominently in center with gentle spring pop + red ring glow pulse.
   - Show public/avatar.png subtly fading in at the bottom or lower side.
   - CtaOutro headline: "Want the GitHub Link?"
   - Subtitle: "I will DM it automatically"
   - Glowing red pill CTA: "Comment SKILL"
   - Keep all text strictly inside 9:16 safe zones (top >= 180px, bottom >= 320px, right >= 140px).

RULES:
- Use <Img src={staticFile('...')} /> for all images.
- Zero CSS transitions or setTimeout.
- Register the composition as "ArnzoVideoSkillReel" in src/Root.tsx.
- After writing code, run npx tsc --noEmit and confirm there are no TypeScript errors.
```
