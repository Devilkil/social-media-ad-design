#!/usr/bin/env python3
"""Photoshop adapter: turn an approved render into a native Photoshop build, check it, and revise only what changed.

Works with the photoshop-mcp server (github.com/alisaitteke/photoshop-mcp, MIT, by Ali Sait Teke). This script makes
no Photoshop calls itself: it writes the exact tool calls for the agent to make, so the plan costs no model tokens to
work out and the same design always gives the same build.

  py ps_plan.py plan exports/x.layout.json [--tools tools.txt] [--fonts fonts.txt] [--font-map "Young Serif=Georgia"]
                     [--out designs/x.ps-plan.json] [--psd designs/x.psd]
  py ps_plan.py revise exports/old.layout.json exports/new.layout.json      only the layers that changed
  py ps_plan.py verify exports/x.ps-plan.json layers.json                     the layer list Photoshop reports vs the plan

--tools: a file listing the tool names the connected server offers (one per line, or the JSON of a tool listing).
Steps whose tool is missing are kept out of the plan and listed as fallbacks, so nothing unsupported is claimed.
--fonts: the font names Photoshop lists (photoshop_list_fonts output saved to a file). Fonts not in it are reported
before any layer is made: a missing font makes Photoshop fall back silently and drop the colour and text box (tested
in Photoshop 2027). Install them with photoshop_install_font, or map them with --font-map and tell the user.
Run the calls in order; each step's "after" tells you what to check. Pixel sizes: documents are 72 dpi, so point
sizes equal pixel sizes.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import cli  # noqa: E402
from layer_spec import spec  # noqa: E402

ALIGN = {"left": "LEFT", "start": "LEFT", "center": "CENTER", "centre": "CENTER", "right": "RIGHT", "end": "RIGHT"}


def rgb(hexs):
    h = hexs.lstrip("#")
    return {"red": int(h[0:2], 16), "green": int(h[2:4], 16), "blue": int(h[4:6], 16)}


def background(layout_path: Path):
    png = layout_path.with_name(layout_path.name.replace(".layout.json", ".png"))
    try:
        from PIL import Image
        im = Image.open(png).convert("RGB")
        w, h = im.size
        px = [im.getpixel(p) for p in ((3, 3), (w - 4, 3), (3, h - 4), (w - 4, h - 4))]
        return max(set(px), key=px.count)
    except Exception:
        return None


def text_args(l):
    a = {"text": l["text"], "x": l["x"], "y": round(l["y"] + (l["size"] or 24) * .8), "fontSize": l["size"] or 24,
         "fontName": l["font"] or "Arial", "tracking": round((l.get("tracking") or 0) * 1000), **rgb(l["colour"])}
    if "\n" in l["text"] or l["h"] > (l["size"] or 24) * 1.6:  # more than one line: a paragraph box keeps the rag
        a.update(kind="paragraph", box_width=l["w"] + 8, box_height=l["h"] + 8)  # y stays the first baseline (measured in Photoshop 2027)
    if l.get("leading"):
        try:
            a["leading"] = round(float(re.sub(r"[^\d.]", "", str(l["leading"]))))
        except ValueError:
            pass
    if l.get("align") in ALIGN:
        a["alignment"] = ALIGN[l["align"]]
    return a


def steps_for(layout_path: Path, psd: str | None):
    L = json.loads(layout_path.read_text(encoding="utf-8"))
    S = spec(L)
    src_dir = (layout_path.parent.parent / Path(L.get("source", "")).parent) if L.get("source") else layout_path.parent
    st = [{"tool": "photoshop_ping", "args": {}, "why": "connection"},
          {"tool": "photoshop_list_fonts", "args": {}, "why": "fonts",
           "after": "every font in 'fonts_needed' must be listed; install missing ones with photoshop_install_font or stop and say which"},
          {"tool": "photoshop_create_document", "args": {"width": S["frame"]["w"], "height": S["frame"]["h"], "resolution": 72, "colorMode": "RGB"},
           "after": "use the returned document.id as document_id on every later call; never touch the user's other open documents"}]
    bg = background(layout_path)
    if bg:
        st += [{"tool": "photoshop_create_layer", "args": {"name": "background / field"}},
               {"tool": "photoshop_fill_layer", "args": {"red": bg[0], "green": bg[1], "blue": bg[2]}},
               {"tool": "photoshop_set_layer_locked", "args": {"locked": True}, "optional": True}]
    for l in S["layers"]:
        if l["type"] == "image":
            p = (src_dir / l["src"]).resolve()
            st += [{"tool": "photoshop_place_image", "args": {"filePath": str(p), "x": l["x"], "y": l["y"]},
                    "after": f"check bounds are {l['w']}x{l['h']}; if not, photoshop_scale_layer to fit", "exists": p.exists()},
                   {"tool": "photoshop_rename_layer", "args": {"name": l["name"]}},
                   {"tool": "photoshop_convert_to_smart_object", "args": {"layer_name": l["name"]}, "optional": True}]
        else:
            st += [{"tool": "photoshop_create_text_layer", "args": text_args(l)},
                   {"tool": "photoshop_rename_layer", "args": {"name": l["name"]}}]
            if l.get("opacity", 1) < 1:
                st.append({"tool": "photoshop_set_layer_opacity", "args": {"opacity": round(l["opacity"] * 100)}})
    st.append({"tool": "photoshop_get_preview", "args": {"max_dimension_px": 1080},
               "after": "compare with the HTML render side by side; fix any layer more than a few pixels off or in the wrong font"})
    if psd:
        st.append({"tool": "photoshop_save_document", "args": {"path": psd, "format": "PSD"}})
        st.append({"tool": "photoshop_export_as", "args": {"path": psd.rsplit(".", 1)[0] + ".png", "format": "PNG"}})
    fonts = sorted({l["font"] for l in S["layers"] if l["type"] == "text" and l["font"]})
    return S, st, fonts


def available(path):
    if not path:
        return None
    t = Path(path).read_text(encoding="utf-8")
    return set(re.findall(r"photoshop_[a-z_]+", t))


def cmd_plan(a):
    S, st, fonts = steps_for(Path(a.layout), a.psd)
    fmap = dict(x.split("=", 1) for x in (a.font_map or "").split(";") if "=" in x)
    for s in st:
        if s["tool"] == "photoshop_create_text_layer" and s["args"].get("fontName") in fmap:
            s["args"]["fontName"] = fmap[s["args"]["fontName"]]
    fonts = sorted({fmap.get(f, f) for f in fonts})
    if a.fonts:
        listed = Path(a.fonts).read_text(encoding="utf-8").lower()
        missing = [f for f in fonts if f.lower() not in listed and f.replace(" ", "").lower() not in listed]
        if missing:
            sys.exit("STOP: Photoshop doesn't have " + ", ".join(missing) + ". Install with photoshop_install_font, "
                     "or rerun with --font-map \"Name=Installed font\" and tell the user about the substitution.")
    have = available(a.tools)
    plan, fallback = [], []
    for s in st:
        if have is not None and s["tool"] not in have:
            fallback.append(f"{s['tool']} not offered by the connected server: "
                + ("skip it" if s.get("optional") else "use photoshop_execute_script, or finish this step by hand and say so"))
            continue
        plan.append(s)
    missing_imgs = [s["args"]["filePath"] for s in plan if s.get("exists") is False]
    out = {"frame": S["frame"], "fonts_needed": fonts, "calls": len(plan), "steps": plan, "fallbacks": fallback,
           "missing_images": missing_imgs, "layers": [l["name"] for l in S["layers"]],
           "credit": "Photoshop execution through photoshop-mcp by Ali Sait Teke (MIT)"}
    txt = json.dumps(out, ensure_ascii=False, indent=1)
    if a.out:
        Path(a.out).write_text(txt, encoding="utf-8")
        print(f"wrote {a.out}: {len(plan)} calls, {len(S['layers'])} layers, fonts {', '.join(fonts) or 'none'}"
              + (f"; {len(fallback)} fallbacks" if fallback else "") + (f"; MISSING images {missing_imgs}" if missing_imgs else ""))
    else:
        print(txt)


def cmd_revise(a):
    old = {l["name"].split(" / ")[0] + "|" + str(i): l for i, l in enumerate(spec(json.loads(Path(a.old).read_text(encoding="utf-8")))["layers"])}
    new = spec(json.loads(Path(a.new).read_text(encoding="utf-8")))["layers"]
    olds = list(old.values())
    steps = []
    for i, l in enumerate(new):
        o = olds[i] if i < len(olds) and olds[i]["type"] == l["type"] else None
        if o is None:
            steps.append({"layer": l["name"], "do": "add", "tool": "photoshop_create_text_layer" if l["type"] == "text" else "photoshop_place_image"})
            continue
        sel = {"tool": "photoshop_select_layer_by_name", "args": {"name": o["name"]}}
        ch = []
        if l["type"] == "text" and l["text"] != o["text"]:
            ch.append({"tool": "photoshop_update_text_content", "args": {"text": l["text"]}})
            ch.append({"tool": "photoshop_rename_layer", "args": {"name": l["name"]}})
        style = {k: v for k, v in (("fontName", l.get("font")), ("fontSize", l.get("size"))) if l["type"] == "text" and v != o.get({"fontName": "font", "fontSize": "size"}[k])}
        if l["type"] == "text" and l["colour"] != o["colour"]:
            style.update(rgb(l["colour"]))
        if style:
            ch.append({"tool": "photoshop_set_text_style", "args": style})
        if (l["x"], l["y"]) != (o["x"], o["y"]):
            ch.append({"tool": "photoshop_move_layer", "args": {"deltaX": l["x"] - o["x"], "deltaY": l["y"] - o["y"]}})
        if ch:
            steps.append({"layer": o["name"], "do": "change", "calls": [sel] + ch})
    for o in olds[len(new):]:
        steps.append({"layer": o["name"], "do": "remove", "calls": [{"tool": "photoshop_select_layer_by_name", "args": {"name": o["name"]}},
                                                                    {"tool": "photoshop_delete_layer", "args": {}}]})
    untouched = len(new) - sum(1 for s in steps if s["do"] != "add")
    print(json.dumps({"changed_layers": len(steps), "untouched_layers": untouched, "steps": steps}, ensure_ascii=False, indent=1))


def cmd_verify(a):
    plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    got = json.loads(Path(a.layers).read_text(encoding="utf-8"))
    names = set(re.findall(r'"name"\s*:\s*"([^"]+)"', json.dumps(got, ensure_ascii=False)))
    missing = [n for n in plan["layers"] if n not in names]
    print(("PASS" if not missing else "FAIL") + f"  {len(plan['layers']) - len(missing)}/{len(plan['layers'])} planned layers found")
    for n in missing:
        print(f"   missing: {n}")
    sys.exit(1 if missing else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = ap.add_subparsers(dest="cmd", required=True)
    p = s.add_parser("plan"); p.add_argument("layout"); p.add_argument("--tools"); p.add_argument("--fonts"); p.add_argument("--font-map"); p.add_argument("--out"); p.add_argument("--psd")
    r = s.add_parser("revise"); r.add_argument("old"); r.add_argument("new")
    v = s.add_parser("verify"); v.add_argument("plan"); v.add_argument("layers")
    a = ap.parse_args()
    globals()["cmd_" + a.cmd](a)


if __name__ == "__main__":
    cli(main)
