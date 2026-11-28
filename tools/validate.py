"""Validate the document-decoder skill and plugin layout.

Checks:
  - SKILL.md has YAML frontmatter with a `name` matching its folder and a `description`
    of at most 1024 characters
  - every `references/*.md` file mentioned in SKILL.md exists, and every reference file
    is mentioned (no orphans)
  - plugin.json and marketplace.json are valid JSON with the expected fields
  - every eval case has prompt.md, case.yaml, at least one grader and its input files

With --package DIR, also writes DIR/document-decoder.zip for upload to claude.ai.

Usage: python tools/validate.py [--package dist]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "document-decoder"
errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        fail("SKILL.md: missing YAML frontmatter")
        return {}
    fields = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith(" "):
            fields[key.strip()] = value.strip()
    return fields


def check_skill() -> None:
    skill_md = SKILL_DIR / "SKILL.md"
    if not skill_md.exists():
        fail("skills/document-decoder/SKILL.md not found")
        return
    text = skill_md.read_text(encoding="utf-8")
    meta = parse_frontmatter(text)
    if meta.get("name") != SKILL_DIR.name:
        fail(f"SKILL.md: name '{meta.get('name')}' must match folder '{SKILL_DIR.name}'")
    description = meta.get("description", "")
    if not description:
        fail("SKILL.md: description is empty")
    elif len(description) > 1024:
        fail(f"SKILL.md: description is {len(description)} chars (max 1024)")

    mentioned = set(re.findall(r"references/([\w.-]+\.md)", text))
    present = {p.name for p in (SKILL_DIR / "references").glob("*.md")}
    for name in sorted(mentioned - present):
        fail(f"SKILL.md mentions references/{name}, which does not exist")
    for name in sorted(present - mentioned):
        fail(f"references/{name} is never mentioned in SKILL.md")

    lines = text.count("\n")
    if lines > 500:
        fail(f"SKILL.md is {lines} lines; keep it under 500")


def check_manifests() -> None:
    plugin = ROOT / ".claude-plugin" / "plugin.json"
    market = ROOT / ".claude-plugin" / "marketplace.json"
    for path, required in ((plugin, ["name", "description", "version"]),
                           (market, ["name", "owner", "plugins"])):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            fail(f"{path.relative_to(ROOT)}: {exc}")
            continue
        for key in required:
            if key not in data:
                fail(f"{path.relative_to(ROOT)}: missing '{key}'")


def check_evals() -> None:
    cases = [p for p in (SKILL_DIR / "evals").iterdir() if p.is_dir()]
    if not cases:
        fail("no eval cases found")
    for case in cases:
        for required in ("prompt.md", "case.yaml"):
            if not (case / required).exists():
                fail(f"evals/{case.name}: missing {required}")
        if not list((case / "graders").glob("*.md")):
            fail(f"evals/{case.name}: no graders")
        prompt = (case / "prompt.md").read_text(encoding="utf-8") if (case / "prompt.md").exists() else ""
        listed = re.search(r"^Input files: (.+)$", prompt, re.M)
        if listed:
            for name in (n.strip() for n in listed.group(1).split(",")):
                if not (case / "files" / name).exists():
                    fail(f"evals/{case.name}: input file {name} missing from files/")


def package(out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "document-decoder.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(SKILL_DIR.rglob("*")):
            if path.is_file() and "evals" not in path.relative_to(SKILL_DIR).parts:
                zf.write(path, Path("document-decoder") / path.relative_to(SKILL_DIR))
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--package", metavar="DIR", help="also build the claude.ai upload zip in DIR")
    args = parser.parse_args()

    check_skill()
    check_manifests()
    check_evals()

    if errors:
        print("Validation failed:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("Skill is valid.")
    if args.package:
        print(f"Packaged {package(ROOT / args.package)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
