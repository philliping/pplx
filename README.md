# pplx — Perplexity skills for Claude Code

A Claude Code plugin that gives Claude web-grounded answers with citations via the [Perplexity Agent API](https://docs.perplexity.ai). Four skills, one dependency-free Python script, no MCP server process.

| Skill | Preset | Use for | Latency |
|---|---|---|---|
| `/pplx:search` | `fast` | quick lookups, URLs, headlines | seconds |
| `/pplx:ask` | `low` | general cited Q&A | ~10s |
| `/pplx:reason` | `medium` | analysis, comparisons, multi-step reasoning | ~30s |
| `/pplx:research` | `high` | deep multi-source research reports | minutes |

Claude also invokes these automatically when a question needs current web information.

## Install

```bash
claude plugin marketplace add philliping/pplx
claude plugin install pplx@pplx
```

Or clone straight into your skills directory (auto-loads as `pplx@skills-dir`):

```bash
git clone https://github.com/philliping/pplx ~/.claude/skills/pplx
```

## Setup

Requires a Perplexity API key ([get one here](https://www.perplexity.ai/settings/api)) exported in your shell:

```bash
export PERPLEXITY_API_KEY=pplx-...
```

## Usage

Inside Claude Code:

```
/pplx:ask what changed in the latest Node.js LTS release?
/pplx:research state of solid-state battery manufacturing in 2026
```

Or run the script directly:

```bash
python3 pplx.py "your question" --preset low \
  [--recency day|week|month|year] \
  [--domains sec.gov,reuters.com] \
  [--instructions "answer in bullet points"] \
  [--json]
```

Output is the answer with inline `[n]` citations followed by a numbered `Sources:` list. `--json` dumps the full Agent API response (tool-call trace, raw search results). A fifth preset, `xhigh`, adds a code sandbox for open-ended tasks.

## Why the Agent API?

The official Perplexity MCP server still targets the legacy Sonar `chat/completions` endpoints. This plugin uses the newer [Agent API](https://docs.perplexity.ai) (`/v1/agent`) with presets, which replaces the Sonar model lineup (`sonar` → `fast`, `sonar-pro` → `low`, `sonar-reasoning-pro` → `medium`, `sonar-deep-research` → `high`) — and skills load on demand instead of keeping an MCP server process running.

## License

MIT
