# Clara-agent Hermes 对标开发规格

日期：2026-06-08

目标：把 Clara-agent 开发成一个“去掉不需要功能的 Hermes”，而不是一个只有模型聊天和手动 `/shell` 的轻量 demo。Clara 必须保留 Hermes 对个人日常使用最关键的 agent 能力：交互 CLI、一次性任务、模型配置、工具调用循环、本地文件/终端操作、会话历史、记忆接入、权限确认和可审计日志。

本文档给 Hermes 执行开发使用。后续 Codex 负责按本文档做代码审阅和验收。

## 1. 当前结论

当前 Clara-agent 的方向是对的，但实现深度不够。它已经有：

- `Clara` 交互入口
- `Clara -z "任务"` 一次性入口
- OpenAI-compatible provider 配置
- API key 本地 `.env` 支持
- Rich/prompt_toolkit 交互外壳
- 最小 Memoria adapter
- 手动 `/shell` 命令

但它还不是一个可替代 Hermes 的 agent，因为缺少 Hermes 的核心运行内核：

- 模型驱动的 tool calling loop
- 工具 schema 注册和选择
- 文件/搜索/编辑/终端工具
- tool result 回灌给模型后的多轮执行
- session/history/resume
- AGENTS/SOUL/规则文件注入
- 上下文压缩和超长工具输出处理
- approval guard 和危险命令拦截
- 一次性任务与交互模式共用同一套 agent 能力

所以后续开发策略应调整为：

> Clara-agent 不再按“从零做一个简单聊天 CLI”推进，而是按“精简 Hermes 核心能力”推进。UI 可以轻，但 agent runtime 不能轻。

## 2. 参考源码结论

### 2.1 Hermes 需要对标的模块

Hermes 源码路径：`/Users/zhouwei/Desktop/hermes-agent`

关键参考文件：

- `hermes_cli/main.py`
  - 顶层命令分发。
  - 默认裸命令进入 chat。
  - 支持 `-z/--oneshot`、`chat -q`、`--model`、`--provider`、`--toolsets`、`--resume`、`--continue`、`--yolo`、`--max-turns`、`--ignore-rules` 等。
- `hermes_cli/_parser.py`
  - chat parser 的核心参数定义。
  - Clara 不必复制全部参数，但要保留同类能力的最小集合。
- `hermes_cli/oneshot.py`
  - `hermes -z` 的关键实现。
  - 它不是简单调用 LLM，而是构建正常 `AIAgent`，复用规则、工具、记忆、session DB、toolsets，然后只输出最终结果。
- `cli.py`
  - 经典交互 CLI。
  - `HermesCLI.chat()` 负责初始化 agent、处理图片、上下文引用、打断、session、流式输出等。
- `run_agent.py`
  - `AIAgent` 主类。
  - `AIAgent.run_conversation()` 转发到 `agent/conversation_loop.py`。
- `agent/conversation_loop.py`
  - Hermes 最重要的运行循环。
  - 负责模型调用、工具调用、结果回灌、重试、fallback、压缩、错误处理、日志和 session 状态。
- `model_tools.py`
  - 工具发现、工具 schema 过滤、toolset 解析、工具调用分发。
- `toolsets.py`
  - Hermes 工具分组。
  - Clara 不应复制全量 toolset，但应采用“工具按场景分组启用”的思想。
- `tools/file_tools.py`
  - `read_file/write_file/patch/search_files`，是 Clara 最应该优先移植/重写的工具能力。
- `tools/terminal_tool.py`、`tools/approval.py`
  - 终端执行和危险命令 approval。
- `agent/memory_manager.py`
  - 记忆上下文注入思路。
  - Clara 暂时接 ClaraCore Memoria，不需要复制 Honcho 或 Hermes 全量 memory provider。

### 2.2 OpenClaw 需要借鉴的模块

OpenClaw 源码路径：`/Users/zhouwei/Desktop/openclaw`

关键参考文件：

- `src/agents/sessions/tools/index.ts`
  - 工具 factory 分组非常清晰：`read/bash/edit/write/grep/find/ls`。
  - 适合 Clara 作为最小工具集合设计参考。
- `src/agents/sessions/tools/bash.ts`
  - 本地命令执行、超时、输出累积、进程树 kill。
- `src/agents/sessions/tools/read.ts`
  - 文件读取、offset/limit、图片文件识别、输出截断。
- `src/agents/sessions/tools/edit.ts`
  - 精确替换、多 edit、diff preview、文件变更队列。
- `src/agents/sessions/tools/write.ts`
  - 写文件、父目录创建、readback/idempotency。
- `src/agents/sessions/tools/grep.ts`
  - ripgrep 搜索、glob、context、limit、输出截断。
- `src/agents/sessions/tools/ls.ts`
  - 目录列举、排序、limit、输出截断。
- `src/agents/embedded-agent-runner/run.ts`
  - 大型 runtime 编排参考，但 Clara 不应复制其复杂插件、gateway、auth profile、lane、context engine 系统。

OpenClaw 对 Clara 的价值主要是：

- 工具名少而稳定。
- 每个工具有独立 factory、schema、execute、render/metadata。
- coding tools 和 read-only tools 分组明确。
- bash/read/edit/write/grep/find/ls 这组能力足够覆盖个人本地 agent 的大部分任务。

### 2.3 当前 Clara-agent 源码状态

Clara-agent 路径：`/Users/zhouwei/Desktop/clara-agent`

当前关键文件：

- `src/clara_agent/cli.py`
- `src/clara_agent/runtime.py`
- `src/clara_agent/config.py`
- `src/clara_agent/providers.py`
- `src/clara_agent/memory.py`
- `src/clara_agent/tools/shell.py`

当前最大问题：`runtime.py` 还是单次 chat completion，没有工具循环。`cli.py` 有交互壳，但交互壳没有真正驱动 agent 能力。

## 3. Clara 应保留的 Hermes 能力

### 3.1 命令入口

必须保留：

- `Clara`
  - 默认进入交互 CLI。
- `Clara chat`
  - 等价进入交互 CLI。
- `Clara -z "任务"`
  - 一次性任务，类似 `Hermes -z`。
  - 必须复用正常 agent runtime、工具、记忆、规则和会话逻辑。
  - 输出应只包含最终回答，除非 `--verbose`。
- `Clara chat -q "任务"`
  - 单次 query 模式，可作为 `-z` 的近似显式形式。
- `Clara config show`
- `Clara config set-model ...`
- `Clara config set-api-key ...`
- `Clara doctor`
- `Clara sessions list`
- `Clara sessions resume <id>`
- `Clara tools list`

建议参数：

- `--model`
- `--provider`
- `--toolsets`
- `--max-turns`
- `--resume`
- `--continue`
- `--dry-run`
- `--verbose`
- `--yolo`，保留但默认关闭，并明确风险
- `--ignore-rules`

暂不需要：

- Hermes profile 系统
- gateway service 管理
- cron
- dashboard/web
- ACP server
- kanban
- plugins marketplace
- 多平台 send/deliver

### 3.2 交互 CLI

Clara 交互 CLI 应至少接近 Hermes classic CLI，而不是只做 Rich prompt。

必须支持：

- prompt 历史
- slash command 补全
- 多行输入，至少支持粘贴长 prompt 不崩
- 流式输出
- 工具调用过程展示
- Ctrl-C 打断当前 turn
- 用户在 agent 执行期间输入下一条消息时，能排队或明确提示
- session id 显示
- `/help`
- `/model`
- `/config`
- `/doctor`
- `/tools`
- `/sessions`
- `/resume`
- `/clear`
- `/exit`

可以晚点做：

- TUI 全屏界面
- 鼠标交互
- tool output expand/collapse
- 图片预览

### 3.3 One-shot `Clara -z`

这是 V0.2 的核心。

必须对标 `hermes_cli/oneshot.py` 的设计：

- 不走简化 runtime。
- 创建和 interactive 同样的 AgentRuntime。
- 加载同样的 config/model/provider/tools/memory/rules。
- 非交互模式默认自动处理 approval：
  - 低风险 read/search/ls 可执行。
  - 写文件/终端命令必须按策略处理。
  - 如果没有 TTY 且需要用户确认，应失败并给出清晰错误，除非 `--yolo`。
- stdout 默认只输出最终回答。
- stderr 可以输出错误。
- exit code 必须可靠：
  - 成功 `0`
  - 参数错误 `2`
  - agent 运行失败 `1`

## 4. Clara 应实现的最小 Agent Runtime

### 4.1 Runtime 抽象

建议新增模块：

```text
src/clara_agent/agent/
  runtime.py
  loop.py
  messages.py
  tools.py
  sessions.py
  approvals.py
  prompts.py
  compaction.py
```

核心对象：

```python
class AgentRuntime:
    def run_turn(self, user_message: str, *, session_id: str | None, stream: bool) -> AgentResult:
        ...
```

`run_turn` 必须做：

1. 加载或创建 session。
2. 构建 system prompt。
3. 注入规则文件和 Memoria 召回。
4. 注入历史消息。
5. 调用 LLM。
6. 如果 LLM 返回 tool calls，执行工具。
7. 把 tool result 回灌给 LLM。
8. 循环直到 final answer 或达到 `max_turns`。
9. 保存 transcript。
10. 返回最终回答、工具摘要、usage、session id。

### 4.2 模型接口

当前只需要 OpenAI-compatible。

保留 provider：

- MiMo
- DeepSeek
- Gemini OpenAI-compatible endpoint
- xAI/Grok

暂不实现：

- Anthropic native
- Bedrock
- Vertex
- OAuth credential pool
- OpenRouter catalog
- Nous 账号体系

但 provider 配置要能扩展：

```yaml
model:
  provider: mimo
  model: mimo-v2.5-pro
  base_url: https://token-plan-cn.xiaomimimo.com/v1
  api_key_env: XIAOMI_API_KEY
```

### 4.3 Tool calling loop

必须实现 OpenAI Chat Completions tool calling：

- request 带 `tools=[...]`
- 处理 `assistant.tool_calls`
- 执行对应工具
- append：
  - assistant message with tool_calls
  - tool result message
- 继续下一轮 model call
- 到普通 assistant content 时结束

必须支持：

- `max_turns`
- tool result 截断
- tool error 也作为 tool message 返回模型
- 工具调用日志
- 工具调用可观察输出

暂不要求：

- Responses API
- parallel tool call 真并发
- MCP
- external plugin tools

## 5. Clara 最小工具集

参考 Hermes 和 OpenClaw，Clara V0.2 应只做以下工具。

### 5.1 默认工具集 `core`

默认启用：

- `read_file`
- `list_dir`
- `search_files`
- `shell`
- `edit_file`
- `write_file`
- `todo`
- `memory_recall`

### 5.2 工具设计

建议工具命名采用 Python/Hermes 风格，但内部实现吸收 OpenClaw 的小工具思想：

| Clara 工具 | Hermes 对应 | OpenClaw 对应 | 说明 |
|---|---|---|---|
| `read_file` | `tools/file_tools.py` | `read.ts` | 支持 offset/limit，输出行号和截断提示 |
| `list_dir` | `search_files` 部分能力 | `ls.ts` | 替代模型乱用 shell `ls` |
| `search_files` | `search_files` | `grep.ts`/`find.ts` | 优先用 `rg` |
| `shell` | `terminal` | `bash.ts` | 本地命令，带 approval、timeout、cwd |
| `edit_file` | `patch` | `edit.ts` | 精确 old/new 替换，返回 diff |
| `write_file` | `write_file` | `write.ts` | 全量写入，默认需 approval |
| `todo` | `todo` | 无 | 简单 session 内计划 |
| `memory_recall` | `memory` | memory-host-sdk 思路 | 对接 ClaraCore Memoria |

暂不做：

- browser automation
- image generation
- video generation
- TTS/STT
- cronjob
- delegate_task/subagent
- kanban
- homeassistant
- web search
- Feishu drive 工具

Feishu gateway 将来可以单独做，不进入 V0.2。

### 5.3 Approval 策略

必须做最小安全层：

默认无需确认：

- `read_file`
- `list_dir`
- `search_files`
- `memory_recall`
- `todo`

默认需要确认：

- `shell`
- `edit_file`
- `write_file`

默认禁止或强确认：

- `rm -rf`
- `sudo`
- `curl | sh`
- `wget | sh`
- 修改 shell rc/profile
- 修改 `~/.clara-agent/config.yaml`
- 修改 `~/.clara-agent/.env`
- 修改密钥文件
- 超出 workspace roots 的写入

`--yolo` 可绕过普通确认，但不能绕过硬禁止列表。

## 6. Session、历史和恢复

Clara 必须有本地 session store。

建议路径：

```text
~/.clara-agent/sessions/
  index.sqlite 或 index.jsonl
  transcripts/<session-id>.jsonl
```

最小字段：

- session_id
- created_at
- updated_at
- cwd
- title
- provider
- model
- source：`cli` / `oneshot`
- transcript_path

必须支持：

- 每个 turn 追加 transcript。
- `Clara sessions list`
- `Clara sessions resume <id>`
- `Clara --continue`
- `Clara -z --resume <id> "继续..."`，可后置。

暂不要求：

- Hermes 那种复杂 session DB 迁移
- gateway session threading
- named channel/home chat

## 7. Rules 和上下文注入

Clara 需要从 Hermes 保留“自动读本地规则”的能力。

查找顺序：

1. 当前目录向上查找 `AGENTS.md`
2. 当前目录向上查找 `CLAUDE.md`
3. `~/.clara-agent/SOUL.md`
4. `~/.clara-agent/rules.md`
5. Memoria recall 结果

注入策略：

- system prompt 中明确 Clara 是本地个人 agent。
- 规则文件内容进入 system/developer 区域。
- Memoria 内容单独标记来源。
- `--ignore-rules` 时跳过规则文件和 Memoria，但保留基础 system prompt。

暂不做：

- Hermes skills marketplace
- 自动 skill index
- skill 管理工具
- Honcho peer/dialectic

## 8. 日志和可观察性

必须有：

```text
~/.clara-agent/logs/clara.log
~/.clara-agent/logs/errors.log
```

记录：

- session_id
- provider/model/base_url host
- tool call name
- tool call duration
- exit code
- truncation
- API error 类型

不得记录：

- API key
- `.env` 明文
- 用户明确要求保护的秘密

CLI 命令：

- `Clara logs`
- `Clara logs --session <id>`
- `Clara doctor`

## 9. 明确删除/不做的 Hermes 能力

这些功能不要搬到 Clara V0.x：

- 多 gateway：Telegram、Discord、WhatsApp、Slack、Signal、Matrix、WeCom、DingTalk、SMS 等。
- web dashboard。
- cron scheduler。
- kanban/swarm 多 agent 协作。
- plugin marketplace。
- bundled skills 大全集。
- TTS/STT/voice call。
- image/video generation。
- browser automation。
- Home Assistant。
- ACP server/editor integration。
- OAuth credential pool。
- Nous subscription/portal。
- Docker/SSH/Modal/Daytona terminal backend。
- Android/mobile。
- OpenClaw remote gateway。

唯一后续可加的 gateway：

- Feishu。并且应作为独立模块 `gateway/feishu.py`，不影响 CLI runtime。

## 10. 分阶段开发计划

### Phase 1：Hermes-like runtime skeleton

目标：让 `Clara` 和 `Clara -z` 共用同一个 agent runtime。

任务：

- 新增 `AgentRuntime.run_turn()`。
- 把当前 `ClaraRuntime.run()` 迁移为 runtime wrapper。
- 增加 session id。
- 保存 transcript JSONL。
- 增加 system prompt builder。
- CLI interactive 和 `-z` 都调用 `run_turn()`。

验收：

- `Clara -z "只回答：ok"` 正常返回。
- `Clara` 内输入普通问题正常返回。
- `~/.clara-agent/sessions/` 有 transcript。
- `Clara sessions list` 能看到记录。

### Phase 2：Tool calling loop

目标：模型能主动调用工具。

任务：

- 定义 tool schema 类型。
- 实现 tool registry。
- 实现 `read_file/list_dir/search_files/shell`。
- 实现 tool call loop。
- 实现 tool result 回灌。
- 实现 `max_turns`。
- 实现 tool error 返回模型。

验收：

- `Clara -z "查看当前目录有哪些文件"` 能调用 `list_dir` 或 `shell`。
- `Clara -z "读 README.md 总结"` 能调用 `read_file`。
- 无权限或错误命令能返回可理解错误。

### Phase 3：写入和编辑工具

目标：Clara 能处理真实本地代码/文档问题。

任务：

- 实现 `edit_file` 精确替换。
- 实现 `write_file`。
- 写入前 approval。
- 返回 diff。
- 基础语法检查可后置。

验收：

- 模型能修改一个测试文件。
- 用户拒绝 approval 时不修改文件。
- 修改后 transcript 记录 tool call 和 diff 摘要。

### Phase 4：规则、记忆和恢复

目标：接近 Hermes 日常使用体验。

任务：

- AGENTS/CLAUDE/SOUL/rules 注入。
- Memoria recall 注入。
- `Clara --continue`。
- `Clara sessions resume <id>`。
- session title 自动生成可后置。

验收：

- 在有 `AGENTS.md` 的项目里，Clara 回答遵守规则。
- 关闭规则 `--ignore-rules` 后不注入。
- resume 后能接着上次 transcript 工作。

### Phase 5：交互体验增强

目标：Hermes classic CLI 体验达标。

任务：

- 流式输出。
- 工具调用过程显示。
- Ctrl-C 中断。
- 多行输入。
- `/tools`、`/sessions`、`/resume`。
- 更好的错误面板和 doctor。

验收：

- 长任务执行时能看到工具进度。
- Ctrl-C 不杀进程，只中断 turn。
- `/help` 覆盖主要命令。

## 11. 给 Hermes 的实现约束

开发时请遵守：

- 不要引入 Hermes 全量 gateway/web/cron/plugin 系统。
- 不要把 Clara 变成 OpenClaw 的 TS monorepo。
- 优先 Python 实现，保持当前项目结构。
- 每个 phase 必须有测试。
- 修改 API key、配置、session、工具执行时必须避免明文泄露。
- `Clara -z` 不能走简化路径，必须和交互模式共用 runtime。
- 工具输出必须有截断，避免把大文件塞爆上下文。
- 文件修改必须有 approval，除非显式 `--yolo`。

## 12. 审阅清单

Codex 后续审阅时按以下清单验收：

- `Clara -z` 是否复用 interactive runtime。
- tool calling loop 是否真实多轮。
- tool result 是否进入 transcript。
- `read_file` 是否支持 offset/limit 和截断。
- `search_files` 是否优先 `rg`。
- `shell` 是否有 timeout、cwd、approval。
- `edit_file/write_file` 是否有 approval 和 diff。
- API key 是否不进入日志。
- session resume 是否可靠。
- `--ignore-rules` 是否真的跳过规则和 memory。
- 测试是否覆盖 CLI、runtime、tools、approval、session。

## 13. 最终一句话规格

Clara-agent 要成为一个个人版 Hermes：去掉多平台、商业化、dashboard、cron、插件市场和多 agent 编排，保留 Hermes 最核心的本地 agent 能力，并用 OpenClaw 的简洁 session tools 思路把工具层做小、做稳、做可控。
