#!/usr/bin/env python3
"""render.py CONFIG.json [--stills 1,2.5]   Paths in the config are relative to its folder."""
import argparse, json, os, pathlib, subprocess
import cv2, numpy as np
from playwright.sync_api import sync_playwright

a = argparse.ArgumentParser(); a.add_argument("config"); a.add_argument("--stills")
x = a.parse_args()
root = pathlib.Path(x.config).resolve().parent
cfg = json.loads(pathlib.Path(x.config).read_text())
video = str(root / cfg["video"])
cap = cv2.VideoCapture(video)
W, H = int(cap.get(3)), int(cap.get(4)); FPS = cap.get(cv2.CAP_PROP_FPS)
K = W / 720  # config coordinates are 720x1280
cfg["width"] = W
url = lambda p: (root / p).as_uri()
cfg["fonts"] = {k: url(v) for k, v in cfg.get("fonts", {}).items()}
for s in cfg["segments"]:
    s["photo"] = url(s["photo"])
    for o in s.get("stickers", []) + s.get("plan", {}).get("hands", []):
        o["img"] = url(o["img"])
S = lambda v: int(round(v * K))

def frame_at(t):
    c = cv2.VideoCapture(video); c.set(cv2.CAP_PROP_POS_FRAMES, round(t * FPS)); ok, f = c.read()
    if not ok: raise SystemExit(f"no frame at {t}")
    return f

def patch(orig, p, t):
    src = frame_at(p["freeze"]) if "freeze" in p else orig
    f = src.copy()
    for r in p.get("fill", []):
        x0, y0, x1, y1 = map(S, r["box"]); f[y0:y1, x0:x1] = r["bgr"]
    for q in p.get("place", []):
        im = cv2.imread(str(root / q["photo"]))
        im = cv2.resize(im, None, fx=q["scale"] * K, fy=q["scale"] * K, interpolation=cv2.INTER_AREA)
        lay = cv2.warpAffine(im, np.float32([[1, 0, S(q["left"])], [0, 1, S(q["top"])]]), (W, H))
        x0, y0, x1, y1 = map(S, q["box"]); f[y0:y1, x0:x1] = lay[y0:y1, x0:x1]
    for q in p.get("keep", []):
        if t >= q.get("at", 0):
            x0, y0, x1, y1 = map(S, q["box"]); f[y0:y1, x0:x1] = src[y0:y1, x0:x1]
    for box in p.get("keepColor", []):
        x0, y0, x1, y1 = map(S, box); reg = src[y0:y1, x0:x1]
        h = cv2.cvtColor(reg, cv2.COLOR_BGR2HSV)
        m = ((h[:, :, 0] <= 18) | (h[:, :, 0] >= 176)) & (h[:, :, 1] > 185) & (h[:, :, 2] > 45)
        f[y0:y1, x0:x1][m] = reg[m]
    return f

page_file = pathlib.Path(__file__).with_name("overlay.html").resolve()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=["--allow-file-access-from-files"])
    page = br.new_page(viewport={"width": W, "height": H})
    page.goto(page_file.as_uri()); page.evaluate("c => setup(c)", cfg)

    def compose(orig, t):
        for i, s in enumerate(cfg["segments"]):
            if s["start"] <= t < s["end"]:
                page.evaluate("a => seek(a[0], a[1])", [i, t])
                return cv2.imdecode(np.frombuffer(page.screenshot(type="jpeg", quality=95), np.uint8), 1)
        for p in cfg.get("patches", []):
            if p["start"] <= t < p["end"]:
                return patch(orig, p, t)
        return orig

    if x.stills:
        for t in map(float, x.stills.split(",")):
            cv2.imwrite(str(root / f"still_{t:g}.jpg"), compose(frame_at(t), t))
    else:
        out = str(root / cfg["out"])
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", video, "-map", "0:v", "-map", "1:a?",
            "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy",
            "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        n = 0
        while True:
            ok, orig = cap.read()
            if not ok: break
            enc.stdin.write(compose(orig, n / FPS).tobytes()); n += 1
        enc.stdin.close()
        if enc.wait(): raise SystemExit("ffmpeg failed")
        print(out, n, "frames")
    br.close()
