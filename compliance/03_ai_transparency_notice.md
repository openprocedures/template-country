# Draft AI transparency notice

**Status:** country-neutral draft template. Pending adaptation and review by a qualified professional in the target jurisdiction. This notice does not claim compliance with any named AI statute.

## Who this notice is for

This notice is for firm staff and, where the firm decides it is appropriate, for clients who ask how AI-assisted draft preparation works.

## What the system is

An OpenProcedures country repository is a local assistant that helps prepare drafts. In the intended design:

- A language model may translate instructions and orchestrate steps
- Deterministic local rules, once a country repository implements and verifies them, perform calculations
- This template contains no implemented calculation rules

The system is not a licensed professional and is not an administration.

## What the system does

- Reads local files after airlock sanitization
- Validates inputs against schemas
- Writes local drafts, warnings, and audit records
- Asks a human to review the result

## What the system does not do

- It does not submit filings
- It does not sign documents
- It does not keep raw client identifiers in model context when the airlock is used correctly
- It does not treat unverified normative metadata as a legal opinion

## Human oversight

A qualified professional remains responsible for:

- Deciding whether a draft is usable
- Checking the human-review checklist
- Signing and filing, if a filing is required
- Explaining the result to the client

## Data used with a model

If the firm uses a language model:

1. Run the local airlock first.
2. Send tokens and non-identifying draft structure, not raw identifiers.
3. Keep the token map on the local machine.
4. Do not use client files to train a third-party model.

## Limits and errors

Drafts can be incomplete or wrong, especially while a country repository still marks procedures as `placeholder` or `scaffold`. Unverified normative metadata is a halt condition for legal applicability. Staff must not hide those limits from a reviewer.

## Contact

Questions about this notice go to `<privacy_contact>` at `<firm_name>` after the firm adapts the template.
