# Gemini prompt (Antigravity or Gemini CLI)

Plain Gemini chat cannot render this. Use a coding agent that can run commands on your computer.
Change the TOPIC line, attach a reel whose feel you like if you have one, and paste.
Build one scene to full quality first and get an OK before building the rest.

```
Clone https://github.com/ashukumar-tech/universal-video-skill. Read completely, before anything else:
skills/reel-remix/references/hooks-and-scripts.md
skills/reel-remix/references/finishing.md
skills/reel-remix/templates/3d-reel/ (README.md, scenes.html, timeline.json, make.py)
skills/reel-remix/templates/3d-shop-example/scenes.html (the quality bar: learn it, do not copy it)
Install what the README lists. Render the example with --stills and look at sheet.jpg:
that is the minimum quality.

TOPIC: <topic or GitHub repo link>

1. Check the facts on the source. Write 5 curiosity hooks, score them, pick the best.
2. Write a 30-35 s Hinglish script, one idea per line, "comment karo" ending.
   Show me the hook choices and script, and wait for my OK.
3. Make the voiceover yourself as voice.mp3: energetic Indian male, natural Hinglish,
   fast reel style, short pause after every line. Speak every line, no timestamps.
   If you cannot create audio files here, give me the voice text and wait for my mp3.
3b. Write the shot table from "Cinematic feel" in finishing.md and wait for my OK.
4. Copy 3d-reel to a new folder. One timeline.json entry per spoken line. Rewrite every sc[n]
   block with NEW 3D objects for that line, and a NEW set and colours chosen from the topic.
5. Run make.py voice.mp3 --stills, open sheet.jpg and check every item in finishing.md, including 3 frames per scene
   (seek start, middle and end of each scene).
   Fix and repeat until all pass. Show me the sheet.
6. Render the full video. Watch it once for audio timing; fix with "starts" in timeline.json.

No real logos, film posters, people's photos or invented numbers. Real 3D only, never a slideshow.
Do not say it is done without having looked at the frames.
```
