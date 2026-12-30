#!/usr/bin/env python3
"""python make.py voice.mp3 [--stills] [--out reel.mp4]
--stills renders one frame per scene into sheet.jpg. Check it before the full render."""
import functools, http.server, json, os, pathlib, re, shutil, subprocess, sys, threading, wave
import numpy as np
from playwright.sync_api import sync_playwright

args = [a for a in sys.argv[1:] if not a.startswith("--")]
if not args: sys.exit(__doc__)
voice = str(pathlib.Path(args[0]).resolve())
out = str(pathlib.Path(sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "reel.mp4").resolve())
os.chdir(pathlib.Path(__file__).resolve().parent)
tl = json.load(open("timeline.json", encoding="utf-8")); scenes = tl["scenes"]; fps = tl.get("fps", 24)
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", voice]))

# Scene starts: expected position from line length, snapped to the nearest real pause (an estimate, verify by ear).
log = subprocess.run(["ffmpeg", "-i", voice, "-af", "silencedetect=n=-30dB:d=0.12", "-f", "null", "-"],
                     capture_output=True, text=True, encoding="utf-8", errors="ignore").stderr
pauses = [(float(e), float(d)) for e, d in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", log)]
total, acc, starts = sum(len(s["say"]) for s in scenes), 0, [0.0]
for s in scenes[:-1]:
    acc += len(s["say"]); want = dur * acc / total
    near = [(e, d) for e, d in pauses if abs(e - want) < 1.4 and e > starts[-1] + 0.8]
    starts.append(max(near, key=lambda p: p[1] - 0.25 * abs(p[0] - want))[0] if near else want)
if "starts" in tl: starts = tl["starts"]          # manual override
if len(starts) != len(scenes): sys.exit("starts and scenes must have the same length")
starts.append(dur); json.dump(starts, open("starts.json", "w"))
print("scene starts:", [round(x, 2) for x in starts])

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory="."))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    br = p.chromium.launch(args=["--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pg = br.new_page(viewport={"width": 1080, "height": 1920}); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{srv.server_port}/scenes.html")
    try: pg.wait_for_function("window.ready", timeout=90000)
    except Exception: sys.exit("Page failed to load: " + str(errs))
    shutil.rmtree("frames", ignore_errors=True); os.mkdir("frames")
    stills = "--stills" in sys.argv
    times = [a + (b - a) * 0.8 for a, b in zip(starts, starts[1:])] if stills else [n / fps for n in range(int(dur * fps))]
    for n, t in enumerate(times):
        pg.evaluate("t => seek(t)", t); pg.screenshot(path=f"frames/{n:05d}.jpg", type="jpeg", quality=93)
        if errs: sys.exit("Scene error: " + errs[0])
        if not stills and n % 50 == 0: print(f"{n}/{len(times)}", flush=True)
    br.close()
srv.shutdown()
if stills:
    cols = 4; rows = -(-len(times) // cols)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "frames/%05d.jpg", "-vf", f"scale=360:-1,tile={cols}x{rows}", "-frames:v", "1", "sheet.jpg"], check=True)
    sys.exit(print("Check sheet.jpg"))

# Sound effects: a whoosh into each scene, a soft click on the big caption.
sr = 44100; x = np.zeros(int(sr * dur) + 1); rng = np.random.default_rng(1)
def add(t, a):
    i = max(0, int(t * sr)); x[i:i + len(a)] += a[:max(0, len(x) - i)]
n = int(sr * 0.35); env = np.sin(np.linspace(0, np.pi, n)) ** 2
t_ = np.arange(int(sr * 0.08)) / sr
for a, b in zip(starts, starts[1:]):
    if a: add(a - 0.15, np.convolve(rng.standard_normal(n), np.ones(18) / 18, "same") * env * 0.28)
    add(a + (b - a) * 0.28, np.sin(2 * np.pi * 1100 * t_) * np.exp(-t_ * 60) * 0.2)
with wave.open("sfx.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-i", "frames/%05d.jpg", "-i", voice, "-i", "sfx.wav",
    "-filter_complex", "[1:a]aresample=44100[v];[v][2:a]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-maxrate", "8M", "-bufsize", "12M", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", out], check=True)
print("Done:", out)
