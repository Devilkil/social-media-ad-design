# Changelog

Versions follow [Semantic Versioning](https://semver.org). A major version changes how you install or call the skill, a minor version adds something, and a patch fixes something.

## [1.1.0] - 2026-12-18

### Added
- `concept_check.py`: checks whether an idea is already common, by meaning, against 2,907 studied ads and the overused ideas for the category. Also flags directions in one set that are too alike.
- `slop_check.py`: flags generated-looking copy (elevate, "where X meets Y", lists of three adjectives, emoji) and styling (purple gradients, glassmorphism, rounded cards, default fonts).
- `brand_memory.py`: remembers each client's fixed rules, feedback, rejected ideas and approved work between jobs, and checks designs against them.
- `campaign_check.py`: checks that the pieces of a campaign share one system (type, logo, colours, margins, formats).
- `layer_spec.py`: turns a rendered design into named, editable layers for Figma, and a script for Photoshop.
- `pin_search.py --like`: search by meaning, not only keywords.
- Guides for ten aesthetic registers, cultural intelligence, an independent review panel of specialist agents, and editable Figma and Photoshop files.
- A photography route and type by register in the craft guides.
- A benchmark kit (`benchmark/`) for blind tests against work made without the skill.
- A token budget per mode in `SKILL.md`.

### Changed
- Premium minimal is no longer forced on every job: the skill chooses a register from the brand, audience and idea.

## [1.0.0] - 2026-12-16

First stable release.

### Added
- Installs as a Claude Code plugin, a Codex plugin, or with `npx skills`.
- An 11-step workflow with five modes, from quick post to full campaign.
- 13 design and strategy guides, including 29 idea engines and a map of overused ideas in 78 categories and festivals.
- A library of 2,907 studied references from Pinterest and Behance, as links and notes.
- 21 scripts for research, rendering, design checks and originality checks.
- A Photoshop build route next to HTML and Figma.
- Documentation, example ads, automatic tests and contribution guidelines.

### Changed
- References you add, your job log and extra feeds now live in `~/.social-media-ad-design/`, so updates don't erase them.

[1.1.0]: https://github.com/Devilkil/social-media-ad-design-skill/releases/tag/v1.1.0
[1.0.0]: https://github.com/Devilkil/social-media-ad-design-skill/releases/tag/v1.0.0
