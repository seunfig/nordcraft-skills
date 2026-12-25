# Amount formatting

- **Store minor units as integers; format only at the display boundary.** Arithmetic on formatted strings or floats is a defect. Conversion (minor → major) happens once, at render, with the currency's exponent from the domain contract — never assumed (some currencies have 0 or 3 decimal places).
- **Locale-correct rendering** via platform formatters (`Intl.NumberFormat` semantics): grouping, decimal separator, currency symbol/code placement follow the user's locale, with the currency code explicit wherever ambiguity is possible.
- **Tabular figures** (`font-variant-numeric: tabular-nums`) for amounts in lists/tables so columns align and updates don't jitter.
- **Never truncate amounts.** Amounts are compared by users; give them room (worst-case data checks apply — long amounts, negative-zero, huge balances).
- **Rounding is explicit:** display rounding must be a named product decision, and the charged/stored value is never silently the rounded display value.
- Sign conventions (debit/credit, +/-) are stated by label or icon + text, not colour alone.
