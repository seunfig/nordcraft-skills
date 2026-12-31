# Nordcraft documentation sources — recorded map

This is an index of source locations already recorded in the repository plus the verified platform-tool surfaces available to an agent. **URLs were not re-fetched for this file**; treat paths as recorded leads and verify the page you actually read before citing it. Do not invent deep links, version numbers, or page titles.

| Source | Location / access | Authoritative for | Caveats / notes |
|---|---|---|---|
| Official Nordcraft docs | `https://docs.nordcraft.com` — recorded in `skills/nordcraft-clipboard/references/resources.md` | Core platform concepts, styling, integrations, reference pages | Check current content and note date checked; repo summaries can lag |
| Formula reference | `https://docs.nordcraft.com/references/formulas` — recorded in `skills/nordcraft-clipboard/references/resources.md` | Built-in formula names, arguments, return behaviour | Verify argument order and units; formulas are `apply`-only in paste JSON |
| Actions reference | `https://docs.nordcraft.com/references/actions` — recorded in `skills/nordcraft-clipboard/references/resources.md` | Built-in actions and their side effects | Actions are not pure formulas; confirm triggers/context |
| Animation editor docs | `https://docs.nordcraft.com/styling/animation-editor` — recorded in `skills/nordcraft-clipboard/references/animations-pages.md` | Visual animation editor and emitted CSS keyframes | Keyframe/animation serialization details live in clipboard reference |
| Nordcraft GitHub | `https://github.com/nordcraftengine/nordcraft` — recorded in clipboard resources | Core types, parser/engine definitions | Engine types describe serialization; editor-observed output still outranks assumptions |
| Community | `https://discord.gg/nordcraft` — recorded in clipboard resources | Community discussion only | Not authoritative platform documentation |
| Built-in file-type skills | Exposed in a Nordcraft editor/MCP session; names recorded in repo include `skill-component`, `skill-formula`, `skill-action`, `skill-theme`, `skill-routes`, plus stdlib formula/action helpers | Current syntax and rules for the file type being authored, as served in that session | Load the built-in skill before editing each file type; names available depend on the session/environment |
| Nordcraft MCP read/validate tools | Session tools such as `files_read`, `files_glob`, `files_search`, `files_validate` (as available) | Installed project state, saved file content, validation output | Read-only inspection does not modify the live project; record project/branch/build |
| Spark Core docs | `https://sparkcoredocs.nordcraft.site/` and editor project `sparkcoredocs` — recorded in `adapters/affectui/SKILL.md` and `skills/spark-core-nordcraft/references/doc-map.md` | Spark Core v1.5.0 component/contract docs | Separate from core Nordcraft docs; installed package still decides what exists |
| Spark docs path map | `skills/spark-core-nordcraft/references/doc-map.md` | Index of Spark docs pages (overview, guides, changelog, components, utilities) | Page paths are recorded for Spark docs, not `docs.nordcraft.com` |
| Repository summaries | `skills/nordcraft-clipboard/references/*`, `skills/spark-core-nordcraft/references/*`, `skills/nordcraft-native/references/*`, `skills/nordcraft-governance/references/*` | Fast orientation and known traps | Treat as secondary; verify against current official/observed evidence when behaviour is load-bearing |
| Project exports/saved rereads | Target project branch, saved file reread, copied editor export | Installed parts, exact saved attribute/event/formula shapes | Evidence is scoped to that project/branch; not portable platform law |

## Category routing

- Formula or expression question → formula reference + built-in stdlib formula skill; then check the exact formula name in the target project if installed-package-specific.
- Action/workflow/event question → actions reference + built-in action skill + observed event/action declaration.
- Component/composition/slot/context question → built-in component skill + official docs + installed package read.
- Theme/token/CSS/animation question → official styling docs + repository guardrails + saved project inspection.
- Spark Core question → `skills/spark-core-nordcraft/SKILL.md` and its references; then installed `sparkcore` package.
- Clipboard serialization question → `skills/nordcraft-clipboard/SKILL.md` (Workflow A) and editor-saved golden exports.
- Project wrapper or `nk-*` / `so-*` convention → project-owned evidence/ADR, never presented as platform API.

## Recording a source

When a source is used, record: claim label, source name/URL or read path, section/page actually read, date, project/branch/editor build if observed, and any mismatch found. If the page could not be accessed, record `Unavailable` — do not cite it as read.
