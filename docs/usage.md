# Usage

Describe the job in plain words. The skill starts on requests like "make an Instagram ad", "give me campaign ideas" or "critique this post".

You can also call it by name: `/social-media-ad-design` in Claude Code (`/social-media-ad-design:social-media-ad-design` if you installed the plugin), or `$social-media-ad-design` in Codex.

## What to tell it

- **Product and offer:** what it is, the price or date if there is one.
- **Audience:** who should stop scrolling.
- **Goal:** awareness, launch, sales, festival.
- **Formats:** feed, Story, Reel cover, landscape.
- **Your material:** logo, product photos, fonts, colours, and any words that must appear.

If something important is missing, it asks.

## Modes

| Mode | Use it for | What it does |
|---|---|---|
| Full assignment | Launches, campaigns, key visuals | All 11 steps and 6–10 concepts |
| Quick creative | One post | Light research and 3–4 concepts |
| Revision | Feedback or a new format | Recomposes the approved design |
| Research | References and competitor ads | A report with links and real counts |
| Critique | An ad that isn't working | A score, reasons and fixes |

It picks a mode from your request. Name one if you want to be sure.

## A typical campaign

1. **Brief:** "Launch campaign for a kokum sherbet from Devgad. Three posts and a Story. Here are the logo and a bottle photo."
2. **Choose a direction:** it shows a shortlist of three with reasons. Pick one, or ask for more.
3. **Design:** it builds the posts and shows the PNGs.
4. **Feedback:** "Make the headline bigger and lose the second line."
5. **Formats:** "Now the Story and a landscape version."

## What you get

```text
<brand>-<campaign>/
├── research/    brief, references, report
├── concepts/    directions with scores
├── designs/     editable HTML (or a link to the Figma or PSD file)
└── exports/     final PNGs
```

## Figma and Photoshop

Connect an MCP server for the tool, then say "build it in Figma" or "build it in Photoshop". You get named layers and live text. The skill doesn't include these servers.

## Search the reference library

Run these in the skill's folder. On Windows use `py` instead of `python3`.

```bash
python3 scripts/pin_search.py "coffee"
python3 scripts/pin_search.py "food" --engine E19
python3 scripts/pin_search.py --engines
```

## Check any ad

```bash
python3 scripts/render.py my-ad.html --format 1080x1350 --outdir exports
python3 scripts/design_validation.py exports/my-ad-1080x1350.png
python3 scripts/originality_check.py exports/my-ad-1080x1350.png --refs references/*.jpg
```

A pass means only that these checks passed. Look at the ad too.
