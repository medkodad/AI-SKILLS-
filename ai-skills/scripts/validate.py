#!/usr/bin/env python3
"""Check every skills/*/SKILL.md. Needs PyYAML."""
import re, sys
from pathlib import Path
import yaml

ALLOWED = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}

def check(folder):
    f = folder / "SKILL.md"
    if not f.is_file():
        return ["SKILL.md missing"]
    parts = re.split(r"^---\s*$", f.read_text(encoding="utf-8"), maxsplit=2, flags=re.M)
    if len(parts) < 3 or parts[0]:
        return ["frontmatter missing"]
    try:
        meta = yaml.safe_load(parts[1])
    except yaml.YAMLError as e:
        return [f"invalid YAML: {e}"]
    if not isinstance(meta, dict):
        return ["frontmatter is not a mapping"]
    errors = [f"unknown field: {k}" for k in set(meta) - ALLOWED]
    name, desc = meta.get("name"), meta.get("description")
    if name != folder.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(name)) or len(str(name)) > 64:
        errors.append("bad name or name differs from folder")
    if not isinstance(desc, str) or not 0 < len(desc) <= 1024:
        errors.append("description must be 1-1024 characters")
    if not parts[2].strip():
        errors.append("empty body")
    return errors

root = Path(__file__).resolve().parents[1] / "skills"
folders = sorted(p for p in root.iterdir() if p.is_dir())
failed = 0
for p in folders:
    errors = check(p)
    failed += bool(errors)
    print("FAIL" if errors else "PASS", p.name, "; ".join(errors))
print(f"{len(folders)} skills, {failed} failed")
sys.exit(1 if failed or not folders else 0)
