---
name: build-presentations
description: Build or revise professional slide decks and presentation files with coherent storytelling, brand-consistent layouts, editable elements, and render-based quality assurance. Use for PowerPoint, PPTX, Google Slides-targeted decks, pitch decks, training decks, executive presentations, or any request to create, redesign, or substantially edit slides.
---

# Build Presentations

Create the deck as a communication artifact, not a stack of decorated pages.

## Workflow

1. Define the audience, communication job, desired outcome, and constraints.
2. Inspect any template, source deck, brand guide, logo, fonts, and visual references before designing.
3. Invoke `$extract-brand-system` when the brand must be inferred from references.
4. Invoke `$plan-deck-narrative` before authoring when the slide sequence is not already fixed.
5. Choose one visual system: palette, type scale, spacing, shapes, image treatment, code/table styles, and page markers.
6. Build the deck with the most editable, deterministic slide-generation surface available.
7. Invoke `$generate-presentation-visuals` only for visuals that materially improve the deck.
8. Render every slide and invoke `$qa-presentation` before delivery.

## Authoring rules

- Give each slide one narrative job and one dominant visual idea.
- Write takeaway titles that state the point instead of naming the topic.
- Keep the title slide minimal.
- Use at least 35 pt for slide titles, 24 pt for subheads, and 16 pt for body copy unless a supplied template establishes a stronger accessible scale.
- Shorten copy before reducing type size.
- Never allow a title designed for one line to wrap accidentally.
- Prefer a flat composition over repeated card grids, pills, tabs, or dashboard chrome.
- Use diagrams only when relationships or sequence are difficult to explain linearly.
- Create connectors before nodes so edges remain behind labels and shapes.
- Keep text, shapes, charts, and tables editable when the target format supports it.
- Do not generate logos. Use official supplied or sourced assets.
- Do not reuse one decorative image across multiple slides unless it is an intentional background.

## Visual system

Design four to six layout families, then vary their silhouette and emphasis:

- cover or section opener;
- claim plus visual evidence;
- worked example;
- comparison or decision;
- process or sequence;
- synthesis or action.

Use consistent margins and baseline spacing. Repeat brand DNA, not identical slide arrangements.

## Delivery gate

Do not deliver from the authoring view alone. Export a PPTX, render all slides to images, inspect them at full size, correct defects, and rerender. Read [deck standards](references/deck-standards.md) for the complete gate.
