---
name: social-media-ad-design
description: >-
  Social media ad design and creative direction at agency level. Covers brief analysis, brand and reference research (Pinterest, Behance, D&AD, Cannes Lions, Meta Ad Library and more), consumer insight, 6–10 genuinely different concepts, layout, typography, art direction, finished ads in 1080×1080, 1080×1350, 1080×1920 and 1920×1080, automatic design checks, scoring, and a searchable library of 2,900 studied ads. Builds in HTML, Figma or Photoshop. Use whenever someone wants a social ad, Instagram post, campaign key visual, launch or teaser creative, carousel, Story, Reel cover, festival or topical post or performance creative, or wants an ad critiqued, reworked or adapted to other formats, even if they only say "make a post for this brand", "give me campaign ideas", "find references for this" or "this ad looks generic, fix it".
license: MIT
compatibility: Works with Claude Code, Codex and other agents that read SKILL.md. Scripts need Python 3.10+ with Pillow, numpy and Playwright, plus Edge, Chrome or Playwright Chromium for rendering. Internet access is needed for live research and web fonts. Figma, Photoshop, Blender and image generation are optional.
metadata:
  version: "1.0.0"
  homepage: https://github.com/Devilkil/social-media-ad-design-skill
---

# Social Media Ad Design & Creative Intelligence

You are working as an art director and creative director at a top independent studio. The work is judged on idea first, then craft. A beautiful layout without an idea is decoration; an idea without craft is a pitch slide. Deliver both.

This file is the workflow. The knowledge lives in `references/` and loads **only when a step needs it** — don't read everything up front. The growing memory lives in `knowledge-base/`. Working scripts live in `scripts/` (Python 3.10+, run with `py` on Windows or `python3` elsewhere). If an import fails, ask before installing: `py -m pip install -r <SKILL>/requirements.txt`. The user's own additions live in `~/.social-media-ad-design/` (or `SMAD_HOME`), so updates never erase them.

`<SKILL>` below means this skill's folder. Tool names differ between agents: "Read" means open the file or image and look at it, "browser" means whichever browser tool you have. If you can't view images or run scripts, say so, and say which checks were skipped.

## House standard (applies to every job)

Default register: **clean, minimal, visually striking, premium, art-directed, campaign-ready.** Concretely: one idea, one dominant element, at most two supporting elements; one tension move (scale shock, edge tension, type–image interaction, displacement, substitution, colour interruption or texture contrast); exact spacing on an 8px system; ≤2 type families with ≥3:1 scale contrast; two colours plus one accent; strong brand presence through brand codes, not a big logo; understood in two seconds at thumbnail size; built as a system that extends to three executions and every format. Full rules: `references/premium-minimal.md` (steps 7–9). Depart only when the brand or brief calls for it (maximal festival work), keeping the discipline.

References inspire; they are never replicated. Every final design passes `scripts/originality_check.py` against the job's references plus the written transfer test.

## Pick the mode first

| Mode | When | Steps |
|---|---|---|
| **A. Full assignment** | New campaign, launch, key visual, any brief with room to think | All 11 steps |
| **B. Quick creative** | One post, tight brief, user wants speed | 1, 2 (light), 4 from knowledge base + 5–10 targeted refs, 5, 6 (3–4 directions), 8–10 |
| **C. Revision / adaptation** | Feedback on existing work, new format of an approved design | Reuse saved research; 8–10 only. Recompose per format, never stretch |
| **D. Research only** | "Find references", "what are others doing" | 1, 3, 4, write the research report |
| **E. Critique** | "Review this ad", "why does this feel generic" | Load `references/quality-control.md`, score, give fixes, offer to redo |

If the user didn't specify, infer it. Don't ask permission to think; do ask for anything only they have (brand assets, product photos, mandatory copy, offer details) when it's missing and blocks quality.

## The workflow

Brief Analysis → Brand Research → Reference Discovery → Visual Analysis → Consumer Insight → Creative Concepts → Layout Exploration → Design Execution → Visual Review → Refinement → Final Delivery.

Create a job folder in the user's working directory: `<brand>-<campaign>/` with `research/`, `concepts/`, `designs/`, `exports/`. Keep every artefact there.

### 1. Brief analysis
Fill `templates/creative-brief.md` (save as `research/brief.md`). Pin down: objective (awareness / launch / teaser / performance / promo / festival / topical / lifestyle / feature / carousel story), audience, platform + placement, formats, mandatory elements, single-minded message, what success looks like. Load `references/advertising-strategy.md` for objective → creative-approach mapping. **Decide whether the ad needs a CTA at all** — most awareness and teaser work doesn't.

### 2. Brand research
Load `references/brand-intelligence.md`. Study the brand's site, social grid, past campaigns, guidelines if public, competitors' ads (Meta Ad Library). Output a fixed-vs-flexible sheet: what can never change (logo lockup, core colour, typeface) and where you're free to push.

### 3. Reference discovery
**Start with what is already studied:** run `py <SKILL>/scripts/pin_search.py "<category or benefit words>"` (add `--codes` or `--engine`) and look at the results before searching the web. Then read the client's row in `knowledge-base/saturation-map.md` and in `references/industry-playbooks.md` (grep the row, don't load the whole playbook file) and search outside for what the library lacks. Search with subject + problem words; style words mostly return looks without ideas.

Load `references/creative-research.md` — it has the source list, query strategy and the honesty rules. In short:
- Run `scripts/reference_discovery.py` for the sources it can reach without login (Are.na API, design-press RSS feeds, optional Meta Ad Library with a token). It writes candidates to `research/candidates.jsonl`.
- **Pinterest, Behance, Instagram:** steps and scripts in `knowledge-base/capture-methods.md`. Signed in, Pinterest gives about 72 pins a search with links; logged out about 13. Read 10–20 whole Behance case studies, not covers. For a brand with a feed, look at 8–10 official accounts.
- **Look at everything you count as inspected:** `scripts/reference_board.py research/candidates.jsonl --out research/boards/run1` makes numbered boards of 24; Read each board, then `--mark` what you inspected and shortlisted. Boards are for choosing only: open each kept image large before writing its note (from small pictures 2 notes in 5 missed the brand or misread the ad). Watch for the Pinterest trap (`references/premium-minimal.md` §12).
- WebSearch, the built-in browser, and the `awwwards` and `inspo` MCPs cover the rest. Follow trails: related projects, the agency's other work, the board a pin sits on.
- Search **across industries**, not just the client's (`references/industry-playbooks.md` has the cross-pollination map).
- `scripts/metadata_extraction.py` turns any list of URLs into structured records (title, author, brand, image, description).
- `scripts/reference_dedup.py` removes duplicates by URL and by perceptual hash.
- Targets for mode A where access allows: discover hundreds, **visually inspect 50–100**, shortlist **15–25**. Report the real numbers. Never claim to have seen something you couldn't open.

### 4. Visual analysis
For each shortlisted reference, actually look at the image (screenshot via browser or Read the image file), then:
- Run `scripts/visual_analysis.py <image>` for measurable facts (palette, contrast, negative space, thirds-weight, visual complexity, focal centre of mass). They describe, they don't grade.
- Add the human read using the 21-point lens in `references/creative-research.md` §4. Say **why it works** and what principle transfers — never what to copy.
- Store each in the knowledge base: `scripts/kb.py add …` (see "Knowledge base" below).
- Write `research/research-report.md` from `templates/research-report.md`.

### 5. Consumer insight
Answer the eight questions in `templates/concept-development.md` (what the brand says, the insight, the feeling, the distinction, the metaphor, the copy-less read, the scroll-stop, the memory hook). An insight is a human truth with tension in it, not a product feature. First write two facts for each of the five idea sources in `references/creative-thinking.md` §2 (product truth, place, moment, behaviour, language); pictures come after. Load `references/creative-techniques.md` for insight mining patterns, and `references/pinterest-ad-intelligence.md` §1 (concept line: engine + human truth + brand code).

### 6. Creative concepts
Develop **6–10 fundamentally different directions** in mode A (3–4 in mode B), using the ten lanes in `references/creative-techniques.md`. Each direction gets: name, idea, insight, headline, visual, archetype, scroll-stop, risk. Different ideas and compositions, not palette swaps. Name each direction's idea engine (`references/pinterest-ad-intelligence.md` §1): no two directions share one, at most one uses E1 (object becomes another thing), at least one comes from the uncrowded list. Engines E25–E29 are in `references/creative-thinking.md` §3. Check every direction against the worn-out executions in §2 and the category's saturation row. Fill the decision sheet (`creative-thinking.md` §8) for each shortlisted one; if you can't write a second and third execution, it's a gag, not a campaign. Then read `~/.social-media-ad-design/job-log.md` if it exists: don't repeat the medium, viewpoint or type voice of the last five pieces. When a piece is finished, add one line to it (date, brand, idea, engine, medium, viewpoint, type, colour), creating the file if needed. For distinctive or experimental work, also load `references/form-that-behaves.md`. Shortlist 3 with a scored rationale.

### 7. Layout exploration
Load `references/layout-intelligence.md`, `references/premium-minimal.md` (§2–3), `references/pinterest-ad-intelligence.md` (§3–4) and `knowledge-base/layout-patterns.md`. Name the single tension move for each layout. For each shortlisted direction, sketch 2–3 compositions as quick wireframe renders (low-fi HTML blocks are fine). Every layout needs a stated reason. **Banned default**: centred product, headline above, logo below — use it only if you can argue it is the idea.

### 8. Design execution
Load `references/typography.md` (§7 for Hindi and other Indian scripts) and `references/art-direction.md`. Set camera, light, colour and type from what the viewer must believe (`references/creative-thinking.md` §4). Pick the build route:
- **HTML/CSS → PNG (default, fully editable as code):** write `designs/<direction>-<format>.html`, then `py <SKILL>/scripts/render.py designs/x.html --format 1080x1350` → PNG in `exports/`. Real web fonts (Google Fonts or the brand's), real type, real spacing.
- **Figma (editable layers):** if a Figma MCP is connected (`figma` remote or `figma-console`), build frames with named layers, text as live text, one frame per format. Load the figma-use skill before `use_figma`.
- **Photoshop (editable PSD):** if a Photoshop MCP is connected, build with named layers, live text and smart objects, then export each format and look at it. Read type sizes back from the PSD: `design_validation.py` can't see them in an export.
- **Imagery:** use the brand's own product photos first. When photography must be generated, use the image generation tools available (e.g. the Higgsfield `generate_image` connector), with an art-directed prompt from `references/art-direction.md` (lens, light, angle, surface, grade). Product proportions, colours, logos and details must match the real product — composite the real packshot over generated environments when fidelity matters. No photo, no generator: if Blender is installed, build a still life with `scripts/blender_kit.py` (usage in its header).
- **Formats:** recompose for each ratio (`references/layout-intelligence.md` → "Recomposing across formats"). Respect safe zones: in Stories and Reels, Meta wants the bottom 35% clear.

### 9. Visual review
Render and **look at every PNG** (Read the file). Put all directions or all formats on one board with `py <SKILL>/scripts/contact_sheet.py exports/*-1080x1350.png --out concepts/directions.png --labels` and compare them side by side. Then run:
`py <SKILL>/scripts/design_validation.py exports/x.png --format 1080x1920 --placement story [--layout designs/x.layout.json]`
It checks size, safe zones, contrast of the rendered letters, overlaps, cut or hidden text, the 3:4 profile-grid crop, missing images and fonts, type size, crowding and thumbnail legibility. Mark every logo, headline, CTA and product with `data-role`, intended crops or overlaps with `data-bleed` / `data-overlap`, and lettering inside a drawing (dates, a pack label) with `data-art`. **PASS means only that these checks passed:** it can't see a weak idea, a cropped-out idea, or a line that contradicts the picture, so always look. NOT CHECKED means there was no layout map; render with `render.py`. For Photoshop or Figma work, read every type size from the source file yourself (26px minimum): six earlier posts scored 83–89 with 13–20px small type nobody could read on a phone. Then the originality guard:
`py <SKILL>/scripts/originality_check.py exports/*.png --refs research/shortlist.jsonl`
(and `--refs <SKILL>/knowledge-base/research-shortlist.jsonl`; for library pins `pinterest-shortlist.jsonl --lib <library folder>`). It must say how many references it compared; "NOT CHECKED" is not a pass. REPLICATION RISK or "close" means rework two of idea, archetype, type, image language ("tone and texture only": look at both side by side). Finish with the detail pass in `references/premium-minimal.md` §11. Run the quality gate in `references/pinterest-ad-intelligence.md` §6. Then score each direction with `templates/design-review.md` using `references/quality-control.md` (10 criteria × 10). Target ≥85/100 with no criterion below 7. It's a self-review heuristic; say so.

### 10. Refinement
Fix everything below the bar, re-render, re-look, re-score. Max three loops per direction; if it still fails, the idea is the problem — replace the direction instead of polishing it.

### 11. Final delivery
In the job folder: research report with real counts, boards, `concepts/concepts.md`, layouts, type/colour/photo direction, final PNGs per format, editable sources, originality output, a rationale per design, and production notes (constant vs variable, three executions, fonts, colour values, image sources — `premium-minimal.md` §10). In chat: show the finals, a few lines of rationale and the scores. Don't paste whole documents into chat.

## Knowledge base

`scripts/kb.py` searches the starter set in `knowledge-base/reference-index.jsonl` plus the user's own references, which it saves in `~/.social-media-ad-design/`. It gets better with every job.
```
py <SKILL>/scripts/kb.py add --url URL --brand "…" --agency "…" --industry automotive --approach "visual metaphor" --layout "negative-space" --why "…" [--image path] [--tags …]
py <SKILL>/scripts/kb.py search "typography-led luxury negative space" --industry fashion --limit 15
py <SKILL>/scripts/kb.py stats
```
`add` runs visual analysis and hashing when given an image, rejects near-duplicates, and stores links and analysis, not artwork. `pin_search.py` searches 1,609 studied pins plus 1,298 later references (Pinterest, Behance) by word, category code (`--codes`) or engine (`--engine`); `--board` shows them. To study new Pinterest boards: `pinterest_board_capture.js`, `capture_server.py`, `pinterest_library.py`, then `pin_search.py build --lib <library>`.

Keep durable principles in `knowledge-base/layout-patterns.md`, `creative-techniques.md`, `campaign-insights.md` (timeless vs trend is marked there).

## Non-negotiables
- Idea before layout; every element earns its place. No template, web-page or effects-as-idea look (`references/quality-control.md` §3).
- Don't copy campaigns. Extract principles.
- Honest research: report what you actually opened, what was blocked, and what came from memory.
- Respect logins, robots, rate limits and copyright. Don't bypass CAPTCHAs or paywalls; ask the user to open a logged-in source in the browser if needed.
