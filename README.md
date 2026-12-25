# experimental-poster-design

An Agent Skill for designing concept-driven, authored **HTML/SVG posters**, key visuals, event flyers, and covers—pushing AI agents past generic SaaS/Canva templates toward real graphic design craft.

## Highlights

- **Copy Purity (`Brief ≠ Copy`)**: Renders only the core title and user-provided details—no hallucinated dates, venues, barcodes, fake slogans, or literal genre labels.
- **Real Typography & Zero Amateur SVG Drawing**: Uses expressive display fonts (`Syne`, `Archivo Black`, `Instrument Serif`, `Bricolage Grotesque`, `Unbounded`, `Space Grotesk`, `Noto Serif SC`) sculpted via cropping, masking, layering, and figure-ground inversion.
- **Master Directions & Avant-Garde Style Presets**: Includes a curated reference library (`references/masters.md`) spanning 5 avant-garde presets (David Carson, Stefan Sagmeister, Paula Scher, Neville Brody, Tadanori Yokoo) and 5 classical/conceptual masters (Josef Müller-Brockmann, Saul Bass, Shigeo Fukuda, Ikko Tanaka, Kenya Hara).
- **Pure Code & Image-Embedded Modes**: Builds rich visual worlds in pure HTML/SVG + `<canvas>` when no image is provided, or embeds and fuses user-supplied photography/artwork directly into the layout.
- **2-Pass Art Director Loop**: Encourages rendering Draft 1, visually inspecting for layout flaws, and making one decisive creative upgrade before delivery.

## Structure

```text
experimental-poster-design/
├── SKILL.md               # Core workflow & non-negotiable craft rules
└── references/
    └── masters.md         # Avant-garde style presets & master taste anchors
```

## Installation

### Antigravity (Global)
```bash
git clone https://github.com/jensenmao/experimental-poster-design.git \
  ~/.gemini/config/skills/experimental-poster-design
```

### Claude Code / Codex / Workspace Project
Clone into `.agents/skills/experimental-poster-design` (or `~/.claude/skills/experimental-poster-design`).
