# Poster Case Studies & Failure-Mode Anti-Examples

Use these concrete breakdowns to calibrate **design judgment**—what makes a
poster genuinely hit vs. what silently ruins it.

---

## Strong Concept-Driven Breakdowns

### Case 1: Physical Metaphor + Organic Info Integration (`snowy` Tour Poster)
- **Central Tension**: Quiet winter stillness vs. the looming weight of an indie
  band's name.
- **Visual Metaphor**: Giant typography physically **half-buried under a rising
  snowdrift** beneath a deep nocturnal snowfall.
- **Why It Works**:
  - Instant 0.5-second visual wit—zero explanation needed.
  - Bold proportion: 65% dark depth-of-field night sky vs. 35% clean bright
    snowbank creates unmistakable thumbnail readability.
  - Level 2 tour dates (`5.12 杭州`, `5.13 上海`, `5.16 北京`) rest organically
    along the rolling contour of the snowline like footsteps—zero footer bar,
    zero chart callout lines.

### Case 2: Type-as-Architecture + Mathematical Tension (`snowy!` Gig Poster)
- **Central Tension**: Explosive live exclamation colliding with hypnotic sonic
  waves.
- **Visual Metaphor**: Tilted `sno / wy` display blocks locking into concentric
  acoustic target rings, with a monumental vermilion `!` landing dead-center in
  the bullseye and inverting the letterforms across the ring boundary.
- **Why It Works**:
  - Typography and geometry are **one indivisible structure** (Paula Scher +
    Müller-Brockmann thinking).
  - Extreme figure-ground inversion (`wy` flipping dark/light across the ring)
    holds up brilliantly even at 200px thumbnail scale.

### Case 3: Full-Bleed Image Respect + Atmospheric Typography
- **Central Tension**: Fleeting urban light streaks vs. permanent typographic
  anchor.
- **Visual Metaphor**: Keeping a moody, motion-blurred night photograph intact
  full-bleed, letting high-contrast serif/grotesque typography ride the photo's
  actual dark negative space and echo the angle of its light rays.
- **Why It Works**:
  - Respects the image's native light, motion, and emotional space instead of
    chopping it into arbitrary decorative strips.

---

## Real Failure Modes to Catch in QA (Anti-Examples)

### Failure 1: The Infographic / PPT Timeline Trap
- **Symptom**: Drawing 3 generic vertical gradient stripes behind a centered
  horizontal wordmark, plus a glowing diagonal line with circular dots and
  hairline callout stems pointing to dates/cities.
- **Diagnosis**: Over-engineered diagram thinking; reads like a corporate slide
  deck rather than a cultural poster.
- **Fix**: Replace diagram lines with a real visual metaphor and integrate
  Level 2 info directly into the poster's surface or typographic grid.

### Failure 2: The Bolted-On Footer Bar
- **Symptom**: Designing a daring upper 85%, then lazily tacking a solid black
  horizontal bar onto the bottom edge (`date left | venue right`) with a thin
  white divider above it.
- **Diagnosis**: Visually amputates the essential information from the poster's
  own world.
- **Fix**: Integrate Level 2 info along an existing curve, diagonal axis,
  architectural margin, or clean negative-space pocket inside the composition.

### Failure 3: Hand-Drawn Raw SVG `<path>` Lettering & Cartoon Clip-Art
- **Symptom**: Hand-coding full multi-letter words (e.g., `hackmeld`) out of
  raw `<rect>`/`<path>` coordinates and adding literal cartoon blood/lava drips.
- **Diagnosis**: Unbalanced amateur stroke widths and cheap literal puns.
- **Fix**: Always load real high-craft display fonts and express concepts via
  cropping, optical masks, geometry, and composition.

### Failure 4: Blind-Guessed Per-Letter `x` Coordinates
- **Symptom**: Splitting a giant word into separate `<text x="...">` elements
  with guessed offsets—causing wide glyphs (`w`, `m`) to crash into neighbors
  and chopping the final letter off the right edge.
- **Fix**: Use single `<text>` + `<tspan>` or compute widths via JS `getBBox()`,
  and always catch overlaps during Rendered Visual QA.

### Failure 5: Copy Pollution & Medium Mismatch
- **Symptom**: Inventing fake dates/venues/barcodes/slogans not in the prompt,
  printing literal genre labels ("独立摇滚"), or forcing heavy silkscreen ink
  bleed onto a crisp contemporary hackathon poster.
- **Fix**: Enforce `Brief ≠ Copy` strictly and match surface materiality to the
  subject's native medium.
