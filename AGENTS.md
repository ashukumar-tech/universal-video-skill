# AGENTS.md

Universal instructions for AI coding agents working with `universal-video-skill`.

## Entry Point

Start by reading [SKILL.md](SKILL.md). Treat it as the router and load only the specific files inside `references/` that match the user's request.

## Working Agreement

1. **Inspect before editing:** Check `package.json`, `src/Root.tsx`, and `public/` before creating or modifying compositions.
2. **Use `templates/` as building blocks:** Copy and adapt `KineticTitle.tsx`, `PhoneMockup.tsx`, `BrowserMockup.tsx`, or `CtaOutro.tsx` into the project's `src/components/` directory.
3. **Never fabricate user assets:** If the user references a logo or screenshot that is missing from `public/`, ask them or clearly mark a placeholder path.
4. **Keep compositions registered:** Register every new composition inside `src/Root.tsx` with explicit `width`, `height`, `fps`, and `durationInFrames`.
5. **Verify before finishing:** Run a quick TypeScript check (`npx tsc --noEmit`) or confirm the composition renders cleanly in Remotion Studio / CLI before handing off.
6. **Follow attribution:** If you add rules derived from another open-source skill, update [CREDITS.md](CREDITS.md) with repository link and license.

## Quick Reference Links

- Motion & timing: [references/01-motion-rules.md](references/01-motion-rules.md)
- 9:16 Reels layout: [references/02-reels-9x16.md](references/02-reels-9x16.md)
- Colors & typography: [references/03-typography-theme.md](references/03-typography-theme.md)
- Logos & screenshots: [references/04-assets-framing.md](references/04-assets-framing.md)
- Audio & captions: [references/05-audio-captions.md](references/05-audio-captions.md)
- Preview & rendering: [references/06-render-debug.md](references/06-render-debug.md)
- 16:9 product demos: [references/07-landscape-16x9.md](references/07-landscape-16x9.md)
