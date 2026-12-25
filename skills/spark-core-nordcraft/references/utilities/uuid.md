# uuid — official reference (Spark Core v1.5.0)

> Source: https://sparkcoredocs.nordcraft.site/docs/uuid (fetched 2026-12-25).

Creates a 20-digit unique ID based on the algorithm that nanoid uses. Inspired by the nanoid package; for more control, check out that package.

> **Reference-form caution (verified, SHIFT spike 01C-SPIKE):** the package exports this
> formula, but a bare unqualified `uuid` function reference in a project variable
> initializer did **not** resolve (live `null`, unknown-formula warning). For variable
> initializers in the native editor, the proven form is the built-in standard-library
> `Id` formula set directly — see the verified-pattern section in
> `skills/spark-core-nordcraft/references/utilities.md`. Always confirm the reference
> form against the installed package/editor before batch use.
