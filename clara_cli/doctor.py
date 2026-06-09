"""Clara Agent doctor — lightweight diagnostics for Clara-specific setup.

This is NOT a full Hermes doctor replacement. It checks only the subset
of configuration that Clara actually uses: config files, API keys,
Feishu gateway credentials, and gateway service status.
"""

import os
import sys
from pathlib import Path


def run_doctor(args):
    """Run Clara-specific diagnostics and print a report."""
    from clara_cli.colors import Colors, color
    from clara_cli.config import get_env_value, get_clara_home

    fix = getattr(args, "fix", False)
    issues = []

    print()
    print(color("💎 Clara Doctor — lightweight check", Colors.CYAN, Colors.BOLD))
    print(color("  (config, keys, Feishu, gateway service — not a full Hermes doctor)", Colors.DIM))
    print()

    # 1. Config home
    home = get_clara_home()
    home_exists = home.exists()
    print(f"  {'✓' if home_exists else '✗'} Clara home: {home}")
    if not home_exists:
        issues.append("Clara home directory does not exist")
        if fix:
            home.mkdir(parents=True, exist_ok=True)
            print("    → created")

    # 2. Config file
    config_path = home / "config.yaml"
    config_exists = config_path.exists()
    print(f"  {'✓' if config_exists else '✗'} Config: {config_path}")
    if not config_exists:
        issues.append("No config.yaml found")

    # 3. .env file
    env_path = home / ".env"
    env_exists = env_path.exists()
    print(f"  {'✓' if env_exists else '✗'} Env file: {env_path}")

    # 4. API keys
    print()
    print(color("  API Keys", Colors.BOLD))
    key_checks = [
        ("DeepSeek", "DEEPSEEK_API_KEY"),
        ("xAI / Grok", "XAI_API_KEY"),
        ("Xiaomi MiMo", "XIAOMI_API_KEY"),
    ]
    for label, env_var in key_checks:
        val = get_env_value(env_var) or ""
        has_key = bool(val)
        print(f"  {'✓' if has_key else '✗'} {label:<16} {'configured' if has_key else 'not set'}")
        if not has_key:
            issues.append(f"{label} ({env_var}) not configured")

    # 5. Feishu gateway — check credentials AND service status
    print()
    print(color("  Feishu Gateway", Colors.BOLD))
    feishu_id = get_env_value("FEISHU_APP_ID") or ""
    feishu_secret = get_env_value("FEISHU_APP_SECRET") or ""
    has_feishu = bool(feishu_id and feishu_secret)
    print(f"  {'✓' if has_feishu else '✗'} Credentials: {'configured' if has_feishu else 'not configured'}")
    if not has_feishu:
        issues.append("Feishu credentials not configured")

    if has_feishu:
        home_ch = get_env_value("FEISHU_HOME_CHANNEL") or ""
        print(f"  {'✓' if home_ch else '·'} Home channel: {home_ch or '(not set)'}")

    # Check gateway service status
    gw_status = _check_gateway_service()
    if gw_status == "running":
        print(f"  ✓ Gateway service: running")
    elif gw_status == "stopped":
        print(f"  ✗ Gateway service: stopped")
        issues.append("Gateway service is not running")
    elif gw_status == "not_installed":
        print(f"  · Gateway service: not installed (run `clara gateway install`)")
    else:
        print(f"  · Gateway service: status unknown")

    # 6. Terminal backend
    print()
    print(color("  Terminal", Colors.BOLD))
    term_env = os.getenv("TERMINAL_ENV", "") or "local"
    print(f"  ✓ Backend: {term_env}")

    # 7. Python
    print()
    print(color("  Runtime", Colors.BOLD))
    print(f"  ✓ Python: {sys.version.split()[0]}")
    print(f"  ✓ Project: {Path(__file__).resolve().parent.parent}")

    # Summary
    print()
    if issues:
        print(color(f"  ⚠ {len(issues)} issue(s) found:", Colors.YELLOW))
        for issue in issues:
            print(f"    - {issue}")
        if not fix:
            print()
            print("  Run `clara doctor --fix` to attempt auto-repair.")
    else:
        print(color("  ✓ All checks passed.", Colors.GREEN))

    print()


def _check_gateway_service() -> str:
    """Check if the gateway service is running.

    Returns: 'running', 'stopped', 'not_installed', or 'unknown'.
    """
    try:
        from clara_cli.gateway import get_gateway_runtime_snapshot
        snapshot = get_gateway_runtime_snapshot()
        if snapshot.running:
            return "running"
        if snapshot.service_installed:
            return "stopped"
        return "not_installed"
    except Exception:
        return "unknown"
