#!/usr/bin/env python3
"""Heuristic checks for common leaked credentials and dangerous commands."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = {
    "private key": r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----",
    "GitHub token": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})\b",
    "AWS access key": r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "recursive root deletion": r"\brm\s+(?:-[a-zA-Z]*r[a-zA-Z]*\s+|--recursive\s+)(?:/|~/)(?:\s|$)",
    "download piped to shell": r"\b(?:curl|wget)\b[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z|sh|ksh)?sh\b",
}

def findings(text):
    for number, line in enumerate(text.splitlines(), 1):
        for label, pattern in PATTERNS.items():
            if re.search(pattern, line):
                yield number, label

def main():
    files = [ROOT / "README.md", ROOT / "scripts/validate.py"]
    files += list((ROOT / "skills").rglob("*.md"))
    files += list((ROOT / ".github/workflows").glob("*.yml"))
    files += list((ROOT / ".github/workflows").glob("*.yaml"))
    failed = False
    for path in sorted(set(files)):
        if path.is_symlink():
            print(f"Symlink not scanned: {path.relative_to(ROOT)}")
            failed = True
            continue
        for number, label in findings(path.read_text(encoding="utf-8")):
            print(f"{path.relative_to(ROOT)}:{number}: {label}")
            failed = True
    if not failed:
        print("Security pattern checks passed")
    return int(failed)

if __name__ == "__main__":
    sys.exit(main())
