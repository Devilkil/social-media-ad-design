#!/usr/bin/env python3
"""Blind A/B sheets and scoring for benchmark runs.

Run folder layout:  <run>/<brief>/with.png  and  <run>/<brief>/without.png
  python3 blind.py make <run>     writes <run>/<brief>/sheet.png (left/right in random order) and <run>/key.json
  python3 blind.py score <run>    reads <run>/<brief>/votes.json, a list of {"judge": "...", "pick": "left"|"right",
                                  "left": {"idea": 7, "craft": 6, "clarity": 8, "brand": 6}, "right": {...}}
                                optional <run>/<brief>/cost.json: {"with": {"tokens": n, "tools": n, "seconds": n}, "without": {...}}
"""
import json
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def make(run: Path):
    key = {}
    for b in sorted(p for p in run.iterdir() if (p / "with.png").exists() and (p / "without.png").exists()):
        order = ["with", "without"]
        random.SystemRandom().shuffle(order)
        ims = [Image.open(b / f"{o}.png").convert("RGB") for o in order]
        h = 900
        ims = [i.resize((round(i.width * h / i.height), h)) for i in ims]
        sheet = Image.new("RGB", (sum(i.width for i in ims) + 120, h + 110), "white")
        d = ImageDraw.Draw(sheet)
        try:
            f = ImageFont.truetype("arial.ttf", 40)
        except OSError:
            f = ImageFont.load_default()
        x = 40
        for lab, im in zip(("LEFT", "RIGHT"), ims):
            sheet.paste(im, (x, 80))
            d.text((x, 20), lab, fill="black", font=f)
            x += im.width + 40
        sheet.save(b / "sheet.png")
        key[b.name] = {"left": order[0], "right": order[1]}
    (run / "key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    print(f"{len(key)} sheets; key saved to {run / 'key.json'} (don't show it to judges)")


def score(run: Path):
    key = json.loads((run / "key.json").read_text(encoding="utf-8"))
    wins = {"with": 0, "without": 0}
    sums = {s: {} for s in wins}
    n = {s: 0 for s in wins}
    for brief, k in key.items():
        vf = run / brief / "votes.json"
        if not vf.exists():
            print(f"{brief}: no votes yet")
            continue
        votes = json.loads(vf.read_text(encoding="utf-8"))
        bw = {"with": 0, "without": 0}
        for v in votes:
            bw[k[v["pick"]]] += 1
            for side in ("left", "right"):
                who = k[side]
                n[who] += 1
                for c, x in v[side].items():
                    sums[who][c] = sums[who].get(c, 0) + x
        for s in wins:
            wins[s] += bw[s]
        print(f"{brief}: with the skill {bw['with']}, without {bw['without']}")
    cost = {"with": {}, "without": {}}
    for brief in key:
        cf = run / brief / "cost.json"
        if cf.exists():
            c = json.loads(cf.read_text(encoding="utf-8"))
            for s in cost:
                for k, x in c.get(s, {}).items():
                    cost[s][k] = cost[s].get(k, 0) + x
    print(f"\nTotal picks: with the skill {wins['with']}, without {wins['without']}")
    for s in cost:
        if cost[s]:
            print(f"{s:8} cost: " + "  ".join(f"{k} {v}" for k, v in cost[s].items()))
    for s in sums:
        if n[s]:
            print(f"{s:8} " + "  ".join(f"{c} {v / n[s]:.1f}" for c, v in sums[s].items()))


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("make", "score"):
        sys.exit(__doc__)
    {"make": make, "score": score}[sys.argv[1]](Path(sys.argv[2]))
