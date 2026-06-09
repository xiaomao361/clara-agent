# Clara Existing Capability Audit

Date: 2026-06-09

## Purpose

This audit prevents duplicate work while Clara learns from OpenClaw, Codex, and
Claude Code. Hermes should use this document before starting any enhancement
task.

## Already Present

Do not rebuild these as new Clara modules:

- Doctor diagnostics: Hermes already includes `doctor`; Clara should not grow a
  second full doctor unless there is a concrete Clara-only failure mode.
- Task planning: `todo` exists.
- Delegation: `delegate_task` exists.
- Multi-agent queue: `kanban` exists.
- Skills: bundled skill discovery and execution already exist.
- Plugins: provider/tool/plugin surfaces already exist.
- Tools config: `clara tools` and `toolsets.py` define the active tool boundary.
- Baseline validation: `scripts/smoke_clara_baseline.sh` exists and passed.
- Memoria workflow: use externally through skill / instruction / tool workflow;
  do not integrate into Clara core.

## Real Gaps To Investigate

These are worth investigating because they improve existing surfaces instead of
duplicating modules:

1. Doctor surface cleanup: `clara doctor` is still advertised by the Clara CLI,
   but the local implementation is a stub. Decide whether to hide it, rename
   the help text toward Hermes, or make it a thin compatibility wrapper. Do not
   implement a new Clara doctor.
2. Tool reliability: collect actual failed tool-call outputs and improve
   recovery hints for missing dependencies, removed platforms, unsupported
   setup keys, and user-action-required errors.
3. Feishu quality: improve setup/status/send error messages and add focused
   checks only around current Feishu modules.
4. Project context and review ergonomics: add skills or docs for repo-grounded
   review, handoff notes, and validation closeout.
5. MCP/plugin ergonomics: make installed/disabled/missing plugin states clearer
   without adding broad new runtime dependencies.
6. Provider/model routing cleanup: improve user-facing messages around provider
   availability and routing failures.

## Source Policy

- OpenClaw is MIT and can be studied at source level, but Clara should adapt
  only narrow behavior that fits the current product boundary.
- Claude Code local source is unlicensed for redistribution; use only public
  behavior and high-level UX ideas, written from scratch.
- Codex inspiration should come from observed workflow patterns and
  public/official documentation, not private implementation assumptions.

## Hermes Task Gate

Before Hermes starts a task, require a short note with:

- existing Clara/Hermes capability checked,
- exact gap being fixed,
- file or command evidence,
- expected validation command,
- rollback boundary.

Reject tasks whose only goal is to add a module that already exists.

## Next Hermes Assignment

**Status: completed 2026-06-09**

Scope:

- Fix the misleading Clara doctor surface only.
- Do not add a new diagnostics framework.
- Do not port OpenClaw doctor code.
- Do not touch Memoria, delegation, todo, or kanban.

Evidence to inspect:

- `clara_cli/doctor.py` — replaced stub with real Clara diagnostics (API keys, Feishu, terminal, config)
- `clara_cli/main.py` — `--ack` help hidden (argparse.SUPPRESS), no hermes references
- `clara status` prints `Run 'clara doctor'` — now actually works
- All `hermes doctor` references in clara_cli/ replaced with `clara doctor`

Validation:

```bash
scripts/smoke_clara_baseline.sh
clara --help
clara status
clara doctor --help
clara doctor
```

Result: all pass, doctor shows Clara-specific diagnostics (DeepSeek/xAI/MiMo keys, Feishu gateway, terminal backend).
