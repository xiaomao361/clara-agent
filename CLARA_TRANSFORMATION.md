# Clara Agent 改造过程文档

> 基于 Hermes Agent 源码，打造 Clara 专属 Agent 的完整记录。
> 供 Codex 审核，确认改造的正确性和完整性。

---

## 一、项目概述

**目标**: 以 Hermes Agent 为基座，裁剪为个人专属的 Clara Agent。
**源码位置**: `/Users/zhouwei/Desktop/clara-agent/`
**参考代码**: `/Users/zhouwei/Desktop/hermes-agent/` (原始 Hermes)
**配置目录**: `~/.clara-agent/`

### 用户使用场景

- CLI 终端交互为主
- 飞书网关消息接入
- 模型: MiMo / DeepSeek / Grok (OpenAI 协议)
- 不对接 Codex CLI / Claude Code CLI
- 记忆: 本地 md 文件，后续对接 Memoria
- macOS 环境，Python 3.11

---

## 二、模块裁剪

### 第一轮: 网关平台 (只留飞书)

**删除的平台适配器** (gateway/platforms/):
- telegram.py, telegram_network.py
- slack.py
- matrix.py
- signal.py, signal_rate_limit.py
- whatsapp.py
- bluebubbles.py
- dingtalk.py
- wecom.py, wecom_callback.py, wecom_crypto.py
- weixin.py
- email.py, sms.py
- webhook.py, api_server.py
- msgraph_webhook.py
- yuanbao.py, yuanbao_proto.py, yuanbao_media.py, yuanbao_sticker.py

**保留**: feishu.py, feishu_comment.py, feishu_comment_rules.py, feishu_meeting_invite.py

### 第二轮: 记忆插件 (全部移除)

**删除** (plugins/memory/):
- honcho, hindsight, holographic, openviking, supermemory, retaindb, byterover, mem0

**方案**: 只保留 tools/memory_tool.py (本地 md 文件读写)，后续对接 Memoria。

### 第三轮: 其他插件

**删除**:
- plugins/google_meet/
- plugins/teams_pipeline/
- plugins/spotify/
- plugins/hermes-achievements/
- plugins/observability/ (Langfuse/Nemo)
- plugins/dashboard_auth/
- plugins/security-guidance/
- plugins/platforms/ (20个平台插件)
- plugins/web/ 中的 tavily, exa, parallel, searxng, brave_free, xai

**保留**:
- plugins/kanban/
- plugins/image_gen/ (后又删除)
- plugins/video_gen/ (后又删除)
- plugins/model-providers/ (全部保留)
- plugins/context_engine/
- plugins/web/ddgs, plugins/web/firecrawl
- plugins/browser/ (简化为桩)

### 第四轮: Agent 适配器

**删除**:
- agent/bedrock_adapter.py
- agent/gemini_native_adapter.py
- agent/gemini_cloudcode_adapter.py
- agent/copilot_acp_client.py
- agent/azure_identity_adapter.py
- agent/google_code_assist.py
- agent/nous_rate_guard.py

**保留**: anthropic_adapter.py, codex_responses_adapter.py, auxiliary_client.py

### 第五轮: 终端后端

**删除** (tools/environments/):
- daytona.py, modal.py, managed_modal.py, modal_utils.py, singularity.py

**保留**: local.py, docker.py, ssh.py, file_sync.py

**注意**: 删除后创建了桩文件保持 import 兼容。

### 第六轮: 工具层

**删除**:
- tools/discord_tool.py
- tools/homeassistant_tool.py
- tools/x_search_tool.py
- tools/xai_http.py (后创建桩)
- tools/mixture_of_agents_tool.py
- tools/website_policy.py (后创建桩)
- tools/tirith_security.py
- tools/osv_check.py
- tools/slash_confirm.py
- tools/microsoft_graph_client.py
- tools/microsoft_graph_auth.py
- tools/fal_common.py (后恢复，image_gen 依赖)
- tools/neutts_synth.py
- tools/yuanbao_tools.py

### 第七轮: CLI 模块

**删除** (hermes_cli/ → clara_cli/):
- web_server.py (10K行 Web 仪表盘)
- nous_subscription.py (创建桩)
- nous_account.py (创建桩)
- gateway_windows.py
- claw.py
- slack_cli.py
- dingtalk_auth.py
- gui_uninstall.py (创建桩)
- xai_retirement.py
- psutil_android.py
- azure_detect.py
- copilot_auth.py
- doctor.py (创建桩)
- uninstall.py (创建桩)
- security_audit.py (创建桩)
- security_advisories.py
- codex_runtime_plugin_migration.py (创建桩)
- codex_runtime_switch.py (创建桩)
- codex_models.py (创建桩)
- portal_cli.py (创建桩)
- dashboard_register.py (创建桩)
- container_boot.py (创建桩)
- telegram_managed_bot.py (创建桩)
- webhook.py (创建桩)
- pairing.py (创建桩)
- managed_uv.py (创建桩)
- browser_connect.py (创建桩)
- pt_input_extras.py (创建桩)

**目录删除**:
- dashboard_auth/ (8个文件)
- proxy/ (4个文件)

### 第八轮: 其他目录

**删除**:
- tests/ (525K行测试代码)
- optional-skills/ (6.3MB)
- optional-mcps/
- tui_gateway/ (9.8K行)
- acp_adapter/, acp_registry/
- ui-tui/ (React TUI)
- packaging/
- datagen-config-examples/
- locales/
- docs/
- plans/

### 第九轮: scripts/ 清理

**删除**:
- release.py, run_tests_parallel.py, check-windows-footguns.py
- profile-tui.py, tool_search_livetest.py, contributor_audit.py
- sample_and_compress.py, discord-voice-doctor.py, build_skills_index.py
- setup_open_webui.sh, lint_diff.py, benchmark_browser_eval.py
- analyze_livetest.py, install_psutil_android.py, build_model_catalog.py
- keystroke_diagnostic.py, kill_modal.sh
- whatsapp-bridge/
- install.cmd, install.ps1

### 第十轮: skills/ 清理

**删除**:
- skills/red-teaming/
- skills/smart-home/
- skills/social-media/
- skills/dogfood/
- skills/yuanbao/

### 第十一轮: toolsets.py 清理

**删除的工具集定义**:
- x_search, moa, homeassistant
- hermes-telegram, hermes-discord, hermes-whatsapp, hermes-slack
- hermes-signal, hermes-bluebubbles, hermes-homeassistant, hermes-email
- hermes-mattermost, hermes-matrix, hermes-dingtalk
- hermes-weixin, hermes-qqbot, hermes-wecom, hermes-wecom-callback
- hermes-yuanbao, hermes-sms, hermes-webhook

**保留**: hermes-feishu, hermes-gateway (只包含 feishu)

**从 _HERMES_CORE_TOOLS 移除**:
- ha_list_entities, ha_get_state, ha_list_services, ha_call_service

### 第十二轮: 项目文件清理

**删除**:
- CONTRIBUTING.md, SECURITY.md, MODULE_REVIEW.md
- hermes-already-has-routines.md, constraints-termux.txt
- package.json, package-lock.json
- setup-hermes.sh
- README.zh-CN.md

**更新**: README.md (Clara 品牌)

---

## 三、品牌重命名

### 文件重命名

```
hermes_constants.py  → clara_constants.py
hermes_state.py      → clara_state.py
hermes_logging.py    → clara_logging.py
hermes_bootstrap.py  → clara_bootstrap.py
hermes_time.py       → clara_time.py
hermes_cli/          → clara_cli/
```

### 函数重命名

```
get_hermes_home()            → get_clara_home()
set_hermes_home_override()   → set_clara_home_override()
get_hermes_home_override()   → get_clara_home_override()
get_hermes_dir()             → get_clara_dir()
display_hermes_home()        → display_clara_home()
hermes_xai_user_agent()      → clara_xai_user_agent()
```

### Import 路径更新

- 所有 `from hermes_cli.xxx` → `from clara_cli.xxx`
- 所有 `from hermes_constants` → `from clara_constants`
- 所有 `from hermes_state` → `from clara_state`
- 等等...

**影响文件数**: 233 个文件，1,599 行替换

### 用户可见文本替换

```
"Hermes Agent"     → "Clara Agent"
"hermes-agent"     → "Clara Agent"
"Hermes CLI"       → "Clara CLI"
"Hermes runtime"   → "Clara runtime"
"⚕"               → "💎"
"Captain Hermes"   → "Captain Clara"
"Nous Research"    → "Clara Agent"
```

### UI 元素

**Logo**: ASCII 艺术字 "CLARA" (粉色系 #FF69B4 → #FF1493 → #C71585)
**符号**: ⚕ (蛇杖) → 💎 (钻石)
**Banner**: assets/banner.png 替换为 Clara 品牌图
**Welcome**: "Welcome to Hermes Agent!" → "Welcome to Clara Agent!"
**Goodbye**: "Goodbye! ⚕" → "Goodbye! 💎"

---

## 四、配置

### 版本号

```
版本: 0.1.0
日期: 2026.6.8
```

### 配置目录

```
~/.clara-agent/
├── config.yaml        ← 模型/工具配置
├── .env               ← API Key
├── sessions/          ← 会话记录
├── skills/            ← 技能库
├── memories/          ← 记忆文件
├── logs/              ← 日志
└── state.db           ← 状态数据库
```

### config.yaml

```yaml
model:
  default: deepseek-v4-pro
  provider: deepseek

providers: {}
fallback_providers: []

terminal:
  timeout: 180
  lifetime_seconds: 3600

toolsets:
  disabled: []

web:
  backend: ddgs
```

### .env (API Key)

```
XIAOMI_API_KEY=...
XIAOMI_BASE_URL=https://token-plan-cn.xiaomimimo.com/v1
DEEPSEEK_API_KEY=...
XAI_API_KEY=...
FEISHU_APP_ID=cli_a94f4575d3ba5cc9
FEISHU_APP_SECRET=...
```

---

## 五、全局命令

### 安装位置

```
~/.local/bin/clara
```

### 脚本内容

```bash
#!/bin/bash
CLARA_DIR="/Users/zhouwei/Desktop/clara-agent"
VENV="$CLARA_DIR/.venv"
export CLARA_HOME="$HOME/.clara-agent"
exec "$VENV/bin/python" -c "from clara_cli.main import main; main()" "$@"
```

### 使用方式

```bash
clara                    ← 交互式聊天
clara -z "你好"          ← 单次提问
clara model              ← 选模型
clara config             ← 看配置
clara gateway run        ← 启动飞书网关
clara gateway start      ← 后台服务
clara gateway status     ← 网关状态
clara gateway stop       ← 停止网关
```

---

## 六、CLARA_ENABLED_COMMANDS 白名单

```python
CLARA_ENABLED_COMMANDS = {
    "chat", "model", "config", "tools", "doctor",
    "sessions", "logs", "status", "version", "memory",
    "computer-use", "prompt-size", "completion",
    "gateway", "setup", "skills", "cron", "send", "plugins",
}
```

此白名单控制 CLI 中可见的子命令。_prune_clara_subcommands() 函数会移除不在白名单中的命令。

---

## 七、搜索后端

**安装**: `pip install duckduckgo-search` (免费，无需 API Key)
**配置**: `web.backend: ddgs` in config.yaml
**保留的插件**: plugins/web/ddgs, plugins/web/firecrawl

---

## 八、创建的桩文件

为保持 import 兼容，以下已删除模块创建了桩文件:

### clara_cli/ 桩文件

| 文件 | 内容 |
|------|------|
| nous_subscription.py | NousFeatureState, NousSubscriptionFeatures 空类 |
| nous_account.py | 空函数 |
| codex_models.py | DEFAULT_CODEX_MODELS = [] |
| codex_runtime_switch.py | 空模块 |
| codex_runtime_plugin_migration.py | 空模块 |
| portal_cli.py | add_parser 空函数 |
| dashboard_register.py | 空函数 |
| security_audit.py | 空函数 |
| doctor.py | run_doctor 空函数 |
| uninstall.py | 空函数 |
| gui_uninstall.py | 空函数 |
| pairing.py | 空函数 |
| webhook.py | 空函数 |
| managed_uv.py | 空函数 |
| container_boot.py | 空模块 |
| telegram_managed_bot.py | 空模块 |
| pt_input_extras.py | 空模块 |
| browser_connect.py | DEFAULT_BROWSER_CDP_URL, 空函数 |
| codex_runtime_switch.py | 空模块 |
| default_soul.py | DEFAULT_SOUL_MD = "" |
| dashboard_auth/__init__.py | 空函数 |
| proxy/__init__.py | 空模块 |
| proxy/cli.py | cmd_proxy 空函数 |

### tools/ 桩文件

| 文件 | 内容 |
|------|------|
| website_policy.py | check_website_policy, check_website_access |
| xai_http.py | xai_http_request, clara_xai_user_agent |
| environments/modal.py | ModalEnvironment 空类 |
| environments/managed_modal.py | ManagedModalEnvironment 空类 |
| environments/daytona.py | DaytonaEnvironment 空类 |
| environments/singularity.py | _get_scratch_dir, SingularityEnvironment |
| environments/modal_utils.py | 空模块 |

### plugins/ 桩文件

| 文件 | 内容 |
|------|------|
| browser/__init__.py | 空模块 |
| browser/browserbase/provider.py | BrowserbaseBrowserProvider 空类 |
| browser/browser_use/provider.py | BrowserUseBrowserProvider 空类 |
| browser/firecrawl/provider.py | FirecrawlBrowserProvider 空类 |
| web/tavily/provider.py | 空函数 |
| web/parallel/provider.py | 空函数 |
| web/exa/provider.py | 空函数 |

### gateway/ 桩文件

| 文件 | 内容 |
|------|------|
| whatsapp_identity.py | canonical/normalize/expand 空函数 |

---

## 九、依赖修改

### pyproject.toml 版本约束

原版锁定了未来版本 (requests==2.33.0 等)，修改为 >= 最低版本:

```
requests>=2.31.0
python-dotenv>=1.0.0
psutil>=5.9.0
openai>=1.50.0
pyyaml>=6.0
httpx[socks]>=0.25.0
Pillow>=10.0.0
rich>=13.0.0
pydantic>=2.0.0
croniter>=2.0.0
pathspec>=0.11.0
tenacity>=8.0.0
ruamel.yaml>=0.18.0
jinja2>=3.1.0
prompt_toolkit>=3.0.0
Markdown>=3.5.0
```

### 新增依赖

```
duckduckgo-search  (免费搜索后端)
```

### 入口点

pyproject.toml:
```
[project.scripts]
Clara = "clara_cli.main:main"
clara = "clara_cli.main:main"
```

---

## 十、代码统计

### 改造前 (原始 Hermes)

```
Python 文件: 1,430+
代码行数: ~497,000
```

### 改造后 (Clara Agent)

```
Python 文件: ~450
代码行数: ~334,000
精简比例: 33%
```

### Git 提交历史

```
91f0aac checkpoint: before module cleanup
fb8a584 clara cleanup: removed 585 files, -192K lines
996b38c fix: stub nous_subscription/nous_account for import compat
c1e8f01 clara: second round cleanup
d3d49a7 fix: all 51 core modules import clean
b32a1f9 clara: third round cleanup
1dfd44c fix: restore -z flag, clean toolsets dead refs
284e9f5 clean: remove homeassistant from core tools list
735b71c clean: remove dead platform toolsets
63cd7ac clean: remove mixture_of_agents from display.py
a3e112a brand: Clara logo, colors, and descriptions
a964c26 brand: version 0.1.0, replace Hermes references
16daad2 brand: fix remaining Hermes references
a79e4e2 cleanup: remove dashboard_auth, proxy, consolidate stubs
d6c31fd refactor: rename hermes_* → clara_*
ff8db23 refactor: rename hermes_ functions → clara_
31d0a96 cleanup: remove unnecessary files, update README
554c250 brand: replace banner with Clara logo
b97885e fix: add gateway to CLARA_ENABLED_COMMANDS
```

---

## 十一、验证状态

### Import 测试

51/51 核心模块全部导入成功。

### CLI 测试

```
clara --help ✓
clara --version ✓ (Clara Agent v0.1.0 (2026.6.8))
clara -z "test" ✓ (单次提问)
```

### 飞书网关测试

```
clara gateway run ✓
[Feishu] Connected in websocket mode (feishu)
✓ feishu connected
Gateway running with 1 platform(s)
```

---

## 十二、待办事项

### 已确认的功能

- [x] CLI 交互式聊天
- [x] -z 单次提问模式
- [x] 飞书网关 WebSocket 连接
- [x] 模型切换 (MiMo/DeepSeek/Grok)
- [x] 本地 md 记忆
- [x] DuckDuckGo 搜索
- [x] 技能管理系统
- [x] 定时任务

### 待做

- [ ] Memoria 记忆系统对接
- [ ] OpenClaw 特性集成
- [ ] Codex/Claude Code 工作流适配
- [ ] 飞书网关消息处理优化
- [ ] Clara 专属 Persona/Soul 配置
- [ ] 桩文件合并 (14个小文件 → 1个 stubs.py)
- [ ] 残留 hermes_ 引用清理 (临时文件名、注释等)
- [ ] gateway/run.py 精简 (20K行，只留飞书逻辑)

---

## 十三、风险点

1. **桩文件**: 大量已删除模块的桩文件保持 import 兼容，但可能导致运行时错误
2. **CLARA_ENABLED_COMMANDS**: 白名单机制可能导致某些命令不可用
3. **pyproject.toml**: 版本约束放宽可能导致依赖冲突
4. **gateway/run.py**: 20K行代码中大量多平台分支，只留飞书但代码未精简
5. **hermes_ 残留**: 临时文件名、注释、技能元数据中仍有 hermes_ 引用

---

> 文档生成时间: 2026-06-08
> Clara Agent v0.1.0
