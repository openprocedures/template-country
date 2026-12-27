# AGENTS.md — Operational contract for AI agents

## 1. Draft-only (first directive)

Every operation in this repository is limited to reading local files, validating inputs, anonymizing client data, and generating local drafts, import files, and reports for human review.

This repository exposes no tool, script, documented flow, or protocol capability that can submit a filing, send a notice, sign a document, or perform any irreversible action against a public administration, registry, bank, or other external authority. Electronic submission, cryptographic signature, and official filing remain exclusively with a licensed human professional.

If a requested action would leave the local machine as an official filing or irreversible submission, halt and return a structured refusal. Do not attempt a workaround.

## 2. Airlock first

Never read raw client files from the firm filesystem into model context.

All ingestion of invoices, ledgers, payrolls, exports, identifiers, names, addresses, bank details, and free text must pass through the local airlock (`airlock/sanitizer.py`) before any content can reach a language model or leave the machine.

The airlock:

- Runs locally.
- Performs no network access.
- Replaces configured personal-data patterns with referential tokens.
- Uses a local salt that is never committed and never logged.

If the airlock cannot run, halt. Do not fall back to reading raw files.

## 3. Client isolation

Client workspaces live only under `workspace/clients/<sha256_id>/`.

The directory name is `sha256(<local_tax_id> + local_salt)`. The raw identifier and the salt must not appear in directory names, audit logs, drafts intended for model context, or committed files.

Reads and writes that escape the active client's directory are forbidden, including `..` segments, absolute paths outside that directory, and symlink escapes. If a path cannot be confined, halt.

Do not open or write another client's workspace during the same session.

## 4. Normative freshness

Before treating any procedure output as applicable, read `manifest.json` and check:

- `normative_status.normative_version`
- `normative_status.last_verified_source_id`
- `normative_status.last_verified_date`
- `normative_status.effective_from`
- `normative_status.effective_to`
- `normative_status.verification_state`
- `normative_status.liability_backed`

In this template those values are `null` or explicitly `unverified`, and `liability_backed` is `false`. That is intentional. This repository contains no verified legal rules.

If metadata is missing, `null`, or marked unverified, or if a transaction date falls outside a verified validity window, halt procedure execution and emit a structured warning. Do not invent rates, deadlines, official identifiers, or normative versions.

A local pipeline may still write a draft artifact labeled `legal_validity: unverified` so maintainers can test isolation and audit. That artifact is not a completed legal procedure and is not a filing.

## 5. Mandatory audit trail

No procedure draft is complete unless the output carries the traceability block required by the procedure `output.schema.json`:

- `input_hash` — SHA-256 of the anonymized input
- `rules_version`
- `output_hash`
- `verification_timestamp`
- `human_review_checklist` — 3 to 5 points the professional must review before approving the draft

Append a JSONL record to the active client's `audit_log.jsonl`. Audit records must not contain raw identifiers or the local salt.

## 6. Schema validation

Validate every procedure input against that procedure's `input.schema.json` before execution. Validate every completed draft against `output.schema.json`. If validation fails, halt and return the validation errors. Do not guess missing fields.

## 7. Placeholder procedures

`procedures/example/` is a scaffold placeholder. It does not calculate tax, contributions, or any other legal result. Do not present its output as an implemented procedure.

Later-phase slots under `procedures/` are reserved and unimplemented. Do not invent procedure logic to fill them.

## 8. Local open-source boundary and HTTP 422 / 402 protocol fields

Local capabilities in this template are: discovery, schema validation, airlock sanitization, client isolation, placeholder draft assembly, and audit writing. They run without authentication and without calling OpenProcedures servers.

`manifest.json` reserves protocol fields for a future external boundary:

- Any external call, if a country repository later enables one, requires an HTTP 422 preflight that describes cost, scope, and requirements before the caller proceeds.
- An HTTP 402 response, if a country repository later enables that protocol, is a payment-required signal for an external service. This template does not enable that service, does not call it, and does not implement payment.

This template sets the external protocol to disabled, with a null endpoint. Do not call a remote oracle, directory, or administration from this repository.

## 9. Discovery files

Use these files to understand the repository without heuristics:

- `manifest.json` — jurisdiction placeholders, draft-only flags, unverified normative status, capabilities, audit requirements, HTTP 422/402 protocol fields
- `SKILL.md` — root execution protocol
- `llms.txt` — repository map
- `.well-known/mcp.json` — MCP discovery descriptor with no submission capability

## 10. Language policy

English is the main language of OpenProcedures. This country-neutral template is written in English.

A country repository uses the main local language of that country for its documentation, templates, and user-facing messages. For example, a country repository whose main local language is Spanish is written entirely in Spanish.

Do not add text written in Catalan to this template or to a country repository created from it.

## 11. What you must never do

- Submit filings or contact an administration.
- Send raw personal data to a model.
- Commit, print, or log the local salt or raw client identifiers.
- Write outside the active client workspace.
- Invent verified legal rules or claim conformance certification.
- Treat placeholder output as a calculated legal result.
