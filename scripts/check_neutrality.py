#!/usr/bin/env python3
"""Flag brand-specific terms used imperatively in core skill mains.

Core skills must stay design-system-neutral: a library name, token
namespace, wrapper prefix, or theme-name pair may be *mentioned* (e.g. as
an example), but a line combining such a term with imperative language
(must / never / always / canonical / required) is flagged for human
review. Warnings only — exit code stays 0; reviewers decide.

Run: python3 scripts/check_neutrality.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TERMS = ["affectui", "affect-ui", "--aui", "heroui", "--hui", "so-dialog", "so-button",
         "rubies", "mingcute", "telegram", "lbo", "light`/`dark", "light/dark"]
IMPERATIVE = re.compile(r"\b(must|never|always|canonical|required|only|exactly)\b", re.I)

def main():
    warnings = 0
    for path in sorted(ROOT.glob("skills/*/SKILL.md")):
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            low = line.lower()
            hit = [t for t in TERMS if t in low]
            if hit and IMPERATIVE.search(line):
                warnings += 1
                print(f"REVIEW {path.relative_to(ROOT)}:{i} terms={hit} :: {line.strip()[:120]}")
    print(f"neutrality: {warnings} flagged line(s) for review (warnings only)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
