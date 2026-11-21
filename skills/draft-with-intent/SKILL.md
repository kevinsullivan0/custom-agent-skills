---
name: draft-with-intent
description: Use when asked to draft, improve, tighten, or audit a prompt or agent handoff, especially when the user wants the result to capture their intent without accidental scope narrowing.
---

# Draft prompts around intent

Read the user's actual request and relevant conversation, corrections, and source material before drafting. Identify the desired outcome, why it matters, and what the user means by completion. Preserve the user's scope, priorities, voice, and explicit constraints. Later instructions can refine earlier ones; do not make an initial sprint or example the whole objective.

Make the prompt operational only where it helps the task. Specify the deliverable, important context and sources, verification standard, continuation expectations, and real stopping conditions when they matter. Distinguish an exploratory example, a milestone, and a negative result from completion of the overall objective. If the user wants an agent to continue until done, direct it to pursue authorized independent work and review material gaps, not merely propose a next step.

Check the draft against the source for omissions and loopholes: Could an agent satisfy a narrow literal reading while missing the purpose? Could it treat a small sample, a partial result, a reviewer signoff, or a plan as the requested result? Could the instructions accidentally rule out a better approach? Repair task-relevant gaps without inventing facts, mandatory methods, budgets, deliverables, or requirements. Do not turn every prompt into a universal template.

Separate the user's explicit instructions from reasonable inferences. Where a consequential ambiguity cannot be resolved from available context, identify it and ask a focused question if it blocks a useful draft; otherwise provide a draft with the assumption plainly labeled. Preserve uncertainty and allow the agent to report a genuine blocker, unavailable evidence, or a bounded impossibility claim without suggesting that difficulty alone proves impossibility.

Match the handoff to the target: include the relevant prior instructions and evidence or stable references, intended audience, access and permission limits, and any needed completion or review criteria. Prefer a usable prompt that stands alone to a commentary about prompting. If the user asks for a prompt, provide it without executing it; when the user asks for both drafting and execution, do both as authorized. Explain significant inferred choices briefly outside the prompt.
