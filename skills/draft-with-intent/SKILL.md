---
name: draft-with-intent
description: Use when asked to draft, improve, tighten, or audit a prompt or agent handoff, especially when the user wants the result to capture their intent without accidental scope narrowing.
---

# Draft prompts around intent

Read the user's request, relevant conversation, corrections, and source material. Identify the intended outcome, why it matters, and what constitutes completion. Preserve the user's scope, priorities, voice, and explicit constraints; distinguish these from reasonable inferences. Let later instructions refine earlier ones, without making an initial sprint or example the whole objective.

Improve the substance of the task where useful. Consider what a strong practitioner would notice that the request leaves implicit, and which primary sources or raw inputs, domain-specific methods or tools, and independent evidence of success would materially improve the work. Express the important outcomes and standards without prescribing a route unnecessarily. Seek depth, not volume. If a broader scope would materially better serve the intent, propose it with the rationale and tradeoffs; adopt a material expansion only if authorized or delegated.

Make the prompt operational in proportion to the task. Include the deliverable, relevant prior instructions and source material or stable references, intended audience, access and permission limits, verification and review criteria, continuation expectations, and real stopping conditions as needed. Distinguish examples, milestones, and negative results from overall completion. If the user wants the agent to continue until done, direct it to pursue authorized independent work and address material gaps rather than merely propose next steps.

Audit the draft against the original intent: Could an agent satisfy the literal wording while missing the purpose, mistake a sample, partial result, reviewer signoff, or plan for completion, or be prevented from finding a better approach? Repair relevant gaps without inventing facts, mandatory methods, budgets, deliverables, or requirements. Do not turn every prompt into a universal template.

Resolve consequential ambiguities from context where possible. Ask a focused question if an unresolved ambiguity blocks a useful draft; otherwise label significant assumptions. Preserve uncertainty and allow genuine blockers, unavailable evidence, and bounded impossibility claims; difficulty alone does not establish impossibility.

Deliver a usable, self-contained prompt suited to its target, not a commentary about prompting. Briefly explain significant inferred choices or proposed scope changes outside the prompt. If the user requests both drafting and execution, do both as authorized; otherwise deliver the draft without executing it.
