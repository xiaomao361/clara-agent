# Clara Agent 💎

**A personal AI agent built on the [Hermes Agent](https://github.com/NousResearch/hermes-agent) open-source runtime.**

Clara is a fork of Hermes Agent, trimmed and rebranded for personal local-first use.
It retains Hermes's core agent loop, tool system, and skill framework while focusing
on a smaller set of model providers and a single messaging gateway (Feishu/Lark).

## Quick Start

```bash
# Clone
git clone git@github.com:xiaomao361/clara-agent.git
cd clara-agent

# Install
pip install -e .

# Configure
cp .env.example ~/.clara-agent/.env
# Edit ~/.clara-agent/.env with your API keys

# Run
clara                    # Interactive chat
clara -z "Hello"         # One-shot mode
clara model              # Select model
clara config             # View configuration
clara doctor             # Check setup
```

## What Clara Keeps from Hermes

- **Agent loop** — the same AIAgent conversation engine with tool calling
- **Tool system** — terminal, file, web search, browser, skills, MCP, cron
- **Skills framework** — bundled + installable skills with auto-creation
- **Session management** — SQLite-backed session history with FTS5 search
- **Gateway architecture** — Feishu/Lark messaging (other platforms removed)
- **Plugin system** — model providers, web search, browser backends

## What Clara Changes

- **Branding** — Clara CLI, `~/.clara-agent/` home, diamond logo
- **Model providers** — DeepSeek, Xiaomi MiMo, xAI/Grok, OpenAI-compatible
- **Messaging** — Feishu only (Telegram, Discord, Slack, WhatsApp, etc. removed)
- **Packaging** — removed tui_gateway, acp_adapter, optional-skills, locales
- **Doctor** — lightweight Clara-specific diagnostics instead of full Hermes doctor

## Configuration

- **Config:** `~/.clara-agent/config.yaml`
- **Environment:** `~/.clara-agent/.env`
- **Sessions:** `~/.clara-agent/sessions/`
- **Skills:** `~/.clara-agent/skills/`

## Model Providers

Clara supports any OpenAI-compatible provider. Built-in providers:

```bash
# Set API key in ~/.clara-agent/.env
DEEPSEEK_API_KEY=sk-...
XIAOMI_API_KEY=...
XAI_API_KEY=xai-...

# Select model
clara model
```

## Feishu Gateway

Clara connects to Feishu/Lark for messaging:

```bash
# Set in ~/.clara-agent/.env
FEISHU_APP_ID=cli_...
FEISHU_APP_SECRET=...
FEISHU_HOME_CHANNEL=oc_...

# Start gateway
clara gateway start
```

## Skills

```bash
clara skills list              # List installed skills
clara skills install <name>    # Install a skill
clara skills create            # Create a new skill
```

## Development

```bash
# Run from source
python -m clara_cli.main

# Compile check
python -m compileall -q clara_cli gateway tools agent cron

# Build package
python -m build --sdist --wheel
```

## Acknowledgements

Clara Agent is a personal fork of [Hermes Agent](https://github.com/NousResearch/hermes-agent)
by [Nous Research](https://nousresearch.com). The core agent loop, tool system, skill framework,
and gateway architecture are all from Hermes. Clara trims the platform surface and rebrands
for personal use — it would not exist without the excellent open-source foundation that Hermes provides.

## License

MIT License — see [LICENSE](LICENSE) for details.
Hermes Agent is also MIT licensed.
