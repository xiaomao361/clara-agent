# Hermes Phase 4 Closeout Guide

Date: 2026-06-08
Repo: `/Users/zhouwei/Desktop/clara-agent`
Executor: Hermes
Reviewer: Codex / user

## Current Status

Phase 1, Phase 2-B, and Phase 3 are accepted as of the latest Codex review.

Do not continue broad cleanup by default. The repo is now in a merge-prep state:
verify, document, and keep the diff controlled.

Current accepted checkpoints:

- Runtime import/crash fixes passed.
- User-facing Clara CLI surfaces passed.
- Phase 3 toolset cleanup passed.
- `build/`, `dist/`, and generated `egg-info` changes are not present in `git status`.
- `repair-official` is no longer exposed in `clara skills --help`.
- `discord`, `discord_admin`, `yuanbao`, and `spotify` are no longer present in `toolsets.TOOLSETS`.
- `clara tools --summary list` no longer shows `spotify`, `yuanbao`, `discord`, or `discord_admin`.

Latest known validation commands that passed:

```bash
PYTHONPYCACHEPREFIX=/private/tmp/clara-agent-pycache .venv/bin/python -m compileall -q clara_cli gateway tools agent cron
clara --help
clara setup --help
clara gateway --help
clara tools --help
clara status
clara skills --help
clara plugins --help
clara computer-use --help
clara tools --summary list
```

## Phase 4 Goal

Prepare the current work for human review without expanding scope.

This phase is not for deleting more modules. It is for:

1. final verification,
2. diff hygiene,
3. documenting what changed,
4. identifying remaining future cleanup without implementing it.

## Hard Boundaries

Do not:

- add new product features,
- delete more platform modules,
- change model/provider behavior,
- change Feishu runtime behavior,
- re-run build commands that leave `build/` or `dist/` in the worktree unless you remove those artifacts afterward,
- commit generated files,
- modify files outside the current cleanup surface unless a validation failure requires it.

If a new issue is found, report it with file/line evidence instead of starting a broad refactor.

## Required Tasks

### 1. Final Status Snapshot

Run:

```bash
git status --short
git diff --stat
```

Expected:

- no `build/`
- no `dist/`
- no generated `egg-info` changes
- only intentional source/docs changes

### 2. Final Runtime Validation

Run:

```bash
PYTHONPYCACHEPREFIX=/private/tmp/clara-agent-pycache .venv/bin/python -m compileall -q clara_cli gateway tools agent cron
clara --help
clara setup --help
clara gateway --help
clara tools --help
clara status
clara skills --help
clara plugins --help
clara computer-use --help
clara tools --summary list
```

Expected:

- all commands exit 0,
- normal help/status surfaces are Clara-first,
- no normal help surface recommends Hermes, Nous Portal, Telegram, Discord, Slack, WhatsApp, BlueBubbles, Yuanbao, or Spotify.

### 3. Toolset Boundary Check

Run:

```bash
.venv/bin/python - <<'PY'
import toolsets
for name in ["discord", "discord_admin", "yuanbao", "spotify"]:
    print(name, name in toolsets.TOOLSETS)
PY
```

Expected:

```text
discord False
discord_admin False
yuanbao False
spotify False
```

### 4. Source Residual Classification

Run a residual scan, but do not treat every match as a failure:

```bash
rg -n "Hermes|hermes|Nous Portal|Telegram|Discord|WhatsApp|Slack|BlueBubbles|Yuanbao|Spotify|optional-skills|web_dist|tui_dist|acp_adapter|tui_gateway" README.md .env.example pyproject.toml MANIFEST.in setup.py toolsets.py clara_cli tools gateway agent providers
```

Classify matches into:

- `blocking`: visible normal CLI/setup/status/tool list output or broken reachable command,
- `compat`: migration fallback, legacy internal name, env compatibility, or intentionally retained runtime key,
- `future cleanup`: reachable only through a removed/hidden/legacy path, not part of this phase,
- `docs/task notes`: audit/task docs only.

Do not change code just to reduce the count. Only fix `blocking` matches.

### 5. Write Closeout Summary

Update or create a short review note, recommended path:

```text
PHASE4_CLOSEOUT_2026-06-08.md
```

Include:

- validation commands and pass/fail result,
- final `git diff --stat`,
- list of changed files grouped by purpose,
- known remaining legacy/compat surfaces,
- explicit "do not expand further without user approval" note.

Keep it concise. This is a handoff note, not a long design doc.

## Current Changed File Groups

Use this grouping when writing the closeout summary.

User-facing Clara cleanup:

- `README.md`
- `.env.example`
- `clara_cli/_parser.py`
- `clara_cli/main.py`
- `clara_cli/status.py`
- `clara_cli/logs.py`
- `clara_cli/inventory.py`
- `clara_cli/setup.py`

Runtime compatibility and removed-platform graceful failure:

- `gateway/run.py`
- `tools/send_message_tool.py`
- `clara_cli/gateway.py`
- `clara_cli/relaunch.py`
- `clara_constants.py`
- `clara_logging.py`

Phase 3 packaging/tool boundary:

- `.gitignore`
- `MANIFEST.in`
- `pyproject.toml`
- `setup.py`
- `toolsets.py`
- `clara_cli/tools_config.py`
- `clara_cli/platforms.py`
- `tools/environments/__init__.py`

Task/audit documents:

- `AUDIT_2026-06-08.md`
- `CLARA_TRANSFORMATION.md`
- `HERMES_TASKS_2026-06-08.md`
- `HERMES_PHASE2B_TASKS_2026-06-08.md`
- `HERMES_PHASE4_CLOSEOUT_2026-06-08.md`

## Acceptance Criteria

Phase 4 is accepted when:

- all required commands above have been run and reported,
- no generated build artifacts are present,
- normal user-facing CLI surfaces remain clean,
- removed toolsets remain absent,
- a concise closeout summary exists,
- no new broad cleanup has been started.

## Suggested Hermes Prompt

```text
In /Users/zhouwei/Desktop/clara-agent, read HERMES_PHASE4_CLOSEOUT_2026-06-08.md and perform only Phase 4 closeout. Do not delete more modules and do not expand scope. Run the required validation commands, classify residual matches without over-fixing, remove any generated build artifacts if created, and write PHASE4_CLOSEOUT_2026-06-08.md with command results, final diff stat, changed-file groups, and remaining future cleanup. Report exact pass/fail results.
```
