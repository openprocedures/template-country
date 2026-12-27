# Security policy

## Scope

This policy covers the country template and the local runtime it ships: airlock sanitization, salt handling, client isolation, draft writing, and audit logs.

The template is draft-only. It has no submission interface to any administration.

## Supported versions

The current default branch is the supported version of the template. Country repositories created from it should apply security fixes promptly.

## How to report a vulnerability

Report security issues privately to the repository maintainers through GitHub private vulnerability reporting if it is enabled, or by contacting the organization owners through a private channel they publish.

Include:

- A description of the issue
- The affected files or commands
- Reproduction steps that use synthetic data only
- The impact on draft-only mode, airlock isolation, salt handling, or audit integrity

Do not include:

- Real client data
- A live local salt
- Secrets, tokens, or credentials

Do not open a public issue for an unfixed vulnerability that would expose personal data or a salt.

## What we treat as security-sensitive

- Any path that can read or write outside `workspace/clients/<sha256_id>/`
- Any log, draft, or committed file that contains a raw identifier or the local salt
- Any network call from the airlock or procedure scaffolding
- Any tool that can submit a filing or perform an irreversible external action
- Any weakening of schema validation or audit requirements

## Local operator duties

- Generate a unique local salt and keep it off git
- Restrict filesystem access to `workspace/`
- Keep token maps inside the active client workspace
- Review drafts before any human filing step

## Disclosure

Maintainers will acknowledge a complete report, investigate it, and publish a fix or a documented limitation. Credit is given when the reporter wants it and when disclosure is safe.
