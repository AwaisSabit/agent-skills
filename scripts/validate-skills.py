#!/usr/bin/env python3
"""Check every skill in this repo and exit non-zero on any failure.

Usage, from the repo root:

    python3 scripts/validate-skills.py

Checks, for each folder under skills/:

- Folder names use lowercase kebab-case.
- SKILL.md exists, is not empty, and starts with a frontmatter block.
- Frontmatter has a name and a description.
- The name matches the folder name.
- The description says when to use the skill.
- Headings are well-formed: a level-1 title exists and heading levels
  never jump by more than one.
- The standard sections are present, in order: When to use, When not
  to use, Workflow, Output format, Worked example, Checklist,
  Anti-patterns, How to verify before reporting, Scope and limitations.
- No placeholder text anywhere in SKILL.md, references/ or
  examples/README.md.
- No forbidden guarantee language anywhere in SKILL.md, references/ or
  examples/README.md.
- A non-empty references/ folder exists.
- A non-empty examples/ folder exists and contains an examples/README.md.
- An executable validate.sh exists and passes when run from the skill
  folder (exit 0 within the time limit).
- Every relative link inside SKILL.md, references/ and examples/README.md
  points at a file that exists.
- No stray files directly under skills/ (only skill folders and the
  files listed in EXPECTED_SKILLS_FILES).
"""

import re
import subprocess
import sys
from pathlib import Path

PLACEHOLDERS = ("TODO", "TBD", "FIXME", "lorem", "xxx")

# Forbidden guarantee phrases, built from parts so the literal phrases
# never appear in this file. Compared case-insensitively.
FORBIDDEN_PHRASES = (
    "100% " + "accuracy",
    "no " + "limitations",
    "guaran" + "teed",
    "works with every " + "agent",
)

KEBAB_CASE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# Files allowed directly under skills/ besides skill folders.
EXPECTED_SKILLS_FILES = ("README.md",)

# Time limit, in seconds, for one skill's own validate.sh run.
VALIDATE_TIMEOUT = 180

# Each entry: (label, words that may appear in a level-2 heading).
# "When to use" is matched separately so a "When not to use" heading
# does not count as a "When to use" heading.
SECTION_ORDER = (
    ("When to use", ("when to use",)),
    ("When not to use", ("when not to use", "do not use")),
    ("Workflow", ("workflow", "steps", "method", "process")),
    ("Output format", ("output format", "output")),
    ("Worked example", ("worked example", "example")),
    ("Checklist", ("checklist",)),
    ("Anti-patterns", ("anti-pattern", "anti-patterns", "common mistakes")),
    ("How to verify before reporting", ("how to verify", "verification", "verify")),
    ("Scope and limitations", ("scope and limitations", "limitations")),
)

LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
PARENT_REF_PATTERN = re.compile(r"\.\./([A-Za-z0-9_.\-/]+)")
HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FENCE_PATTERN = re.compile(r"^(```+|~~~+)(.*)$")


def is_fence(line):
    """True when the line is a real fenced-code-block delimiter.

    A fence is a run of three or more backticks or tildes followed only
    by an info string. The info string must not contain the fence
    character itself, so a pytest traceback line such as
    "~~~~~~~~~~~~~^~~~~~~~~~~~~~" (tildes on both sides of a caret)
    is not a fence, even though it starts with tildes.
    """
    match = FENCE_PATTERN.match(line)
    if not match:
        return False
    fence, info = match.group(1), match.group(2)
    if fence.startswith("`"):
        return "`" not in info
    return "~" not in info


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


def parse_headings(text):
    """Return a list of (level, lower-cased text) for real headings.

    Lines inside fenced code blocks are ignored, so a comment line in
    an example never counts as a heading.
    """
    found = []
    in_fence = False
    for line in text.splitlines():
        stripped = line.strip()
        if is_fence(stripped):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_PATTERN.match(stripped)
        if match:
            found.append((len(match.group(1)), match.group(2).strip().lower()))
    return found


def heading_matches(words, heading):
    """True when a heading counts as the section described by words."""
    if words == ("when to use",):
        return "when to use" in heading and "not to use" not in heading
    return any(word in heading for word in words)


def check_text_clean(text, label, errors):
    """Check one Markdown text for placeholders and forbidden language."""
    lowered = text.lower()
    for marker in PLACEHOLDERS:
        if marker.lower() in lowered:
            errors.append(f"{label}: placeholder text found: {marker}")
    for phrase in FORBIDDEN_PHRASES:
        if phrase in lowered:
            errors.append(
                f"{label}: forbidden guarantee language found: {phrase!r}"
            )


def check_links(text, source_file, errors):
    """Check every relative link in one Markdown text resolves.

    Links resolve against the directory of the file that contains
    them, so a link in references/ may climb to ../../ as needed.
    """
    targets = set()
    for target in LINK_PATTERN.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = target.split("#", 1)[0]
        if path:
            targets.add(path)
    for ref in PARENT_REF_PATTERN.findall(text):
        targets.add("../" + ref)
    for target in sorted(targets):
        resolved = (source_file.parent / target).resolve()
        if not resolved.is_file() and not resolved.is_dir():
            errors.append(
                f"{source_file.name}: relative reference points at a "
                f"missing file: {target}"
            )


def run_skill_validation(skill_dir, errors):
    """Run the skill's own validate.sh and record failures."""
    script = skill_dir / "validate.sh"
    if not script.is_file():
        errors.append("missing validate.sh")
        return
    import os

    if not os.access(script, os.X_OK):
        errors.append("validate.sh is not executable")
    try:
        result = subprocess.run(
            ["bash", "validate.sh"],
            cwd=skill_dir,
            capture_output=True,
            text=True,
            timeout=VALIDATE_TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        errors.append(
            f"validate.sh timed out after {VALIDATE_TIMEOUT} seconds"
        )
        return
    if result.returncode != 0:
        tail = "\n".join(
            (result.stdout + result.stderr).strip().splitlines()[-5:]
        )
        errors.append(
            f"validate.sh failed with exit code {result.returncode}"
            + (f":\n{tail}" if tail else "")
        )


def check_skill(skill_dir):
    """Check one skill folder. Return a list of error strings (empty = pass)."""
    errors = []
    if not KEBAB_CASE.match(skill_dir.name):
        errors.append(
            f"folder name {skill_dir.name!r} is not lowercase kebab-case"
        )
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return errors + [f"missing {skill_file}"]
    text = skill_file.read_text(encoding="utf-8")
    if not text.strip():
        return errors + ["SKILL.md is empty"]

    frontmatter = parse_frontmatter(text)
    if frontmatter is None:
        return errors + ["no frontmatter block at the top of SKILL.md"]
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

    found = parse_headings(text)
    if not any(level == 1 for level, _ in found):
        errors.append("no level-1 title heading")
    previous_level = None
    for level, heading in found:
        if previous_level is not None and level > previous_level + 1:
            errors.append(
                f"heading level jumps from {'#' * previous_level} to "
                f"{'#' * level}: {heading!r}"
            )
        previous_level = level

    level_two = [heading for level, heading in found if level == 2]
    positions = {}
    for label, words in SECTION_ORDER:
        for index, heading in enumerate(level_two):
            if heading_matches(words, heading):
                positions[label] = index
                break
    for label, _ in SECTION_ORDER:
        if label not in positions:
            errors.append(f"missing the {label} section")
    last_position = -1
    last_label = None
    for label, _ in SECTION_ORDER:
        if label in positions:
            if positions[label] <= last_position:
                errors.append(
                    f"{label} section is out of order "
                    f"(comes after {last_label})"
                )
            else:
                last_position = positions[label]
                last_label = label

    check_text_clean(text, "SKILL.md", errors)
    check_links(text, skill_file, errors)

    references_dir = skill_dir / "references"
    if not references_dir.is_dir():
        errors.append("missing references/ folder")
    else:
        reference_files = sorted(references_dir.glob("*.md"))
        if not reference_files:
            errors.append("references/ folder is empty")
        for ref_file in reference_files:
            ref_text = ref_file.read_text(encoding="utf-8")
            check_text_clean(ref_text, ref_file.name, errors)
            check_links(ref_text, ref_file, errors)

    examples_dir = skill_dir / "examples"
    if not examples_dir.is_dir():
        errors.append("missing examples/ folder")
    else:
        example_files = sorted(
            p for p in examples_dir.rglob("*") if p.is_file()
        )
        if not example_files:
            errors.append("examples/ folder is empty")
        examples_readme = examples_dir / "README.md"
        if not examples_readme.is_file():
            errors.append("missing examples/README.md")
        else:
            readme_text = examples_readme.read_text(encoding="utf-8")
            check_text_clean(readme_text, "examples/README.md", errors)
            check_links(readme_text, examples_readme, errors)

    run_skill_validation(skill_dir, errors)

    return errors


def main():
    root = Path(__file__).resolve().parent.parent
    skills_dir = root / "skills"
    print(f"Checking skills in {skills_dir}")
    if not skills_dir.is_dir():
        print("FAIL: no skills directory")
        return 1
    skill_dirs = sorted(d for d in skills_dir.iterdir() if d.is_dir())
    stray_files = sorted(
        entry.name
        for entry in skills_dir.iterdir()
        if entry.is_file() and entry.name not in EXPECTED_SKILLS_FILES
    )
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
    for name in stray_files:
        failed += 1
        print(f"  {name}: FAIL")
        print(f"    - stray file directly under skills/ (expected a skill folder)")
    if failed:
        print(f"{failed} of {len(skill_dirs) + len(stray_files)} items failed.")
        return 1
    print(f"All {len(skill_dirs)} skills passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
