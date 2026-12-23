# Workflow — which skill/reference for which task

Agents: load only what the task needs. **Governance** = `skills/nordcraft-design-system-governance/` · **Registry** = `skills/nordcraft-registry/` · **Clipboard** = `skills/nordcraft/` · **Spark** = `skills/spark-core-nordcraft/` · **affectUI ports** = `skills/affectui-to-nordcraft/` (+ its `references/`) · **Native editor/MCP** = `skills/nordcraft-design-system/`. The generic org-process `design-system-governance` skill is external/optional and is not part of this repository.

| Task | Load/apply |
|---|---|
| Start / structure a design system | Governance |
| Extract source (any library) | Governance + that library's port skill (affectUI: `affectui-to-nordcraft`; Arc: same method via Arc MCP/docs; HeroUI: see below) |
| Create foundation/semantic tokens | Governance + source skill |
| Build a native (non-Spark) component | Governance + source skill + Clipboard **or** Native-editor skill (by authoring path) |
| Build a Spark-backed component | Governance + source skill + Spark + Clipboard/Native |
| Generate clipboard assets | Clipboard (+ Spark/source as above) |
| Build directly in the editor | Native-editor skill (+ Spark/source as above) |
| Build/block-compose a composite | Governance + Registry (existing assets first — reuse before creating) |
| Audit a component | Governance + source + Registry QA levels; Clipboard for shape findings |
| Release a component | Governance + Registry |
| Upgrade a component | Governance + Registry + migration records |

## Design sources (pick per component, record in extraction sheet)

- **affectUI Classic (free/MIT)** — `affectui-to-nordcraft` skill. Intake: affectUI MCP (`search_components`/`get_component`/`get_source`), registry `affectui.com/r/<slug>.json`, single-file TSX+CSS. Best for: AI-product surfaces, core primitives with plain-CSS recipes, `--aui-*` token model.
- **Arc / UIArc (free tier)** — same extraction method via Arc MCP/docs; best for: general SaaS components/blocks, motion-rich pieces. (Tailwind classes must be decoded to style records.)
- **HeroUI v3 (free OSS; Pro excluded)** — intake: HeroUI docs/MDX (raw source linked per page), agent API / MCP servers (`heroui.com/docs/react/getting-started/mcp-server`), component CSS in `heroui-inc/heroui` (`packages/styles/components/*.css`, BEM classes). Built on **React Aria + Tailwind Variants**: semantics map strongly onto Spark Core (Dialog/Popover/Menu/Select/Tabs/Switch/Slider/Tooltip…), `tv()` variant recipes map to classes formulas + customProperties, BEM modifier classes (`.button--primary`) map to variant styles. Pro components/templates are out of scope unless licensed — verify tier per item, exactly as with affectUI/Arc.

## Authoring precedence

Native editor authoring (when the agent has project write access) for iteration and validation; clipboard JSON for distribution, review-before-install, and external generation. Released artifacts are always **editor-saved exports** (see `nordcraft-registry`).

## Templates

Canonical record shapes live in `templates/` (component/block manifests, extraction sheet pointer, verification report, release checklist, migration guide, source inventory). Copy, fill every field, never ship placeholders.
