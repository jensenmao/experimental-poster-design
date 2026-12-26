# Visual Techniques: Image Integration, SVG/Canvas & Materiality

Choose visual techniques that serve the **visual thesis and native medium**—
never pile on filters or effects to fake sophistication.

---

## 1. User-Provided Image Analysis (Mandatory Before Laying Out a Photo)
When the user supplies an image, **analyze all 6 dimensions first** before
choosing how to integrate it:
1. **Subject Positioning**: Where is the visual center of gravity? Never cover
   faces or key focal details with heavy type unless intentional erasure is the
   concept.
2. **Light Direction**: Where are the highlights, shadows, and directional rays
   (e.g., diagonal light streaks, backlit glow)? Let typography echo or counter
   that real light flow.
3. **Dominant Colors**: Sample harmonious or high-tension accent inks directly
   from the image's actual palette.
4. **Negative Space**: Locate quiet dark or light zones where Level 1/Level 2
   type can sit cleanly with crisp contrast.
5. **Perspective & Motion**: Respect directional motion blur, vanishing lines,
   or horizon lines rather than fighting them with arbitrary geometry.
6. **Image Resolution & Aspect**: Match crop/framing to the photo's sharpness
   (`preserveAspectRatio="xMidYMid slice"`).

### Choosing the Image Strategy (Based on the Analysis)
- **Full-Bleed Cinematic Stage**: Best for moody photography, motion blur, or
  rich atmospheric images—preserve the full emotional field and weave
  expressive typography into its light/negative space.
- **Asymmetric Architectural Crop / Window**: Best when pairing a strong image
  with bold paper/monochrome negative space for editorial tension.
- **Letterform Mask (`<clipPath>` / `<mask>`)**: Best when the image has rich
  texture/color and the hero title itself becomes the window into that world.
- **Foreground/Midground Interleaving**: Layer subtle translucent tint/vignette
  bands or typographic elements interacting with the image's depth.
- **Self-Contained Image Embedding**: Never hardcode machine-local absolute
  paths (`/Users/.../photo.jpg`) inside `<image href="...">` or CSS `url(...)`,
  which break when shared or opened in strict browser contexts. Embed
  user-provided images as **base64 Data URIs** (for truly self-contained HTML)
  or copy them alongside `index.html` using a clean relative path (`./photo.jpg`).

## 2. Pure-Code Visual Worlds (When No Image Is Provided)
Avoid leaving large areas as dead-flat smooth gradients with scattered dots.
Build real visual substance through:
- **Sculptural Typography as Architecture**: Oversized cropped letterforms,
  figure-ground `<clipPath>` inversions, or kinetic rhythm.
- **Procedural SVG & HTML5 `<canvas>`**: Harmonic arcs, optical moiré,
  hand-cut multi-vertex `<polygon>` silhouettes (never crude cartoon clip-art),
  or layered `<canvas>` atmospheres (depth-of-field snow, mist corridors, soft
  light apertures, painterly washes).

## 3. Medium-Authentic Surface Finish
Let the subject choose its finish—never apply one finish globally:
- **Crisp Optical / Modernist Precision**: Ideal for hackathons, tech,
  architecture, Swiss modernism, and clean editorial—keep vectors razor-sharp,
  clean, and free of fake vintage ink bleed or paper noise.
- **Tactile Print & Physical Materiality**: Ideal for indie gigs, zines,
  poetry, exhibitions, and analog nostalgia—break sterile vector smoothness
  selectively using:
  - *True Overprint Chemistry*: `mix-blend-mode: multiply` across ink plates
    (with optional `0.8–1.5px` micro-registration offset).
  - *Subtle Ink-Roller Density*: Low-frequency `feTurbulence` masked softly
    into large solid ink areas (`0.15–0.28` variation) so fills breathe like real
    ink on uncoated stock.
  - *Micro Ink-Spread Edge*: Ultra-subtle `feDisplacementMap` (`scale="1.2–2.0"`)
    only when print softness fits—never heavy cartoonish wobble.
  - *Fine `<canvas>` Paper/Film Grain*: Per-pixel monochrome `<canvas>` grain
    (`mix-blend-mode: multiply`, low opacity) looks far sharper and more
    natural than coarse SVG `feTurbulence` noise alone.
