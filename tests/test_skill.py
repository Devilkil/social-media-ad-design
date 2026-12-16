"""Checks for the skill package: structure, data, links, privacy and the main scripts. Run: python -m unittest discover -s tests -v"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "social-media-ad-design"
SCRIPTS = SKILL / "scripts"
TMP = tempfile.TemporaryDirectory()
T = Path(TMP.name)
ENV = {**os.environ, "SMAD_HOME": str(T / "home"), "SMAD_CACHE": str(T / "cache"), "PYTHONIOENCODING": "utf-8",
       "PYTHONDONTWRITEBYTECODE": "1"}


def run(script, *args):
    return subprocess.run([sys.executable, str(SCRIPTS / script), *map(str, args)], capture_output=True, text=True,
                          encoding="utf-8", env=ENV, timeout=300)


def jsonl(p):
    return [json.loads(x) for x in p.read_text(encoding="utf-8").split("\n") if x.strip()]


def text_files():
    skip = {".git", "__pycache__", ".venv"}
    return [p for p in ROOT.rglob("*") if p.is_file() and not skip & set(p.parts)
            and p.suffix in {".md", ".py", ".js", ".json", ".jsonl", ".html", ".yml", ".yaml", ".txt"}]


class Package(unittest.TestCase):
    def setUp(self):
        self.md = (SKILL / "SKILL.md").read_text(encoding="utf-8")

    def test_frontmatter(self):
        head = self.md.split("\n---\n")[0]
        self.assertEqual(re.search(r"^name: (.+)$", head, re.M)[1], SKILL.name)
        desc = re.search(r"^description: >-\n  (.+)$", head, re.M)[1]
        self.assertLessEqual(len(desc), 1024)
        self.assertLessEqual(len(re.search(r"^compatibility: (.+)$", head, re.M)[1]), 500)
        self.assertLess(len(self.md.splitlines()), 500)

    def test_versions_match(self):
        v = re.search(r'version: "(.+)"', self.md)[1]
        for f in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
            self.assertEqual(json.loads((ROOT / f).read_text(encoding="utf-8"))["version"], v, f)
        self.assertIn(f"## [{v}]", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_json_files_parse(self):
        for p in text_files():
            if p.suffix == ".json":
                json.loads(p.read_text(encoding="utf-8"))

    def test_links_and_images_exist(self):
        bad = []
        for p in ROOT.rglob("*.md"):
            t = re.sub(r"```.*?```", "", p.read_text(encoding="utf-8"), flags=re.S)
            for u in re.findall(r'\]\(([^)\s]+)\)|src="([^"]+)"', t):
                u = (u[0] or u[1]).split("#")[0]
                if u and not re.match(r"https?:|mailto:", u) and not (p.parent / u).exists():
                    bad.append((p.name, u))
        self.assertEqual(bad, [])

    def test_pointers_in_the_skill_exist(self):
        made_per_job = {"brief.md", "concepts.md", "research-report.md", "shortlist.jsonl", "candidates.jsonl", "job-log.md"}
        bad = []
        for p in [SKILL / "SKILL.md", *SKILL.glob("references/*.md"), *SKILL.glob("knowledge-base/*.md")]:
            for d, f in re.findall(r"`(?:<SKILL>/)?(scripts|references|knowledge-base|templates)/([\w-]+\.\w+)", p.read_text(encoding="utf-8")):
                if f not in made_per_job and not (SKILL / d / f).exists():
                    bad.append((p.name, f"{d}/{f}"))
        self.assertEqual(bad, [])

    def test_no_private_data(self):
        pats = {"email": r"[\w.+-]+@[\w-]+\.(?:com|net|org|in|co)\b", "user folder": r"[A-Z]:[\\/]+Users[\\/]+\w",
                "key": r"gh[pousr]_\w{20}|sk-[A-Za-z0-9]{20}|AKIA[A-Z0-9]{12}"}
        bad = []
        for p in text_files():
            t = p.read_text(encoding="utf-8")
            bad += [(p.name, k, m[0]) for k, r in pats.items() for m in re.finditer(r, t) if "@media" not in m[0]]
        self.assertEqual(bad, [])

    def test_reference_library(self):
        a, b = (jsonl(SKILL / "knowledge-base" / f) for f in ("pinterest-shortlist.jsonl", "research-shortlist.jsonl"))
        for rows in (a, b):
            self.assertEqual(len({r["ref"] for r in rows}), len(rows))
            self.assertTrue(all(r["note"] for r in rows))
        self.assertTrue(all(r["url"].startswith("https://") for r in b))
        self.assertIn(f"{len(a) + len(b):,}", (ROOT / "README.md").read_text(encoding="utf-8"))


class Scripts(unittest.TestCase):
    def test_help(self):
        for p in SCRIPTS.glob("*.py"):
            if p.name not in {"_common.py", "blender_kit.py"}:
                with self.subTest(p.name):
                    r = run(p.name, "--help")
                    self.assertEqual(r.returncode, 0, r.stderr)

    def test_search(self):
        r = run("pin_search.py", "coffee", "--limit", 5)
        self.assertIn("matches", r.stdout, r.stderr)
        self.assertIn("pinterest.com/pin/", r.stdout)

    def test_your_references_stay_out_of_the_skill(self):
        shipped = SKILL / "knowledge-base" / "reference-index.jsonl"
        before = shipped.read_bytes()
        r = run("kb.py", "add", "--url", "https://example.com/ad", "--brand", "Zebra", "--why", "stripes make the headline")
        self.assertIn("added", r.stdout, r.stderr)
        self.assertIn("skipped", run("kb.py", "add", "--url", "https://example.com/ad").stdout)
        self.assertIn("Zebra", run("kb.py", "search", "stripes headline").stdout)
        self.assertEqual(shipped.read_bytes(), before)
        self.assertTrue((T / "home" / "reference-index.jsonl").exists())

    def test_render_and_validate_every_format(self):
        for fmt in ("1080x1080", "1080x1350", "1080x1920", "1920x1080"):
            with self.subTest(fmt):
                r = run("render.py", SKILL / "templates" / "ad-canvas.html", "--format", fmt, "--outdir", T / "out")
                png = T / "out" / f"ad-canvas-{fmt}.png"
                self.assertTrue(png.exists(), r.stdout + r.stderr)
                v = run("design_validation.py", png)
                self.assertEqual(v.returncode, 0, v.stdout + v.stderr)

    def test_bad_design_fails(self):
        (T / "bad.html").write_text('<body style="margin:0;background:#fff"><h1 data-role="headline" style="position:absolute;'
                                    'left:80px;top:80px;color:#eee;font:700 90px sans-serif">Unreadable</h1></body>', encoding="utf-8")
        run("render.py", T / "bad.html", "--format", "1080x1350", "--outdir", T / "out")
        self.assertEqual(run("design_validation.py", T / "out" / "bad-1080x1350.png").returncode, 1)

    def test_copy_is_flagged(self):
        ad = ROOT / "assets" / "examples" / "mitti.jpg"
        r = run("originality_check.py", ad, "--refs", ad)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("REPLICATION", r.stdout)


if __name__ == "__main__":
    unittest.main()
