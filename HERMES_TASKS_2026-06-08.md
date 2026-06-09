# Clara Agent Task Guide

Date: 2026-06-08
Repo: `/Users/zhouwei/Desktop/clara-agent`
Executor: Hermes
Reviewer: Codex / user

## Purpose

This repo is a Clara Agent fork trimmed from Hermes Agent. Hermes should help with bounded implementation tasks, but every task must be small, file-scoped, and independently verifiable.

Do not do broad cleanup in one pass. Fix the runtime boundary first, then brand/config cleanup, then module deletion.

## Target Product Boundary

Clara should keep:

- macOS local CLI
- local one-shot and interactive agent runs
- Feishu gateway
- MiMo / DeepSeek / Grok / OpenAI-compatible model providers
- local markdown memory for now
- future Memoria integration
- local terminal, file, web, skills, MCP, cron, browser/computer-use only where already working

Clara should not expose as active product surface:

- Telegram, Slack, WhatsApp, Matrix, Signal, DingTalk, WeCom, Weixin, SMS, email, BlueBubbles, Yuanbao, API server, generic webhook messaging
- Codex CLI / Claude Code CLI integration as a first-class Clara feature
- Nous Portal subscription/account flows
- large web dashboard as a core feature
- Termux / Android / Windows specific behavior
- remote execution backends that were removed or stubbed, such as Modal, Daytona, Singularity

## Current Known State

At the end of Phase 1 + Phase 2 (2026-06-08), 12 files modified:

```text
 .env.example               | 466 +++---
 README.md                  |   2 +-
 clara_cli/gateway.py       |  22 +-
 clara_cli/inventory.py     |   4 +-
 clara_cli/logs.py          |  28 +-
 clara_cli/main.py          | 271 +++---
 clara_cli/relaunch.py      |  55 +-
 clara_cli/status.py        |  26 +-
 clara_constants.py         |  34 +-
 clara_logging.py           |  10 +-
 gateway/run.py             | 120 +++
 tools/send_message_tool.py |  36 +-
 12 files changed, 360 insertions(+), 714 deletions(-)
```

Untracked: `AUDIT_2026-06-08.md`, `CLARA_TRANSFORMATION.md`, `HERMES_TASKS_2026-06-08.md`

## Progress

- [x] **Phase 1: Runtime Crash Fixes** — completed 2026-06-08
- [x] **Phase 2: User-Facing Clara Cleanup** — completed 2026-06-08
- [x] **Phase 2B: Help/Setup Surface Cleanup** — completed 2026-06-08
- [x] **Phase 3: Packaging and Module Boundary Cleanup** — completed 2026-06-08
- [x] **Phase 4: Closeout** — completed 2026-06-08 (see PHASE4_CLOSEOUT_2026-06-08.md)
  - Verified: `compileall` exit 0, `python -m build --sdist --wheel` success (clara_agent-0.16.0)

## Working Rules

1. Do not modify files outside the task's allowed file list.
2. Do not add report files unless explicitly asked.
3. Do not delete modules in the same task as runtime crash fixes.
4. Do not claim success from narrative summaries. Run the stated commands and include results.
5. Preserve Feishu behavior while disabling or gracefully failing removed platforms.
6. Prefer small compatibility shims over broad rewrites.
7. If a platform was removed, user-facing output should say it is unavailable in this Clara build, not crash with `ImportError`.
8. Keep `hermes` compatibility fallbacks only where they are needed for migration, but prefer `clara`, `Clara`, or `clara-agent` for new behavior.

## Phase 1: Runtime Crash Fixes

Allowed files:

- `gateway/run.py`
- `tools/send_message_tool.py`
- `clara_cli/gateway.py`
- `clara_cli/relaunch.py`

Goals:

- Removed messaging platform modules must not crash gateway startup.
- Removed messaging platform modules must not crash `send_message`.
- Feishu must still work.
- QQBot may remain for now; do not delete it in this phase.
- `clara_cli/relaunch.py` should search `clara`, `Clara`, and `clara-agent` before falling back to `hermes`.

Platforms to treat as removed/unavailable unless their module exists:

- `telegram`
- `whatsapp`
- `slack`
- `signal`
- `email`
- `sms`
- `dingtalk`
- `wecom`
- `wecom_callback`
- `weixin`
- `matrix`
- `bluebubbles`
- `api_server`
- `webhook`
- `msgraph_webhook`
- `yuanbao`

Acceptance commands:

```bash
cd /Users/zhouwei/Desktop/clara-agent
PYTHONPYCACHEPREFIX=/tmp/clara-agent-pycache .venv/bin/python -m compileall -q gateway tools clara_cli
CLARA_HOME=/tmp/clara-agent-home PYTHONPYCACHEPREFIX=/tmp/clara-agent-pycache .venv/bin/python -m clara_cli.main status
git diff --stat
```

Expected result:

- `compileall` exits 0.
- `status` exits 0.
- Feishu remains listed/configurable.
- Missing removed platforms do not produce Python tracebacks.
- Diff is limited to the allowed files.

## Phase 2: User-Facing Clara Cleanup

Phase 1 must be complete before starting.

Likely files:

- `.env.example`
- `README.md`
- `clara_cli/main.py`
- `clara_cli/status.py`
- `clara_cli/logs.py`
- `clara_cli/inventory.py`
- `clara_constants.py`
- `clara_logging.py`
- `pyproject.toml`

Goals:

- Replace user-facing `hermes` command references with `clara`.
- Keep `HERMES_HOME` compatibility only as a migration fallback.
- Prefer `CLARA_HOME` and `~/.clara-agent`.
- Rewrite `.env.example` as a small Clara template, not a full inherited Hermes provider/platform catalog.
- Remove or hide status sections for unsupported messaging platforms and Nous/Codex/Qwen OAuth surfaces unless deliberately retained.

Acceptance commands:

```bash
cd /Users/zhouwei/Desktop/clara-agent
rg -n "run `hermes|hermes model|hermes setup|~/.hermes|Hermes Agent Status|Nous Portal" README.md .env.example clara_cli clara_constants.py clara_logging.py
CLARA_HOME=/tmp/clara-agent-home PYTHONPYCACHEPREFIX=/tmp/clara-agent-pycache .venv/bin/python -m clara_cli.main --help | sed -n '1,120p'
CLARA_HOME=/tmp/clara-agent-home PYTHONPYCACHEPREFIX=/tmp/clara-agent-pycache .venv/bin/python -m clara_cli.main status
```

Expected result:

- Remaining `hermes` references are compatibility notes or internal legacy names only.
- Help text and status look like Clara, not Hermes.
- `.env.example` contains only Clara-relevant keys.

## Phase 3: Packaging and Module Boundary Cleanup

Phase 1 and Phase 2 must be complete before starting.

Areas to inspect:

- `pyproject.toml`
- `setup.py`
- `MANIFEST.in`
- `.gitignore`
- `toolsets.py`
- `gateway/platforms/`
- `plugins/model-providers/`
- `plugins/web/`
- `plugins/browser/`
- `tools/environments/`
- `skills/`

Known risks to verify:

- `setup.py` still references `optional-skills`.
- `pyproject.toml` still references deleted or unsupported directories such as `tui_gateway`, `acp_adapter`, `locales`, and web/tui dist assets.
- `toolsets.py` still exposes unavailable toolsets such as Discord/Yuanbao.
- `gateway/platforms/qqbot` exists even though the stated first target is Feishu-only.
- `.gitignore` still contains many Hermes-era paths.
- `clara_agent.egg-info`, `.venv`, and `__pycache__` should remain untracked/generated.

Acceptance commands:

```bash
cd /Users/zhouwei/Desktop/clara-agent
PYTHONPYCACHEPREFIX=/tmp/clara-agent-pycache .venv/bin/python -m compileall -q clara_cli gateway tools agent cron
.venv/bin/python -m build --sdist --wheel
git status --short
```

Only run package build after packaging files have been intentionally updated.

## Do Not Delete Yet

Do not delete these in an early cleanup pass:

- `run_agent.py`
- `clara_cli/main.py`
- `clara_constants.py`
- `clara_state.py`
- `clara_logging.py`
- `agent/conversation_loop.py`
- `agent/prompt_builder.py`
- `agent/system_prompt.py`
- `agent/chat_completion_helpers.py`
- `agent/agent_init.py`
- `tools/registry.py`
- `tools/terminal_tool.py`
- `tools/file_tools.py`
- `tools/web_tools.py`
- `tools/memory_tool.py`
- `tools/send_message_tool.py`
- `tools/mcp_tool.py`
- `gateway/run.py`
- `gateway/config.py`
- `gateway/platforms/base.py`
- `gateway/platforms/feishu.py`
- `cron/`
- `providers/`

These are either core runtime, shared registry, or currently load-bearing.

## Suggested Next Prompt

For Phase 3 (packaging cleanup), use:

```text
In /Users/zhouwei/Desktop/clara-agent, Phase 1 and Phase 2 are done. Continue with Phase 3 from HERMES_TASKS_2026-06-08.md. Inspect pyproject.toml, setup.py, MANIFEST.in, .gitignore, toolsets.py, and gateway/platforms/. Fix known risks listed in the doc. Run the Phase 3 acceptance commands after editing.
```

