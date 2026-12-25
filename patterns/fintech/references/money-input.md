# Money input

- Correct input mode (numeric/decimal) and keyboard; paste works and is re-validated like typing.
- Validate against the domain's constraints (min/max, exponent) with inline errors in plain language; **never silently correct an amount** (rounding, clamping, dropping digits) — show what was rejected and why.
- Preserve the entered value on error and on navigation within the flow; losing a typed amount is a defect.
- Format while typing only if the caret behaviour stays sane; otherwise format on blur/confirmation. Thousands separators must not fight the user's editing.
- Amount entry is never the only input path: hardware keyboard / assistive input must work equivalently (see keypad rules).
- Submit is guarded against double activation while a request is in flight (see `pending-and-retry.md`).
