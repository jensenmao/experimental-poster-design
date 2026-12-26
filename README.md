# experimental-poster-design (v2.0)

An Agent Skill that turns an AI coding assistant into a **concept-driven poster
design director** for HTML/SVG posters, key visuals, event flyers, and covers—
moving past generic templates toward authored visual thinking, disciplined
typography, and rendered visual QA.

## What's New in v2.0

Built around three core design capabilities: **Think → Create → Critique**.

- **Think — Concept Development & Design Exploration Mode**: Derives *Central
  Tension → Visual Metaphor → Visual Thesis → Focal Point* before touching
  code, and supports internally exploring (or pitching) **3 genuinely divergent
  conceptual directions** rather than color/font swaps.
- **Design Thinking Over Style Templates**: `references/masters.md` focuses on
  *how* masters think (David Carson, Stefan Sagmeister, Paula Scher, Neville
  Brody, Tadanori Yokoo, Josef Müller-Brockmann, Saul Bass, Shigeo Fukuda, Ikko
  Tanaka, Kenya Hara) rather than surface-level cloning.
- **Full CJK & Latin Typography System**: Dedicated `references/typography.md`
  covering hierarchy, optical alignment, active line breaks, Hanzi stroke
  density, CJK+Latin pairing, and collision prevention.
- **Information Architecture & Image Analysis**: Explicit L1/L2/L3 information
  priority (`Brief ≠ Copy`) and a 6-dimension analysis protocol before
  integrating user-supplied photography.
- **Production Visual QA & Thumbnail Test**: 8-point rendered QA checklist +
  3-view inspection (**Full-size**, **Thumbnail**, **Information**) and clean
  output specs (HTML / SVG / PNG on demand).
- **10-Brief Regression Suite**: Built-in `examples/regression-briefs.md` to
  benchmark future iterations objectively across music, tech, art, books,
  commerce, and photo-embedded posters.

## Repository Structure

```text
experimental-poster-design/
├── SKILL.md                          # Core entry: principles & Think → Create → Critique workflow
├── README.md                         # Overview & installation
├── scripts/
│   └── render_poster.py              # Zero-dependency dual-view PNG renderer (full-size + 260px thumbnail)
├── references/
│   ├── masters.md                    # 10 masters: Design Thinking & visual grammar
│   ├── typography.md                 # CJK & Latin hierarchy, optical alignment, pairing, collision safety
│   ├── composition.md                # IA (L1/L2/L3), focal point, negative space, exploration mode
│   ├── visual-techniques.md          # 6-point image analysis, SVG/Canvas worlds, medium-authentic finish
│   └── quality-control.md            # 8-point Visual QA, Thumbnail Test, output specifications
└── examples/
    ├── poster-examples.md            # Concept-driven case studies & real failure-mode anti-examples
    └── regression-briefs.md          # 10 diverse regression briefs for systematic benchmarking
```

## Installation

### Antigravity (Global)
```bash
git clone https://github.com/jensenmao/experimental-poster-design.git \
  ~/.gemini/config/skills/experimental-poster-design
```

### Claude Code / Codex / Workspace Project
Clone into `.agents/skills/experimental-poster-design` (or
`~/.claude/skills/experimental-poster-design`).
