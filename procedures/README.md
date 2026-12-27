# Procedures

Each procedure folder is self-contained. An agent that needs one procedure loads that folder only: `PROCEDURE.md`, `SKILL.md`, `rules.yaml`, `input.schema.json`, `output.schema.json`, and `examples/`.

## Status values

| Status | Meaning |
| --- | --- |
| `placeholder` | The folder exists so the layout is visible. No calculation is implemented. |
| `scaffold` | Files exist, but rules are not verified or not implemented. |
| `implemented` | A country repository may use this status only after local rules are implemented and reviewed. This template does not use it. |

## Current catalog

| Path | Status | Notes |
| --- | --- | --- |
| `procedures/example/` | `placeholder` | Required-file example. Does not calculate. |
| `procedures/later-phase/` | `placeholder` | Reserved slot for procedures a country repository will add later. |

## Rules for country maintainers

- Keep calculation logic in `rules.yaml` and local engines, not in agent prose.
- Keep agent instructions in `SKILL.md`.
- Keep human guidance in `PROCEDURE.md`.
- Use synthetic examples only.
- Do not invent verified legal rules.
