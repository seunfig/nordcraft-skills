# Clipboard-path checks (Workflow A evidence)

1. **Static preflight:** correct envelope for the paste mode; root present; no orphan nodes; token references declared (in project or earlier payload); formula/workflow serialization per shape table; context expose + subscribe pairs complete.
2. **Paste acceptance:** payload accepted by the intended panel without manual structural repair. Any repair needed is a finding against the generator/skill, not a silent fix.
3. **Save + copy-back:** editor-saved export retrieved and diffed against the generated payload in order: envelope → structure → serialization → references → dependencies → public API → runtime semantics → styling. Classify each difference: harmless normalisation (IDs, ordering) vs behavioural break (changed reference, dropped slot/event). The editor-saved version wins on serialization.
4. **Distribution claims additionally require:** clean-target installation test (fresh project with declared dependencies only), provider present where required, fonts verified rendering (declared ≠ loaded), theme-name/namespace mapping applied, and upgrade behaviour tested in a copy before in-place upgrade is promised.
