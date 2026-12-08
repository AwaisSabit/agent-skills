#!/usr/bin/env python3
"""Check every skill in this repo and exit non-zero on any failure.

Usage, from the repo root:

    python3 scripts/validate-skills.py

Checks, for each folder under skills/:

- SKILL.md exists and starts with a frontmatter block.
- Frontmatter has a name and a description.
- The name matches the folder name.
- The description says when to use the skill.
- The required sections are present: When to use, a workflow or steps
  section, a checklist, an example, and an anti-patterns section.
- No placeholder text anywhere in the file.
- Every relative link points at a file that exists.
"""

import re
import sys
from pathlib import Path

PLACEHOLDERS = ("TODO", "TBD", "FIXME", "lorem", "xxx")

# Each entry: (label, words that may appear in a heading, lower case).
REQUIRED_SECTIONS = (
    ("When to use", ("when to use",)),
    ("Workflow or steps", ("workflow", "steps", "method", "process")),
    ("Checklist", ("checklist",)),
    ("Example", ("example",)),
    ("Anti-patterns", ("anti-pattern", "anti-patterns", "common mistakes")),
)

LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def parse_frontmatter(text):
    """Return the frontmatter dict, or None if the file has none."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None
    data = {}
    for line in lines[1:end]:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip().lower()] = value.strip()
    return data


def headings(text):
    """Return the lower-cased heading texts in the file."""
    found = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            found.append(stripped.lstrip("#").strip().lower())
    return found


def check_skill(skill_dir):
    """Check one skill folder. Return a list of error strings (empty = pass)."""
    errors = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"missing {skill_file}"]
    text = skill_file.read_text(encoding="utf-8")

    frontmatter = parse_frontmatter(text)
    if frontmatter is None:
        return ["no frontmatter block at the top of SKILL.md"]
    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    if not name:
        errors.append("frontmatter has no name")
    elif name != skill_dir.name:
        errors.append(
            f"frontmatter name {name!r} does not match folder name "
            f"{skill_dir.name!r}"
        )
    if not description:
        errors.append("frontmatter has no description")
    elif "when" not in description.lower():
        errors.append("description does not say when to use the skill")

    found = headings(text)
    for label, words in REQUIRED_SECTIONS:
        if not any(word in heading for heading in found for word in words):
            errors.append(f"missing a {label} section")

    lowered = text.lower()
    for marker in PLACEHOLDERS:
        if marker.lower() in lowered:
            errors.append(f"placeholder text found: {marker}")

    for target in LINK_PATTERN.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = target.split("#", 1)[0]
        if not path:
            continue
        resolved = (skill_file.parent / path).resolve()
        if not resolved.is_file():
            errors.append(f"relative link points at a missing file: {target}")

    return errors


def main():
    root = Path(__file__).resolve().parent.parent
    skills_dir = root / "skills"
    print(f"Checking skills in {skills_dir}")
    if not skills_dir.is_dir():
        print("FAIL: no skills directory")
        return 1
    skill_dirs = sorted(d for d in skills_dir.iterdir() if d.is_dir())
    if not skill_dirs:
        print("FAIL: no skills found")
        return 1
    failed = 0
    for skill_dir in skill_dirs:
        errors = check_skill(skill_dir)
        if errors:
            failed += 1
            print(f"  {skill_dir.name}: FAIL")
            for error in errors:
                print(f"    - {error}")
        else:
            print(f"  {skill_dir.name}: PASS")
    if failed:
        print(f"{failed} of {len(skill_dirs)} skills failed.")
        return 1
    print(f"All {len(skill_dirs)} skills passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
