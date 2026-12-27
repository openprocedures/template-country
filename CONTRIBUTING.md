# Contributing

This is a public open-source project. Contributions are welcome when they keep the template country-neutral, draft-only, and safe for professional users.

## Before you start

Read:

- [AGENTS.md](AGENTS.md) for the agent safety contract
- [GOVERNANCE.md](GOVERNANCE.md) for roles, review, and merge rules
- [SECURITY.md](SECURITY.md) for private vulnerability reports
- [SUPPORT.md](SUPPORT.md) for questions that are not bugs
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

Do not put real client data, live identifiers, salts, secrets, or credentials in an issue, discussion, pull request, fixture, log, or screenshot.

## Language policy

English is the main language of OpenProcedures. Write contributions to this country-neutral template in English.

A country repository created from this template uses the main local language of that country. Translate that repository's documentation, templates, and user-facing messages into that language. For example, a country repository whose main local language is Spanish is written entirely in Spanish.

Do not add text written in Catalan.

## What to contribute

Useful contributions include:

- Clearer maintainer or user documentation
- Stronger airlock, isolation, or audit tests that use synthetic data
- Additional synthetic edge cases
- Corrections that keep the template country-neutral
- Reports of places where a placeholder could be mistaken for an implemented procedure
- CI, documentation, or collaboration improvements that do not weaken safety checks

Do not contribute:

- Real client data, live identifiers, or a local salt
- Invented legal rules presented as verified
- Submission, signature, or administration-login tools
- Empty documentation files
- Weakened tests, skipped safety checks, or unverified normative claims

## Fork-based workflow

External contributors work from a fork:

1. Fork `openprocedures/template-country`.
2. Create a focused branch on the fork.
3. Open an issue first when the change is more than a trivial documentation fix. Use the issue forms. Do not include personal data.
4. Keep draft-only mode, airlock-first ingestion, salted hashing, client isolation, and the audit trail unchanged.
5. Add or update tests when behavior changes.
6. Run `python -m pip install -r requirements.txt`, `python -m pytest`, and `python scripts/conformance_hook.py`.
7. Open a pull request against `main` and complete the pull request template.

Maintainers with write access may use a branch on this repository. `main` accepts changes only through pull requests.

First-time contributors from a fork may need a maintainer to approve workflow runs before CI starts. That approval is a repository setting, not a reason to skip checks.

## AI-assisted contributions

AI tools may help draft code or documentation. The human contributor remains responsible for the result.

- Review every generated change before opening a pull request.
- Do not paste real client data, salts, or secrets into an AI tool.
- Do not submit generated legal rules as verified.
- Say in the pull request if AI assistance was used for a substantial part of the change.
- Follow `AGENTS.md`: draft-only, airlock first, no invented verified rules.

## Review and merge

A pull request to `main` must:

- Pass the required checks `Template checks and local conformance hook` and `Local conformance hook (Phase 2 suite not wired)`
- Have review conversations resolved
- Receive a recorded review before merge

Reviewers check that:

- `AGENTS.md` still opens with the draft-only directive
- No code path submits a filing or calls an administration
- Documentation remains complete and honest about scaffold status
- Tests still reject path escape and still require the audit fields
- Normative metadata is not marked verified without a documented local review
- No real client data or salt is present

Maintainers merge. Contributors do not merge their own unreviewed work to `main`.

## Style

Python logic is organized as classes with static functions. Prefer that shape over piles of module-level helpers.

## Country repositories

If you maintain a country repository created from this template, keep the shared topology and apply the repository settings in [docs/REPOSITORY_SETTINGS.md](docs/REPOSITORY_SETTINGS.md). Localize patterns, documentation language, and verified rules in that repository. Send template-level fixes back here so every jurisdiction inherits them.
