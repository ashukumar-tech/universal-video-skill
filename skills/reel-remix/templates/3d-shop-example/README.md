# Cinematic example: photocopy shop (quality reference)

Read `scenes.html` to see how the cinematic rules in `../../references/finishing.md` are met: a detailed set,
multi-point camera paths (`CAMS`), three light looks (`LOOK`), bending paper (`sheet`), particle bursts,
a laser-written prompt and an original desk-lamp mascot (`makeBot`).
Scene times, captions and camera keys are hard-coded at the top of each table for one 35 s voiceover.
It is a reference to learn from. Do not reuse its set, mascot or colours for another topic.

To run: `npm install three@0.180.0 @fontsource/anton @fontsource/noto-sans-devanagari`, serve this folder
over HTTP and call `seek(seconds)` once `window.ready` is true.
