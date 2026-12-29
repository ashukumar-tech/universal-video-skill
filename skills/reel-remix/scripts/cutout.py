#!/usr/bin/env python3
"""Cut a coloured sticker (orange glove by default) out of one frame.
cutout.py VIDEO SECONDS x0,y0,x1,y1 OUT.png [--hue LO,HI] [--sat MIN]"""
import argparse, cv2, numpy as np
a = argparse.ArgumentParser()
a.add_argument("video"); a.add_argument("t", type=float); a.add_argument("box"); a.add_argument("out")
a.add_argument("--hue", default="176,18"); a.add_argument("--sat", type=int, default=185)
x = a.parse_args()
cap = cv2.VideoCapture(x.video); cap.set(cv2.CAP_PROP_POS_MSEC, x.t * 1000)
ok, im = cap.read()
if not ok: raise SystemExit("no frame at that time")
x0, y0, x1, y1 = map(int, x.box.split(",")); c = im[y0:y1, x0:x1]
h = cv2.cvtColor(c, cv2.COLOR_BGR2HSV); lo, hi = map(int, x.hue.split(","))
hue = ((h[:, :, 0] >= lo) | (h[:, :, 0] <= hi)) if lo > hi else ((h[:, :, 0] >= lo) & (h[:, :, 0] <= hi))
m = (hue & (h[:, :, 1] > x.sat) & (h[:, :, 2] > 45)).astype(np.uint8) * 255
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
if n < 2: raise SystemExit("nothing matched; adjust --hue/--sat or box")
m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8) * 255
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(m, cs, -1, 255, -1)
ys, xs = np.where(m)
rgba = np.dstack([c, cv2.GaussianBlur(m, (3, 3), 0)])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
cv2.imwrite(x.out, rgba)
