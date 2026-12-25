---
name: experimental-poster-design
description: >-
  Use this skill when the user asks to design or generate posters, key visuals,
  exhibition graphics, event flyers, album/book covers, or expressive graphic
  layouts in HTML/SVG. Pushes past generic AI templates toward authored,
  concept-driven poster design tailored to the theme.
---

# Poster Design (HTML/SVG)

Design like an art director, not a template generator. Every poster needs
**one unforgettable visual idea** rooted in the subject—whether raw and loud,
witty and physical, crisp and modernist, or silent and atmospheric.

## Non-Negotiable Craft Rules

1. **Copy Purity (Brief ≠ Copy)**:
   - Render ONLY the core title and details the user actually provided.
   - Never invent dates, venues, prices, slogans, serial codes, or literal
     genre/category labels (e.g., never print "独立摇滚" or "乐队演出" on a
     band poster—express that energy visually).
   - When dates/venues *are* provided, weave them organically into the poster's
     own geometry or surface—never bolt on a black footer bar or PPT callout
     timeline (diagonal line + dots + stems).
2. **Real Typography, Zero Amateur SVG Drawing**:
   - Load expressive real fonts (e.g., Google Fonts like `Syne`, `Archivo Black`,
     `Instrument Serif`, `Bricolage Grotesque`, `Unbounded`, `Space Grotesk`,
     `Noto Serif SC`) and sculpt them with scale, cropping, masks, layering, and
     figure-ground inversion.
   - Never hand-draw whole words out of raw SVG `<path>`/`<rect>` blocks, and
     never draw crude literal clip-art (cartoon drips, flames, gears).
   - Never blind-guess separate `x` coordinates for giant individual letters—use
     a single `<text>`/`<tspan>` or measure with JS `getBBox()` so letters never
     collide or get chopped off.
3. **Real Visual Substance & Compositional Variety (No Cliché Layouts)**:
   - Let the subject's world *physically or structurally interact* with the
     type—buried, inverted, edge-cropped, diagonal, or immersed in atmosphere.
   - **Never Repeat Vertical Strip / Bar-Chart Layouts**: Do NOT default to
     chopping the canvas or photo into a row of stepped vertical rectangular
     strips/slabs. Choose fresh spatial geometry every time (e.g., full-bleed
     cinematic field, bold asymmetric crop, tilted typographic plane, single
     dramatic window/aperture, negative-space mask, or stark emptiness).
   - **If the user provides NO image**: Never leave large areas as empty smooth
     gradients with scattered dots. Either make the **typography itself
     monumental and sculptural**, OR craft a **rich, layered visual world** via
     SVG + `<canvas>`.
   - **If the user PROVIDES an image**: Respect the image's own mood and motion!
     Embed it (`<image preserveAspectRatio="xMidYMid slice">` or CSS) as a
     full-bleed cinematic stage, a bold asymmetric frame, a dramatic letterform
     mask, or an atmospheric tint/bleed—integrating typography with the photo's
     real light, direction, and negative space rather than mechanically slicing
     it into vertical rectangles.
4. **Medium-Authentic Finish**:
   - Let the theme choose the finish: tactile grain, ink overprint, or mist
     when physical/atmospheric fits; razor-sharp optical precision when clean or
     contemporary fits. Never force one style or filter on every theme.

## Workflow (2-Pass Art Director Loop)

1. **Concept**: Choose one sharp visual idea that hits in 0.5 seconds.
   Consult [masters.md](./references/masters.md) and pick **ONE** primary
   direction that best unlocks the theme—either an avant-garde style preset
   (David Carson, Stefan Sagmeister, Paula Scher, Neville Brody, Tadanori
   Yokoo) or a classical/conceptual master (Müller-Brockmann, Saul Bass,
   Fukuda, Ikko Tanaka, Kenya Hara).
2. **Draft 1**: Build a self-contained HTML/SVG (`2:3` or `3:4` canvas,
   `overflow: hidden`).
3. **Visual Critique & Push**: Whenever a browser/screenshot tool is available,
   render Draft 1 and **inspect it with your own eyes**. Fix any layout bugs
   (letter overlap, stray seam clipping, weak contrast), then ask brutally:
   *"Does this still look safe, generic, or empty?"* Make one decisive upgrade
   before delivering.
