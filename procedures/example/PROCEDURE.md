# Example procedure (placeholder)

**Status:** `placeholder`. This is not an implemented procedure.

## Purpose

This folder shows the files every OpenProcedures procedure must contain. It exists so maintainers and agents can see the contract without mistaking the template for a country implementation.

This procedure does **not**:

- Calculate tax, contributions, or any other legal result
- Apply rates, thresholds, or deadlines
- Produce an official form
- Submit a filing

## Required files

| File | Role |
| --- | --- |
| `PROCEDURE.md` | Human guide: purpose, inputs, outputs, draft-only limit, review checklist |
| `SKILL.md` | Agent instructions for this folder only |
| `rules.yaml` | Deterministic rules. Here the status is `placeholder` and the rule list is empty |
| `input.schema.json` | JSON Schema for anonymized input |
| `output.schema.json` | JSON Schema for the local draft, including the audit block |
| `examples/` | Synthetic fixtures |

## Inputs

The synthetic example input contains:

- `procedure_id`
- `client_local_tax_id` (synthetic; replaced by the airlock before validation)
- `transaction_date`
- `payload` with synthetic personal-data fields

Raw input must pass through the local airlock before validation or model context.

## Outputs

The local pipeline may write a draft that records:

- `status: placeholder`
- `execution_mode: DRAFT_ONLY`
- `legal_validity: unverified`
- `calculation_performed: false`
- `submission_attempted: false`
- The anonymized input
- A normative warning
- The audit block

That draft is a pipeline artifact for human review and testing. It is not a legal result.

## Draft-only limit

No step in this procedure submits a filing or contacts an administration. A human professional remains responsible for any later official action.

## Human review checklist

1. Confirm the airlock replaced every synthetic identifier in the example.
2. Confirm the draft states that no calculation was performed.
3. Confirm normative metadata is unverified.
4. Confirm the audit block is present and complete.
5. Confirm no file was written outside the active client workspace.

## How a country repository replaces this folder

Create real procedure folders under `procedures/<vertical>/<agency>/<procedure>/`. Keep this example only if it remains clearly marked as a placeholder, or remove it after the country catalog exists. Do not copy empty rules into a real procedure and present them as verified.
