# Security policy

## Scope

This policy covers the public country template and the local runtime it ships: airlock sanitization, salt handling, client isolation, draft writing, and audit logs.

The template is draft-only. It has no submission interface to any administration.

## Supported versions

The current default branch, `main`, is the supported version of the template. After tagged releases begin, the latest release line is supported. Country repositories created from the template should apply security fixes promptly.

## How to report a vulnerability

Report security issues privately. Do not open a public issue, discussion, or pull request for an unfixed vulnerability.

Preferred channel: GitHub private vulnerability reporting on this repository.

Include:

- A description of the issue
- The affected files or commands
- Reproduction steps that use synthetic data only
- The impact on draft-only mode, airlock isolation, salt handling, or audit integrity

Do not include:

- Real client data
- A live local salt
- Secrets, tokens, or credentials

## What we treat as security-sensitive

- Any path that can read or write outside `workspace/clients/<sha256_id>/`
- Any log, draft, or committed file that contains a raw identifier or the local salt
- Any network call from the airlock or procedure scaffolding
- Any tool that can submit a filing or perform an irreversible external action
- Any weakening of schema validation or audit requirements
- Any workflow that executes untrusted fork code with write tokens or secrets

## Repository protections

This public repository uses secret scanning, push protection, Dependabot alerts and security updates, private vulnerability reporting, read-only default workflow tokens, and approval for first-time external contributor workflow runs. Details and the matching settings for new country repositories are in [docs/REPOSITORY_SETTINGS.md](docs/REPOSITORY_SETTINGS.md).

## Local operator duties

- Generate a unique local salt and keep it off git
- Restrict filesystem access to `workspace/`
- Keep token maps inside the active client workspace
- Review drafts before any human filing step
- Never commit real client data

## Disclosure

Maintainers will acknowledge a complete report, investigate it, and publish a fix or a documented limitation. Credit is given when the reporter wants it and when disclosure is safe.
