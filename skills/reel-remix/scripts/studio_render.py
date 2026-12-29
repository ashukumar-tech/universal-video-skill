#!/usr/bin/env python3
"""studio_render.py scenes.json beats.json voice.(wav|mp3) out.mp4 [--stills 1,5,9]
Run `npm install three` inside this scripts folder first."""
import base64, functools, http.server, json, pathlib, subprocess, sys, threading
from playwright.sync_api import sync_playwright

scenes, beats, audio, out = sys.argv[1:5]
cfg, b = json.load(open(scenes, encoding="utf-8")), json.load(open(beats, encoding="utf-8"))
here = str(pathlib.Path(__file__).resolve().parent)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=here))
threading.Thread(target=srv.serve_forever, daemon=True).start()
font = cfg.get("font", "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf")
css = "@font-face{font-family:Anton;src:url(data:font/ttf;base64,%s)}" % base64.b64encode(open(font, "rb").read()).decode()
with sync_playwright() as p:
    br = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pg = br.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(f"http://127.0.0.1:{srv.server_port}/studio.html"); pg.wait_for_function("window.ready")
    pg.add_style_tag(content=css); pg.evaluate("a => setup(a[0], a[1])", [cfg, b])
    if "--stills" in sys.argv:
        for t in map(float, sys.argv[sys.argv.index("--stills") + 1].split(",")):
            pg.evaluate("t => seek(t)", t); pg.screenshot(path=f"{out}_{t:g}.jpg")
    else:
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-i", "-",
            "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for n in range(int(b["duration"] * 30)):
            pg.evaluate("t => seek(t)", n / 30); enc.stdin.write(pg.screenshot(type="jpeg", quality=92))
        enc.stdin.close()
        if enc.wait(): sys.exit("ffmpeg failed")
    br.close()
srv.shutdown()
