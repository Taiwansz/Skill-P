---
name: extract-brand-system
description: Inspect websites, brand manuals, templates, source decks, logos, fonts, imagery, and screenshots to derive a presentation-ready brand system. Use when a deck must match a company identity, when visual rules are incomplete, or when exact colors, typography, shape language, and image treatment need to be documented before design.
---

# Extract Brand System

Turn references into concrete design decisions and record evidence for each exact claim.

## Source priority

1. Supplied brand manual or official template.
2. Official asset library and font files.
3. Current official website and its stylesheets.
4. Recent official publications and presentations.
5. Inference from screenshots, clearly labeled as inference.

## Audit

Capture:

- primary, secondary, support, success, warning, and neutral colors;
- font family names, available weights, fallbacks, and embedding constraints;
- logo variants, exclusion zones, and allowed backgrounds;
- recurring geometry, corner treatment, masks, rules, and motion cues;
- photography or illustration style;
- density, whitespace, hierarchy, and tone;
- patterns to avoid.

Do not infer a hex value from a compressed screenshot when CSS, SVG, or a brand file is available.

## Output

Produce a concise presentation system with tokens, usage rules, and source notes. Separate:

- **verified:** directly supported by an official source;
- **adapted:** translated from another medium into slides;
- **inferred:** a defensible design choice without an explicit rule.

Read [brand audit template](references/brand-audit-template.md) for the recommended structure.
