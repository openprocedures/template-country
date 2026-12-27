# Integrations

**Status:** documented, not implemented.

Country repositories may later add local adapters that read exports from firm software and write import files. The goal is coexistence with existing systems, not a forced migration.

This template ships no adapter, no vendor mapping, and no official record layout. Invented layouts must not be presented as published specifications.

## Intended adapter rules

When a country repository implements an adapter:

- Run the airlock before any model context is built from an export
- Keep the adapter local
- Write outputs only inside the active client workspace
- Treat generated files as drafts for human import
- Do not add submission or login automation for an administration or a vendor cloud

## Placeholder

`integrations/example_adapter/README.md` marks a reserved adapter slot. It contains no mapping tables.
