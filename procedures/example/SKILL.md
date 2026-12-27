# SKILL.md — Example procedure (placeholder)

Load this folder only when you need the template example. Do not load other procedure folders into the same context unless the user asked for them.

## Status

This procedure is a `placeholder`. It does not calculate anything. If the user asks for a legal result, say that the template has no implemented procedures and stop.

## Allowed actions

1. Read `PROCEDURE.md`, `rules.yaml`, and the schemas in this folder.
2. Require airlock sanitization of the input.
3. Validate the anonymized input against `input.schema.json`.
4. Confirm `rules.yaml` still has `status: placeholder` and an empty `rules` list.
5. If a local draft is requested for pipeline testing, write only a placeholder draft with `calculation_performed: false` and a complete audit block.
6. Return the draft and the human-review checklist.

## Forbidden actions

- Inventing rates, deadlines, or official identifiers
- Presenting the draft as a completed legal procedure
- Submitting or signing anything
- Reading or writing outside the active client workspace
- Skipping the normative freshness check

## Normative check

Read `manifest.json`. In this template, normative metadata is unverified. Emit the structured warning and do not treat the draft as legally applicable.

## Audit

The output must include `input_hash`, `rules_version`, `output_hash`, `verification_timestamp`, and a 3-to-5 point `human_review_checklist`. Append the client `audit_log.jsonl` without raw identifiers or the salt.
