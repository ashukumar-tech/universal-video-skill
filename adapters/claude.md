# Adapter: Claude Code / Claude Desktop

Back to [README](../README.md)

## Option A — Project Skill (Recommended)

Copy or symlink `universal-video-skill` into your project's `.claude/skills/` directory:

```bash
mkdir -p .claude/skills
git clone https://github.com/ashukumar-tech/universal-video-skill.git .claude/skills/universal-video-skill
```

Claude Code automatically discovers `.claude/skills/universal-video-skill/SKILL.md`.

## Option B — Reference via `CLAUDE.md`

Add this line to your project's `CLAUDE.md`:

```markdown
For animated video / Remotion work, follow `.skills/universal-video-skill/SKILL.md`.
```
