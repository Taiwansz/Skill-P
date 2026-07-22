---
name: generate-presentation-visuals
description: Art-direct, generate, edit, and validate raster visuals for slide decks, including cover concepts, hero images, textures, diagrams, cutouts, and visual variants. Use when a presentation needs original imagery, a visual direction must be approved, or existing images require controlled edits for slide composition.
---

# Generate Presentation Visuals

Create visuals for known slide slots rather than generating generic art first.

## Workflow

1. Identify the slide, aspect ratio, crop, text-safe area, and visual job.
2. Extract the deck palette, shape language, image style, and mood.
3. Decide whether to generate, edit, composite, or source an official asset.
4. Produce distinct alternatives when art direction is unresolved.
5. Inspect text accuracy, brand fidelity, crop safety, and unwanted artifacts.
6. Iterate with one targeted change at a time.
7. Save the selected project-bound asset beside the deck source.

## Cover concepts

When the user wants to approve direction before the full deck:

- generate three compositionally distinct covers;
- keep title copy identical across variants;
- vary structure, not merely color;
- show each proposal at the final slide ratio;
- wait for selection before propagating the system.

## Brand safety

- Do not ask the image model to redraw a logo; insert the official logo separately.
- Preserve supplied products, people, buildings, and marks when they are edit invariants.
- Distinguish exact brand tokens from inferred stylistic choices.
- Avoid invented slogans or claims.

## Slide integration

Prefer keeping titles and body copy as editable slide text. Bake text into an image only for a deliberate visual preview or when the user explicitly requests it.

Read [prompt patterns](references/prompt-patterns.md) when preparing generation briefs.
