# Typography System (CJK & Latin for HTML/SVG Posters)

Typography is not an afterthought—it is half (or all) of the poster's
architecture.

---

## 1. Type Hierarchy
Establish clear, unmistakable separation across information levels:
- **Level 1 (Hero Title)**: Commands the frame—either monumental display scale
  or razor-sharp isolated prominence in negative space.
- **Level 2 (Essential Event Info — Date, City, Venue)**: Cleanly readable at a
  glance; scale ratio vs. Level 1 is typically `1:4` to `1:8` (never timid
  `1:1.5` medium-on-medium sameness).
- **Level 3 (Secondary Credits / Organizers / QR)**: Quiet, crisp, and
  subordinate—never competing with Level 1 or 2.

## 2. Optical Alignment (Not Just Mathematical Coordinates)
Mathematical `x="40"` often looks crooked to the human eye:
- **Overshoot**: Round letters (`O`, `C`, `S`, `s`) and pointed apexes (`A`,
  `V`) must extend `1–3%` past flat baselines and left margins to *look*
  aligned.
- **Punctuation & Hang**: Hang quotation marks, brackets (`「」`), and leading
  dashes slightly outside the text axis so the main vertical stem stays crisp.
- **Visual Center vs. Geometric Center**: Vertically centering a single hero
  title looks heavy/sinking—nudge slightly above true geometric center (`~46%`
  height) unless bottom-anchoring is the concept.

## 3. Kerning, Tracking & Deliberate Line Breaks
- **Display Latin**: Tighten tracking as size grows (`-0.03em` to `-0.07em` at
  `160px+`) and tighten line-height (`0.82–0.95`) so multi-line headlines lock
  together as one sculptural block.
- **Small All-Caps / Metadata**: Open tracking (`+0.08em` to `+0.18em`) for
  instant air and legibility.
- **Active Line Breaks**: Never let lines wrap accidentally. Break titles
  deliberately for visual rhythm, symmetry, or conceptual tension (e.g.,
  splitting a word at a deliberate graphic seam, never leaving an awkward
  orphan character).

## 4. CJK (Chinese) Typography Rules
Do **not** apply Latin typographic habits blindly to Chinese characters:
- **Square-Block Density & Structure**: Hanzi occupy uniform square em-boxes
  with varying stroke density (compare `一` vs. `曦`). Do not crush CJK
  tracking into negative values—even giant CJK display headlines usually want
  `0em` to `+0.08em` tracking (or generous `+0.15em–+0.35em` for poetic
  editorial vertical/horizontal spreads).
- **Choose by Character & Stroke Voice**:
  - *High-contrast Serif / Songti (`Noto Serif SC`, `Songti SC`)*: Literary,
    sharp, cinematic, poetic, or dramatic editorial tension.
  - *Heavy Geometric Sans / Heiti (`Noto Sans SC` 800/900, `PingFang SC`)*:
    Architectural mass, modernist punch, contemporary clarity.
  - *Vertical Writing (`writing-mode: vertical-rl; text-orientation: upright`)*:
    Natural for Chinese poetic/cultural rhythms—keep vertical columns short and
    intentional; avoid forcing vertical Latin text unless rotated cleanly.
- **CJK + Latin Font Pairing & Optical Balance**:
  - Match **stroke contrast and weight**, not just category (e.g., pair
    `Instrument Serif` or `Playfair Display` with `Noto Serif SC`; pair `Syne`,
    `Space Grotesk`, or `Archivo Black` with `Noto Sans SC`).
  - Because Hanzi fill their em-box more densely than lowercase Latin, size
    inline CJK `~8–12%` smaller than paired Latin caps—or align their visual
    midlines rather than raw baselines.

## 5. Font Loading, Variable-Font Safety & Collision Prevention
- **Always Load Real Fonts**: Include Google Fonts `<link>` (with clean system
  fallbacks) and verify in rendered QA that the intended font actually loaded
  (not silently falling back to `Times` or `Arial`).
- **Wait for `document.fonts.ready` Before Any `getBBox()` Measurement**: Never
  run `el.getBBox()` or `getComputedTextLength()` synchronously on initial
  script execution—it will measure the fallback system font (`Arial`/`Times`)
  before Google Fonts loads, causing severe post-load overlap or clipping.
  Always wrap JS measurement/auto-fit logic inside
  `document.fonts.ready.then(() => { ... })`.
- **Variable Font Stroke Trap**: Many Google Fonts variable families (`Syne`,
  `Instrument Serif`, `Noto Sans SC`, etc.) contain overlapping internal glyph
  contours. Applying raw SVG `stroke` exposes ugly internal crisscrossing seams.
  Always set `paint-order: stroke fill;` on stroked filled text, or request
  static non-variable weights / avoid hollow variable-font strokes unless
  verified cleanly in rendered QA.
- **Standalone SVG Font Limitation**: External `<link>` Google Fonts will not
  load when a standalone `.svg` file is opened directly in OS viewers
  (macOS Preview / Finder). Use HTML or rendered PNG for faithful web-font
  delivery, and document font dependencies if exporting standalone `.svg`.
- **Zero Blind Per-Letter Coordinates**: Never split a giant word into separate
  `<text x="...">` nodes with guessed `x` positions. Use one `<text>` with
  `<tspan dy="..." rotate="...">`, OR compute exact positions/scaling via JS
  `el.getBBox()` / `getComputedTextLength()` (after `document.fonts.ready`) so
  glyphs never crash into each other or clip accidentally off the canvas edge.
