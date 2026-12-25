# Sensitive-data display

- **Mask by default:** account/card identifiers shown partially (last digits per domain policy); full secrets (PINs, CVVs, tokens, full account numbers) are never rendered back, logged, or placed in attributes/titles/tooltips.
- Balances and amounts are sensitive in context: follow the profile's privacy settings (e.g. reveal/hide balance where the product offers it); recents/app-switcher thumbnails and notifications follow the domain's redaction policy — stated in the profile, not invented per screen.
- Error messages must not echo secrets back ("wrong PIN" — never which digits, never the entered value).
- Sensitive screens lock/re-mask on leave/background per the domain contract; verify the behaviour claim needed rather than asserting platform magic.
- Copy/share actions exclude secret fields by construction (allowlist of fields, not blocklist).
- Screenshots in verification reports: redact real-user data before attaching evidence; test fixtures use synthetic values only.
