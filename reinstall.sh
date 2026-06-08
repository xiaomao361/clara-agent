#!/bin/bash
# 重新安装 Clara Agent (代码更新后运行此脚本)
set -e
cd /Users/zhouwei/Desktop/clara-agent
source .venv/bin/activate
pip install --force-reinstall --no-deps -e . 2>&1 | tail -3
echo ""
echo "=== Clara 已更新，运行 clara --help 验证 ==="
clara --help 2>&1 | head -3
