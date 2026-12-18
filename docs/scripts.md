# Scripts

All of them are in [`skills/social-media-ad-design/scripts/`](../skills/social-media-ad-design/scripts). Run them from the skill's folder with `python3 scripts/<name>.py` (`py` on Windows). The Python command-line scripts print their options with `--help`.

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
| `concept_check.py` | Is the idea already common? Compares concepts by meaning with 2,907 studied ads and the category's overused ideas; flags directions that are too alike. FRESH / FAMILIAR / WORN | no |
| `slop_check.py` | Flags generated-looking copy and styling in HTML, text or layout maps | no |
| `brand_memory.py` | Keeps each client's rules, feedback and approved work; prints a short brief; checks designs against it | no |
| `campaign_check.py` | Checks that a campaign's pieces share one system: type, logo, colours, margins, formats | no |
| `layer_spec.py` | Turns a rendered design into named editable layers for Figma, or a Photoshop script | no |
| `ps_plan.py` | Native Photoshop through photoshop-mcp: the exact calls to build an approved design, a layer check afterwards, and revisions that touch only changed layers | no |
| `job_cost.py` | Tokens, tool calls, time and cache hits per job | no |
| `kb.py` | add / import / search (TF-IDF + filters) / similar (visual) / show / stats / export the reference library | only for URL images |

Mistakes such as a missing file give one clear line and exit code 2.

## Known limits

- `concept_check.py` and `pin_search.py --like` match words and related words, not true meaning. An idea described in very different words can slip through.
- `slop_check.py` finds habits. A gradient or a centred layout can be the idea; keep it if you can say why.
- The image analysis measures things. It doesn't judge whether an ad is good.
- The originality check finds the same picture when it is cropped, mirrored or slightly rotated, and similar layouts. It can miss collages, redrawn copies and large rotations.
- Story and Reel safe zones follow Meta's Ads Guide as read on 15 December 2026. The TikTok values come from a third party. Check the current rules before an important launch.
