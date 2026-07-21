---
name: reason
description: Use for web-grounded analysis requiring multi-step reasoning — comparisons, trade-off evaluations, "which is better / why did X happen" questions that need both current sources and thinking. Mid Perplexity tier (~30s).
---

# Perplexity reason

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/pplx.py" "question" --preset medium [--recency day|week|month|year] [--domains a.com,b.com] [--instructions "..."]
```

Returns a reasoned, cited answer. For exhaustive multi-source reports use pplx:research instead.

`${CLAUDE_PLUGIN_ROOT}` is the plugin root (two directories above this skill's base directory) — substitute the literal path if the variable is unset.
