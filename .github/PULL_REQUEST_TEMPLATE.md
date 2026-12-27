## Summary

Describe the change and why it belongs in the country template.

## Safety impact

- [ ] Draft-only mode is unchanged
- [ ] Airlock-first ingestion is unchanged
- [ ] Client isolation and salted hashing are unchanged
- [ ] Audit requirements are unchanged
- [ ] No real client data, salt, or secret is included
- [ ] No verified legal rule was invented

## AI assistance

- [ ] No substantial AI assistance was used
- [ ] Substantial AI assistance was used, and I reviewed the result

## Test evidence

List the commands you ran and the results.

```
python -m pytest -q
python scripts/conformance_hook.py
```

## Checklist

- [ ] The pull request targets `main`
- [ ] Documentation stays complete and country-neutral
- [ ] Required checks are expected to run: `Template checks and local conformance hook` and `Local conformance hook (Phase 2 suite not wired)`
