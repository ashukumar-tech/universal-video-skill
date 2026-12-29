#!/usr/bin/env python3
"""timing.py AUDIO script.txt beats.json
One sentence per line. Line breaks are matched to the longest pauses; words are spread by length.
Check the result against the audio: this is an estimate, not speech recognition."""
import json, re, subprocess, sys

audio, script, out = sys.argv[1:4]
lines = [re.sub(r"^\[[^\]]*\]\s*", "", l).strip() for l in open(script, encoding="utf-8")]
lines = [l for l in lines if l]
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "csv=p=0", audio]))
log = subprocess.run(["ffmpeg", "-i", audio, "-af", "silencedetect=n=-35dB:d=0.2", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
pauses = list(zip(starts, ends + [dur] * (len(starts) - len(ends))))
first = next((e for s, e in pauses if s < 0.05), 0.0)
last = next((s for s, e in pauses if e > dur - 0.05), dur)
inner = [(s, e) for s, e in pauses if s > first and e < last]
need = len(lines) - 1
if len(inner) >= need:
    cuts = sorted(sorted(inner, key=lambda p: p[0] - p[1])[:need])
    spans = list(zip([first] + [e for _, e in cuts], [s for s, _ in cuts] + [last]))
else:
    print(f"warning: found {len(inner)} pauses for {need} line breaks; spreading by text length")
    total, t, spans = sum(map(len, lines)), first, []
    for l in lines:
        d = (last - first) * len(l) / total; spans.append((t, t + d)); t += d
words = []
for n, (line, (a, b)) in enumerate(zip(lines, spans)):
    w = line.split(); total = sum(len(x) + 1 for x in w); t = a
    for x in w:
        d = (b - a) * (len(x) + 1) / total
        words.append({"w": x, "t": round(t, 3), "e": round(t + d, 3), "line": n}); t += d
json.dump({"duration": dur, "lines": [{"text": l, "start": round(a, 3), "end": round(b, 3)}
          for l, (a, b) in zip(lines, spans)], "words": words}, open(out, "w"), ensure_ascii=False, indent=1)
for l, (a, b) in zip(lines, spans): print(f"{a:6.2f}-{b:6.2f}  {l}")
