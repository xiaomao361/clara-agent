# Clara Agent Baseline

Date: 2026-06-09
Status: enhancement baseline after Clara cleanup phases 1-4

## Purpose

This document fixes the current Clara Agent boundary before adding capabilities
from other agents. Future work should extend this baseline deliberately instead
of reopening broad cleanup.

## Current Product Shape

Clara Agent is a local-first personal agent with:

- CLI and one-shot agent runs
- Feishu gateway as the primary messaging surface
- local terminal, files, web, browser, code execution, cron, skills, memory,
  delegation, and computer-use toolsets
- model provider support through the retained provider/plugin layer
- Hermes compatibility where required for migration or internal runtime names

Clara Agent is not currently exposing these as first-class user surfaces:

- Telegram, Discord, Slack, WhatsApp, BlueBubbles, Yuanbao, Spotify
- Nous Portal setup as a recommended path
- `optional-skills` restore/repair flows
- generated web/TUI dashboard assets as packaged runtime requirements

## Module Inventory

### Core Runtime

- `agent/`: conversation loop, context, memory, model dispatch, tool dispatch
- `tools/`: tool implementations and environment adapters
- `toolsets.py`: built-in toolset definitions
- `providers/`: provider abstractions and shared provider helpers
- `cron/`: scheduled job runtime

### CLI Surface

- `clara_cli/`: command parser, config, setup, status, tools UI, skills,
  plugins, gateway control, logs, sessions
- entry points: `clara`, `Clara`, `clara-agent`

### Messaging Gateway

- `gateway/`: gateway runtime, config, sessions, delivery helpers
- `gateway/platforms/`: Feishu-focused platform modules only

### Extension Assets

- `plugins/`: retained model, web, browser, context, and kanban plugins
- `skills/`: bundled skill library
- `scripts/`: install/test/maintenance scripts

## Accepted Tool Boundary

These toolsets are currently allowed to appear in normal Clara tool surfaces:

- `web`
- `browser`
- `terminal`
- `file`
- `code_execution`
- `vision`
- `image_gen`
- `tts`
- `skills`
- `todo`
- `memory`
- `session_search`
- `clarify`
- `delegation`
- `cronjob`
- `messaging`
- `homeassistant` (disabled by default)
- `computer_use`
- retained internal/system toolsets such as `hermes-cli`, `hermes-cron`,
  `hermes-feishu`, and `hermes-gateway`

These toolsets must remain absent from `toolsets.TOOLSETS` unless intentionally
reintroduced with a new product decision:

- `discord`
- `discord_admin`
- `yuanbao`
- `spotify`

## Stability Baseline

Before adding any new capability, run:

```bash
scripts/smoke_clara_baseline.sh
```

The smoke script verifies:

- Python compileability
- core CLI help/status/config surfaces
- toolset boundary
- removed post-setup keys stay disabled
- no build artifacts are present

## Enhancement Rules

1. Add one capability at a time.
2. Prefer adapter boundaries over broad rewrites.
3. Keep Feishu behavior stable.
4. Do not re-expose removed platforms through config, setup, status, or tools.
5. If importing an idea from another agent, write the source and intended
   behavioral improvement in the change notes.
6. Add or update smoke coverage for the new capability.
7. Do not rename internal Hermes compatibility keys unless the migration impact
   has been reviewed.
8. Follow `CLARA_ENHANCEMENT_SOURCES.md` when borrowing ideas from OpenClaw,
   Codex, Claude Code, or other agents.

## Memory Boundary

Memoria should not be integrated into Clara's core runtime by default.

Use Memoria the same way other agents use external methodology or memory
systems:

- as a bundled or user-installed skill,
- as SOUL.md / AGENTS.md / project-instruction guidance,
- as an external CLI/tool invoked by the agent when the user enables it,
- as a documented workflow rather than a hard dependency.

Clara's built-in memory should remain lightweight and local-first. A future
Memoria bridge may be added only as an optional skill or tool adapter, not as a
required base module.

## Existing Capabilities Not To Rebuild

These are already covered by inherited Hermes/Clara surfaces or by the current
external workflow. Do not schedule them as new Clara modules unless there is a
specific bug report or product decision:

- `doctor`-style environment checks: Hermes already has the full doctor
  surface. Clara may keep lightweight smoke scripts, but should not rebuild a
  parallel doctor module by default.
- task planning and delegation: `todo`, `delegate_task`, and `kanban` already
  exist.
- Memoria: current read/write usage works as an external skill / instruction /
  tool workflow. Do not integrate Memoria into Clara core.
- baseline validation: `scripts/smoke_clara_baseline.sh` already covers the
  trimmed Clara boundary.

## Recommended Enhancement Order

1. tool reliability and error recovery
2. Feishu workflow improvements
3. local code/file workflow improvements
4. project context and review ergonomics
5. MCP and plugin boundary ergonomics
6. provider/model routing cleanup
7. UI/TUI/dashboard work only after the runtime baseline stays stable

## Future Cleanup Candidates

These are not blockers for enhancement work:

- internal `hermes-*` toolset names
- legacy comments and compatibility env vars
- unused provider plugins outside Clara's preferred provider set
- dead setup functions for removed messaging platforms
- optional skills helper functions whose callers are already hidden

Treat these as separate, reviewed cleanup tasks.
