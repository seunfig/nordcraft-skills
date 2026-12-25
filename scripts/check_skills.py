#!/usr/bin/env python3
"""Check core skill files for frontmatter presence and size ceilings.

Scope: skills/*/SKILL.md + adapters/*/SKILL.md (max 2200 words) and
skills/*/references/**/*.md + adapters/*/references/**/*.md (max 1500 words). Examples under examples/ are
archives and exempt. Word counts are a proxy — the binding constraint is
the observed ~10k-token first-read truncation, which these ceilings stay
well under.

Run from repo root:  python3 scripts/check_skills.py   (exit 1 on failure)
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_MAX = 2200
REF_MAX = 1500
REQUIRED_FM = ("name:", "workflows:")

def words(p: Path) -> int:
    return len(p.read_text(encoding="utf-8").split())

def main() -> int:
    failures = []
    skills = sorted((ROOT / "skills").glob("*/SKILL.md")) + sorted((ROOT / "adapters").glob("*/SKILL.md")) + sorted((ROOT / "patterns").glob("*/SKILL.md")) + sorted((ROOT / "planning").glob("*/SKILL.md"))
    for skill in skills:
        text = skill.read_text(encoding="utf-8")
        rel = skill.relative_to(ROOT)
        if not text.startswith("---\n"):
            failures.append(f"NO FRONTMATTER  {rel}")
        else:
            fm = text.split("---\n", 2)[1]
            for key in REQUIRED_FM:
                if key not in fm:
                    failures.append(f"FRONTMATTER MISSING {key}  {rel}")
        n = words(skill)
        if n > SKILL_MAX:
            failures.append(f"OVERSIZE SKILL ({n} > {SKILL_MAX} words)  {rel}")
    refs = sorted((ROOT / "skills").glob("*/references/**/*.md")) + sorted((ROOT / "adapters").glob("*/references/**/*.md")) + sorted((ROOT / "patterns").glob("*/references/**/*.md")) + sorted((ROOT / "planning").glob("*/references/**/*.md"))
    for ref in refs:
        n = words(ref)
        if n > REF_MAX:
            failures.append(f"OVERSIZE REFERENCE ({n} > {REF_MAX} words)  {ref.relative_to(ROOT)}")
    for f in failures:
        print(f)
    print(f"checked {len(skills)} skills, {len(refs)} references, {len(failures)} failures")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
