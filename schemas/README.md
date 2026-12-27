# Temporary local schemas

Canonical schemas, including `business_context.schema.json` and the audit structure, live in `openprocedures/core`.

That repository is not yet available as a dependency for this template. The files in this directory are **temporary local copies of the expected shape**. They are not published core schemas.

When core publishes the canonical schemas, a country repository should depend on those schemas and stop treating these temporary copies as authoritative.

Procedure schemas under `procedures/example/` are likewise local to the placeholder procedure.
