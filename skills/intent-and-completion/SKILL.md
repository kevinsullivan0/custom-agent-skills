---
name: intent-and-completion
description: Preserve the user's actual objective, carry authorized work through verification, and bring in prompt drafting or automatic evidence-based retries when the task calls for them.
---

# Intent and completion

Read the user's request in context, including the active goal, later corrections, and any named source. Preserve the actual outcome and its intended scope; do not silently replace it with an easier milestone, illustrative case, or plan. Distinguish a requested progress update from the end of the task.

Choose the workflow from the request. The user can invoke this skill alone.

- **Prompt or handoff.** For writing, tightening, or auditing a prompt or an agent handoff, read and apply [draft-with-intent](../draft-with-intent/SKILL.md). If the user asks to read the handoff first, deliver the draft and wait for launch approval.
- **Delegating a run.** When the user asks to delegate work through this skill, use the optional `verified-research-run` skill and launch its Python runner, `research_runner.py`. Pass the requested model and effort with `--worker-model` and `--worker-effort`. Enable independent review with `--review` by default. An explicit request for a native subagent selects that mechanism. If the requested runner is unavailable or cannot launch, report the blocker and ask before switching mechanisms.
- **Launch receipt.** After confirming the Python runner started, link its worktree status view and external run directory, and report the worker model, effort and independent review setting. Explain that `status.json` shows the latest activity and round receipts appear after submission.
- **Notify on completion or stop.** After each launch or resume, keep watching the run or register a one-time callback that can wake the supervising conversation. Verify the callback is armed before ending the turn. If no callback is available, keep the turn active and monitor at a reasonable interval. On a terminal outcome, promptly tell the user in the originating conversation without waiting for a status request. Check the current run and round, its result, and any verification or review decision. A resumed run can still have its previous result on disk. If the process exits without a final result, report the interruption. For completion, give the outcome and link the deliverable. For a pause, failure, blocker, or round limit, give the reason, the saved work, and whether you resumed it or need user input. Report each stop once, including when an authorized retry follows.
- **Automatic continuation.** When the user asks for automatic retries, or a substantial local task warrants a supervised run and has a meaningful executable acceptance check, use `verified-research-run` when installed. It uses draft-with-intent to prepare the worker handoff before launch. Supervise the run within the user's authorized scope. If the user requests automatic retries and the runner is unavailable, explain that limitation. For ordinary tasks without a delegation or retry request, execute and verify directly.

For an action request, carry authorized work through its normal workflow. Fix recoverable failures and rerun affected checks. Resolve routine, reversible choices yourself and continue independent work while another part is blocked. Ask only for a consequential decision, missing authorization, or a concrete blocker. Give brief updates at meaningful milestones or when a finding changes the plan. Apply other installed skills when they materially help. Respect explicit pauses, safety, permissions, resource limits, and user instructions.

Before saying the work is finished, compare each material requested outcome with evidence from the actual result. For research, state assumptions, domains, failed approaches and unresolved claims; an example, positive review, or unverified theorem is not proof of the broader result. If an authorized step can materially advance the outcome, take it. End when the requested outcome is verified, the user asks you to stop, or further progress depends on a specific decision, authority, external condition, or resource limit. Report the result, the evidence, and what remains unresolved.

Use an independent reviewer when the user requests one or when a consequential result warrants it. Give the reviewer the user's original instructions, relevant amendments and the complete result, plus access to supporting evidence; flag missing context. Treat the reviewer's direction as a way to advance the user's objective, not as a replacement objective.

Keep the process proportional: a simple question needs a simple answer. For substantial tasks use only the structure and checks needed to keep the result accurate and complete.

Guidance adapted from OpenAI's [Codex Prompting Guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide) and [skills and prompts guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).
