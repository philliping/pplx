---
name: reason
description: Use for web-grounded analysis requiring multi-step reasoning — comparisons, trade-off evaluations, "which is better / why did X happen" questions that need both current sources and thinking. Mid Perplexity tier (~30s). Requires PERPLEXITY_API_KEY.
---

# Perplexity reason

Run the `pplx.py` script located in this skill's own directory (same folder as this SKILL.md):

```bash
python3 "<this-skill-dir>/pplx.py" "question" --preset medium [--recency day|week|month|year] [--domains a.com,b.com] [--instructions "..."]
```

Returns a reasoned, cited answer. For exhaustive multi-source reports use the companion research skill instead.
