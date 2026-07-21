---
name: research
description: Use for deep multi-source research — comprehensive reports, due diligence, literature-style surveys across many sources. Slowest Perplexity tier (several minutes).
---

# Perplexity deep research

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/pplx.py" "research task" --preset high [--recency ...] [--domains ...] [--instructions "..."]
```

**Always run this via Bash with `run_in_background: true`** — it takes minutes. `--preset xhigh` adds a code sandbox for open-ended tasks.

Returns a long cited report plus a `Sources:` list. Add `--json` for the full run trace.

`${CLAUDE_PLUGIN_ROOT}` is the plugin root (two directories above this skill's base directory) — substitute the literal path if the variable is unset.
