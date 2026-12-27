# Governance

This document describes technical governance for `openprocedures/template-country` and for country repositories created from it. It covers maintainership, review, and compatibility. It does not describe commercial programs.

## Purpose

The template exists so that every country repository shares one safe topology: draft-only execution, local airlock, salted client isolation, and an audit trail. Governance keeps that topology stable while local communities maintain their own procedures.

## Roles

- **Template maintainers** review changes to this repository, protect the shared contract, and reject changes that weaken draft-only mode, isolation, or audit requirements.
- **Country maintainers** instantiate the template, replace placeholders, configure local airlock patterns, and maintain verified local procedures in their own repository.
- **Contributors** propose documentation, tests, and code through issues and pull requests.
- **Reviewers** record a review before merge. Review is technical: safety, honesty of status, tests, and documentation completeness.

## Decision making

1. Safety contract changes (`AGENTS.md`, draft-only flags, airlock requirements, isolation, audit fields) require explicit maintainer review.
2. Documentation corrections may be merged when they keep the template country-neutral and complete.
3. A country repository may add local procedures without changing this template, provided it keeps the shared layout and safety contract.
4. If this template and a country repository disagree on a safety rule, the stricter local control may add protection. A country repository may not remove draft-only mode, airlock-first ingestion, salted hashing, client isolation, or the audit trail.

## Compatibility

Country repositories should:

- Keep the root discovery files (`AGENTS.md`, `SKILL.md`, `llms.txt`, `manifest.json`, `.well-known/mcp.json`)
- Depend on canonical schemas from `openprocedures/core` when those schemas are published
- Mark unimplemented procedures as `placeholder` or `scaffold`
- Keep normative metadata honest

The later-phase `openprocedures/conformance` suite is the intended automated compatibility check. Until that suite exists, this repository's CI and local conformance hook are the available checks. Passing them is not certification.

## Changes to this template

1. Propose the change in an issue.
2. Implement it on a branch.
3. Keep documentation complete.
4. Run the local tests and conformance hook.
5. Record review before merge.

## Security and conduct

Security reports follow `SECURITY.md`. Participation follows `CODE_OF_CONDUCT.md`.

## License

This template is licensed under the MIT License in `LICENSE`.
