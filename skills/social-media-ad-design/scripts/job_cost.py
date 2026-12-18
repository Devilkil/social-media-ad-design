#!/usr/bin/env python3
"""Track what a job costs: tokens, model, tool calls, time, cache hits. Kept in the job folder as cost.jsonl.

  py job_cost.py log <job> --step concepts --model sonnet --in 4200 --out 900 --tools 3 [--cached] [--seconds 40]
  py job_cost.py report <job>

Log a line per step from the numbers your agent shows (many show tokens per turn; if yours doesn't, log tool calls
and time and leave tokens out). Prices are never guessed: put your own in ~/.social-media-ad-design/prices.json as
{"model name": [input $ per million tokens, output $ per million]} and the report adds an estimate.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import USER_DIR, cli  # noqa: E402


def cmd_log(a):
    f = Path(a.job) / "cost.jsonl"
    f.parent.mkdir(parents=True, exist_ok=True)
    row = {"t": round(time.time()), "step": a.step, "model": a.model or "", "in": a.tin, "out": a.tout,
           "tools": a.tools, "cached": a.cached, "seconds": a.seconds}
    with f.open("a", encoding="utf-8") as h:
        h.write(json.dumps(row) + "\n")
    print(f"logged {a.step}")


def cmd_report(a):
    f = Path(a.job) / "cost.jsonl"
    if not f.exists():
        sys.exit(f"no {f}; log steps with: job_cost.py log {a.job} --step <name> …")
    rows = [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
    pf = USER_DIR / "prices.json"
    prices = json.loads(pf.read_text(encoding="utf-8")) if pf.exists() else {}
    by = {}
    for r in rows:
        s = by.setdefault(r["step"], {"in": 0, "out": 0, "tools": 0, "seconds": 0, "cached": 0, "n": 0, "usd": 0.0})
        s["in"] += r["in"] or 0; s["out"] += r["out"] or 0; s["tools"] += r["tools"] or 0
        s["seconds"] += r["seconds"] or 0; s["cached"] += bool(r["cached"]); s["n"] += 1
        p = prices.get(r["model"])
        if p:
            s["usd"] += (r["in"] or 0) / 1e6 * p[0] + (r["out"] or 0) / 1e6 * p[1]
    tot = {k: sum(s[k] for s in by.values()) for k in ("in", "out", "tools", "seconds", "cached", "n", "usd")}
    print(f"{'step':16} {'tokens in':>10} {'out':>8} {'tools':>6} {'sec':>6}")
    for k, s in by.items():
        print(f"{k:16} {s['in']:>10} {s['out']:>8} {s['tools']:>6} {s['seconds']:>6}")
    print(f"{'total':16} {tot['in']:>10} {tot['out']:>8} {tot['tools']:>6} {tot['seconds']:>6}")
    print(f"cache hits: {tot['cached']} of {tot['n']} steps")
    print(f"estimated cost: ${tot['usd']:.3f}" if prices else "no prices.json: cost not estimated")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = ap.add_subparsers(dest="cmd", required=True)
    l = s.add_parser("log"); l.add_argument("job"); l.add_argument("--step", required=True); l.add_argument("--model")
    l.add_argument("--in", dest="tin", type=int, default=0); l.add_argument("--out", dest="tout", type=int, default=0)
    l.add_argument("--tools", type=int, default=0); l.add_argument("--seconds", type=int, default=0); l.add_argument("--cached", action="store_true")
    r = s.add_parser("report"); r.add_argument("job")
    a = ap.parse_args()
    globals()["cmd_" + a.cmd](a)


if __name__ == "__main__":
    cli(main)
