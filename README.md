# social-media-ad-design

An agency-grade skill for social media advertising: research-first creative workflow, reference deconstruction, concept development across ten lanes, layout and typography intelligence, HTML/Figma execution with per-format recomposition, automated validation, senior-CD scoring and a reference knowledge base that grows with each job.

## What it makes

Practice ads made with this skill. The brands are invented. Under each one is the idea, then the type of idea ("engine") behind it.

<table>
<tr>
<td width="25%" valign="top"><img src="docs/examples/chhaunk.jpg" alt="Chhaunk, mustard oil ad"><br><b>Chhaunk, mustard oil</b><br>The seeds sit still and spell "Not yet." because the oil isn't hot.<br><sub>E25 Material truth</sub></td>
<td width="25%" valign="top"><img src="docs/examples/seedhi.jpg" alt="Seedhi, knee clinic ad"><br><b>Seedhi, knee clinic</b><br>One patient has worn the 1 off the lift panel.<br><sub>E5 Problem caught in the act</sub></td>
<td width="25%" valign="top"><img src="docs/examples/mitti.jpg" alt="Mitti, plant nursery ad"><br><b>Mitti, plant nursery</b><br>The plant label stands like a gravestone, with the cause of death.<br><sub>E21 Double read</sub></td>
<td width="25%" valign="top"><img src="docs/examples/ratamba.jpg" alt="Ratamba, kokum sherbet ad"><br><b>Ratamba, kokum sherbet</b><br>The stain is the proof that the fruit is real.<br><sub>E28 Deliberate flaw</sub></td>
</tr>
<tr>
<td width="25%" valign="top"><img src="docs/examples/kanosa.jpg" alt="Kanosa, hearing clinic ad"><br><b>Kanosa, hearing clinic</b><br>The festival greeting says "speak sweetly". The reply: "a little louder."<br><sub>E2 Type and image interact</sub></td>
<td width="25%" valign="top"><img src="docs/examples/nukkad.jpg" alt="Nukkad Chai, Republic Day ad"><br><b>Nukkad Chai, Republic Day</b><br>Free speech, served at the tea stall.<br><sub>E8 Witty headline</sub></td>
<td width="25%" valign="top"><img src="docs/examples/aadha.jpg" alt="Aadha, mattress ad"><br><b>Aadha, mattress</b><br>The duvet is a chart of who had how much bed, hour by hour.<br><sub>E7 Data as drama</sub></td>
<td width="25%" valign="top"><img src="docs/examples/second-molar.jpg" alt="Second Molar, dentist ad"><br><b>Second Molar, dentist</b><br>The floss box tells on you.<br><sub>E7 Data as drama</sub></td>
</tr>
</table>

## How it works

1. **Brief:** you describe the product, audience and offer.
2. **Research:** it looks up studied ads and the live web, and notes why each one works.
3. **Ideas:** it writes several directions, each using a different engine.
4. **Design:** it builds the best ones as HTML and exports PNGs for feed, square, story and landscape.
5. **Checks:** scripts test text size, contrast, safe zones and similarity to the references. It then scores the work and fixes the weak parts.

Try: *"Make an Instagram ad for my café's new breakfast menu."*

## References

### Examples of studied ads

The skill learns the principle from an ad and never copies it. Eight of the 2,907 it can search, as links to the original posts:

| Engine | Brand | What to learn from it | Source |
|---|---|---|---|
| E1 Object becomes another thing | Uber | A sleeping baby's closed lashes are the route line from the airport to the newest family member. | [Pinterest](https://in.pinterest.com/pin/589267932529344142/) |
| E5 Problem caught in the act | Bangalore Mirror | Two drivers stuck in traffic play chess from window to window. | [Pinterest](https://in.pinterest.com/pin/426434658442878057/) |
| E9 The medium does the work | Berger Paints | A painter rolls sky blue over a billboard until it disappears into the sky. | [Pinterest](https://in.pinterest.com/pin/937452478658962673/) |
| E18 Burden made of words | Asics | Words for worry shake off a runner's leg like sweat. | [Pinterest](https://in.pinterest.com/pin/468585536200413937/) |
| E19 Many units, one picture | Ecofill printer ink | A line of bridesmaids loses its magenta towards the end, as a cartridge does. | [Pinterest](https://in.pinterest.com/pin/61009769928970049/) |
| E21 Double read | Rapido bike taxi | The traffic jam is a zip, and the motorbike is the slider opening it. | [Pinterest](https://in.pinterest.com/pin/850687817166335231/) |
| E25 Material truth | Águila Light | Frost blurs the beer label until the brand can hardly be read. | [Behance](https://www.behance.net/gallery/252108093/Icedentity-Aguila-Light) |
| E27 Line that edits itself | Swiss Life | One sentence changes meaning at the middle word. | [Pinterest](https://www.pinterest.com/pin/779545016802619099/) |

All 29 engines are explained in [pinterest-ad-intelligence.md](references/pinterest-ad-intelligence.md) (E1–E24) and [creative-thinking.md](references/creative-thinking.md) (E25–E29).

### Where the references came from

| Source | Studied | Kept and searchable |
|---|---|---|
| Pinterest boards (first study) | 11,227 pins on 61 boards | 1,609 |
| Pinterest searches (second study) | 7,450 pins from 110 searches | 1,249 |
| Behance | 50 case studies | 49 |
| Instagram | about 26 brand and studio accounts | lessons only, in [creative-thinking.md](references/creative-thinking.md) |

Most pins were seen at small size on contact boards. The 1,249 notes from the second study were also checked against larger pictures. Only links and notes are stored here, not other people's artwork.

### Search them yourself

```powershell
py scripts/pin_search.py "coffee"
py scripts/pin_search.py "food" --engine E19
```

### Which guide to read

| You want to… | Read |
|---|---|
| Find a stronger idea | [creative-thinking.md](references/creative-thinking.md), [creative-techniques.md](references/creative-techniques.md) |
| Avoid overused ideas in your category | [saturation-map.md](knowledge-base/saturation-map.md), [industry-playbooks.md](references/industry-playbooks.md) |
| Plan the layout | [layout-intelligence.md](references/layout-intelligence.md), [layout-patterns.md](knowledge-base/layout-patterns.md) |
| Choose and set type | [typography.md](references/typography.md) |
| Direct photos, light and colour | [art-direction.md](references/art-direction.md) |
| Get a clean, premium look | [premium-minimal.md](references/premium-minimal.md) |
| Match the approach to the goal | [advertising-strategy.md](references/advertising-strategy.md) |
| Judge a finished ad | [quality-control.md](references/quality-control.md) |

## Structure

```
social-media-ad-design/
├── SKILL.md                    workflow + mode selection (loaded when the skill triggers)
├── references/                 loaded only when a step needs them
│   ├── creative-research.md    sources, query strategy, honesty rules, 21-point deconstruction lens
│   ├── layout-intelligence.md  28 archetypes, grids, recomposition, safe zones
│   ├── typography.md           classification, pairing, scale, spacing, expressive techniques
│   ├── art-direction.md        camera, light, grading, materials, genre playbook, image prompts, AI tells
│   ├── brand-intelligence.md   brand audit, fixed-vs-flexible sheet, brand-fit test
│   ├── advertising-strategy.md objective → approach, scroll-stop, carousel, platform behaviour
│   ├── creative-techniques.md  insight mining, questions leading to the E1–E29 engines, 10 exploration lanes, concept card
│   ├── creative-thinking.md    idea vs look, five idea sources, E25–E29, craft by belief, saturation map, choosing references, Instagram systems, decision sheet
│   ├── industry-playbooks.md   26 industries: clichés, what works, donor industries
│   ├── pinterest-ad-intelligence.md  E1–E24 idea engines with counts, worn-out executions, measured composition, quality gate
│   ├── form-that-behaves.md    for distinctive work: make the type, layout or colour act out the idea; saturated looks to avoid
│   ├── premium-minimal.md      the house standard: tension moves, spacing, type craft, brand presence, detail pass, Pinterest trap
│   └── quality-control.md      process, 10×10 rubric, anti-generic hard fails
├── scripts/                    working Python tools (see below)
├── knowledge-base/
│   ├── reference-index.jsonl   the searchable reference library (managed by kb.py)
│   ├── pinterest-shortlist.jsonl  1,609 shortlisted pins: links, codes, notes (searched by pin_search.py)
│   ├── research-shortlist.jsonl   1,298 hand-noted references from 110 Pinterest searches and 49 Behance case studies (also searched)
│   ├── capture-methods.md      how to capture from Pinterest, Behance, Instagram
│   ├── study-limits.md         what the Pinterest study cannot show
│   ├── saturation-map.md       overused ideas and open space per category (grep one row)
│   ├── job-log.md              finished pieces with medium and viewpoint, read before choosing a direction
│   ├── layout-patterns.md      durable layout principles with geometry
│   ├── creative-techniques.md  techniques with mechanism / test / failure mode
│   ├── campaign-insights.md    lessons from canonical campaigns (verification status marked)
│   └── feeds.json              extra RSS feeds to add to discovery {"name": "url"}
├── templates/
│   ├── creative-brief.md · research-report.md · concept-development.md · design-review.md
│   ├── ad-canvas.html          technical starter for HTML renders (sizing, fonts, roles) — not a layout
│   └── hand-line.html          pen wobble + paper grain for flat SVG drawings
├── docs/examples/              practice ads shown in this README
├── requirements.txt
└── README.md
```

## Install

```powershell
py -m pip install -r requirements.txt
py -m playwright install chromium   # optional: render.py falls back to installed Edge/Chrome
```
Python 3.10+. On macOS/Linux use `python3`. The skill folder lives at `~/.claude/skills/social-media-ad-design/` so every project can use it.

## Scripts

| Script | What it does | Network |
|---|---|---|
| `reference_discovery.py rss` | Pulls design-press + Behance featured feeds, filters by keywords → JSONL candidates | yes (public RSS) |
| `reference_discovery.py plan` | Builds a query matrix (idea, craft, cross-industry, brand) and ready-to-open search URLs for 13 sources + brand sources → JSONL and clickable Markdown | no |
| `reference_discovery.py arena` | Are.na block search | needs `ARENA_TOKEN` |
| `reference_discovery.py meta` | Meta Ad Library API search | needs `META_ACCESS_TOKEN` |
| `metadata_extraction.py` | URL → title, description, image, author, site, date, award-site credits (agency, client, CD…) | yes (respects robots.txt) |
| `reference_dedup.py` | Collapses duplicates by canonical URL, title and perceptual image hash; optional drop of items already in KB | optional (images) |
| `visual_analysis.py` | Palette, temperature, contrast, colourfulness, complexity, negative space, focal point, thirds-grid weight, symmetry, nearest format, hashes | only for URL images |
| `render.py` | HTML → exact-size PNG per format (+ phone-scale thumbnail + layout map; `data-role`, `data-bleed`, `data-overlap`, `data-art` marks). Sets `data-format`/`data-ratio`/`--w`/`--h` so one file can recompose per format; warns on `fill=white/>`-style unquoted values that break SVG | fonts only |
| `blender_kit.py` | Runs inside Blender: boxes, turned objects, glass, labels, printed paper (pages, tickets, notes), lights and camera for a photo-like still life | no |
| `grain_bed.py` | Draws a bed of crumbs (soil, coffee, spice, gravel) as a transparent PNG to stand or bury objects in; colours, grain size and seed are options | no |
| `design_validation.py` | Dimensions, safe zones (feed/story/reel/tiktok/reel-cover/landscape), contrast measured from the rendered letters, text touching text, cut-off or hidden text, images and fonts that failed to load, text half under a button, a cut-out whose rectangle still shows, headline or logo cut by Instagram's 3:4 profile grid, min type size, blurred text, Indian-script leading, letter-spacing and missing glyphs, margins, copy load, font families, hierarchy, missing logo, banned-default detector, clutter, thumbnail contrast. PASS / CHECK / FAIL / NOT CHECKED; exit 1 on the last two | no |
| `pinterest_search_capture.js` | Run on a signed-in Pinterest search; about 72 pins with links per search, handed to the capture server | browser |
| `behance_capture.js` | Run on Behance: project grids, or whole case studies with their text | browser |
| `behance_ingest.py` | Behance captures → candidates, or one readable sheet per case study | images |
| `pin_search.py` | Searches the 2,907 studied references by subject, category code or idea engine; optional visual board; `build` refreshes it from a library | no |
| `pinterest_board_capture.js` | Run on a signed-in Pinterest board; scrolls it and hands every pin to the capture server | browser |
| `capture_server.py` | Local receiver for captures (127.0.0.1 only, listed design sites only, never overwrites a capture) | no |
| `pinterest_library.py` | Captures → index → images → duplicates → numbered sheets → tags → stats | images |
| `pinterest_capture.js` | Run in the browser pane on a Pinterest search/board; returns pins shown on the page (image URLs; pin links/sources when the user is signed in) | browser |
| `pinterest_ingest.py` | Pinterest capture JSON → candidate JSONL, merging duplicate images | no |
| `reference_board.py` | Numbered boards of 24 candidate images for visual inspection; `--mark` records inspected/shortlisted numbers so research counts stay honest | images |
| `originality_check.py` | Compares designs to the job's references: same image (also cropped or mirrored), same layout in other colours or words, weight, palette; says when a match is tone and texture only. Exit 1 if flagged, 2 if nothing could be compared | images |
| `contact_sheet.py` | Tiles directions or formats onto one board for comparison | no |
| `kb.py` | add / import / search (TF-IDF + filters) / similar (visual) / show / stats / export the reference library | only for URL images |

All scripts print `--help`. Mistakes such as a missing file give one clear line and exit code 2; set `SMAD_DEBUG=1` for the full traceback.

## Verified access (December 2026)

Pinterest: works in the browser pane logged out (~13 image-only pins per search; deeper and with sources when the user signs in). Working without login: Behance featured feed, It's Nice That (feedburner), BP&O, The Dieline, Design Week, Creative Boom, Adweek, designboom, Creative Bloq. Metadata extraction works on press sites.

Blocked for scripts (use the built-in browser pane, the `awwwards`/`inspo` MCPs, or WebSearch): Ads of the World (403/no feed), Are.na API (403 without token), D&AD/Cannes archives (partly paywalled), Meta Ad Library API (token + verified account). Brand New's feed returned errors. These are listed in the research plan as browser links instead. Behance project pages refuse scripts (403) but open in a browser. Instagram needs the user's own signed-in browser. Pinterest's official MCP server is announced but not public yet (`creative-research.md` §2b).

## Permissions & ethics

- Scripts identify themselves, honour robots.txt, rate-limit per host (`SMAD_MIN_DELAY`, default 1s) and never bypass logins, paywalls or CAPTCHAs.
- The knowledge base stores links and analysis, not artwork. Images fetched for analysis go to a cache (`~/.cache/social-media-ad-design`, override with `SMAD_CACHE`) and can be deleted any time.
- Research reports must log discovered vs inspected vs blocked counts; unverified knowledge is labelled.

## Invocation

The skill triggers on requests like "design an Instagram ad for…", "campaign ideas for…", "find references for…", "critique this ad", "adapt this to stories". Or call it explicitly: `/social-media-ad-design <brief>`.

## Limitations

- Visual analysis measures; it doesn't judge. The creative read is done by looking at the image.
- No visual embeddings (CLIP etc.) — the copy check matches pixels, crops, mirrors, small rotations (to about 6°) and layouts, but misses heavily rotated, collaged or redrawn copies. Text search is TF-IDF. Both run offline with no model downloads.
- Story and Reel safe zones follow Meta's Ads Guide as read on 2026-12-15; TikTok values are a third-party measurement. Confirm against current platform docs for high-stakes deliveries.
- The CD score is a self-review heuristic, not proof of quality.
