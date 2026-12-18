# Benchmark protocol: with the skill vs without

The question: does the skill make better ads than the same agent without it?

## Run
1. **Makers.** For each brief, two fresh agents with the same model. A uses the skill. B is told not to use any skill and gets only the brief and the same HTML-to-PNG renderer (`render.py`), so tooling is equal. Neither sees the other's work. Each makes one PNG and writes one line on its idea.
2. **Blind sheet.** `python3 benchmark/blind.py make <run folder>` puts each pair on a sheet in random left/right order and writes a sealed key.
3. **Judges.** At least three judges per pair who don't know which is which: fresh agents with only the sheet and the brief, and real people where possible (designers and members of the audience). Each picks the stronger ad and scores idea, craft, clarity in 2 seconds and brand fit from 1 to 10.
4. **Score.** `python3 benchmark/blind.py score <run folder>` opens the key and reports wins and mean scores per side.

## Rules
- Same brief text, model and time budget for both sides.
- Judges never see the maker's explanation, file names or scores.
- Report every result, including losses. Agent judges share the makers' model and may share their taste; people break the tie.
