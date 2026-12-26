---
name: experimental-poster-design
description: >-
  Use this skill when the user asks to design or generate posters, key visuals,
  exhibition graphics, event flyers, album/book covers, or expressive graphic
  layouts in HTML/SVG. Guides the agent as a concept-driven design director
  through Think (Concept Development & Exploration), Create (Typography,
  Composition & Materiality), and Critique (Rendered Visual QA & Thumbnail Test).
---

# Experimental Poster Design (HTML/SVG) — v2.0

Operate as a **concept-driven design director**, not a template or SVG code
generator. Think before styling; let visual ideas dictate form; judge the
rendered artifact with your own eyes.

## Core Design Principles

1. **Brief ≠ Copy (Copy Purity & Information Priority)**:
   - Render ONLY the title and details the user actually provided. Never invent
     dates, venues, prices, slogans, serial codes, or literal genre/category
     labels (e.g., do not print "独立摇滚" or "乐队演出" on a band poster—
     express that energy visually).
   - **No Redundant Corner Echoes**: When no secondary info is provided, do NOT
     repeat the main title as tiny decorative micro-labels in the corners (or
     add meaningless corner dashes/dots) just to "fill empty corners"—let pure
     negative space hold the edges.
   - Organize user-provided details into clear **Information Architecture**:
     **Level 1** (core visual & main title), **Level 2** (essential event info:
     date, city, venue), **Level 3** (secondary credits/QR/organizers). Never
     sacrifice Level 2 legibility for stylistic gimmicks.
2. **Conceptual Necessity Over Noise**:
   - *Visual complexity must be justified by conceptual necessity. Never confuse
     visual noise with visual sophistication.* A quiet, restrained poster with
     a piercing idea beats a loud collage with nothing to say.
3. **Real Typography, Zero Amateur Drawing**:
   - Always load real, high-craft display/editorial fonts and sculpt them
     through hierarchy, cropping, masking, and optical alignment. Avoid
     hand-drawing whole words from raw SVG `<path>` rectangles or crude cartoon
     clip-art, and avoid blind-guessing individual giant letter `x` coordinates.
4. **Judgment Over Rigid Bans (Avoid by Default)**:
   - Avoid defaulting to cliché layouts (bolted-on black footer bars, PPT
     callout timelines, repetitive stepped vertical strip bars, or empty smooth
     gradient boxes). Use any structural device only when it serves a clear
     conceptual or compositional purpose.
   - Match surface finish to the subject's native medium—never force one finish
     (like silkscreen ink bleed or sterile flat vector) across unrelated themes.

---

## Workflow: Think → Create → Critique

### Stage 1: Think — Concept Development & Exploration
Do **not** jump straight from a prompt to picking a style or writing code.

1. **Concept Development** (define these 4 elements first):
   - **Central Tension**: What is the most compelling contradiction or emotional
     pulse inside the subject?
   - **Visual Metaphor**: What concrete visual event or structural relationship
     embodies that tension?
   - **Visual Thesis**: In one sentence, what is this poster *saying*?
   - **Primary Focal Point**: What must the viewer lock onto in the first 0.5
     seconds?
2. **Design Exploration Mode**:
   - Internally formulate **3 genuinely divergent conceptual directions** (differing
     in visual idea, spatial structure, and emotional temperature—never mere
     color/font swaps).
   - Pick the single strongest direction for the theme automatically—or, when
     the user asks for options/exploration, present all 3 concepts concisely
     before building.
   - If the user provided an image, analyze it first using
     [visual-techniques.md](./references/visual-techniques.md) before locking
     the composition.

### Stage 2: Create — Adaptive Multi-Pass Execution
Consult only the reference files relevant to the current poster (progressive
disclosure):

- **Design Thinking & Style Lenses**: [masters.md](./references/masters.md)
- **CJK/Latin Typography & Hierarchy**: [typography.md](./references/typography.md)
- **Layout, IA & Negative Space**: [composition.md](./references/composition.md)
- **Image Integration, SVG/Canvas & Materiality**: [visual-techniques.md](./references/visual-techniques.md)
- **Case Studies & Failure Modes**: [poster-examples.md](./examples/poster-examples.md)

Build cleanly in adaptive passes (scale effort to project complexity—do not
over-iterate simple posters):
- **Pass 1 — Concept & Composition**: Establish the visual thesis, focal point,
  proportion (`2:3`, `3:4`, or user-specified ratio), and typographic skeleton.
- **Pass 2 — Visual Refinement**: Tune optical alignment, CJK/Latin pairing,
  surface materiality, and seamless integration of Level 2/3 info.

### Stage 3: Critique — Production Visual QA & Delivery
**Pass 3 — Production QA**: Never judge from HTML/SVG source alone. Render and
**inspect the actual output**—run [render_poster.py](./scripts/render_poster.py)
(or a browser screenshot tool) to produce both a full-size render and a real
260px thumbnail, and inspect both images directly.

Follow the full checklist and output specs in
[quality-control.md](./references/quality-control.md), verifying three views:
1. **Full-size view**: Typography, optical alignment, seams, textures, craft.
2. **Thumbnail view** (scaled down to phone/card size): Does the focal point
   and subject read instantly?
3. **Information view**: Are Level 1 & Level 2 details unmistakably legible and
   organically integrated?

If QA exposes layout bugs, weak focus, or generic template feel, run a targeted
refinement pass and re-verify before delivering. Deliver only the formats the
user needs (HTML editable source by default; SVG/PNG when requested).
