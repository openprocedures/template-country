# Local airlock

The airlock is the first processing step for client data. It runs on the local machine and performs no network access.

## Files

| File | Role |
| --- | --- |
| `patterns.yaml` | Example personal-data patterns. A country repository must replace them. |
| `sanitizer.py` | `AirlockSanitizer` class with static functions for text, JSON, and CSV |
| `workspace.py` | `ClientWorkspace` class: salted hashes and path confinement |
| `audit.py` | `AuditTrail` class: traceability block and JSONL writer |
| `salt.py` | `LocalSalt` class: load the local salt without logging it |
| `vault_policy.json` | Retention rules. Contains no salt and no client identifiers |

## Salt handling

Client workspace names are `sha256(<local_tax_id> + local_salt)`.

Configure the salt in one of these local places:

1. Environment variable `OPENPROCEDURES_LOCAL_SALT`
2. Git-ignored file `.local_salt` at the repository root

Rules:

- Never commit the salt
- Never log the salt
- Never write the salt into drafts, audit logs, or model context
- Use a unique salt per installation
- If the salt may have been exposed, rotate it locally and recompute workspace names

Tests use synthetic salts that are not production secrets.

## Sanitization

`AirlockSanitizer` loads `patterns.yaml` and replaces matches with tokens such as `[LOCAL_TAX_ID:1]`. The same raw value reuses the same token in one run. The token map is written only inside the active client workspace.

The example patterns match synthetic template values (`SYNTH-TAX-0001`, `PERSON-ALPHA`, and similar). They are not identifier specifications for any jurisdiction.

## Isolation

`ClientWorkspace` rejects:

- `..` path segments
- Absolute paths
- Symlinks that resolve outside the active client directory

## What the airlock does not do

- It does not submit filings
- It does not verify legal rules
- It does not send data to a model by itself
