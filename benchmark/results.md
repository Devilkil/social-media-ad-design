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
