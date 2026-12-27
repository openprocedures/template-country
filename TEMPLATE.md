# TEMPLATE.md — Maintainer checklist

Use this checklist to turn `openprocedures/template-country` into a country repository. Do not skip the safety items. Do not invent verified legal rules to fill empty fields.

## 1. Copy the template

1. Create the new repository from this GitHub template.
2. Keep the directory topology. Agents and reviewers rely on the same paths in every country repository.
3. Keep `LICENSE` as the full MIT text unless the organization later publishes a different license decision for that country repository. This template itself stays MIT.
4. Keep `workspace/` git-ignored except for `workspace/clients/.gitkeep`.
5. Apply the repository settings in [docs/REPOSITORY_SETTINGS.md](docs/REPOSITORY_SETTINGS.md): public collaboration features, `main` branch protection, required CI check names, secret scanning, Dependabot, private vulnerability reporting, read-only workflow tokens, and approval for first-time external contributor workflow runs.
6. Update `.github/CODEOWNERS` to the country maintainers.
7. Translate the country repository's documentation, templates, and user-facing messages into that country's main local language. English is the main language of OpenProcedures and of this template. Do not add text written in Catalan.

## 2. Replace placeholders

Search the repository for these placeholders and replace them with jurisdiction values that local maintainers have confirmed:

| Placeholder | Meaning |
| --- | --- |
| `<country_code>` | ISO-style country code used in `manifest.json` |
| `<jurisdiction>` | Human-readable jurisdiction name |
| `<local_tax_id>` | The local client identifier used only as a concept in documentation |

Also replace:

- `manifest.json` → `jurisdiction.country_code` and `jurisdiction.name`
- `manifest.json` → `repository.id` with the new `openprocedures/<country_code>` identifier
- `.well-known/mcp.json` → name and description
- `llms.txt`, `README.md`, `SKILL.md`, and `AGENTS.md` titles and jurisdiction sentences

Do not leave another country's agency names, procedure codes, or identifier names in a repository that is not that country. This template itself stays country-neutral.

Normative field names in this template are country-neutral (`last_verified_source_id`). A country repository may add a jurisdiction-specific alias after maintainers document the official source. Leave values `null` or `unverified` until a qualified local review records a real verification.

## 3. Configure the airlock

1. Read [airlock/README.md](airlock/README.md).
2. Replace every pattern in `airlock/patterns.yaml` with validated local patterns for tax identifiers, bank accounts, addresses, phones, and names.
3. Keep the sanitizer local. Do not add network lookups.
4. Generate a local salt. Store it in `OPENPROCEDURES_LOCAL_SALT` or a git-ignored `.local_salt` file. Never commit the salt. Never log it.
5. Confirm client directories are named `sha256(<local_tax_id> + local_salt)`.
6. Add airlock tests that use synthetic identifiers only and prove that the new patterns are replaced.

## 4. Depend on core schemas

Canonical schemas, including `business_context.schema.json` and the audit structure, live in `openprocedures/core`.

If core is not yet available to depend on:

- Keep the local files under `schemas/` marked as temporary copies of the expected shape.
- Do not present those files as published core schemas.
- When core publishes the canonical schemas, import them as a dependency and stop treating the temporary copies as authoritative.

## 5. Implement procedures

For each priority procedure:

1. Create a self-contained folder under `procedures/<vertical>/<agency>/<procedure>/`.
2. Write complete `PROCEDURE.md` and `SKILL.md` files.
3. Put deterministic calculation rules in `rules.yaml`. Identical inputs must produce identical outputs.
4. Provide valid `input.schema.json` and `output.schema.json`. The output schema must require the audit block.
5. Add synthetic `examples/` and regression cases under `tests/cases/`.
6. Keep calculation logic separate from the agent interface. The agent orchestrates; it does not invent arithmetic.

Until a procedure is implemented, mark it `placeholder` or `scaffold` in `rules.yaml`, `PROCEDURE.md`, `SKILL.md`, and `manifest.json`. Do not pretend that a placeholder calculates anything.

`procedures/example/` and `procedures/later-phase/` show how to mark unimplemented work.

## 6. Normative metadata

1. Keep `normative/registry.json` unverified until local maintainers record real sources.
2. Keep `normative/scripts/check_normative_updates.py` non-networking until a country repository adds a verified local process.
3. Set `liability_backed` to `false` unless a separate, documented coverage arrangement actually exists. This template does not create that arrangement.
4. If metadata is unverified, agents must halt before treating output as legally applicable.

## 7. Compliance pack

The files in `compliance/` are country-neutral draft templates. Before a firm files them:

1. Adapt names, roles, and processing descriptions to the jurisdiction.
2. Have a qualified professional in that jurisdiction review them.
3. Do not present the template text as approved legal advice.

## 8. Integrations

`integrations/` is documented and not implemented. Add adapters only as local import/export helpers. Do not invent official record layouts and present them as published specifications.

## 9. HTTP 422 / 402 protocol fields

`manifest.json` reserves protocol fields for an external boundary:

- `preflight_required` and HTTP 422 mean that any future external call must be preceded by a preflight that describes scope and requirements.
- HTTP 402 is reserved as a payment-required status if a country repository later enables an external service.
- This template keeps `enabled: false` and `endpoint: null`. Do not add a live endpoint, payment flow, or submission tool to the template.

## 10. Checks before review

- [ ] Placeholders replaced or still clearly marked
- [ ] Airlock patterns replaced and tested with synthetic data
- [ ] Salt is local and absent from git
- [ ] Draft-only still declared in `AGENTS.md`, `manifest.json`, and `.well-known/mcp.json`
- [ ] No submission code path exists
- [ ] Unimplemented procedures marked `placeholder` or `scaffold`
- [ ] Normative metadata still honest
- [ ] `python -m pytest` passes
- [ ] `python scripts/conformance_hook.py` passes
- [ ] Documentation listed in the country-template issue remains complete
- [ ] Repository settings in `docs/REPOSITORY_SETTINGS.md` are applied on the new country repository
- [ ] Documentation, templates, and messages are in the country's main local language
- [ ] No text written in Catalan was added
- [ ] Required CI checks still run on every pull request to `main`

## 11. What not to add

- Verified-looking legal rules that have not been reviewed
- Real client data
- The local salt
- Submission or signature tools
- A claim that the later-phase conformance suite has certified the repository
