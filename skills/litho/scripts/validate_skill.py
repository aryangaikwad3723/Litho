#!/usr/bin/env python3
"""Validate litho skill package for cross-host compatibility and link integrity."""

from __future__ import annotations

import re
import sys
from pathlib import Path


FORBIDDEN_CLAUDE_VARS = (
    "${CLAUDE_SESSION_ID}",
    "${CLAUDE_SKILL_DIR}",
    "${CLAUDE_PLUGIN_ROOT}",
    "${CLAUDE_PROJECT_DIR}",
    "$ARGUMENTS",
)

ALLOWED_FRONTMATTER_KEYS = {"name", "description", "metadata", "license", "allowed-tools"}


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        raise ValueError("Missing or malformed YAML frontmatter block")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.startswith((" ", "\t", "-")):
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            fields[key.strip()] = val.strip()
    return fields


def main() -> int:
    skill_dir = Path(__file__).resolve().parent.parent
    skill_md = skill_dir / "SKILL.md"
    errors: list[str] = []

    if not skill_md.is_file():
        print(f"FAIL: Missing {skill_md}", file=sys.stderr)
        return 1

    text = skill_md.read_text(encoding="utf-8")
    line_count = len(text.splitlines())
    if line_count > 220:
        errors.append(f"SKILL.md is {line_count} lines; keep <= 220 lines for cross-LLM attention discipline.")

    try:
        fm = parse_frontmatter(text)
    except ValueError as exc:
        errors.append(str(exc))
        fm = {}

    if fm.get("name") != skill_dir.name:
        errors.append(f"Frontmatter name '{fm.get('name')}' must match directory '{skill_dir.name}'.")
    if not fm.get("description"):
        errors.append("Frontmatter description is empty.")

    extra_keys = set(fm.keys()) - ALLOWED_FRONTMATTER_KEYS
    if extra_keys:
        errors.append(f"Non-portable frontmatter keys present: {sorted(extra_keys)}")

    # Check relative markdown links in SKILL.md
    for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        if link.startswith(("http://", "https://", "#")):
            continue
        target = (skill_dir / link).resolve()
        if not target.exists():
            errors.append(f"Broken relative link in SKILL.md: {link}")

    # Check executable / markdown files for Claude-only shell substitutions
    self_path = Path(__file__).resolve()
    for path in skill_dir.rglob("*"):
        if path.resolve() == self_path:
            continue
        if path.is_file() and path.suffix in {".md", ".py", ".sh", ".yaml", ".yml"}:
            content = path.read_text(encoding="utf-8")
            for token in FORBIDDEN_CLAUDE_VARS:
                if token in content:
                    errors.append(f"Host-locked token '{token}' found in {path.relative_to(skill_dir)}")

    # Check template integrity and companion files
    required_files = [
        "PORTABLE_PROMPT.md",
        "agents/openai.yaml",
        "templates/poster-base.html",
        "examples/specimen-keyart.html",
        "examples/specimen-swiss.html",
        "scripts/print_math.py",
        "scripts/render_poster.py",
        "scripts/test_poster_skill.py",
    ]
    for rel in required_files:
        if not (skill_dir / rel).is_file():
            errors.append(f"Missing required package file: {rel}")

    template_path = skill_dir / "templates/poster-base.html"
    if template_path.is_file():
        tpl = template_path.read_text(encoding="utf-8")
        for marker in ("layer-1-base", "layer-2-behind", "layer-2-subject-mask", "layer-2-front", "layer-3-grain", "press-marks"):
            if marker not in tpl:
                errors.append(f"templates/poster-base.html missing required layer/marker: {marker}")

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"PASS: {skill_dir.name} ({line_count} lines in SKILL.md, all links and cross-host checks clean)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
