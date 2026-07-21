---
name: apple-keynote-ppt-creator
description: >-
  Creates ultra-high-end, Apple Keynote and Bento Grid style presentations (.pptx and interactive HTML5 slide decks). Use when the user asks to make, generate, design, or update a presentation, PPT, slide deck, Keynote, or report.
---

# Apple Keynote & High-Tech Presentation Creator

## Overview
This skill provides instructions and automation scripts for generating world-class, Apple Keynote-inspired presentations. It produces a **double deliverable**:
1. **Microsoft PowerPoint File (`.pptx`)**: Built using `python-pptx`, formatted with a 16:9 widescreen layout, dark titanium Bento Box shapes, and embedded image assets.
2. **Interactive HTML5 Slide Deck (`.html`)**: A web-based presentation featuring Apple Intelligence particle canvas animation, frosted glassmorphism cards, zero bullet points, and fluid keyboard navigation.

---

## Design Principles (The Apple Keynote Rules)

### 1. The No-Bullets Rule
Apple Keynotes never use dense bullet points. Replace bullets with:
- **Bento Grid Cards** (`border-radius: 28px` / `32px`).
- **Feature Pill Badges** (`border-radius: 20px`, translucent pill tags).
- **High-Impact Stat Blocks** (Giant bold numbers + 2-3 word label).

### 2. Highrise Display Typography
- Primary Titles: `San Francisco Display` / `Microsoft YaHei` (Bold, 30pt - 44pt, text gradient fill from `#FFFFFF` to `#A1A1A6`).
- Section Tags: Neon green (`#30d158`) or cyan (`#5ac8fa`) uppercase category headers.

### 3. Dark OLED Theme & Glassmorphism
- Background: Pitch OLED Black (`#000000` / `RGBColor(0,0,0)`).
- Card Fill: Dark Titanium (`RGBColor(18,18,22)` / `rgba(22,22,26,0.75)`).
- Hairline Border: Thin silver border (`RGBColor(50,50,60)` / `1px solid rgba(255,255,255,0.12)`).

---

## Workflow Instructions

### Step 1: Content Extraction & Inspection
1. Read source documents (`.docx`, `.xlsx`, `.md`, `.txt`).
2. Inspect any image assets in the workspace (`pic/`, `images/`) using Python scripts (e.g. PIL for resolution and COM/OCR for labels if needed).
3. Synthesize the content into a **10-Slide Outline**:
   - **Slide 1**: Hero Cover & Key Metrics Bento
   - **Slide 2**: Paradigm Shift (Legacy vs. New Approach Bento Grid)
   - **Slide 3**: 3-Tier Layered Architecture Grid
   - **Slide 4**: Hardware/Robot Asset Showcase
   - **Slide 5**: Software Architecture Brain Overview
   - **Slides 6-9**: Core Subsystems (2 subsystems per slide in Bento Cards)
   - **Slide 10**: Vision & Strategic Conclusion

### Step 2: Generate Editable PPTX Presentation
Write and execute a Python script using `python-pptx`:
```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
prs.save("Presentation_AppleEdition.pptx")
```

### Step 3: Generate Interactive HTML Slide Deck
Create a self-contained HTML5 file with embedded CSS and JS:
- Canvas animation for background ambient particle field.
- CSS Bento grid container (`display: grid; gap: 20px; border-radius: 28px`).
- Keynote pill navigation bar (`←`, `→`, slide counter, `[Fullscreen]`).

---

## Common Pitfalls to Avoid

- **Do NOT put long paragraphs in slides**: Break long text into single-line feature pills.
- **Do NOT use standard white backgrounds**: Default to Apple pitch black `#000000` with titanium cards.
- **Do NOT miss file locks**: On Windows, if a `.pptx` file is currently open in PowerPoint, save to a new filename (e.g., `_AppleEdition.pptx`) to prevent `PermissionError`.
