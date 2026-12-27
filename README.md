# OpenProcedures country template

This repository is the official public template for a new OpenProcedures country repository. Local maintainers copy it to start a jurisdiction such as a future `openprocedures/<country_code>` repository. The layout, agent contract, airlock, client isolation, and audit trail are shared so that a person or agent who can navigate one country repository can navigate the next.

**This template contains no implemented procedures.** The folder `procedures/example/` is a scaffold placeholder. It does not calculate tax, contributions, or any other legal result.

English is the main language of OpenProcedures, and this country-neutral template is written in English. A country repository created from it uses the main local language of that country for documentation, templates, and messages. Do not add text written in Catalan.

## Guarantees

- **Local-first and airlock-first.** Client data is anonymized on the local machine before any content can reach a language model or leave the computer. The airlock performs no network access.
- **Draft-only.** No tool in this repository can submit a filing or perform an irreversible action against an administration. Outputs are local drafts, import files, and reports for human review. Signature and official filing stay with the licensed professional.
- **Salted client isolation.** Each client workspace is named `sha256(<local_tax_id> + local_salt)`. The salt is local, never committed, and never logged. Reads and writes that escape the active client directory are rejected.
- **Audit trail.** Completed drafts carry `input_hash`, `rules_version`, `output_hash`, `verification_timestamp`, and a 3-to-5 point `human_review_checklist`. Per-client events append to `audit_log.jsonl`.
- **MIT license.** This repository is licensed under the MIT License. See [LICENSE](LICENSE). You may use, copy, modify, and distribute the template, including commercially, provided the copyright and permission notice are kept.

## What this template is not

- It is not a country implementation.
- It does not contain verified legal rules, rates, deadlines, or official identifiers.
- Normative metadata in `manifest.json` is `null` or explicitly `unverified`. `liability_backed` is `false`.
- It does not claim certification from `openprocedures/conformance`. That suite is a later-phase project and is not wired yet. CI runs this template's own checks through a documented hook.
- Canonical schemas live in `openprocedures/core`. That repository is not yet available as a dependency. Local schema files under `schemas/` and `procedures/example/` are temporary copies of the expected shape. They are not published core schemas.

## Layout

```
AGENTS.md  SKILL.md  llms.txt  manifest.json
LICENSE
README.md  TEMPLATE.md
CONTRIBUTING.md  GOVERNANCE.md  SECURITY.md  SUPPORT.md  CODE_OF_CONDUCT.md
docs/USER.md  docs/REPOSITORY_SETTINGS.md
.well-known/mcp.json
compliance/                  draft templates, country-neutral
procedures/
  example/                   placeholder procedure
  later-phase/               reserved unimplemented slot
airlock/                     patterns.yaml  sanitizer.py  vault_policy.json
workspace/clients/           git-ignored except for a kept placeholder
integrations/                documented, not implemented
schemas/                     temporary local copies of expected core shapes
tests/cases/
normative/                   unverified registry + non-networking check stub
.github/workflows/           CI plus conformance-suite hook
```

## Instantiate a country repository

1. Create a new repository from this template.
2. Follow [TEMPLATE.md](TEMPLATE.md): replace `<country_code>`, `<jurisdiction>`, and `<local_tax_id>` placeholders; configure local identifier patterns in `airlock/patterns.yaml`; keep unimplemented procedures marked `placeholder` or `scaffold`.
3. Depend on the canonical schemas from `openprocedures/core` when they are published. Until then, keep local schemas marked as temporary copies.
4. Implement each priority procedure with deterministic rules in `rules.yaml`, human documentation in `PROCEDURE.md`, and agent instructions in `SKILL.md`. Keep calculation logic separate from the agent interface.
5. Keep draft-only mode, airlock-first ingestion, salted hashing, client isolation, and the audit trail unchanged.
6. Apply the public collaboration and security settings in [docs/REPOSITORY_SETTINGS.md](docs/REPOSITORY_SETTINGS.md).
7. Run `python -m pytest` and `python scripts/conformance_hook.py` before asking for review.

## Who reads which document

| Reader | Start here |
| --- | --- |
| Agent | [AGENTS.md](AGENTS.md), [SKILL.md](SKILL.md), [llms.txt](llms.txt), [manifest.json](manifest.json) |
| Maintainer | [TEMPLATE.md](TEMPLATE.md), [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), [docs/REPOSITORY_SETTINGS.md](docs/REPOSITORY_SETTINGS.md) |
| Professional user | [docs/USER.md](docs/USER.md), [compliance/](compliance/) |
| Support question | [SUPPORT.md](SUPPORT.md) |
| Security report | [SECURITY.md](SECURITY.md) |

## License

MIT. The full license text is in [LICENSE](LICENSE).
