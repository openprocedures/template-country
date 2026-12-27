# Governance

This document describes technical governance for the public `openprocedures/template-country` repository and for country repositories created from it. It covers maintainership, review, merge rules, releases, and compatibility. It does not describe commercial programs.

## Purpose

The template exists so that every country repository shares one safe topology: draft-only execution, local airlock, salted client isolation, and an audit trail. Governance keeps that topology stable while local communities maintain their own procedures.

English is the main language of OpenProcedures. This template stays in English. Each country repository uses the main local language of that country. Text written in Catalan is not used.

## Roles

- **Template maintainers** review changes to this repository, protect the shared contract, and reject changes that weaken draft-only mode, isolation, or audit requirements. The current code owner is `@acrespillo`.
- **Country maintainers** instantiate the template, replace placeholders, configure local airlock patterns, apply the repository settings in [docs/REPOSITORY_SETTINGS.md](docs/REPOSITORY_SETTINGS.md), and maintain verified local procedures in their own repository.
- **Contributors** propose documentation, tests, and code through issues and fork-based pull requests.
- **Reviewers** record a review before merge. Review is technical: safety, honesty of status, tests, and documentation completeness.

## Decision making

1. Safety contract changes (`AGENTS.md`, draft-only flags, airlock requirements, isolation, audit fields) require explicit maintainer review.
2. Documentation corrections may be merged when they keep the template country-neutral and complete.
3. A country repository may add local procedures without changing this template, provided it keeps the shared layout and safety contract.
4. If this template and a country repository disagree on a safety rule, the stricter local control may add protection. A country repository may not remove draft-only mode, airlock-first ingestion, salted hashing, client isolation, or the audit trail.
5. Disagreement that is not a safety issue is resolved in the pull request or in Discussions. Maintainers decide when consensus is not reached.

## Review and merge rules

- `main` is protected. Changes land through pull requests.
- Required status checks are `Template checks and local conformance hook` and `Local conformance hook (Phase 2 suite not wired)`.
- Review conversations must be resolved before merge.
- Protection applies to administrators.
- Force pushes and deletion of `main` are blocked.
- A review must be recorded before merge.
- CI checks are not skipped to land a change.

## Releases and versioning

This template uses semantic version tags on `main` after the change has been reviewed and merged.

- `MAJOR` changes break the shared country-repository contract.
- `MINOR` changes add compatible template capability or documentation.
- `PATCH` changes fix defects without changing the contract.

A release note states what changed, whether country repositories must update, and that the later-phase conformance suite is still not a certification authority for this template. Country repositories version their own procedure implementations separately.

Until the first tag exists, `main` is the supported line. Consumers should pin a commit or tag once releases begin.

## Compatibility

Country repositories should:

- Keep the root discovery files (`AGENTS.md`, `SKILL.md`, `llms.txt`, `manifest.json`, `.well-known/mcp.json`)
- Depend on canonical schemas from `openprocedures/core` when those schemas are published
- Mark unimplemented procedures as `placeholder` or `scaffold`
- Keep normative metadata honest
- Apply the public-repository collaboration and security settings documented for maintainers

The later-phase `openprocedures/conformance` suite is the intended automated compatibility check. Until that suite exists, this repository's CI and local conformance hook are the available checks. Passing them is not certification.

## Changes to this template

1. Propose the change in an issue when it is more than a trivial fix.
2. Implement it on a fork or branch.
3. Keep documentation complete.
4. Run the local tests and conformance hook.
5. Open a pull request to `main`.
6. Record review before merge.

## Security, support, and conduct

Security reports follow [SECURITY.md](SECURITY.md). Usage questions follow [SUPPORT.md](SUPPORT.md). Participation follows [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License

This template is licensed under the MIT License in [LICENSE](LICENSE).
