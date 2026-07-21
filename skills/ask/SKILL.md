---
name: ask
description: Use for general web-grounded questions needing a solid cited answer — documentation lookups, "what is / how does / what's the latest" questions beyond training data. Balanced Perplexity tier (~10s).
---

# Perplexity ask

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/pplx.py" "question" --preset low [--recency day|week|month|year] [--domains a.com,b.com] [--instructions "..."]
```

Returns the answer with inline `[n]` citations plus a `Sources:` list. Escalate to pplx:reason for analysis or pplx:research for reports.

`${CLAUDE_PLUGIN_ROOT}` is the plugin root (two directories above this skill's base directory) — substitute the literal path if the variable is unset.
