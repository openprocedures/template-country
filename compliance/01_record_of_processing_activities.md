# Draft record of processing activities

**Status:** country-neutral draft template. Pending adaptation and review by a qualified professional in the target jurisdiction. This text is not a completed legal filing and does not claim that any specific statute has been satisfied.

## 1. Controller

- Firm name: `<firm_name>`
- Jurisdiction: `<jurisdiction>`
- Contact for data-protection questions: `<privacy_contact>`
- Review date: `<review_date>`

The firm remains the controller of client data. This template repository is not a controller and does not receive client data.

## 2. Purpose of processing

The firm uses a local OpenProcedures country repository to:

- Read client exports that the firm already holds
- Anonymize personal data through a local airlock
- Validate draft inputs against local schemas
- Prepare draft calculations, import files, and review reports
- Keep a local audit trail of draft preparation

The purpose is assistance with professional preparation. The purpose is not official filing, not model training by a third party, and not sale of client data.

## 3. Categories of data

Depending on the country repository and the firm's work, local files may contain:

- Client local tax identifiers
- Names, addresses, phone numbers, and email addresses
- Bank-account details
- Accounting, payroll, or administrative source documents
- Draft outputs and review notes

This template uses only synthetic examples. A country repository must list the real categories it processes after local review.

## 4. Categories of data subjects

Typical categories, to be confirmed locally:

- Clients of the firm
- Counterparties named in client documents
- Employees or officers named in client documents

## 5. Local processing path

1. Source files stay on the firm's systems.
2. The local airlock replaces configured identifiers with referential tokens.
3. A client workspace is created under `workspace/clients/<sha256_id>/`, where the directory name is `sha256(<local_tax_id> + local_salt)`.
4. Drafts and the audit log stay in that workspace.
5. A human professional reviews the draft.
6. Official filing, if any, is a separate human action outside this software.

## 6. Recipients

In the intended local configuration:

- Firm staff who already have a professional need to see the file
- A language model only after airlock sanitization, and only if the firm chooses to use a model
- No public administration through this software

If the firm later enables an external service in a country repository, that recipient must be added to this record after review. This template enables no external service.

## 7. International transfers

The intended configuration keeps processing on the firm's local infrastructure. If a firm sends sanitized context to an external model, the firm must record that transfer and the safeguards that apply in its jurisdiction. This template does not perform that transfer.

## 8. Retention

- Raw source files follow the firm's existing retention rules.
- Client workspaces remain local and git-ignored.
- Token maps stay inside the active client workspace.
- The local salt is stored separately, never committed, and never logged.
- Audit logs stay with the client workspace for the firm's review period.

## 9. Security measures

- Draft-only execution
- Airlock-first ingestion
- Salted workspace names
- Path confinement, including rejection of `..` and symlink escapes
- Audit trail without raw identifiers or the salt
- No submission tools

## 10. Review

This draft must be adapted to the firm's actual processing and reviewed by a qualified professional before use. Record the reviewer, the date, and the jurisdiction-specific changes in the firm's own file.
