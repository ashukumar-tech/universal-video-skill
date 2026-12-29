#!/usr/bin/env python3
"""Timestamped contact sheets of a reel: analyze.py VIDEO OUTDIR [--from S] [--fps N]"""
import argparse, os, subprocess
a = argparse.ArgumentParser()
a.add_argument("video"); a.add_argument("out")
a.add_argument("--from", dest="start", type=float, default=0)
a.add_argument("--fps", type=float, default=2)
x = a.parse_args()
os.makedirs(x.out, exist_ok=True)
vf = (f"select='gte(t,{x.start})',fps={x.fps},scale=180:-1,"
      "drawtext=text='%{pts\\:hms}':fontcolor=yellow:fontsize=18:box=1:boxcolor=black,tile=8x6")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", x.video, "-vf", vf,
                os.path.join(x.out, "sheet%02d.png")], check=True)
