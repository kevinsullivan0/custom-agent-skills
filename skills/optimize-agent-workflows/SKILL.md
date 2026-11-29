---
name: optimize-agent-workflows
description: Shape scheduled automations, recurring research jobs, and clearly large agentic tasks before execution to reduce subscription/API cost and token usage by avoiding repeated context, unnecessary model continuations, oversized tool results, and mechanical model work; lower latency is secondary. Use proactively when a proposed task will likely require many web/file/API/tool calls, repeated source processing, large documents, subagents, or recurring runs; also use to audit measured high cached-input usage and when the user asks about Programmatic Tool Calling, batching, scripts, context growth, or agent efficiency. Support explicit invocation with $optimize-agent-workflows. Do not trigger for small tasks with only a few judgment-dependent calls.
---

# Optimize Agent Workflows

Choose the least token- and cost-intensive execution shape that preserves evidence and correctness.

## Run a cheap preflight

Spend at most one brief planning pass before execution:

1. Identify the likely dominant waste: repeated context, many model/tool round trips, large raw results, repeated fetching, or mechanical work assigned to a model.
2. Change the execution shape only when the likely savings clearly exceed the planning or implementation overhead.
3. Otherwise proceed normally. Do not turn optimization into a research task, produce an optimization report, or inspect historical traces unless measured waste or the user asks for an audit.

For a recurring workflow, favor a small durable improvement because its cost is amortized. For a one-off task, optimize only an obvious high-cost stage.

## Select the execution shape

- Use direct tool calls when one to three calls suffice, each result changes the next decision, an action needs approval, or native citations or artifacts must remain intact.
- Use one bounded programmatic stage for several predictable read-only calls that benefit from concurrency, filtering, joining, ranking, deduplication, aggregation, validation, or compact output.
- Use a small local script when deterministic work recurs, has rate limits or cache rules, repeatedly downloads the same sources, or needs stable parsing. Prefer the standard library and existing project tools.
- Use subagents only for independent semantic judgment. Do not use model calls for mechanical fetching, parsing, deduplication, conversion, or formatting.
- Use a less costly capable model for mechanical inventory or classification when the harness supports model routing; reserve stronger models for consequential synthesis and judgment.

## Keep intermediates out of context

- Fetch or download once, then parse, filter, date-check, and deduplicate locally.
- Keep raw listings, PDFs, logs, and full API responses in files; return compact structured records, paths, citations, and bounded excerpts.
- Batch independent reads and network calls safely.
- Cache stable downloads and extracted text.
- Cap pagination, candidates, retries, output lines, and excerpt sizes; expand only shortlisted ambiguities.
- Read durable instructions and automation memory once per run.
- Prefer `rg`, SQL, `jq`, `awk`, `pdftotext`, or equivalent deterministic tools over repeated model inspection.
- Consolidate safe read-only operations into one narrowly scoped invocation without weakening approvals or sandboxing.

For a bounded programmatic stage, specify eligible tools, input and output schema, concurrency or rate limits, retry and size caps, stop conditions, structured failures, and one handoff back to model judgment. Preserve source URLs, identifiers, dates, and useful locations. Never batch side effects merely to save tokens.

## Audit only when warranted

When usage is unexpectedly high, inspect available traces and find the dominant cause: model continuations, direct versus programmatic calls, subagents, approval reviews, cumulative and largest-call context, cached input, repeated queries or downloads, and oversized tool results. Separate unique material from repeatedly processed context. Do not claim exact savings without a representative rerun.

## Implement and verify

Make the smallest prompt, script, or `AGENTS.md` change that addresses the dominant waste. Leave one bounded check for new deterministic logic and run a representative smoke test when practical. Judge success by result quality first, then model continuations, cumulative context, cached input, latency, and approvals.
