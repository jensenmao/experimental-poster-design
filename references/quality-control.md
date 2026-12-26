# Production Visual QA & Output Specifications

Never judge a poster solely from HTML/SVG source code. Always inspect the
**actual rendered image** whenever a browser or screenshot tool is available.

### One-Command Dual-View Render Helper
Use the bundled helper script to generate **both** a high-res full-size render
(`preview_full.png`) and a real 260px phone-scale thumbnail
(`preview_thumb.png`) in one step, then open **both** images with `read_file`:

```bash
python3 scripts/render_poster.py /path/to/index.html --width 800 --height 1200 --scale 2
```

- Match `--width` and `--height` to the poster's aspect ratio (e.g., `800×1200`
  for `2:3`, `900×1200` for `3:4`, `800×1132` for `A3`).
- Keep the poster flush in the viewport (or add a `?clean` / print rule without
  extra page margins/toolbars) so the exported PNG captures the exact poster
  frame cleanly.

---

## 1. Three-View Visual Inspection
Inspect the rendered poster from three distinct lenses:
1. **Full-Size View (100%–150%)**: Check typography craft, optical alignment,
   clipping seams, image quality, and surface materiality.
2. **Thumbnail View (Mobile / Feed Card Scale, ~200–300px wide)**: Shrink the
   poster mentally or visually—does the **primary focal point** and **subject
   identity** still hit within 0.5 seconds? If it turns into unreadable visual
   mush at small scale, strengthen hierarchy and simplify.
3. **Information View**: Scan strictly as an attendee—can you immediately read
   Level 1 (what/who) and Level 2 (when/where) without squinting or guessing?

## 2. Production QA Checklist (8 Mandatory Checks)
Before delivering, verify every item on the rendered artifact:
- [ ] **No Accidental Cropping**: Every required character in Level 1 & Level 2
      is intact (intentional edge-bleed never sacrifices recognizability).
- [ ] **No Unintended Text Overlap**: No colliding glyphs, crashing lines, or
      unreadable overlaps with busy photo regions.
- [ ] **No SVG Overflow / Seam Glitches**: Clean `viewBox` clipping, zero
      stray pixel slivers peeking across mask/panel seams.
- [ ] **Thumbnail Legibility**: Main visual hook and title hold up clearly at
      phone-thumbnail size.
- [ ] **Sufficient Contrast**: All Level 1 & Level 2 text passes clear visual
      contrast against its immediate background.
- [ ] **Fonts Actually Loaded**: Confirm Google Fonts / specified CJK & Latin
      typefaces rendered properly—no silent fallback to default serif/Arial.
- [ ] **Zero Unjustified Clutter**: Every element serves the visual thesis; no
      invented copy, fake metadata, redundant tiny corner repeats of the main
      title, or filler corner dashes/ticks.
- [ ] **Proportion & Assets Intact**: Exported dimensions preserve the exact
      canvas aspect ratio, and all embedded images/resources load cleanly (no
      broken paths or missing CORS assets).

---

## 3. Output Specifications
Deliver **only the formats appropriate to the user's request** (do not force
unwanted extra files on every simple request):

- **HTML (Default Editable Source)**: Self-contained `.html` with clean inline
  `<svg>` / CSS / `<canvas>`, explicit aspect ratio (`2:3`, `3:4`, `A3`
  `1:1.414`, or user-specified), and optional print/export CSS (`@page`).
- **SVG (Vector Output, when requested)**: Clean standalone `.svg` with explicit
  `viewBox`, `width`, `height`, and documented font dependencies (or embedded
  base64 images if raster assets are used).
- **PNG (Preview / Share Output, when requested)**: High-resolution raster
  export (e.g., `1600×2400` or `1800×2400` at 2x/3x scale, or `300 DPI`
  equivalent for print—e.g., A3 ≈ `3508×4961` px) preserving exact aspect
  ratio and verified font rendering.
