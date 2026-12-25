# Native-path checks (Workflow B evidence)

1. **Protocol compliance:** branch `start`; built-in file-type skill loaded per edited file type (record which); `files_edit` used XML Diff DSL only; `files_validate` run after every edit and clean on all touched files.
2. **Saved-state reread:** re-read each edited file after save; confirm the saved content matches intent (no partial writes, no repair-on-save surprises).
3. **Reference integrity:** formulas, workflows, contexts, tokens, and component references resolve; no unresolved names; state has exactly one owner (no double-control).
4. **Scope diff:** project diff compared against the approved execution agreement — anything outside scope is reported as a finding, not absorbed silently.
5. **Limits to state honestly:** validation coverage is not runtime proof; exact Issues-panel contents and transient interaction states may need user-supplied evidence.
