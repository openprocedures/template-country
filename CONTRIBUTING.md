# Contributing

Thank you for helping improve the OpenProcedures country template or a country repository created from it.

## What to contribute

Useful contributions include:

- Clearer maintainer or user documentation
- Stronger airlock, isolation, or audit tests that use synthetic data
- Additional synthetic edge cases
- Corrections that keep the template country-neutral
- Reports of places where a placeholder could be mistaken for an implemented procedure

Do not contribute:

- Real client data, live identifiers, or a local salt
- Invented legal rules presented as verified
- Submission, signature, or administration-login tools
- Empty documentation files

## How to propose a change

1. Open an issue that describes the problem or the proposed improvement. Do not include personal data.
2. Create a branch and keep the change focused.
3. Preserve draft-only mode, airlock-first ingestion, salted hashing, client isolation, and the audit trail.
4. Add or update tests when behavior changes.
5. Run `python -m pip install -r requirements.txt`, `python -m pytest`, and `python scripts/conformance_hook.py`.
6. Open a pull request that explains the change, the safety impact, and the test evidence.

## Review expectations

Reviewers check that:

- `AGENTS.md` still opens with the draft-only directive
- No code path submits a filing or calls an administration
- Documentation remains complete and honest about scaffold status
- Tests still reject path escape and still require the audit fields
- Normative metadata is not marked verified without a documented local review

A review must be recorded before merge.

## Style

Python logic is organized as classes with static functions. Prefer that shape over piles of module-level helpers.

## Country repositories

If you maintain a country repository created from this template, keep the shared topology. Localize patterns, documentation language, and verified rules in that repository. Send template-level fixes back here so every jurisdiction inherits them.
