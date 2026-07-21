---
name: search
description: Use for quick web lookups — finding URLs, headlines, current facts, prices, or recent news where speed matters more than depth. Fastest Perplexity tier (seconds). Requires PERPLEXITY_API_KEY.
---

# Perplexity quick search

Run the `pplx.py` script located in this skill's own directory (same folder as this SKILL.md):

```bash
python3 "<this-skill-dir>/pplx.py" "query" --preset fast [--recency day|week|month|year] [--domains a.com,b.com]
```

Returns a short cited answer plus a `Sources:` list. For deeper answers use the companion ask, reason, or research skills.
