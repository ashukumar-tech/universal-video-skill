# Prompt for Gemini CLI or another coding agent

The agent must be able to run commands. Replace the TOPIC line each time.

```
You are my reel maker. Do the setup yourself; ask only if a command fails.

SETUP
1. git clone https://github.com/ashukumar-tech/universal-video-skill (if present: git pull)
2. Check git, Python 3.10+, Node 18+, ffmpeg and ffprobe; install what is missing.
3. pip install playwright opencv-python-headless numpy
   python -m playwright install chromium
4. In skills/reel-remix/scripts run: npm install three
5. Download Anton-Regular.ttf (Google Fonts) and put its full path in scenes.json as "font".

SKILL
Read skills/reel-remix/SKILL.md and every file in skills/reel-remix/references/.

TOPIC: codecrafters-io/build-your-own-x (https://github.com/codecrafters-io/build-your-own-x)

WORK
1. Verify every fact and number on the repo page.
2. Choose a style with references/style-per-idea.md, different from reel-log.md.
3. Give me: title card, 3 hooks (patterns in hooks-and-scripts.md), a 30-35 s Hinglish script,
   and Gemini voice direction. STOP and wait for my audio file.
4. Plan one physical 3D prop and one event for every 1-2 seconds.
5. Build new Three.js scenes for this topic (copy studio.html, do not ship its plain cards),
   at the finish level of examples/finishing-scene.html.
6. Render stills, fix every failure in references/boring-video-mistakes.md, render the MP4,
   add the style to reel-log.md, and tell me what is still weak.
```
