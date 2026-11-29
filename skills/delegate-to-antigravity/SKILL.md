---
name: delegate-to-antigravity
description: Delegate bounded, independently verifiable research, codebase scouting, classification, or other substantial read-only work to the local Antigravity CLI as a lower-cost external worker, then return one compact artifact to Codex. Use proactively only when delegation is likely to save meaningful Codex subscription/token usage without lowering task quality, or explicitly with $delegate-to-antigravity. Do not use for small tasks, sensitive material, consequential final judgment, tightly interactive work, or when the handoff and verification would cost more than doing the task directly.
---

# Delegate to Antigravity

Keep task quality primary. Treat subscription load-sharing as a secondary execution choice, not a goal that overrides correctness.

## Decide once

Delegate only a bounded stage that:

- Has a clear deliverable and can run independently.
- Is large enough to repay handoff and verification overhead.
- Fits the read-only Antigravity worker's capabilities.
- Can be checked from cited sources, local evidence, or a stronger model's focused review.

Otherwise continue directly. Use one worker by default; do not create recursive delegation.

Good candidates include broad source discovery, metadata extraction, first-pass classification, codebase scouting, and independent candidate generation. Keep final synthesis, high-stakes conclusions, ambiguous decisions, and actions requiring writes or approvals with Codex.

## Prepare a compact task packet

Write a temporary prompt file containing only:

- Objective and explicit scope.
- Relevant paths or sources.
- Required output schema and size limit.
- Evidence and citation requirements.
- Stop conditions and known constraints.

Do not copy the full conversation, secrets, credentials, unrelated files, or large raw sources into the prompt. Prefer paths and bounded excerpts.

## Run the worker

Use `scripts/agy_delegate.sh --cwd <workspace> <prompt-file>`. The wrapper:

- Selects the restricted global `codex-delegate` Antigravity agent.
- Prepends a capability contract naming its four available tools and requiring an immediate structured blocked result instead of permission requests or waiting.
- Uses sandboxed plan mode and headless `--print`.
- Detaches stdin, applies a timeout, captures stdout and stderr as artifacts, and returns only a bounded result.
- Never uses `--dangerously-skip-permissions`.

If the worker cannot obtain a permission, accept the failed-closed result. Do not retry in a model loop. Either finish directly or ask the user to run the task interactively when the missing capability is genuinely necessary.

## Verify proportionally

Inspect the worker's final artifact, not its live transcript. Verify load-bearing claims and rerun decisive checks locally; do not reflexively repeat the entire delegated task. Treat web research as candidate evidence until its cited pages support the claims.

Use tmux only as an optional human-attached fallback for interactive approvals or long-lived follow-up. Do not poll a tmux pane through repeated model calls.
