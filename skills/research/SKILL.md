---
name: research
description: Use for deep multi-source research — comprehensive reports, due diligence, literature-style surveys across many sources. Slowest Perplexity tier (several minutes). Requires PERPLEXITY_API_KEY.
---

# Perplexity deep research

Run the `pplx.py` script located in this skill's own directory (same folder as this SKILL.md):

```bash
python3 "<this-skill-dir>/pplx.py" "research task" --preset high [--recency ...] [--domains ...] [--instructions "..."]
```

**Run this in the background / async if your harness supports it** — it takes several minutes. `--preset xhigh` adds a code sandbox for open-ended tasks.

Returns a long cited report plus a `Sources:` list. Add `--json` for the full run trace.
