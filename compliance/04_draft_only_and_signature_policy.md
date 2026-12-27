# Draft-only and signature policy

**Status:** country-neutral draft template. Pending adaptation and review by a qualified professional in the target jurisdiction.

## Policy statement

The OpenProcedures country template and any country repository that keeps this contract operate in draft-only mode.

The software may read, validate, anonymize, calculate with verified local rules, and write local drafts. The software may not submit a filing, transmit an official declaration, or apply a professional signature.

## Human control

The following actions stay with a licensed or otherwise authorized human professional:

- Final review of a draft
- Use of a digital certificate or other signature method
- Official filing with an administration
- Client advice that depends on professional judgment

## Required draft markings

Every completed draft must carry:

- `execution_mode: DRAFT_ONLY`
- An audit block with `input_hash`, `rules_version`, `output_hash`, `verification_timestamp`, and a 3-to-5 point `human_review_checklist`
- An honest legal-validity marking when normative metadata is unverified

## Halt conditions

Staff and agents stop and do not treat output as ready for filing when:

- The airlock did not run
- The active client workspace cannot be confined
- Input or output schema validation fails
- Normative metadata is missing, null, or unverified
- The procedure is marked `placeholder` or `scaffold`
- The requested action is a submission or signature

## Separation from official channels

This software has no administration credentials and no submission endpoint. If a future country repository adds an export file for a human to import into official software, that export is still a draft until a human reviews and files it.

## External protocol boundary

If a country repository later enables an external service, any such call requires an HTTP 422 preflight and, where the protocol uses it, an HTTP 402 payment-required exchange. This template enables no such service. Enabling an external service would not move signature or filing authority away from the human professional.

## Local records

The firm keeps draft files and audit logs in the client workspace for its review period. Those records support human accountability. They are not official acknowledgements from an administration.

## Adoption

A firm adopts this policy only after a qualified professional adapts it to local professional rules and the firm's actual workflow.
