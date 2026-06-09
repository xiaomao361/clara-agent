# Hermes Phase 2-B Task Guide

Date: 2026-06-08
Repo: `/Users/zhouwei/Desktop/clara-agent`
Purpose: finish the user-facing Clara cleanup after Phase 2 review.

## Review Result

Phase 2 is not accepted yet.

The code compiles, `.env.example` is much cleaner, and `clara status` runs with the Clara title. The remaining problem is that the main user-facing surfaces still expose Hermes-era or non-Clara product surfaces.

Do not perform broad module deletion in this task. This is a user-facing cleanup pass only.

## Allowed Files

Only modify these files:

- `clara_cli/status.py`
- `clara_cli/main.py`
- `clara_cli/setup.py`
- `README.md`

Do not modify:

- `gateway/run.py`
- `tools/send_message_tool.py`
- `clara_cli/gateway.py`
- `clara_cli/relaunch.py`
- `pyproject.toml`
- `plugins/`
- `skills/`
- `agent/`
- `tools/`
- `.env.example`

If a change seems to require files outside the allowed list, stop and report the reason instead of expanding scope.

## Product Boundary

Clara should expose:

- local CLI
- one-shot and interactive agent runs
- Feishu gateway
- MiMo / DeepSeek / Grok / OpenAI-compatible providers
- local markdown memory
- future Memoria integration
- local terminal, files, web, skills, MCP, cron, browser/computer-use where already working

Clara should not expose as first-class user-facing product surface:

- Nous Portal subscription/account flows
- OpenAI Codex OAuth
- Qwen OAuth
- Telegram, Discord, WhatsApp, Signal, Slack, Email, SMS, DingTalk, WeCom, Weixin, BlueBubbles, QQBot, Yuanbao
- Codex CLI / Claude Code CLI integrations
- large web dashboard as core feature
- Termux / Android / Windows-specific setup guidance

Compatibility code may remain internally, but `clara --help`, `clara status`, and `clara setup` should not lead users toward those removed/non-target surfaces.

## Required Fixes

### 1. `clara_cli/status.py`

Current problems:

- `clara status` still prints `Nous Portal`, `OpenAI Codex`, `Qwen OAuth`, MiniMax OAuth, and xAI OAuth as main Auth Providers.
- It still prints all removed messaging platforms.
- It still contains messages such as `Run \`hermes auth\`` and `hermes model`.

Target behavior:

- Keep the Clara title.
- Keep Environment, API Keys, Terminal Backend, Feishu Gateway, Gateway Service, Scheduled Jobs, Sessions.
- Limit provider/key status to Clara-relevant items:
  - DeepSeek
  - xAI / Grok
  - Xiaomi MiMo
  - OpenRouter or generic OpenAI-compatible if already supported
  - Firecrawl if retained for web tools
- Hide or remove status rows for:
  - Nous Portal
  - OpenAI Codex
  - Qwen OAuth
  - removed messaging platforms
- Messaging section should either be renamed `Feishu Gateway` or contain only Feishu.
- Any command hints must use `clara`, not `hermes`.

### 2. `clara_cli/main.py`

Current problems visible in `clara --help`:

- Description says `built on Hermes runtime`.
- Help text mentions `HERMES_INFERENCE_MODEL`.
- Help text says `use \`hermes setup\``.
- `--ignore-user-config` mentions `~/.hermes/config.yaml`.
- `logs` help says `View and filter Hermes log files`.
- Internal env names can remain only if they are truly compatibility-only and not prominent user guidance.

Target behavior:

- Main help should read as Clara.
- User-facing command examples must use `clara`.
- Prefer `CLARA_HOME` in user-facing help.
- If `HERMES_*` env vars are still supported, describe them only as legacy compatibility aliases where needed.

### 3. `clara_cli/setup.py`

Current problems:

- Many visible setup messages still say `hermes setup`, `hermes model`, `hermes gateway`.
- The setup flow still presents Telegram/Discord/Slack/BlueBubbles/Nous Portal as normal options.
- New users can be routed into platforms and auth flows outside Clara's current target.

Target behavior:

- Setup should guide users toward:
  - model/provider setup for DeepSeek, Xiaomi MiMo, xAI/Grok, generic OpenAI-compatible
  - local terminal defaults
  - Feishu gateway only
  - tools that are still part of Clara's target
- Hide or disable setup options for removed messaging platforms.
- Hide Nous Portal quick setup as a default/recommended path.
- Replace visible `hermes ...` command hints with `clara ...`.
- If old setup functions remain for compatibility, they must not be offered in the normal Clara setup path.

### 4. `README.md`

Current problem:

- The first tagline says `built on open-source Hermes runtime`.

Target behavior:

- First screen should be Clara-first.
- If Hermes ancestry is kept, move it to a short acknowledgement/lower section rather than the opening tagline.

## Acceptance Commands

Run these from the repo root:

```bash
cd /Users/zhouwei/Desktop/clara-agent

PYTHONPYCACHEPREFIX=/tmp/clara-agent-pycache .venv/bin/python -m compileall -q clara_cli gateway tools agent cron

CLARA_HOME=/tmp/clara-agent-home PYTHONPYCACHEPREFIX=/tmp/clara-agent-pycache .venv/bin/python -m clara_cli.main --help | sed -n '1,160p'

CLARA_HOME=/tmp/clara-agent-home PYTHONPYCACHEPREFIX=/tmp/clara-agent-pycache .venv/bin/python -m clara_cli.main status

rg -n "run `hermes|hermes model|hermes setup|hermes auth|hermes portal|~/.hermes|Hermes Agent Status|Nous Portal|OpenAI Codex|Qwen OAuth|Telegram|Discord|WhatsApp|Signal|Slack|DingTalk|WeCom|Weixin|BlueBubbles|Yuanbao" README.md clara_cli/main.py clara_cli/status.py clara_cli/setup.py

git diff --stat
git diff --name-only
```

Expected:

- `compileall` exits 0.
- Help output looks Clara-first.
- Status output does not show removed messaging platforms.
- Status output does not show Nous/Codex/Qwen as primary Clara auth surfaces.
- Residual `hermes` matches are either internal comments, compatibility names, or clearly marked legacy aliases, not user command guidance.
- Diff is limited to the allowed files.

## Suggested Hermes Prompt

Use this prompt for the next pass:

```text
In /Users/zhouwei/Desktop/clara-agent, read HERMES_PHASE2B_TASKS_2026-06-08.md and implement only that task. Allowed files: clara_cli/status.py, clara_cli/main.py, clara_cli/setup.py, README.md. Do not modify any other files and do not add report files. Goal: make clara --help, clara status, and the normal setup path Clara-first, hiding removed messaging platforms and non-target Nous/Codex/Qwen surfaces. Keep compatibility code if needed, but do not expose those surfaces as recommended user paths. Run the acceptance commands from the document and report exact results plus git diff --stat.
```

