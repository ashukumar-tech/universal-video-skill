# Prompt for Gemini or another coding agent

Use an agent that can read files and run Python and Node (for example Gemini CLI).
A chat or text-to-video prompt alone cannot run these scripts.

```
Read skills/reel-remix/SKILL.md and every file in skills/reel-remix/references/.
Topic: <TOPIC + repo link>
1. Verify facts on the repo page.
2. Give me title card, 3 hooks and a timed script. Stop and wait for my voiceover.
3. After I add the audio: plan one physical 3D prop and one event for every 1-2 seconds.
4. Build in Three.js at the finish level of examples/finishing-scene.html.
5. Render stills, check them against references/boring-video-mistakes.md, fix every failure,
   then render the MP4. Tell me what is still weak.
```
