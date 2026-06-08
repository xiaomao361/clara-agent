# Clara Hermes-based Baseline

日期：2026-06-08

本仓库现在是 Clara-agent 的主线实现：从 `/Users/zhouwei/Desktop/hermes-agent` 复制而来，保留 Hermes 的核心 agent runtime、tool/function calling、文件/终端工具、session/history、oneshot 等能力，再逐步删减不需要的外围模块。

旧的从零 prototype 已归档到：

```text
/Users/zhouwei/Desktop/clara-agent-archive-from-scratch-20260608
```

## 已完成的第一轮改造

- 新项目已重新初始化为独立 git 仓库。
- Python 包名改为 `clara-agent`。
- Console scripts 改为：
  - `Clara`
  - `clara`
  - `clara-agent`
- 默认 home 目录改为 `~/.clara-agent`，优先读取 `CLARA_HOME`，兼容读取 `HERMES_HOME`。
- 默认 SOUL identity 改为 Clara。
- 顶层 help 改为 Clara 品牌。
- CLI 子命令做白名单裁剪，当前只暴露个人 agent 需要的命令：
  - `chat`
  - `model`
  - `config`
  - `tools`
  - `doctor`
  - `sessions`
  - `logs`
  - `status`
  - `version`
  - `memory`
  - `computer-use`
  - `prompt-size`
  - `completion`
- 已删除明显外围源码目录：
  - `web`
  - `website`
  - `apps`
- 已删除明显不属于个人本地 agent 主线的项目外壳：
  - upstream `.github` workflows / issue templates / PR 截图
  - Docker / docker-compose / s6 service wrapper
  - Nix / flake packaging
  - upstream `.plans`
  - kanban、middleware、observability、安全运维等外围文档和插图
- `package.json` 已去掉删除后的 workspace。

## 当前保留边界

本轮仍保留以下代码，不代表它们最终都会存在，而是因为它们可能与 Hermes 的 tool loop、TUI、session、gateway 事件流存在隐式依赖：

- `agent`
- `tools`
- `hermes_cli`
- `tui_gateway`
- `ui-tui`
- `gateway`
- `acp_adapter`
- `optional-skills`
- `optional-mcps`
- `tests`

这些目录下一轮按入口和 import 图继续收缩。当前策略是先保证 `Clara` / `Clara -z` / tools 可用，再做物理删除。

## 已验证

在 `conda` 环境 `clara-agent` 中：

```bash
conda run -n clara-agent Clara --help
conda run -n clara-agent Clara --version
conda run -n clara-agent Clara config show
conda run -n clara-agent Clara -z "只回答两个字：可用"
conda run -n clara-agent Clara -z "请使用可用工具查看当前目录下是否有 pyproject.toml，然后只回答：有 或 没有"
```

验证结果：

- `Clara --help` 只显示 Clara 白名单命令。
- `Clara --version` 显示 Clara Agent。
- `Clara config show` 读取 `~/.clara-agent/config.yaml` 和 `.env`。
- `Clara -z` 能真实调用当前 MiMo 配置。
- `Clara -z` 能使用工具判断当前目录存在 `pyproject.toml`。
- `Clara gateway --help` 已被 argparse 拒绝，说明外围命令不再暴露。

## 下一阶段

下一步不要急着暴力删除 Python 模块。先做依赖审计和入口审计：

1. 继续替换用户可见的 Hermes 文案。
2. 把 `config show` 的 API key 列表收缩到 MiMo、DeepSeek、Gemini、Grok。
3. 将 `toolsets` 默认从 `hermes-cli` 收缩为 Clara core toolset。
4. 逐步移除或冻结 gateway、cron、kanban、plugins、dashboard、voice、image/video generation。
5. 接入 ClaraCore Memoria，替代 Hermes/Honcho 风格 memory provider。
6. 保留 Feishu gateway 的未来预留位，但不恢复多平台 gateway。

原则：先禁用和隐藏，再删除。只在确认不影响 `Clara`、`Clara -z`、tools、session、file edit、shell approval 后，才做物理删除。
