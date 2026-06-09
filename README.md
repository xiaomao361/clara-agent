# Clara Agent 💎

**Your personal AI agent for local-first use.**

Clara is a personal AI assistant designed for local-first use. It runs in your terminal, connects to your preferred LLM providers (MiMo, DeepSeek, Grok, etc.), and can be extended with skills, tools, and messaging integrations.

## Quick Start

```bash
# Install
git clone <repo-url> clara-agent
cd clara-agent
pip install -e .

# Configure
cp .env.example ~/.clara-agent/.env
# Edit ~/.clara-agent/.env with your API keys

# Run
clara                    # Interactive chat
clara -z "Hello"         # One-shot mode
clara model              # Select model
clara config             # View configuration
```

## Features

- **Terminal Interface** — Rich CLI with streaming, tool previews, and session management
- **Multi-Model Support** — MiMo, DeepSeek, Grok, and any OpenAI-compatible provider
- **Tool Calling** — File operations, web search, code execution, browser automation
- **Skills System** — Extensible skill library with auto-creation and self-improvement
- **Memory** — Persistent memory across sessions via local markdown files
- **MCP Integration** — Model Context Protocol for external tool servers
- **Cron Jobs** — Scheduled tasks with delivery to messaging platforms
- **Feishu Gateway** — Connect to Feishu/Lark messaging

## Configuration

- **Config:** `~/.clara-agent/config.yaml`
- **Environment:** `~/.clara-agent/.env`
- **Sessions:** `~/.clara-agent/sessions/`
- **Skills:** `~/.clara-agent/skills/`

## Model Providers

Clara supports any OpenAI-compatible provider:

```bash
# Set API key in ~/./.env
DEEPSEEK_API_KEY=your_key
XIAOMI_API_KEY=your_key
XAI_API_KEY=your_key

# Select model
clara model
```

## Skills

```bash
# List installed skills
clara skills list

# Install a skill
clara skills install <skill-name>

# Create a new skill
clara skills create
```

## Development

```bash
# Run tests
python -m pytest tests/

# Update Clara
git pull
pip install -e .
```

## Acknowledgements

Clara Agent is built on the [Hermes Agent](https://github.com/NousResearch/hermes-agent) open-source runtime by Nous Research.

## License

MIT License — see [LICENSE](LICENSE) for details.
