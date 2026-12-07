# agentic-army

One terminal command, `ai`, that routes work across a tiered "army" of AI agents, so the
one paid model (Claude) is saved for the hard problems and free models do the grunt work.

```
Tier 1  Claude Code       paid      hard reasoning, architecture, writing that matters   ai claude
Tier 2  Antigravity       free/wk   browser automation, coding overflow                  ai ag
Tier 3  OpenCode + free   free      everyday agent work, file edits, browser, bulk text  ai, ai do, ai ask
```

Tier 3 runs [OpenCode](https://opencode.ai) (an open-source coding agent) on whichever free
model is available: OpenCode's own free models, Google AI Studio (Gemini), NVIDIA NIM (Kimi,
GLM) and Groq. When a model hits its rate limit, `ai` moves to the next one in the chain.

## How it works

```
you type `ai ...`
   │
   ├─ git pull (background)          get usage logged on your other devices
   ├─ write OpenCode config           providers, model nicknames, browser tool (only if changed)
   ├─ pick a model                    nickname / chain -> skip models with no key or on cooldown
   ├─ run OpenCode                    interactive, or one-shot with automatic fallback
   ├─ log usage                       usage/<device>/<YYYY-MM>.jsonl  (tokens only, never prompts)
   └─ git push (background)           so every device sees the same usage dashboard
```

- **Fallback:** `ai do` tries models in order; on 429/402/403/529 or "quota" errors it parks
  that model for 15 minutes and continues with the next.
- **Browser:** OpenCode gets [Playwright MCP](https://github.com/microsoft/playwright-mcp) in
  extension mode, so the agent drives your real Chrome (your logins), not a headless browser.
- **Sync without conflicts:** each device appends only to its own usage files, so two
  machines can never produce a merge conflict.

## Files

| File | What it is |
|---|---|
| `ai.py` | The whole program (config, git sync, usage log, model picking, OpenCode setup, commands) |
| `models.yaml` | Model nicknames, providers and fallback chains: the only file you normally edit |
| `.env.example` | Template for API keys; copy to `.env` (gitignored) on each device |
| `pyproject.toml` | Installs `ai.py` as the global `ai` command |
| `delegate.md` | `/delegate [model] <task>` for Claude Code: hands work to `ai do` (Claude may also do this on its own) |
| `dashboard/build.py` | Collects usage, Claude Code's session logs and task details into one page |
| `dashboard/template.html` | The dashboard page itself (HTML/CSS/JS, no libraries) |
| `reports/`, `research_notes/` | Research behind the model rankings (free LLM APIs, Dec 2026) |

## Setup (once per device)

```powershell
git clone https://github.com/Zain-Usmani10/agentic-army
cd agentic-army
pip install -e .                 # makes `ai` a global command
npm i -g opencode-ai             # the Tier 3 agent
npm i -g @playwright/mcp         # browser tool (global = starts in <1s instead of ~5s via npx)
copy .env.example .env           # then paste your API keys into .env
ai setup                         # checks keys, writes OpenCode config, installs /delegate
```

For browser tasks, install the **Playwright MCP Bridge** extension in Chrome once.

## Commands

| Command | Use it when |
|---|---|
| `ai` | Everyday: open an agent in this folder and type in English |
| `ai kimi` (any nickname or chain) | You want a specific model |
| `ai "task"` | Open the agent and start on this task immediately |
| `ai do [models] "task"` | One-shot, fire-and-forget, with automatic fallback (`--yes` auto-approves) |
| `ai ask [model] "question"` | Quick answer with no file/browser access (cheapest) |
| `ai claude` / `ai ag` | Open Claude Code / Antigravity here |
| `ai usage` / `ai dash` | Usage table in the terminal / full dashboard: which agent did what, tokens per task, Claude sessions and what they delegated |
| `ai limit claude 5h 42%` | Tell the dashboard your real limit: type `/usage` in Claude Code, copy the % shown. Free models: `ai limit free day 5000` (requests) |
| `ai models` / `ai check` | List nicknames and status / test every model |
| `ai setup` / `ai sync` | First-time checks / manual git pull + push |

Inside Claude Code: `/delegate rename all variables in utils.py to snake_case`.
