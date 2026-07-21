---
name: ask
description: Use for general web-grounded questions needing a solid cited answer — documentation lookups, "what is / how does / what's the latest" questions beyond training data. Balanced Perplexity tier (~10s). Requires PERPLEXITY_API_KEY.
---

# Perplexity ask

Run the `pplx.py` script located in this skill's own directory (same folder as this SKILL.md):

```bash
python3 "<this-skill-dir>/pplx.py" "question" --preset low [--recency day|week|month|year] [--domains a.com,b.com] [--instructions "..."]
```

Returns the answer with inline `[n]` citations plus a `Sources:` list. Escalate to the companion reason skill for analysis or the research skill for reports.
