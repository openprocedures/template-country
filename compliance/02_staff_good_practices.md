# Staff good-practice guide

**Status:** country-neutral draft template. Pending adaptation and review by a qualified professional in the target jurisdiction.

This guide tells administrative staff what the local system may process and what the airlock is meant to block before any language model sees a file.

## What staff may do

- Collect client exports that the firm is already authorized to hold
- Run the local airlock on those files
- Ask the system to validate anonymized inputs
- Prepare local drafts for a qualified reviewer
- Read the human-review checklist and record the review outcome locally

## What staff must not do

- Paste raw tax identifiers, bank details, or client names into an external chat
- Commit `workspace/` client folders, token maps, or the local salt
- Ask the system to submit a filing, sign a document, or log in to an administration
- Reuse one client's workspace for another client
- Treat a placeholder or unverified draft as a finished legal result
- Disable path checks or audit logging to "save time"

## What the airlock is for

The airlock replaces configured personal-data patterns with tokens such as `[LOCAL_TAX_ID:1]`. In this template the patterns match only synthetic examples. A country repository replaces those patterns with local identifier rules.

After sanitization:

- Model context should contain tokens, not raw identifiers
- The token map stays in the client workspace
- Staff who need to re-identify a draft do so locally, after review rights are confirmed

## What the airlock does not do

- It does not decide whether a legal rule is correct
- It does not submit filings
- It does not replace professional secrecy duties
- It does not make an unverified procedure safe to file

## Daily checklist

1. Confirm you are working in the correct client workspace.
2. Confirm the airlock ran.
3. Confirm the draft is marked draft-only.
4. Confirm normative status before anyone relies on a calculation. In this template the status is unverified.
5. Hand the draft to the professional who will review and, if appropriate, file.

## If something looks wrong

Stop the session. Do not upload the file to a public issue. Tell the firm's reviewer and, if the problem is a software defect, follow `SECURITY.md` with synthetic reproduction steps only.
