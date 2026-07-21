---
name: search
description: Use for quick web lookups — finding URLs, headlines, current facts, prices, or recent news where speed matters more than depth. Fastest Perplexity tier (seconds).
---

# Perplexity quick search

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/pplx.py" "query" --preset fast [--recency day|week|month|year] [--domains a.com,b.com]
```

Returns a short cited answer plus a `Sources:` list. For deeper answers use pplx:ask, pplx:reason, or pplx:research.

`${CLAUDE_PLUGIN_ROOT}` is the plugin root (two directories above this skill's base directory) — substitute the literal path if the variable is unset.
