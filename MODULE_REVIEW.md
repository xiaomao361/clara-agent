# Clara Agent 模块裁剪清单

> 毛仔的实际使用场景: CLI + 飞书网关，模型只用 MiMo/DeepSeek/Grok (OpenAI 协议)，
> 不对接 Codex/Claude Code CLI，不做企业 SSO，不做多平台网关。
> 记忆方案: 只保留本地 md 记忆 (memory_tool.py)，后续对接 Memoria。
> 逐步删减，不求一步到位。

---

## 一、核心引擎 — 全部保留 (~33K 行)

这些是 Agent 的心脏，不能动。

| 行数   | 文件                     | 说明             |
| ------ | ------------------------ | ---------------- |
| 16,180 | cli.py                   | CLI 主入口       |
| 5,307  | run_agent.py             | Agent 核心循环   |
| 4,366  | hermes_state.py          | SessionDB (FTS5) |
| 1,579  | trajectory_compressor.py | 轨迹压缩         |
| 1,321  | batch_runner.py          | 批处理           |
| 1,216  | model_tools.py           | 工具调度         |
| 897    | mcp_serve.py             | MCP 服务         |
| 882    | toolsets.py              | 工具集定义       |
| 731    | mini_swe_runner.py       | Mini SWE         |
| 536    | hermes_logging.py        | 日志             |
| 472    | hermes_constants.py      | 路径常量         |
| 376    | utils.py                 | 工具函数         |
| 364    | toolset_distributions.py | 工具集分发       |
| 129    | hermes_bootstrap.py      | 引导启动         |
| 104    | hermes_time.py           | 时间工具         |
| 28     | setup.py                 | 安装脚本         |

---

## 二、Agent 内部 (agent/) — 大幅精简

你用 OpenAI 协议的模型 (MiMo/DeepSeek/Grok)，不走 Anthropic/Gemini/Bedrock/Azure。
子 Agent 调度、记忆策展、对话压缩这些核心机制还是要保留。

### 保留 (~60K 行)

| 行数  | 文件                        | 说明                                            |
| ----- | --------------------------- | ----------------------------------------------- |
| 5,928 | auxiliary_client.py         | 子Agent调度                                     |
| 4,965 | conversation_loop.py        | 对话循环                                        |
| 2,482 | agent_runtime_helpers.py    | 运行时辅助                                      |
| 2,472 | chat_completion_helpers.py  | 补全辅助                                        |
| 2,303 | anthropic_adapter.py        | Anthropic 适配(保留，openai 协议兼容层可能依赖) |
| 2,183 | credential_pool.py          | 凭证池                                          |
| 2,109 | context_compressor.py       | 上下文压缩                                      |
| 1,925 | model_metadata.py           | 模型元数据                                      |
| 1,843 | curator.py                  | 记忆策展                                        |
| 1,739 | agent_init.py               | Agent 初始化                                    |
| 1,553 | prompt_builder.py           | Prompt 构建                                     |
| 1,409 | tool_executor.py            | 工具执行器                                      |
| 1,319 | error_classifier.py         | 错误分类                                        |
| 1,067 | google_oauth.py             | Google OAuth (可能被其他模块依赖)               |
| 1,046 | plugin_llm.py               | 插件 LLM                                        |
| 1,033 | display.py                  | 显示                                            |
| 930   | insights.py                 | 洞察                                            |
| 905   | usage_pricing.py            | 用量计费                                        |
| 847   | shell_hooks.py              | Shell 钩子                                      |
| 785   | conversation_compression.py | 对话压缩                                        |
| 725   | models_dev.py               | 模型元数据                                      |
| 723   | credits_tracker.py          | 积分追踪                                        |
| 695   | curator_backup.py           | 策展备份                                        |
| 683   | memory_manager.py           | 记忆管理                                        |
| 666   | skill_utils.py              | 技能工具                                        |
| 640   | file_safety.py              | 文件安全                                        |
| 597   | background_review.py        | 后台审查                                        |
| 555   | account_usage.py            | 账户用量                                        |
| 535   | codex_runtime.py            | Codex 运行时(内部可能被引用)                    |
| 527   | skill_commands.py           | 技能命令                                        |
| 518   | context_references.py       | 上下文引用                                      |
| 511   | image_routing.py            | 图片路由                                        |
| 496   | redact.py                   | 脱敏                                            |
| 475   | tool_guardrails.py          | 工具护栏                                        |
| 448   | message_sanitization.py     | 消息净化                                        |
| 444   | credential_sources.py       | 凭证来源                                        |
| 444   | skill_bundles.py            | 技能包                                          |
| 417   | tool_dispatch_helpers.py    | 工具分发                                        |
| 412   | system_prompt.py            | 系统提示                                        |
| 386   | think_scrubber.py           | 思维清洗                                        |
| 324   | image_gen_provider.py       | 图片生成提供商                                  |
| 309   | markdown_tables.py          | Markdown 表格                                   |
| 302   | i18n.py                     | 国际化                                          |
| 299   | video_gen_provider.py       | 视频生成提供商                                  |
| 296   | memory_provider.py          | 记忆提供商                                      |
| 280   | stream_diag.py              | 流诊断                                          |
| 274   | tts_provider.py             | TTS 提供商                                      |
| 270   | subdirectory_hints.py       | 子目录提示                                      |
| 253   | onboarding.py               | 引导                                            |
| 246   | rate_limit_tracker.py       | 限速追踪                                        |
| 245   | web_search_registry.py      | 搜索注册                                        |
| 231   | moonshot_schema.py          | Moonshot Schema                                 |
| 193   | transcription_provider.py   | 转录提供商                                      |
| 185   | web_search_provider.py      | 搜索提供商                                      |
| 175   | credential_persistence.py   | 凭证持久化                                      |
| 174   | process_bootstrap.py        | 进程引导                                        |
| 171   | title_generator.py          | 标题生成                                        |
| 167   | prompt_caching.py           | Prompt 缓存                                     |
| 145   | image_gen_registry.py       | 图片生成注册                                    |
| 139   | skill_preprocessing.py      | 技能预处理                                      |
| 133   | tts_registry.py             | TTS 注册                                        |
| 122   | transcription_registry.py   | 转录注册                                        |
| 117   | video_gen_registry.py       | 视频生成注册                                    |
| 104   | debug_helpers.py            | 调试                                            |
| 99    | gemini_schema.py            | Gemini Schema                                   |
| 68    | async_utils.py              | 异步工具                                        |
| 64    | portal_tags.py              | Portal 标签                                     |
| 62    | iteration_budget.py         | 迭代预算                                        |
| 62    | runtime_cwd.py              | 运行时 CWD                                      |
| 57    | retry_utils.py              | 重试                                            |
| 56    | trajectory.py               | 轨迹                                            |
| 49    | manual_compression_feedback | 压缩反馈                                        |
| 48    | lmstudio_reasoning.py       | LMStudio 推理                                   |
| 39    | jiter_preload.py            | Jiter 预加载                                    |
| 26    | tool_result_classification  | 结果分类                                        |
| 192   | browser_registry.py         | 浏览器注册                                      |
| 174   | browser_provider.py         | 浏览器提供商                                    |

### 移除 (~6K 行)

你不用 AWS/Azure/Gemini/Codex CLI，这些适配器和相关认证可以干掉。

| 行数  | 文件                        | 说明               | 原因             |
| ----- | --------------------------- | ------------------ | ---------------- |
| 1,277 | bedrock_adapter.py          | AWS Bedrock        | 不用 AWS         |
| 990   | gemini_native_adapter.py    | Gemini 原生        | 不用 Gemini      |
| 909   | gemini_cloudcode_adapter.py | Gemini CloudCode   | 不用 Gemini      |
| 683   | copilot_acp_client.py       | Copilot ACP        | 不对接 Copilot   |
| 555   | azure_identity_adapter.py   | Azure 认证         | 不用 Azure       |
| 451   | google_code_assist.py       | Google Code Assist | 不用             |
| 325   | nous_rate_guard.py          | Nous 限速          | 不用 Nous Portal |
| 104   | debug_helpers.py            | 调试(重复)         | 已有             |
| 48    | lmstudio_reasoning.py       | LMStudio           | 不用 LMStudio    |

---

## 三、工具层 (tools/) — 聚焦核心

### 保留 (~50K 行)

你日常用的核心工具: 终端、文件、搜索、记忆、技能、MCP、图片/视频生成、飞书、元宝。

| 行数  | 文件                      | 说明                            |
| ----- | ------------------------- | ------------------------------- |
| 3,920 | mcp_tool.py               | MCP 集成                        |
| 3,873 | browser_tool.py           | 浏览器自动化                    |
| 3,748 | skills_hub.py             | 技能中心                        |
| 2,860 | delegate_tool.py          | 子Agent委托                     |
| 2,611 | terminal_tool.py          | 终端执行                        |
| 2,551 | tts_tool.py               | TTS                             |
| 2,292 | file_operations.py        | 文件操作                        |
| 1,831 | code_execution_tool.py    | 代码执行                        |
| 1,831 | process_registry.py       | 进程注册                        |
| 1,797 | transcription_tools.py    | 语音转文字                      |
| 1,787 | send_message_tool.py      | 消息发送                        |
| 1,701 | approval.py               | 审批机制                        |
| 1,640 | checkpoint_manager.py     | 检查点                          |
| 1,616 | skills_tool.py            | 技能管理                        |
| 1,591 | vision_tools.py           | 视觉工具                        |
| 1,533 | file_tools.py             | 文件工具                        |
| 1,475 | browser_supervisor.py     | 浏览器监控                      |
| 1,431 | kanban_tools.py           | 看板工具                        |
| 1,374 | web_tools.py              | 网页搜索                        |
| 1,217 | voice_mode.py             | 语音模式                        |
| 1,180 | image_generation_tool.py  | 图片生成                        |
| 1,086 | skills_guard.py           | 技能防护                        |
| 1,043 | skill_manager_tool.py     | 技能管理器                      |
| 959   | discord_tool.py           | Discord(可能被send_message引用) |
| 901   | cronjob_tools.py          | 定时任务                        |
| 897   | skills_sync.py            | 技能同步                        |
| 860   | fuzzy_match.py            | 模糊匹配                        |
| 852   | skill_usage.py            | 技能使用统计                    |
| 820   | tirith_security.py        | 安全扫描(保留，通用安全)        |
| 794   | browser_camofox.py        | CamoFox                         |
| 783   | session_search_tool.py    | 会话搜索                        |
| 735 | tool_search.py | 工具搜索 |
| 723   | memory_tool.py            | 记忆工具                        |
| 639   | lazy_deps.py              | 惰性依赖                        |
| 622   | patch_parser.py           | 补丁解析                        |
| 607   | mcp_oauth_manager.py      | MCP OAuth                       |
| 569   | browser_cdp_tool.py       | CDP 工具                        |
| 562   | video_generation_tool.py  | 视频生成                        |
| 542   | mixture_of_agents_tool.py | MoA                             |
| 525   | x_search_tool.py          | X/Twitter 搜索                  |
| 513   | homeassistant_tool.py     | 智能家居(保留，以后可能用)      |
| 454   | credential_files.py       | 凭证文件                        |
| 445   | schema_sanitizer.py       | Schema 清洗                     |
| 431   | feishu_drive_tool.py      | 飞书云盘                        |
| 402   | url_safety.py             | URL 安全                        |
| 278   | clarify_gateway.py        | Clarify                         |
| 277   | todo_tool.py              | TODO                            |
| 252   | threat_patterns.py        | 威胁模式                        |
| 247   | env_probe.py              | 环境探测                        |
| 232   | tool_result_storage.py    | 结果存储                        |
| 192   | managed_tool_gateway.py   | 托管网关                        |
| 182   | tool_backend_helpers.py   | 后端辅助                        |
| 169   | osv_check.py              | 漏洞检查                        |
| 163   | feishu_doc_tool.py        | 飞书文档                        |
| 163   | env_passthrough.py        | 环境透传                        |
| 167   | slash_confirm.py          | 斜杠确认                        |
| 148   | browser_dialog_tool.py    | 浏览器对话                      |
| 141   | clarify_tool.py           | Clarify                         |
| 133   | skills_ast_audit.py       | AST 审计                        |
| 128   | xai_http.py               | xAI HTTP                        |
| 120   | thread_context.py         | 线程上下文                      |
| 110   | tool_output_limits.py     | 输出限制                        |
| 98    | interrupt.py              | 中断                            |
| 776   | mcp_oauth.py              | MCP OAuth                       |
| 51    | budget_config.py          | 预算配置                        |
| 47    | browser_camofox_state.py  | CamoFox 状态                    |
| 44    | ansi_strip.py             | ANSI 剥离                       |
| 43    | path_security.py          | 路径安全                        |
| 42    | binary_extensions.py      | 二进制扩展                      |
| 39    | computer_use_tool.py      | 计算机使用                      |
| 33    | openrouter_client.py      | OpenRouter                      |
| 25    | __init__.py               | 包初始化                        |

### 移除 (~5K 行)

你不用企业安全审计、NeuTTS、FAL AI、企业微信专用加密。

| 行数 | 文件                      | 原因         |
| ---- | ------------------------- | ------------ |
| 408  | microsoft_graph_client.py | 不用微软     |
| 245  | microsoft_graph_auth.py   | 不用微软     |
| 163  | fal_common.py             | 不用 FAL AI  |
| 104  | neutts_synth.py           | 不用 NeuTTS  |
| 453  | security_advisories.py    | 企业安全公告 |
| 576  | security_audit.py         | 企业安全审计 |

### 终端后端 (tools/environments/)

| 行数  | 文件             | 说明        | 决定     |
| ----- | ---------------- | ----------- | -------- |
| 895   | base.py          | 基类        | 保留     |
| 697   | local.py         | 本地        | 保留     |
| 1,296 | docker.py        | Docker      | 保留     |
| 375   | ssh.py           | SSH         | 保留     |
| 403   | file_sync.py     | 文件同步    | 保留     |
| 270   | daytona.py       | Daytona 云  | **移除** |
| 478   | modal.py         | Modal 云    | **移除** |
| 282   | managed_modal.py | 托管 Modal  | **移除** |
| 204   | modal_utils.py   | Modal 工具  | **移除** |
| 262   | singularity.py   | Singularity | **移除** |

---

## 四、网关层 (gateway/) — 只留飞书+元宝

### 核心保留 (~30K 行)

| 行数   | 文件                   | 说明             |
| ------ | ---------------------- | ---------------- |
| 20,121 | run.py                 | 网关主循环       |
| 4,818  | platforms/base.py      | 平台基类         |
| 2,004  | config.py              | 网关配置         |
| 1,400  | session.py             | 会话管理         |
| 1,358  | stream_consumer.py     | 流消费           |
| 1,049  | status.py              | 状态             |
| 450    | delivery.py            | 投递             |
| 357    | channel_directory.py   | 频道目录         |
| 278    | helpers.py             | 辅助             |
| 260    | platform_registry.py   | 平台注册         |
| 240    | display_config.py      | 显示配置         |
| 230    | memory_monitor.py      | 内存监控         |
| 210    | hooks.py               | 钩子             |
| 194    | session_context.py     | 会话上下文       |
| 168    | mirror.py              | 镜像             |
| 155    | whatsapp_identity.py   | 身份(可能被引用) |
| 149    | runtime_footer.py      | 运行时页脚       |
| 132    | stream_dispatch.py     | 流分发           |
| 171    | stream_events.py       | 流事件           |
| 132    | sticker_cache.py       | 贴纸缓存         |
| 124    | slash_access.py        | 斜杠访问         |
| 84     | _http_client_limits.py | HTTP 限制        |
| 45     | __init__.py            | 包初始化         |
| 35     | restart.py             | 重启             |
| 20     | __init__.py            | 包初始化         |

### 飞书 — 保留

| 行数  | 文件                     | 说明         |
| ----- | ------------------------ | ------------ |
| 6,081 | feishu.py                | 飞书主适配器 |
| 1,382 | feishu_comment.py        | 飞书评论     |
| 429   | feishu_comment_rules.py  | 飞书评论规则 |
| 212   | feishu_meeting_invite.py | 飞书会议邀请 |

### 元宝 — 移除 (你不用元宝)

| 行数 | 文件 | 说明 |
|------|------|------|
| 4,941 | yuanbao.py | 元宝主适配器 | 移除 |
| 1,209 | yuanbao_proto.py | 元宝协议 | 移除 |
| 645 | yuanbao_media.py | 元宝媒体 | 移除 |
| 558 | yuanbao_sticker.py | 元宝贴纸 | 移除 |

### 移除 (~28K 行)

你只用飞书+元宝，其他平台全部干掉。

| 行数  | 文件                                           | 平台            |
| ----- | ---------------------------------------------- | --------------- |
| 6,081 | telegram.py + telegram_network.py              | Telegram        |
| 4,278 | api_server.py                                  | REST API 服务器 |
| 3,589 | slack.py                                       | Slack           |
| 2,983 | matrix.py                                      | Matrix          |
| 2,247 | weixin.py                                      | 微信            |
| 1,635 | wecom.py + wecom_callback.py + wecom_crypto.py | 企业微信        |
| 1,543 | signal.py + signal_rate_limit.py               | Signal          |
| 1,503 | dingtalk.py                                    | 钉钉            |
| 1,387 | whatsapp.py                                    | WhatsApp        |
| 1,038 | bluebubbles.py                                 | BlueBubbles     |
| 934   | webhook.py                                     | Webhook         |
| 773   | email.py                                       | Email           |
| 421   | msgraph_webhook.py                             | 微软 Graph      |
| 379   | sms.py                                         | SMS             |

---

## 五、插件层 (plugins/) — 只留看板+生成+浏览器

### 记忆方案说明

Honcho 是外部记忆服务 (Plastic Labs)，通过 API 调用做用户画像建模——你用不到。
所有外部记忆插件 (Honcho/Hindsight/Holographic/OpenViking/SuperMemory/RetainDB/ByteRover/Mem0) **全部移除**。
只保留 tools/memory_tool.py (本地 md 文件读写)，后续对接 Memoria 替代。

### 保留 (~8K 行)

| 行数 | 目录 | 说明 |
|------|------|------|
| 2,454 | kanban/ | 看板系统 |
| 1,822 | image_gen/ | 图片生成 |
| 1,192 | model-providers/ | 模型提供商 |
| 1,117 | video_gen/ | 视频生成 |
| 876 | disk-cleanup/ | 磁盘清理(实用) |
| 830 | browser/ | 浏览器 |
| 285 | context_engine/ | 上下文引擎 |

### 移除 (~47K 行)

你不用外部记忆提供商、元宝、企业监控、Google Meet、成就系统、Spotify、20个平台插件。

| 行数   | 目录                 | 原因                                    |
| ------ | -------------------- | --------------------------------------- |
| 17,883 | platforms/           | 20个平台插件，只留飞书元宝已在gateway层 |
| 3,411  | google_meet/         | 不用 Google Meet                        |
| 2,433  | teams_pipeline/      | 不用 Teams                              |
| 2,402  | web/                 | Web 工具(可选)                          |
| 2,117  | hermes-achievements/ | 成就系统，花架子                        |
| 1,894  | observability/       | Langfuse/Nemo 企业监控                  |
| 1,894  | dashboard_auth/      | 仪表盘认证                              |
| 1,782  | memory/holographic   | 不用                                    |
| 1,777  | memory/hindsight     | 不用                                    |
| 1,217  | hermes-achievements/ | 成就(重复计)                            |
| 978    | memory/openviking    | 不用                                    |
| 955    | spotify/             | 不用                                    |
| 897    | memory/supermemory   | 不用                                    |
| 766    | memory/retaindb      | 不用                                    |
| 627    | security-guidance/   | 企业安全指南                            |
| 383    | memory/byterover     | 不用                                    |
| 374    | memory/mem0          | 不用                                    |

---

## 六、CLI 层 (hermes_cli/) — 大刀阔斧

### 保留 (~85K 行)

| 行数   | 文件                           | 说明             |
| ------ | ------------------------------ | ---------------- |
| 16,194 | main.py                        | CLI 主入口       |
| 7,713  | kanban_db.py                   | 看板数据库       |
| 6,748  | gateway.py                     | 网关启动         |
| 6,361  | config.py                      | 配置管理         |
| 3,917  | tools_config.py                | 工具配置         |
| 3,896  | models.py                      | 模型管理         |
| 3,361  | setup.py                       | 安装向导         |
| 2,830  | kanban.py                      | 看板 CLI         |
| 2,023  | model_switch.py                | 模型切换         |
| 1,946  | plugins.py                     | 插件管理         |
| 1,834  | skills_hub.py                  | 技能中心         |
| 1,740  | commands.py                    | 命令注册         |
| 1,694  | runtime_provider.py            | 运行时提供商     |
| 1,691  | plugins_cmd.py                 | 插件命令         |
| 1,661  | profiles.py                    | Profile 管理     |
| 1,041  | backup.py                      | 备份             |
| 930    | goals.py                       | 目标             |
| 926    | skin_engine.py                 | 皮肤引擎         |
| 912    | hooks.py                       | 钩子             |
| 872    | curses_ui.py                   | Curses UI        |
| 846    | voice.py                       | 语音 CLI         |
| 829    | debug.py                       | 调试             |
| 781    | auth_commands.py               | 认证命令         |
| 771    | banner.py                      | Banner           |
| 757    | codex_runtime_plugin_migration | Codex 迁移       |
| 731    | backup.py                      | 备份             |
| 721    | profile_distribution.py        | Profile 分发     |
| 598    | curator.py                     | 策展 CLI         |
| 586    | status.py                      | 状态             |
| 576    | security_audit.py              | 安全审计         |
| 494    | clipboard.py                   | 剪贴板           |
| 486    | tips.py                        | 提示             |
| 477    | kanban_decompose.py            | 看板分解         |
| 472    | memory_setup.py                | 记忆设置         |
| 472    | model_normalize.py             | 模型规范化       |
| 453    | security_advisories.py         | 安全公告         |
| 445    | send_cmd.py                    | 发送命令         |
| 406    | azure_detect.py                | Azure 检测       |
| 394    | logs.py                        | 日志 CLI         |
| 392    | copilot_auth.py                | Copilot 认证     |
| 387    | inventory.py                   | 清单             |
| 385    | hooks.py                       | 钩子             |
| 381    | oneshot.py                     | 单次执行         |
| 366    | cron.py                        | 定时任务 CLI     |
| 358    | telegram_managed_bot.py        | TG 托管 Bot      |
| 354    | fallback_cmd.py                | 回退命令         |
| 349    | dump.py                        | 转储             |
| 344    | env_loader.py                  | 环境加载         |
| 322    | mcp_picker.py                  | MCP 选择器       |
| 319    | completion.py                  | 补全             |
| 316    | session_recap.py               | 会话回顾         |
| 313    | middleware.py                  | 中间件           |
| 300    | dashboard_register.py          | 仪表盘注册       |
| 298    | profile_describer.py           | Profile 描述     |
| 298    | webhook.py                     | Webhook          |
| 293    | dingtalk_auth.py               | 钉钉认证         |
| 285    | gui_uninstall.py               | GUI 卸载         |
| 279    | kanban_swarm.py                | 看板集群         |
| 276    | pty_bridge.py                  | PTY 桥接         |
| 273    | kanban_specify.py              | 看板规格         |
| 266    | codex_runtime_switch.py        | Codex 运行时切换 |
| 253    | stdio.py                       | StdIO            |
| 251    | managed_uv.py                  | 托管 UV          |
| 245    | portal_cli.py                  | Portal CLI       |
| 244    | checkpoints.py                 | 检查点           |
| 242    | callbacks.py                   | 回调             |
| 235    | partial_compress.py            | 部分压缩         |
| 234    | _subprocess_compat.py          | 子进程兼容       |
| 229    | browser_connect.py             | 浏览器连接       |
| 217    | dep_ensure.py                  | 依赖确保         |
| 206    | codex_models.py                | Codex 模型       |
| 204    | relaunch.py                    | 重启             |
| 177    | skills_config.py               | 技能配置         |
| 1691   | skills_hub.py                  | 技能中心         |
| 159    | slack_cli.py                   | Slack CLI        |
| 153    | secret_prompt.py               | 密钥提示         |
| 126    | secret_prompt.py               | 密钥提示         |
| 120    | pt_input_extras.py             | PT 输入扩展      |
| 115    | migrate.py                     | 迁移             |
| 115    | pairing.py                     | 配对             |
| 108    | psutil_android.py              | Android          |
| 83     | platforms.py                   | 平台             |
| 82     | timeouts.py                    | 超时             |
| 77     | build_info.py                  | 构建信息         |
| 72     | fallback_config.py             | 回退配置         |
| 59     | mcp_startup.py                 | MCP 启动         |
| 51     | browser_connect.py             | 浏览器连接       |
| 47     | __init__.py                    | 包初始化         |
| 38     | colors.py                      | 颜色             |
| 9      | default_soul.py                | 默认灵魂         |

### 移除 (~35K 行)

不用企业 SSO、Web 仪表盘、Nous 账户、Windows 网关、Slack CLI、钉钉认证、Android。

| 行数   | 文件                 | 原因                           |
| ------ | -------------------- | ------------------------------ |
| 10,062 | web_server.py        | Web 仪表盘，你不用             |
| 7,706  | auth.py              | 企业 SSO/OAuth，精简为基本认证 |
| 2,189  | doctor.py            | 诊断(花哨，可以后加)           |
| 1,311  | gateway_windows.py   | Windows 网关                   |
| 1,121  | nous_subscription.py | Nous 订阅                      |
| 764    | nous_account.py      | Nous 账户                      |
| 809    | claw.py              | Claw 功能                      |
| 406    | azure_detect.py      | Azure 检测                     |
| 392    | copilot_auth.py      | Copilot 认证                   |
| 293    | dingtalk_auth.py     | 钉钉认证                       |
| 298    | webhook.py           | Webhook CLI                    |
| 285    | gui_uninstall.py     | GUI 卸载                       |
| 253    | xai_retirement.py    | xAI 退役迁移                   |
| 159    | slack_cli.py         | Slack CLI                      |
| 108    | psutil_android.py    | Android                        |

---

## 七、其他模块

| 行数    | 目录                     | 说明          | 决定                               |
| ------- | ------------------------ | ------------- | ---------------------------------- |
| 3,666   | cron/                    | 定时任务引擎  | **保留**                           |
| 9,885   | tui_gateway/             | TUI 后端      | **保留**                           |
| 4,950   | acp_adapter/             | ACP 适配器    | **移除**(不对接 Codex/Claude Code) |
| 7,234   | scripts/                 | 辅助脚本      | **保留**                           |
| 398     | providers/               | 提供商        | **保留**                           |
| 525,338 | tests/                   | 测试套件      | **暂不动**                         |
| 17,476  | optional-skills/         | 可选技能      | **按需裁剪**                       |
| —       | ui-tui/                  | React TUI     | **移除**                           |
| —       | packaging/               | Homebrew 打包 | **移除**                           |
| —       | datagen-config-examples/ | 数据生成配置  | **移除**                           |
| —       | locales/                 | 国际化        | **移除**                           |
| —       | acp_registry/            | ACP 注册      | **移除**                           |
| —       | docs/                    | 文档          | **移除**                           |
| —       | plans/                   | 计划          | **移除**                           |
| —       | assets/                  | 资源          | **保留**                           |

---

## 八、技能库 (skills/) — 保留你用的

### 保留

| 目录                  | 技能                                              |
| --------------------- | ------------------------------------------------- |
| autonomous-ai-agents/ | claude-code, codex, opencode, hermes-agent        |
| software-development/ | plan, debugging, tdd, spike, systematic-debugging |
| github/               | 全部 (pr, review, issues, auth, repo)             |
| devops/               | kanban-orchestrator, kanban-worker                |
| apple/ | 全部 (notes, reminders, findmy, imessage, macos) |
| email/                | himalaya                                          |
| note-taking/          | obsidian                                          |
| productivity/         | google-workspace, notion, ocr, powerpoint, etc.   |
| creative/             | 保留核心 (ascii-art, excalidraw, design, etc.)    |
| media/                | youtube-content, gif-search                       |
| research/             | arxiv, blogwatcher                                |
| data-science/         | jupyter-live-kernel                               |
| mcp/                  | native-mcp                                        |

### 移除

| 目录                | 原因             |
| ------------------- | ---------------- |
| red-teaming/godmode | 越狱工具，不需要 |
| smart-home/openhue  | 不用 Hue 灯      |
| social-media/xurl   | 不用 X 发帖      |
| dogfood/            | Hermes 内部 QA   |

### optional-skills/ 暂不动

整个目录默认不加载，不占运行时开销，以后需要哪个单独启用。

---

## 九、裁剪汇总

```
移除总量估算:
  gateway 平台适配器     ~35K 行 (含元宝7K)
  plugins 记忆+平台      ~47K 行 (含honcho+8个记忆插件)
  agent 模型适配器       ~6K  行
  tools 移除项           ~5K  行
  tools/environments     ~1.5K 行
  hermes_cli 移除项      ~35K 行
  acp_adapter            ~5K  行
  其他目录 (ui-tui 等)    ~10K 行
  ─────────────────────────────
  合计约移除              ~145K 行 (原 497K 的 29%)

保留约 352K 行，其中 tests/ 占 525K (暂不动)。
实际业务代码从 ~250K 精简到 ~105K。
```

---

## 十、执行计划 (逐步来，不求一步到位)

### 第一步: 删目录 (最安全，不影响 import)

```bash
cd /Users/zhouwei/Desktop/clara-agent

# --- 网关平台 (只留飞书) ---
rm -f gateway/platforms/telegram.py gateway/platforms/telegram_network.py
rm -f gateway/platforms/slack.py gateway/platforms/matrix.py
rm -f gateway/platforms/signal.py gateway/platforms/signal_rate_limit.py
rm -f gateway/platforms/whatsapp.py gateway/platforms/whatsapp_identity.py
rm -f gateway/platforms/bluebubbles.py
rm -f gateway/platforms/dingtalk.py
rm -f gateway/platforms/wecom.py gateway/platforms/wecom_callback.py gateway/platforms/wecom_crypto.py
rm -f gateway/platforms/weixin.py
rm -f gateway/platforms/email.py gateway/platforms/sms.py
rm -f gateway/platforms/webhook.py gateway/platforms/api_server.py
rm -f gateway/platforms/msgraph_webhook.py
rm -f gateway/platforms/yuanbao.py gateway/platforms/yuanbao_proto.py
rm -f gateway/platforms/yuanbao_media.py gateway/platforms/yuanbao_sticker.py

# --- 记忆插件 (全部，只留本地 memory_tool.py) ---
rm -rf plugins/memory/

# --- 不用的插件 ---
rm -rf plugins/google_meet plugins/teams_pipeline plugins/spotify
rm -rf plugins/hermes-achievements plugins/observability
rm -rf plugins/dashboard_auth plugins/security-guidance
rm -rf plugins/platforms

# --- 终端后端 (只留 local/docker/ssh) ---
rm -f tools/environments/daytona.py tools/environments/modal.py
rm -f tools/environments/managed_modal.py tools/environments/modal_utils.py
rm -f tools/environments/singularity.py

# --- ACP (不对接 Codex/Claude Code) ---
rm -rf acp_adapter/ acp_registry/

# --- 其他目录 ---
rm -rf ui-tui/ packaging/ datagen-config-examples/ locales/ docs/ plans/

# --- CLI 移除项 ---
rm -f hermes_cli/web_server.py hermes_cli/nous_subscription.py hermes_cli/nous_account.py
rm -f hermes_cli/gateway_windows.py hermes_cli/claw.py
rm -f hermes_cli/slack_cli.py hermes_cli/dingtalk_auth.py
rm -f hermes_cli/gui_uninstall.py hermes_cli/xai_retirement.py
rm -f hermes_cli/psutil_android.py hermes_cli/azure_detect.py
rm -f hermes_cli/copilot_auth.py

# --- Agent 适配器 ---
rm -f agent/bedrock_adapter.py agent/gemini_native_adapter.py
rm -f agent/gemini_cloudcode_adapter.py agent/copilot_acp_client.py
rm -f agent/azure_identity_adapter.py agent/google_code_assist.py
rm -f agent/nous_rate_guard.py

# --- Tools 移除项 ---
rm -f tools/microsoft_graph_client.py tools/microsoft_graph_auth.py
rm -f tools/fal_common.py tools/neutts_synth.py
rm -f tools/yuanbao_tools.py

# --- Skills 移除 ---
rm -rf skills/red-teaming skills/smart-home skills/social-media skills/dogfood
rm -rf skills/yuanbao
```

### 第二步: 跑 import 检查

```bash
python -c "from hermes_cli.main import HermesCLI; print('CLI OK')" 2>&1 | head -30
```

### 第三步: 逐个修复 broken import

根据报错逐个修，哪里断了修哪里。这步最费时间但最安全。

### 第四步: 验证基本流程

```bash
python cli.py --help
```

---

> **注意**: review 完确认没问题再执行第一步。
> 可以先 `ls` 看看哪些文件实际存在。
> 测试 (tests/) 暂不动，等核心流程跑通后再清理。
