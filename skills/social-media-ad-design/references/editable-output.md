# Editable output: Figma and Photoshop

Load in step 8 when the user wants layered files. The HTML render stays the master for review; the editable file must match it.

## 1. From render to layers
1. Render the approved HTML with `render.py`; it writes `<name>.layout.json` next to the PNG.
2. `py <SKILL>/scripts/layer_spec.py exports/x.layout.json --out designs/x.layers.json` lists every layer back to front with names, positions, fonts, sizes, colours, tracking and leading.
3. Build the file from the spec with the connected tool (below), then export it and compare it with the render side by side (`contact_sheet.py`). Fix any difference larger than a few pixels or any wrong font.

## 2. Naming and structure (both tools)
- One frame or document per format, named `<campaign> / <direction> / <format>`, e.g. `diwali / lamp-count / 1080x1350`.
- Layer names start with the role: `headline / …`, `body / …`, `cta / …`, `logo`, `product`, `image / …`, `lettering / …`.
- Group as: `copy`, `brand`, `product`, `background`. Lock the background.
- Text stays live text; never outline or rasterise it. Images go in as smart objects (Photoshop) or image fills in named frames (Figma), not flattened.
- Keep exact type values: size, weight, tracking in thousandths of an em, leading in pixels.
- Colours as styles or variables named by role (`ink`, `field`, `accent`), not raw hex scattered across layers.

## 3. Figma
- Load the figma-use skill before `use_figma`. Search existing components and styles in the client's file first; use their variables when they exist.
- Use auto layout only where the content will change (body copy, CTA); keep the art direction absolute.
- Place each format frame inside one section named after the campaign. Add a text note with the fonts, colours and image sources.

## 4. Photoshop
- `layer_spec.py … --script photoshop --out designs/x.jsx` writes a script that creates the document, live text layers and grey placeholders for images; run it with the Photoshop connection's script tool, then place the real images into the placeholders as smart objects.
- Check type sizes in the PSD itself (26 px minimum at 1080 wide): `design_validation.py` reads exports, not layers.
- Save the PSD and export PNGs per format; run `design_validation.py` on the exports.

## 5. Hand-off note
Write in the delivery: tool and file link or path, fonts (with licence status), colour values, image sources and rights, which layers change per execution, and anything that differs from the HTML master.
