# Repository settings for this template and for new country repositories

This document records the collaboration and security settings that apply to the public `openprocedures/template-country` repository, and it tells new country maintainers how to apply the same settings. Applying settings is a GitHub administration task. This repository's files do not change those settings by themselves.

## Settings on this repository

The following settings are the intended public-repository baseline.

### Confirmed from the GitHub repository record

- Visibility: public
- Template repository: yes
- Discussions: enabled
- Issues: enabled
- Forking: allowed
- Private vulnerability reporting: enabled
- Secret scanning: enabled
- Secret scanning push protection: enabled
- Dependabot security updates: enabled
- Squash merge: allowed
- Rebase merge: allowed
- Merge commits: disabled
- Delete head branches on merge: enabled

### Configured branch protection and Actions settings

These items were configured by the repository maintainers. This documentation records that configuration. It does not change it.

- `main` requires a pull request before merge
- `main` requires passing CI
- Required check names:
  - `Template checks and local conformance hook`
  - `Local conformance hook (Phase 2 suite not wired)`
- Review conversations must be resolved before merge
- Protection applies to administrators
- Force pushes to `main` are blocked
- Deletion of `main` is blocked
- Dependabot alerts are enabled
- Default workflow token permission is read-only
- Workflow runs from first-time external contributors require approval

Both required checks run on every pull request targeting `main`.

## How a new country maintainer applies the same settings

Do this after creating `openprocedures/<country_code>` from this template. You need administration rights on the new repository.

### 1. Visibility and collaboration features

1. Keep the country repository public if it is an open-source jurisdiction repository.
2. Enable Issues.
3. Enable Discussions.
4. Enable the repository as needed for forks. Allow forking if external contributors should use the fork workflow in `CONTRIBUTING.md`.
5. Prefer squash or rebase merges. Disable merge commits if you want the same history shape as this template.
6. Enable automatic deletion of head branches after merge.

### 2. Branch protection for `main`

In **Settings → Branches** or **Settings → Rules**, protect `main`:

1. Require a pull request before merging.
2. Require status checks to pass.
3. After the first CI run on the new repository, select these check names if the workflows were copied unchanged:
   - `Template checks and local conformance hook`
   - `Local conformance hook (Phase 2 suite not wired)`
4. Require conversations to be resolved before merging.
5. Include administrators.
6. Block force pushes.
7. Block branch deletion.
8. Do not allow bypass that skips the required checks.

If a country repository renames a workflow job, update the required check names to match. Do not drop the checks.

### 3. Security features

In **Settings → Code security**:

1. Enable secret scanning.
2. Enable push protection.
3. Enable Dependabot alerts.
4. Enable Dependabot security updates.
5. Enable private vulnerability reporting.
6. Keep code scanning enabled by leaving `.github/workflows/codeql.yml` in place, or by enabling GitHub's default CodeQL setup if you replace that workflow.

### 4. Actions permissions

In **Settings → Actions → General**:

1. Set workflow permissions to read repository contents by default.
2. Do not grant write permission to the default `GITHUB_TOKEN` unless a specific workflow documents why it needs a narrower extra permission, such as CodeQL uploading results.
3. Require approval for workflow runs from first-time external contributors.
4. Do not use `pull_request_target` to run untrusted fork code with a write token or secrets.

### 5. Collaboration files to keep

Keep these files and update only the country-specific names:

- `CONTRIBUTING.md`
- `GOVERNANCE.md`
- `SECURITY.md`
- `SUPPORT.md`
- `CODE_OF_CONDUCT.md`
- `.github/CODEOWNERS` — replace `@acrespillo` with the country maintainers
- `.github/PULL_REQUEST_TEMPLATE.md`
- `.github/ISSUE_TEMPLATE/`
- `.github/dependabot.yml`
- `.github/workflows/ci.yml`
- `.github/workflows/conformance-hook.yml`
- `.github/workflows/codeql.yml`
- `.github/workflows/dependency-review.yml`

### 6. Verify

1. Open a test pull request to `main`.
2. Confirm both required checks start.
3. Confirm a direct push to `main` is rejected.
4. Confirm a public issue cannot be used as the security-report channel.
5. Confirm Discussions is available for support questions.

## What not to do

- Do not weaken branch protection to land an urgent change.
- Do not disable secret scanning or push protection.
- Do not document a setting as enabled unless it is actually enabled on that repository.
- Do not put real client data in a public issue while testing these settings.
