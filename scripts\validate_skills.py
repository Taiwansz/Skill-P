#!/usr/bin/env python3
"""Lightweight validator for the skill packages in this repository."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9-]{1,63}$")


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    values: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"')
    return values


def validate_skill(path: Path) -> list[str]:
    errors: list[str] = []
    if not NAME_RE.fullmatch(path.name):
        errors.append(f"{path.name}: invalid folder name")

    skill_file = path / "SKILL.md"
    if not skill_file.exists():
        return errors + [f"{path.name}: missing SKILL.md"]

    meta = frontmatter(skill_file.read_text(encoding="utf-8"))
    if meta.get("name") != path.name:
        errors.append(f"{path.name}: frontmatter name must match folder")
    if len(meta.get("description", "")) < 40:
        errors.append(f"{path.name}: description is missing or too short")
    extra = set(meta) - {"name", "description"}
    if extra:
        errors.append(f"{path.name}: unsupported frontmatter keys: {sorted(extra)}")

    agent_file = path / "agents" / "openai.yaml"
    if not agent_file.exists():
        errors.append(f"{path.name}: missing agents/openai.yaml")
    else:
        agent_text = agent_file.read_text(encoding="utf-8")
        if f"${path.name}" not in agent_text:
            errors.append(f"{path.name}: default_prompt must mention ${path.name}")

    return errors


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("skills directory not found", file=sys.stderr)
        return 1
    errors: list[str] = []
    skill_paths = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    for skill_path in skill_paths:
        errors.extend(validate_skill(skill_path))
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Validated {len(skill_paths)} skills successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
