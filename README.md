# AI Presentation Skills

A small, original collection of Codex-style skills for planning, designing, building, and reviewing professional presentations.

These packages reproduce the **workflow** behind strong decks without copying bundled or proprietary skill files. They are written to be useful with any agent that can read procedural Markdown, although the folder structure follows the Codex skill format.

## Included skills

| Skill | Purpose |
| --- | --- |
| `extract-brand-system` | Convert brand references into practical visual rules and tokens. |
| `plan-deck-narrative` | Turn a brief into a coherent slide-by-slide argument or learning journey. |
| `design-practice-first-training` | Create beginner training with more applications than theory. |
| `build-presentations` | Build polished, editable decks and enforce presentation standards. |
| `generate-presentation-visuals` | Art-direct covers and supporting visuals that fit the slide system. |
| `qa-presentation` | Render and inspect every slide before delivery. |

## Recommended workflow

```text
extract-brand-system
        |
        v
plan-deck-narrative
        |
        v
design-practice-first-training   (when the deck teaches)
        |
        v
build-presentations <- generate-presentation-visuals
        |
        v
qa-presentation
```

## Install in Codex

Copy the desired skill folders into your Codex skills directory:

```powershell
Copy-Item -Recurse .\skills\build-presentations "$env:CODEX_HOME\skills\"
```

If `CODEX_HOME` is not set, use `~/.codex/skills/`.

## Validate

```powershell
python .\scripts\validate_skills.py
```

The validator checks folder names, YAML frontmatter, required skill metadata, and agent interface files.

## Compatibility note

The skills are not Microsoft Copilot plugins by themselves. Their instructions can be adapted into a custom agent or orchestration layer, but the host must provide the actual slide, image-generation, browser, and file tools.

