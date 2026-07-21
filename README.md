# pplx — Perplexity skills for coding agents

Web-grounded answers with citations via the [Perplexity Agent API](https://docs.perplexity.ai), in the open [Agent Skills](https://agentskills.io) `SKILL.md` format — works in Claude Code, Codex CLI, Gemini CLI, Cursor, GitHub Copilot, OpenCode, Goose, and any other harness that supports the spec. Four skills, one dependency-free Python script, no MCP server process.

| Skill | Preset | Use for | Latency |
|---|---|---|---|
| `search` | `fast` | quick lookups, URLs, headlines | seconds |
| `ask` | `low` | general cited Q&A | ~10s |
| `reason` | `medium` | analysis, comparisons, multi-step reasoning | ~30s |
| `research` | `high` | deep multi-source research reports | minutes |

Your agent invokes these automatically when a question needs current web information.

## Setup

Requires Python 3 (standard library only) and a Perplexity API key ([get one here](https://www.perplexity.ai/settings/api)) exported in your shell:

```bash
export PERPLEXITY_API_KEY=pplx-...
```

## Install

### One-liner (any supported agent)

```bash
npx skills add philliping/pplx
```

Uses the [skills CLI](https://github.com/vercel-labs/skills) — detects your installed agents and installs all four skills. Add `-g` for user-level install, `-a <agent>` to target a specific agent.

### Claude Code

```bash
claude plugin marketplace add philliping/pplx
claude plugin install pplx@pplx
```

Or clone straight into your skills directory (auto-loads as `pplx@skills-dir`):

```bash
git clone https://github.com/philliping/pplx ~/.claude/skills/pplx
```

Skills appear as `/pplx:search`, `/pplx:ask`, `/pplx:reason`, `/pplx:research`.

### Any Agent Skills-compatible harness

(Codex CLI, Gemini CLI, Cursor, GitHub Copilot, OpenCode, Goose, Amp, Qwen Code, Junie, Roo Code, …)

```bash
git clone https://github.com/philliping/pplx
cd pplx
./install.sh                      # installs to ~/.agents/skills (cross-tool standard)
./install.sh ~/.codex/skills      # or your harness-specific skills dir
```

Each skill installs as a self-contained `pplx-<name>/` directory (SKILL.md + script). Common harness-specific locations: `~/.codex/skills` (Codex CLI), `~/.gemini/skills` (Gemini CLI), `~/.cursor/skills` (Cursor), `~/.config/opencode/skills` (OpenCode), `~/.config/goose/skills` (Goose), `~/.qwen/skills` (Qwen Code).

### Harnesses without Agent Skills support

Paste this into your `AGENTS.md` / `GEMINI.md` / rules file, adjusting the path:

```markdown
## Web search (Perplexity)

For questions needing current web information, run:
`python3 /path/to/pplx/pplx.py "question" --preset <tier>`
Tiers: fast (quick lookup), low (cited Q&A), medium (reasoning, ~30s),
high (deep research, minutes — run in background). Optional flags:
--recency day|week|month|year, --domains a.com,b.com, --instructions "...".
Output is the answer plus a numbered Sources list.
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

Output is the answer with inline `[n]` citations followed by a numbered `Sources:` list. `--json` dumps the full Agent API response (tool-call trace, raw search results, per-call cost in `usage.cost`). A fifth preset, `xhigh`, adds a code sandbox for open-ended tasks.

## Why the Agent API?

The official Perplexity MCP server still targets the legacy Sonar `chat/completions` endpoints. This plugin uses the newer [Agent API](https://docs.perplexity.ai) (`/v1/agent`) with presets, which replaces the Sonar model lineup (`sonar` → `fast`, `sonar-pro` → `low`, `sonar-reasoning-pro` → `medium`, `sonar-deep-research` → `high`) — and skills load on demand instead of keeping an MCP server process running.

## Repo layout

`pplx.py` at the repo root is the canonical script; each `skills/<name>/` directory carries its own copy so skills stay self-contained when installed individually. After editing the root script, re-sync:

```bash
for s in search ask reason research; do cp pplx.py skills/$s/pplx.py; done
```

## License

MIT
