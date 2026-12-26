# 02 — 9:16 Reels & Shorts Layout

Back to [SKILL.md](../SKILL.md)

Standard vertical format for **Instagram Reels**, **YouTube Shorts**, and **TikTok**.

---

## Canvas Specs

- **Width × Height:** `1080 × 1920`
- **FPS:** `30` (smooth, fast to render; use `60` only if requested)
- **Sweet-spot duration:** `15–40 seconds` (`450–1200 frames` at 30fps)

## Safe Zones (Critical)

Platform UI covers the edges of vertical videos. Keep all important text, logos, and CTAs inside the safe box:

| Edge | Keep Clear | Reason |
| --- | :---: | --- |
| **Top** | `180 px` | Status bar, Reels/Shorts header |
| **Bottom** | `320 px` | Caption, username, audio bar |
| **Right** | `140 px` | Like / Comment / Share icons |
| **Left** | `70 px` | Comfortable breathing room |

> Rule of thumb: place your hero visual between `y = 260` and `y = 1480`, and keep main horizontal text padding at `px-14` (`56px–72px`).

## High-Retention Structure (20–35s)

| Beat | Time | Goal | Component |
| --- | :---: | --- | --- |
| **1. Hook** | `0–3s` | Stop the scroll with 1 bold promise / problem | [KineticTitle.tsx](../templates/KineticTitle.tsx) |
| **2. Context / Before** | `3–7s` | Briefly show the painful manual way | Short text + subtle badge |
| **3. Demo / Proof** | `7–22s` | Show real screenshots or steps (2–3 quick beats) | [PhoneMockup.tsx](../templates/PhoneMockup.tsx) / [BrowserMockup.tsx](../templates/BrowserMockup.tsx) |
| **4. Result** | `22–26s` | 1 crisp outcome line (e.g., "10 min → 30 sec") | Big stat or highlight card |
| **5. CTA Outro** | `26–30s` | Single action: "Comment `SKILL` for link in DM" | [CtaOutro.tsx](../templates/CtaOutro.tsx) |

## Pacing Checklist

- First visible frame (`frame 0`) must **already** look compelling — never start from a blank black screen.
- Change visual framing every **3–5 seconds** (zoom, next screenshot, new caption beat).
- Limit text on screen to **6–10 words per card**.

---

Related: [01 — Motion Rules](01-motion-rules.md) · [04 — Assets & Framing](04-assets-framing.md)
