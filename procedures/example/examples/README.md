# Example fixtures

These files use synthetic identifiers only. They exist so maintainers and CI can exercise the airlock, schema validation, isolation, and audit trail.

- `synthetic_input.json` is raw synthetic input. It must pass through the local airlock before any model context is built.
- The example procedure does not calculate a legal result. Expected drafts are placeholder artifacts marked `legal_validity: unverified`.

Do not replace these fixtures with real client data.
