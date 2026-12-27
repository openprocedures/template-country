# User guide for professionals

This guide is for accountants, tax advisors, administrative managers, and other professionals who will use a country repository created from this template. The template itself contains no implemented procedures.

## What you can expect

A country repository built from this template is a local assistant for preparing drafts. It is designed to sit beside the software you already use. It does not replace your professional judgment, your signature, or your filing credentials.

You should see four practical guarantees:

1. **Local processing.** Client files are anonymized on your machine before any language model sees them.
2. **Draft-only work.** The system prepares drafts and reports. It does not submit filings.
3. **No forced migration.** Adapters, when a country repository implements them, are import and export helpers. This template documents that boundary and does not ship adapters.
4. **Open source under MIT.** You can inspect the code and run it locally.

## What you must still do

- Review every draft.
- Keep the local salt and any token maps under your control.
- Use only synthetic or properly authorized client data in tests.
- File official documents yourself, with your own credentials, after review.
- Have a qualified professional adapt the compliance drafts in `compliance/` before you place them in a firm manual.

## How a session should run

1. Start from anonymized or airlock-processed inputs. Do not paste raw client identifiers into a chat with an external model.
2. Confirm the repository is in draft-only mode.
3. Confirm normative metadata. In this template it is unverified, so no legal calculation should be treated as applicable.
4. Read the draft and the human-review checklist.
5. Approve, correct, or discard the draft. Official submission is a separate human step.

## Where drafts live

Each client has an isolated local folder:

`workspace/clients/<sha256_id>/`

That folder can contain:

- `business_context.json` — anonymized profile
- `drafts/` — generated drafts
- `audit_log.jsonl` — local execution log
- `token_map.json` — local de-anonymization map; do not send this file to a model

`workspace/` is git-ignored so client data is not committed.

## Compliance pack

Open `compliance/` if you are preparing a firm data-protection file. The documents explain local processing, the airlock, staff practice, AI transparency, and draft-only signature policy. They are templates. They are not a completed legal opinion.

## How to report a problem

- Procedure or documentation errors: open an issue in the country repository, without attaching real client data.
- Security issues: follow `SECURITY.md` and do not file a public issue that contains secrets or personal data.

## Honest limits of this template

This repository does not calculate a tax or prepare an official form. It shows the safe path a country repository must follow when those procedures are later implemented.
