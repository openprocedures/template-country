# Normative metadata

This directory holds the country-neutral placeholder for legal-source tracking.

## Current state

- `registry.json` is unverified.
- `last_verified_source_id` is `null`.
- No official provision is listed.
- `scripts/check_normative_updates.py` is a non-networking stub. It reads local files only and does not contact a gazette, administration, or other official source.

## Rules

- Do not invent official identifiers or verification dates.
- Do not mark metadata verified without a documented local review.
- Agents halt legal applicability while metadata is unverified.
- A country repository replaces this placeholder with its own official-source history after maintainers verify it.

## Running the stub

```
python normative/scripts/check_normative_updates.py
```

The command prints a local status report. A successful run does not mean that any legal source was checked.
