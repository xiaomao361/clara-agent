# Clara Enhancement Sources

Date: 2026-06-09

## Purpose

Clara can learn from other agent systems, but source boundaries matter. This
document defines what can be borrowed, what must stay conceptual, and which
enhancement tracks are worth pursuing first.

## Source Policy

### OpenClaw

Local path:

```text
/Users/zhouwei/Desktop/openclaw
```

Status:

- license: MIT
- source-level study is allowed
- code can be adapted when useful, with attribution where appropriate

Good fit for Clara:

- gateway health and daemon behavior
- onboarding / doctor / setup diagnostics
- channel security and pairing concepts
- Feishu and messaging workflow ideas
- benchmark/check scripts
- architecture smell checks
- docs and runbook structure

Do not import broad multi-channel behavior by default. Clara's current product
boundary remains Feishu-first.

### Claude Code

Local path:

```text
/Users/zhouwei/Desktop/claude-code-source-code-full
```

Status:

- license file says "UNLICENSED - NOT FOR REDISTRIBUTION"
- do not copy source code or transplant implementation
- do not use proprietary file contents as implementation material

Allowed use:

- high-level behavior study
- public UX patterns
- command/workflow concepts
- permission and review model ideas
- prompts/checklists written from scratch in Clara's own terms

Good fit for Clara:

- permission flow discipline
- compact terminal interaction patterns
- project context collection ideas
- MCP discovery and setup ergonomics
- cost/usage visibility concepts
- review/diagnostic command ergonomics

### Codex

Status:

- use observed workflow behavior and official/public documentation only
- do not assume access to private implementation
- prefer patterns that already work well in this local Codex collaboration:
  repo-grounded inspection, patch-scoped edits, validation-first closeout,
  file-linked review findings, and explicit handoff docs

Good fit for Clara:

- review-first task loops
- patch hygiene and diff boundaries
- smoke scripts before enhancement
- handoff documents for long-running work
- structured final reports with validation evidence

## Current Capability Inventory

Before assigning work to Hermes, check whether the target is already present.
The current Clara fork still inherits several Hermes-grade capabilities:

- task planning: `todo`
- subagent execution: `delegate_task`
- multi-agent work queue: `kanban`
- gateway/status surfaces: `clara status`, gateway commands, Feishu modules
- tool configuration and visibility: `clara tools`, `toolsets.py`
- skills and plugins: bundled skill/plugin surfaces
- doctor-style diagnostics: Hermes has the full `doctor` surface; Clara's
  local baseline should remain a smoke/validation script unless a concrete
  Clara-specific bug requires more

Do not create new modules for these just because OpenClaw, Codex, or Claude
Code also has similar concepts. The correct next step is to improve the
existing Clara/Hermes surface, or document a narrow gap with evidence.

## Enhancement Tracks

### Track 1: Tool Reliability and Error Recovery

Goal:

Make failed tool calls easier for the agent to recover from.

Candidate improvements:

- normalize common tool error messages,
- add recovery hints for missing dependencies and unavailable platforms,
- classify errors as retryable / needs user action / unsupported,
- improve smoke coverage around unavailable removed modules.

Likely source inspiration:

- OpenClaw doctor/check scripts
- Codex-style validation closeout
- Claude Code-style permission/recovery UX, implemented from scratch

### Track 2: Baseline and Boundary Checks

Goal:

Keep the trimmed Clara boundary stable without rebuilding Hermes doctor.

Candidate improvements:

- extend `scripts/smoke_clara_baseline.sh` only when a real regression appears,
- check removed platform/toolset boundaries,
- check generated artifact pollution,
- check critical command surfaces.

Likely source inspiration:

- OpenClaw benchmark and `check-*` script organization
- Codex smoke-script workflow

### Track 3: Feishu Workflow Quality

Goal:

Make Feishu the best-supported channel rather than one of many inherited
messaging channels.

Candidate improvements:

- clearer Feishu setup/status diagnostics,
- better delivery error messages,
- thread/comment/document workflow review,
- targeted Feishu smoke tests.

Likely source inspiration:

- OpenClaw gateway/channel runbooks
- Clara's existing Feishu modules

### Track 4: Project Context and Review Ergonomics

Goal:

Make Clara better at entering a repo, understanding scope, and closing tasks.

Candidate improvements:

- stronger local project summary workflow,
- review command/checklist as a skill or CLI helper,
- change summary generation,
- handoff document templates.

Likely source inspiration:

- Codex collaboration patterns
- Claude Code public UX concepts, written from scratch

### Track 5: MCP and External Tool Ergonomics

Goal:

Make external tool setup easier without adding heavy core dependencies.

Candidate improvements:

- clearer MCP discovery/status,
- better plugin install diagnostics,
- standard tool adapter checklist.

Likely source inspiration:

- Claude Code's public MCP UX patterns
- OpenClaw extension boundaries

## Near-Term Recommendation

Start with Track 1 and Feishu-specific parts of Track 3:

1. keep `scripts/smoke_clara_baseline.sh` as the boundary guard,
2. audit real tool failure messages from recent runs,
3. improve only the highest-friction recovery hints,
4. then add focused Feishu smoke checks if there is a concrete Feishu
   regression.

Do not start by copying UI, multi-channel gateway scope, or proprietary code.
Do not rebuild Hermes doctor, delegation, todo, kanban, or Memoria integration.
