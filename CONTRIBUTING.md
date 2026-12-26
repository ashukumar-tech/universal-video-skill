# Contributing to Universal Video Skill

Thanks for helping make programmatic AI video creation easier for every developer and creator!

## Ways to Contribute

- **New Remotion template** in `templates/` (must use `useCurrentFrame()`, `spring()`, clamped `interpolate()`, and `staticFile()` for assets).
- **New AI agent adapter** in `adapters/` (e.g., Windsurf, OpenCode, Cline).
- **Prompt recipe** in `examples/` that produces a clean 9:16 or 16:9 result.
- **Refinements** to any guide in `references/`.

## Rules

1. Keep `SKILL.md` concise — put detailed rules inside `references/`.
2. Never copy proprietary code or closed-source prompts verbatim.
3. If adapting ideas from another open-source repository, add proper credit and license details to [CREDITS.md](CREDITS.md).
4. Use clear TypeScript prop interfaces on all templates in `templates/`.
5. Update `llms.txt` when adding new top-level files, templates, or reference modules.

## Pull Request Flow

1. Fork this repository.
2. Create a feature branch (`git checkout -b feat/your-template`).
3. Make focused edits and test any new `.tsx` template inside a Remotion project (`npx tsc --noEmit`).
4. Open a PR describing what it adds and which agents/formats it supports.
