#!/usr/bin/env bash
set -u

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

PYTHON="${PYTHON:-.venv/bin/python}"
PYCACHE="${PYTHONPYCACHEPREFIX:-/private/tmp/clara-agent-pycache}"

failures=0

run() {
  printf '\n==> %s\n' "$*"
  "$@"
  local status=$?
  if [ "$status" -ne 0 ]; then
    printf 'FAIL: %s (exit %s)\n' "$*" "$status" >&2
    failures=$((failures + 1))
  fi
}

expect_fail() {
  printf '\n==> expecting failure: %s\n' "$*"
  "$@"
  local status=$?
  if [ "$status" -eq 0 ]; then
    printf 'FAIL: command unexpectedly succeeded: %s\n' "$*" >&2
    failures=$((failures + 1))
  fi
}

run env PYTHONPYCACHEPREFIX="$PYCACHE" "$PYTHON" -m compileall -q clara_cli gateway tools agent cron

run clara --help
run clara setup --help
run clara gateway --help
run clara tools --help
run clara status
run clara config
run clara skills --help
run clara plugins --help
run clara computer-use --help
run clara tools --summary list

expect_fail clara tools post-setup spotify

printf '\n==> toolset boundary\n'
"$PYTHON" - <<'PY'
import sys
import toolsets

for name in ["discord", "discord_admin", "yuanbao", "spotify"]:
    present = name in toolsets.TOOLSETS
    print(f"{name} {present}")
    if present:
        sys.exit(1)
PY
status=$?
if [ "$status" -ne 0 ]; then
  printf 'FAIL: removed toolset is still present\n' >&2
  failures=$((failures + 1))
fi

printf '\n==> build artifact check\n'
artifact_count="$(find build dist -maxdepth 2 -type f 2>/dev/null | wc -l | tr -d ' ')"
printf 'build/dist files: %s\n' "$artifact_count"
if [ "$artifact_count" != "0" ]; then
  printf 'FAIL: build/dist artifacts are present\n' >&2
  failures=$((failures + 1))
fi

printf '\n==> diff whitespace check\n'
git diff --check
status=$?
if [ "$status" -ne 0 ]; then
  printf 'FAIL: git diff --check failed\n' >&2
  failures=$((failures + 1))
fi

if [ "$failures" -ne 0 ]; then
  printf '\nSmoke failed: %s issue(s)\n' "$failures" >&2
  exit 1
fi

printf '\nSmoke passed.\n'
