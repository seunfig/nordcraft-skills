#!/usr/bin/env python3
"""Check skill routing metadata: workflow values, referenced paths, cycles.

For every skills/*/SKILL.md and adapters/*/SKILL.md: frontmatter
`workflows` must be a subset of {A, B}; every skills/, adapters/, or
examples/ path cited in `requires:` / `conditional_references:` must exist;
the requires-graph must be acyclic. Run: python3 scripts/check_routing.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return ""
    return text.split("---\n", 2)[1]

def main():
    failures = []
    skills = {}
    for path in sorted(ROOT.glob("skills/*/SKILL.md")) + sorted(ROOT.glob("adapters/*/SKILL.md")) + sorted(ROOT.glob("patterns/*/SKILL.md")) + sorted(ROOT.glob("planning/*/SKILL.md")):
        rel = path.relative_to(ROOT).as_posix()
        skills[rel] = path
    graph = {}
    for rel, path in skills.items():
        fm = frontmatter(path)
        m = re.search(r"^workflows:\s*\[(.*?)\]", fm, re.M)
        vals = [v.strip() for v in m.group(1).split(",") if v.strip()] if m else []
        kind_m = re.search(r"^kind:\s*(\S+)", fm, re.M)
        is_planning = bool(kind_m and kind_m.group(1) == "planning")
        if vals:
            if any(v not in ("A", "B") for v in vals):
                failures.append(f"BAD WORKFLOWS {vals}  {rel}")
        elif not is_planning:
            failures.append(f"BAD WORKFLOWS {vals}  {rel} (empty allowed only for kind: planning)")
        refs = re.findall(r"(skills|adapters|examples)/[A-Za-z0-9_./<>-]+", fm)
        cited = re.findall(r"(?:skills|adapters|examples)/[A-Za-z0-9_./<>-]+", fm)
        for c in cited:
            c = c.rstrip(".,")
            if "<" in c:
                continue
            if not (ROOT / c).exists():
                failures.append(f"MISSING REF {c}  cited by {rel}")
        graph[rel] = [c for c in cited if c.endswith("SKILL.md")]
    # cycle check (DFS)
    state, stack = {}, []
    def visit(node):
        state[node] = 1
        stack.append(node)
        for nxt in graph.get(node, []):
            if state.get(nxt) == 1:
                failures.append("CYCLE: " + " -> ".join(stack + [nxt]))
            elif state.get(nxt, 0) == 0 and nxt in graph:
                visit(nxt)
        stack.pop()
        state[node] = 2
    for n in graph:
        if state.get(n, 0) == 0:
            visit(n)
    for f in failures:
        print(f)
    print(f"checked {len(skills)} skills, {len(failures)} failures")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
