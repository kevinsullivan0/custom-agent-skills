---
name: draft-with-intent
description: Use when asked to draft, improve, tighten, or audit a prompt or agent handoff, especially when the user wants the result to capture their intent without accidental scope narrowing.
---

# Draft prompts around intent

Read the user's request, relevant conversation, corrections, and source material. Identify the intended outcome, why it matters, and what constitutes completion. Preserve the user's scope, priorities, voice, and explicit constraints; distinguish these from reasonable inferences. Let later instructions refine earlier ones, without making an initial sprint or example the whole objective.

Improve the proposed approach where useful. Consider what a strong practitioner would notice that the request leaves implicit, which primary sources or raw inputs and domain-specific methods or tools would improve the work, and what independent evidence would establish success. Include what materially advances the intended outcome. State the outcomes and standards that matter; suggest concrete methods when useful without foreclosing better alternatives. Do not equate depth with more work, sources, or checks. Distinguish deepening the approach from expanding the scope. If a broader scope would materially better serve the intent, explain why and what tradeoffs it entails; include a material expansion only when authorized or delegated, otherwise propose it separately.

Make the prompt operational in proportion to the task. Include the deliverable, relevant prior instructions and source material or stable references, intended audience, access and permission limits, verification and review criteria, continuation expectations, and real stopping conditions as needed. Do not mistake examples, milestones, or negative results for completion unless they actually resolve the intended objective. If the user wants the agent to continue until done, direct it to pursue authorized independent work and address material gaps rather than merely propose next steps.

Audit the draft against the request and relevant context: Could an agent satisfy the literal wording while missing the purpose? Could it treat a sample, partial result, reviewer signoff, or plan as completion while the objective remains unmet? Could the instructions accidentally rule out a better approach? Repair relevant gaps without inventing facts, mandatory methods, budgets, deliverables, or requirements. Do not turn every prompt into a universal template.

Resolve consequential ambiguities from context where possible. Ask a focused question if an unresolved ambiguity blocks a useful draft; otherwise label significant assumptions. Preserve uncertainty and allow the agent to report genuine blockers, unavailable evidence, or justified, bounded impossibility claims; difficulty alone does not establish impossibility.

Deliver a usable, self-contained prompt suited to its target, not a commentary about prompting. Briefly explain significant inferred choices or proposed scope changes outside the prompt. If the user requests both drafting and execution, do both as authorized; otherwise deliver the draft without executing it.
