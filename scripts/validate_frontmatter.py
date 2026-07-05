#!/usr/bin/env python3
"""Frontmatter validator for canonical notes.

Deterministic quality gate for every note under notes/: checks the frontmatter
against schema/schema.yaml and schema/taxonomy.yaml and exits non-zero on any
violation. Runs from the pre-commit hook on staged files, or standalone:

    py scripts/validate_frontmatter.py --all          # validate whole vault
    py scripts/validate_frontmatter.py notes/foo.md   # validate specific files
"""

import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
NOTES_DIR = REPO_ROOT / "notes"
SCHEMA_FILE = REPO_ROOT / "schema" / "schema.yaml"
TAXONOMY_FILE = REPO_ROOT / "schema" / "taxonomy.yaml"

WIKILINK_RE = re.compile(r"^\[\[[^\[\]]+\]\]$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)


def load_schema():
    with open(SCHEMA_FILE, encoding="utf-8") as f:
        schema = yaml.safe_load(f)
    with open(TAXONOMY_FILE, encoding="utf-8") as f:
        taxonomy = yaml.safe_load(f)
    return schema, set(taxonomy["domains"])


def extract_frontmatter(path):
    """Return (frontmatter_dict, error). Exactly one may be non-None."""
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None, "no frontmatter block found (file must start with ---)"
    try:
        fm = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        return None, f"frontmatter is not valid YAML: {exc}"
    if not isinstance(fm, dict):
        return None, "frontmatter did not parse to a mapping"
    return fm, None


def check_note(fm, schema, domains):
    """Return a list of violation strings for one note's frontmatter."""
    errors = []
    enums = schema["enums"]

    for field in schema["required_fields"]:
        if field not in fm:
            errors.append(f"missing required field: {field}")
    for field in schema["forbidden_fields"]:
        if field in fm:
            errors.append(
                f"forbidden field '{field}': inverse relationships are always "
                "derived from forward edges, never hand-authored"
            )

    for field, allowed in enums.items():
        if field in fm and fm[field] not in allowed:
            errors.append(f"{field}: '{fm[field]}' not in {allowed}")

    if "domain" in fm:
        dom = fm["domain"]
        if not isinstance(dom, str) or not dom:
            errors.append("domain: must be a non-empty string")
        elif dom.split(".")[0] not in domains:
            errors.append(
                f"domain: top-level namespace '{dom.split('.')[0]}' not in "
                f"schema/taxonomy.yaml ({sorted(domains)})"
            )

    for field in schema["date_fields"]:
        if field in fm:
            val = fm[field]
            # PyYAML parses bare yyyy-mm-dd into a date object; both forms OK.
            if isinstance(val, date):
                continue
            if not (isinstance(val, str) and DATE_RE.match(val)):
                errors.append(f"{field}: '{val}' is not a yyyy-mm-dd date")

    if "version" in fm and not (
        isinstance(fm["version"], int) and not isinstance(fm["version"], bool)
    ):
        errors.append(f"version: '{fm['version']}' is not an integer")

    if "id" in fm and not (isinstance(fm["id"], str) and fm["id"].strip()):
        errors.append("id: must be a non-empty string")

    for field in schema["wikilink_fields"]:
        if field not in fm:
            continue
        val = fm[field]
        if not isinstance(val, list):
            errors.append(f"{field}: must be a list (found {type(val).__name__})")
            continue
        for entry in val:
            if not (isinstance(entry, str) and WIKILINK_RE.match(entry)):
                errors.append(
                    f"{field}: entry '{entry}' must be a [[wikilink]] string, "
                    "never a bare id"
                )

    for field in ("tags",):
        if field in fm and not isinstance(fm[field], list):
            errors.append(f"{field}: must be a list")

    return errors


def all_vault_notes():
    return sorted(NOTES_DIR.rglob("*.md")) if NOTES_DIR.exists() else []


def staged_note_files():
    out = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        capture_output=True, text=True, check=True, cwd=REPO_ROOT,
    ).stdout
    return [
        REPO_ROOT / line
        for line in out.splitlines()
        if line.startswith("notes/") and line.endswith(".md")
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", help="specific note files to check")
    parser.add_argument("--all", action="store_true", help="validate every note in the vault")
    parser.add_argument("--staged", action="store_true", help="validate git-staged notes (pre-commit mode)")
    args = parser.parse_args()

    if args.all:
        targets = all_vault_notes()
    elif args.staged:
        targets = staged_note_files()
    else:
        targets = [Path(f).resolve() for f in args.files]
    if not targets:
        print("validate_frontmatter: no note files to check")
        return 0

    schema, domains = load_schema()

    # id uniqueness is checked vault-wide, not just among the target files.
    ids_seen = {}
    for path in all_vault_notes():
        fm, err = extract_frontmatter(path)
        if fm and isinstance(fm.get("id"), str):
            ids_seen.setdefault(fm["id"], []).append(path)

    failed = False
    for path in targets:
        rel = path.relative_to(REPO_ROOT)
        fm, err = extract_frontmatter(path)
        if err:
            print(f"FAIL {rel}: {err}")
            failed = True
            continue
        errors = check_note(fm, schema, domains)
        note_id = fm.get("id")
        if isinstance(note_id, str) and len(ids_seen.get(note_id, [])) > 1:
            others = [str(p.relative_to(REPO_ROOT)) for p in ids_seen[note_id] if p != path]
            errors.append(f"id: '{note_id}' is not unique — also used by {', '.join(others)}")
        if errors:
            failed = True
            print(f"FAIL {rel}:")
            for e in errors:
                print(f"  - {e}")
        else:
            print(f"ok   {rel}")

    if failed:
        print("\nvalidate_frontmatter: schema violations found — commit rejected.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
