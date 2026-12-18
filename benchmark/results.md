# Results

## Run 1, 18 Dec 2026
Three briefs (B1 bakery, B2 bike-taxi, B3 term insurance) from `briefs.md`, one feed post each. Six fresh makers on the same model and renderer: three with the skill (mode B), three without any skill. Three blind judges on the same model: an art director, a creative director and an ordinary viewer.

| Brief | With the skill | Without | Picks (with–without) |
|---|---|---|---|
| B1 bakery | Loaf sliced into hours, the 11 am slice gone | Clock whose 5–11 wedge is a crust | 1–2 |
| B2 bike-taxi | "Reached office. Coffee still too hot." | Yellow route weaving through traffic | 2–1 |
| B3 insurance | Height chart where each mark is an excuse | Checklist with "term insurance" pushed 14 weeks | 2–1 |

**Total picks: 5 with the skill, 4 without.** Mean scores, with vs without: idea 8.0 vs 7.0, craft 7.6 vs 8.0, clarity 6.7 vs 8.7, brand 7.0 vs 7.0.

What it says: the skill produced more original ideas (judges called the alternatives "the usual picture for this category"), but they took longer to read. The fix in 1.1.0: mode B now ends with an independent two-second test.

Limits: three briefs, agent judges on the same model as the makers, makers skipped parts of mode B to save time. Not proof; a direction. Run it again with real people as judges.

The run also found a false alarm: `concept_check.py` called two good ideas WORN because they shared an audience (parents, office workers) with unrelated ads. WORN now needs two matches at 0.6 or above.

## Run 2, 18 Dec 2026: regression set, v1.2 depths
Four regression briefs (008 scooter, 013 mattress, 039 jollof seasoning, 066 craft beer). Eight fresh makers on the same model with the same 40-call budget; the skill chose its own depth (Fast on all four). One agent judged blind in three roles (art director, creative director, viewer); that is one evaluator's three views, not an independent panel.

| Brief | Picks (with–without) | Note |
|---|---|---|
| 008 scooter, Jakarta | 2–1 | "One day's petrol money lasts ten days" receipt, in Bahasa |
| 013 mattress, USA | 0–3 | the skill's maker skipped concept_check; its sprawling figure read as a blob |
| 039 jollof, Lagos | 3–0 | the only maker that ran concept_check and the reference search; "Save me the bottom pot" |
| 066 craft beer, Melbourne | 1–2 | close; the viewer preferred the skill's version |

**Total 6–6.** Mean scores with vs without: idea 7.5 vs 7.1, craft 7.0 vs 7.2, clarity 6.9 vs 7.3, brand 6.4 vs 6.4.

**Cost:** tokens 394,755 vs 339,110 (+16%), tool calls 38 vs 16, time 517 s vs 186 s. Most of the extra is render-and-validate loops; the validator caught real overlaps and clipped text each time.

What it says: across both runs the skill wins 11 picks to 10, gives better ideas and slightly weaker clarity, and costs more. It wins when its makers use the idea check and loses when Fast skips it. Change in 1.2.0: Fast now always runs `concept_check.py` and the two-second test.

## Photoshop, 18 Dec 2026
`ps_plan.py` was run step by step in Photoshop 2027 (Windows) through photoshop-mcp:
- Built a new 1080×1350 document with a locked background layer, two smart-object image layers and live text layers, all named as planned. The user's seven open documents were not touched.
- The plan's check found a placed image at 549 px tall against a 560 px box (placed images keep their own size), so the guide now says to scale it.
- Missing fonts (Young Serif, Nanum Pen Script) made Photoshop fall back to a default face and drop the colour and text box. `ps_plan.py --fonts` now stops before any layer is made, and `--font-map` substitutes. With an installed font the colour and wrapping were correct.
- A text box's y is its first baseline; the plan now uses that.
Not tested: Photoshop on macOS, the export recipes and the `revise` path inside Photoshop.

## Run 3: v1.3 vs v1.2 vs no skill (regression briefs 008, 013, 039, 066)

Same model makes each arm. v1.2 and no-skill outputs come from run 2; v1.3 was made fresh. Three independent blind judges each saw shuffled three-way sheets with no key: a creative director and an art director on a different model from the makers, and an audience reader on a small model. Twelve votes in all.

| | v1.3 | v1.2 | no skill |
|---|---|---|---|
| Picks (of 12) | **7** | 2 | 3 |
| Idea | 6.8 | 6.8 | 7.0 |
| Craft | 6.9 | 6.2 | 6.9 |
| Clarity | **7.8** | 6.5 | 6.8 |
| Brand | 7.1 | 6.6 | 6.6 |
| Subagent tokens | 360,493 | 394,755 | 339,110 |
| Tool calls | 41 | 38 | 16 |
| Seconds | 358 | 517 | 186 |

- **Token overhead** over no skill went from 55.6k to 21.4k, 62% less. **Time overhead** went from 331 s to 172 s, 48% less.
- **Tool calls did not fall.** Every maker now runs the mandatory concept check, design check and two-second test.
- **Clarity** is the gain: makers fix what check.py names, and an outsider reads the thumbnail before the gate passes.
- **Idea scores are flat** against no skill. The reader preferred the no-skill ads on 013 and 039.
- **Limits:** only four briefs, all judged by models. No human judges yet.
