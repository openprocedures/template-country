# SKILL.md — Root execution protocol

This file is the root agent protocol for a repository instantiated from the OpenProcedures country template. Procedure folders add their own `SKILL.md`. Load only the procedure folder you need.

## Mode

- Execution mode: `DRAFT_ONLY`
- Airlock required: yes
- Personal-data retention by this protocol: zero raw identifiers in model context
- Submission tools: none

## Discovery

1. Read `manifest.json`.
2. Confirm `repository.execution_mode` is `DRAFT_ONLY`.
3. Confirm `repository.airlock_required` is `true`.
4. Read `normative_status`. If `verification_state` is not `verified`, or required normative fields are `null`, do not treat any procedure output as legally applicable.
5. Read `capabilities.local_oss_procedures` for available folders and honest status values (`placeholder`, `scaffold`, or a later implemented status).
6. Read `capabilities.paid_extensions_x402`. In this template the external protocol is disabled and the endpoint is `null`.

## Local execution sequence

1. **Refuse irreversible work.** If the user asks to submit, sign, or file with an administration, stop and explain that a human professional must perform that step.
2. **Load the local salt** from `OPENPROCEDURES_LOCAL_SALT` or `.local_salt`. If it is missing, stop. Never print the salt.
3. **Airlock first.** Pass raw text, JSON, or CSV through `airlock/sanitizer.py`. Do not place raw identifiers in model context.
4. **Isolate the client.** Derive `sha256(<local_tax_id> + local_salt)` and confine every path to `workspace/clients/<sha256_id>/`.
5. **Validate input** against the procedure `input.schema.json` after sanitization.
6. **Check normative freshness.** If metadata is unverified or the transaction date is outside a verified window, emit a structured warning and halt legal applicability.
7. **Execute only deterministic local rules.** If `rules.yaml` has status `placeholder` or an empty rule list, do not invent a calculation.
8. **Write a local draft** under the client `drafts/` directory.
9. **Attach the audit block** required by `output.schema.json` and append `audit_log.jsonl`.
10. **Return the draft for human review.** Do not submit it.

The template helper for this sequence is `runtime.pipeline.DraftPipeline`.

## Placeholder procedure

`procedures/example/` is a scaffold. Its skill file explains the required files and states that no calculation is implemented. Follow that file if you are asked to exercise the template pipeline.

## External protocol boundary (HTTP 422 / 402)

This template implements no external service call.

If a country repository later enables an external capability:

1. The agent must perform an HTTP 422 preflight that describes scope, requirements, and any cost or approval needed.
2. The user or the calling budget must approve that preflight before the agent continues.
3. An HTTP 402 response means the external service requires payment before it will proceed.
4. This template keeps that capability disabled. Do not call a remote endpoint from this repository.

## Outputs

Acceptable outputs are local drafts, local import files, structured warnings, and audit records. Unacceptable outputs are official filings, signatures, and any claim that unverified rules were applied.
