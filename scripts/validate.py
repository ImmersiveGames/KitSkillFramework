#!/usr/bin/env python3
"""Lightweight static consistency check; does not simulate Codex or Unity."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "framework-next-cut",
    "framework-evolve",
    "framework-closeout",
    "framework-architecture-review",
    "framework-improvement",
    "immersive-ecosystem",
    "immersive-framework-install",
    "immersive-framework-player",
)


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for name in SKILLS:
        path = root / "skills" / name / "SKILL.md"
        if not path.is_file():
            errors.append(f"missing skill: {path}")
            continue
        data = path.read_text(encoding="utf-8")
        match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", data, flags=re.S)
        if not match:
            errors.append(f"frontmatter missing: {name}")
            continue
        header = match.group(1)
        if not re.search(rf"(?m)^name:\s*{re.escape(name)}\s*$", header):
            errors.append(f"name mismatch: {name}")
        if not re.search(r"(?m)^description:\s*\S+", header):
            errors.append(f"description missing: {name}")
        if len(data.splitlines()) < 15:
            errors.append(f"skill unexpectedly short: {name}")
    for p in ("README.md", "AGENTS.md", "docs/ADR-001-KIT-INDEPENDENTE.md", "skills/framework-closeout/references/delivery-evidence.md"):
        if not (root / p).is_file():
            errors.append(f"missing document: {p}")
    documents = [root / "README.md", root / "AGENTS.md", *sorted((root / "docs").rglob("*.md"))]
    documents.extend(sorted((root / "skills").rglob("*.md")))
    for document in documents:
        if not document.is_file():
            continue
        data = document.read_text(encoding="utf-8")
        for href in re.findall(r"\]\(([^\s)]+)\)", data):
            address = href.split("#", 1)[0]
            if address and "://" not in address and not (document.parent / address).exists():
                errors.append(f"broken local reference in {document.relative_to(root)}: {href}")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1
    print(f"PASS: {len(SKILLS)} skills and local Markdown references checked (static checks only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
