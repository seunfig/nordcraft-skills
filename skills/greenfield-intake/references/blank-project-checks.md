# Blank-project verification

Before intake questions, establish what "blank" means for this project — record as found:

- **Themes:** names exactly as they exist (a fresh project may have only `Default`); token definitions present? fonts declared?
- **Packages:** is Spark Core installed? Read `sc-version` display *and* inspect package contents (manifest commit if exported); note label/content mismatches as unknowns, never resolve them by assumption.
- **Pages/components:** inventory routes and components; distinguish starter-template content (e.g. Spark One demo leftovers) from user intent — demo material is example, not profile.
- **Existing provider/app shell:** any `app-provider`/root composition already present?
- **Project documentation pages** (design guide/showcase) already existing?

Outcomes: (a) genuinely blank → proceed with intake; (b) starter/template present → treat as *existing system* (audit path) unless user confirms replace/keep per element; (c) partial real system → stop, route to audit, do not re-profile over it. Screenshot the initial state where the editor allows — it is the before picture for the pilot's diff.
