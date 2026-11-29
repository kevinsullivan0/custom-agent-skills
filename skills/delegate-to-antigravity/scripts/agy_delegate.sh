#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo "usage: agy_delegate.sh [--cwd DIR] [--timeout DURATION] [--max-output BYTES] PROMPT_FILE" >&2
}

worker_cwd=$PWD
worker_timeout=5m
max_output=12000

while [[ $# -gt 0 ]]; do
  case "$1" in
    --cwd)
      [[ $# -ge 2 ]] || { usage; exit 2; }
      worker_cwd=$2
      shift 2
      ;;
    --timeout)
      [[ $# -ge 2 ]] || { usage; exit 2; }
      worker_timeout=$2
      shift 2
      ;;
    --max-output)
      [[ $# -ge 2 ]] || { usage; exit 2; }
      max_output=$2
      shift 2
      ;;
    --self-test)
      command -v agy >/dev/null
      [[ -f "$HOME/.gemini/config/agents/codex-delegate/agent.md" ]]
      echo "agy delegate prerequisites available"
      exit 0
      ;;
    -*)
      usage
      exit 2
      ;;
    *)
      break
      ;;
  esac
done

[[ $# -eq 1 && -f "$1" && -d "$worker_cwd" ]] || { usage; exit 2; }
[[ "$max_output" =~ ^[1-9][0-9]*$ ]] || { echo "--max-output must be a positive integer" >&2; exit 2; }
command -v agy >/dev/null || { echo "agy is not installed" >&2; exit 127; }

task_prompt=$(<"$1")
capability_preamble='You are an external read-only sub-agent working for a parent Codex agent.

AVAILABLE TOOLS: read_file, grep_search, search_web, read_url_content.
UNAVAILABLE: shell or command execution, file creation/editing/deletion, browser actuation, MCP tools, permission escalation, and spawning other agents.

Use only the available tools. Never request permission for, wait for, or attempt to bypass an unavailable capability. If the task materially requires one, immediately return:
BLOCKED_CAPABILITY: <capability and why it is required>
Then include any useful partial result already supported by evidence.

Complete the bounded task below and return only a compact, structured, independently verifiable result. Cite exact URLs or file locations and distinguish evidence from inference.

TASK:'
prompt="$capability_preamble
$task_prompt"

artifact_dir=$(mktemp -d "${TMPDIR:-/tmp}/agy-delegate.XXXXXX")
stdout_file=$artifact_dir/output.md
stderr_file=$artifact_dir/stderr.log

set +e
(
  cd "$worker_cwd"
  agy \
    --sandbox \
    --mode plan \
    --agent codex-delegate \
    --print-timeout "$worker_timeout" \
    --print "$prompt" \
    </dev/null
) >"$stdout_file" 2>"$stderr_file"
status=$?
set -e

printf 'status=%s\nartifact_dir=%s\noutput=%s\nstderr=%s\n' \
  "$status" "$artifact_dir" "$stdout_file" "$stderr_file"

if [[ -s "$stdout_file" ]]; then
  echo "result:"
  head -c "$max_output" "$stdout_file"
  [[ $(wc -c <"$stdout_file") -le "$max_output" ]] || echo $'\n[result truncated; inspect output artifact if needed]'
elif [[ -s "$stderr_file" ]]; then
  echo "error:"
  head -c "$max_output" "$stderr_file"
fi

exit "$status"
