---
name: qa-presentation
description: Inspect and validate presentation decks before delivery by rendering every slide and checking visual layout, typography, brand consistency, accessibility, content accuracy, editability, and file integrity. Use for final QA, slide review, presentation audits, or whenever a PPTX, PDF, or slide export must be verified rather than assumed correct.
---

# QA Presentation

Review the rendered artifact, not only the authoring code or slide object tree.

## Required evidence

Collect:

- one rendered image per slide;
- a deck-level montage for pacing and consistency;
- structural or layout diagnostics when the slide tool provides them;
- the final exported file reopened or reimported when possible.

## Review passes

1. **Deck flow:** narrative order, pacing, repetition, and section transitions.
2. **Full-size visual:** clipping, overlap, wrapping, alignment, crop, and contrast.
3. **Typography:** hierarchy, font substitutions, glyph problems, and minimum sizes.
4. **Content:** calculations, examples, labels, sources, chart values, and conclusions.
5. **Brand:** palette, geometry, image treatment, logo handling, and tone.
6. **Delivery:** editability, file opening, aspect ratio, unresolved placeholders, and notes.

Treat overlap warnings as defects until visually proven intentional.

## Severity

- **Blocker:** unreadable slide, broken file, wrong result, missing required content.
- **Major:** clipping, unintended overlap, weak contrast, misleading chart, severe inconsistency.
- **Minor:** small alignment drift, inconsistent punctuation, or nonessential polish issue.

Fix blockers and major issues before delivery. Record any accepted minor issues explicitly.

Read [QA checklist](references/qa-checklist.md) for the final gate.
