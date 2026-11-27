---
name: draft-with-intent
description: Use when asked to draft, improve, tighten, or audit a prompt or agent handoff, especially when the user wants the result to capture their intent without accidental scope narrowing.
---

# Draft prompts around intent

Read the user's actual request and relevant conversation, corrections, and source material before drafting. Identify the desired outcome, why it matters, and what the user means by completion. Preserve the user's scope, priorities, voice, and explicit constraints. Later instructions can refine earlier ones; do not make an initial sprint or example the whole objective.

Make the prompt operational only where it helps the task. Specify the deliverable, important context and sources, verification standard, continuation expectations, and real stopping conditions when they matter. Distinguish an exploratory example, a milestone, and a negative result from completion of the overall objective. If the user wants an agent to continue until done, direct it to pursue authorized independent work and review material gaps, not merely propose a next step.

Deepen the work, not merely the prompt. When useful, consider what a strong practitioner would notice that the request leaves implicit, what more direct source material or raw evidence could improve the result, what domain-specific methods or tools are worth considering, and what independent evidence would establish success. Incorporate only what materially advances the intended outcome. Prefer stating the properties and evidence that matter over prescribing a particular route; name concrete methods when useful, but leave room for better alternatives. Do not equate depth with more work, sources, or checks.

Distinguish a deeper approach within the intended scope from a broader objective or deliverable. If broadening the scope would materially better serve the user's underlying intent, explain why, identify the tradeoffs, and propose the change explicitly. Incorporate a material scope expansion when the user has authorized or delegated that choice; otherwise preserve the requested scope and present the expansion as an option for their consideration.

Check the draft against the source for omissions and loopholes: Could an agent satisfy a narrow literal reading while missing the purpose? Could it treat a small sample, a partial result, a reviewer signoff, or a plan as the requested result? Could the instructions accidentally rule out a better approach? Repair task-relevant gaps without inventing facts, mandatory methods, budgets, deliverables, or requirements. Do not turn every prompt into a universal template.

Separate the user's explicit instructions from reasonable inferences. Where a consequential ambiguity cannot be resolved from available context, identify it and ask a focused question if it blocks a useful draft; otherwise provide a draft with the assumption plainly labeled. Preserve uncertainty and allow the agent to report a genuine blocker, unavailable evidence, or a bounded impossibility claim without suggesting that difficulty alone proves impossibility.

Match the handoff to the target: include the relevant prior instructions and evidence or stable references, intended audience, access and permission limits, and any needed completion or review criteria. Prefer a usable prompt that stands alone to a commentary about prompting. If the user asks for a prompt, provide it without executing it; when the user asks for both drafting and execution, do both as authorized. Explain significant inferred choices briefly outside the prompt.
