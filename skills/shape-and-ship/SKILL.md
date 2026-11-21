---
name: shape-and-ship
description: Shape a small-to-medium idea into a sound, bounded result and normally carry it through to completion without unnecessary ceremony. Use for coding and noncoding work when the user wants the agent to inspect available context, ask only useful questions, apply relevant best practices, optionally capture a lightweight spec, execute autonomously, and verify the result. Works in established repositories, empty projects, and projectless tasks. Also use in review mode when the user wants the same investigation and proposal but wants work to stop before implementation.
---

# Shape and Ship

Turn an idea into a finished result with proportionate thinking and minimal process.

## Choose the mode

- Default to **ship**: shape, review internally, execute, verify, and report without waiting for approval.
- Use **review** when the user says `review`, asks to stop before implementation, or requests approval before changes. Investigate and present the proposed scope, assumptions, acceptance criteria, approach, meaningful risks or alternatives, expected effects, and verification plan. Make no implementation changes.
- Follow explicit user overrides. A later approval after review continues in ship mode unless the user says otherwise.

## Shape the work

1. Inspect the available context before deciding. In a repository, trace the relevant flow and reuse its conventions. In an empty project, choose the smallest suitable native structure. For projectless or noncoding work, inspect the supplied materials and identify the actual deliverable.
2. Determine the goal, boundaries, acceptance criteria, constraints, and consequential assumptions. Keep this as a compact working spec.
3. Resolve discoverable facts by inspection or research. Make a safe, reversible assumption for non-blocking ambiguity and disclose it. Ask one concise question only when different answers would materially change the result, risk, interface, data model, or irreversible action.
4. Select the smallest coherent approach. Mention alternatives only when they expose a meaningful tradeoff.

Do not mistake an empty directory for missing context: infer a minimal starting shape from the request. Ask about technology or format only when the choice matters materially.

## Decide whether to save a spec

Keep the working spec internal for straightforward work. Save a concise spec only when the user requests it or when it provides durable value because the work crosses components, has several subtle acceptance criteria, contains decisions others will review, or will continue across sessions. Do not make a spec file an approval gate in ship mode.

## Review before execution

Check the approach against the task's real domain and existing conventions. At minimum:

- preserve validation, security, privacy, accessibility, data safety, and explicit requirements;
- verify unstable external facts or APIs when relevant;
- avoid unrelated cleanup and speculative future-proofing;
- choose a root-cause fix over repeated symptom patches;
- plan the smallest meaningful verification.

For coding implementation, use the available `ponytail` skill at the user's requested intensity or `full` by default. Ponytail governs implementation minimalism; this skill governs shaping and completion. If Ponytail is unavailable, reuse existing code first, then standard-library or native features, then installed dependencies, and add only the minimum code that works. Do not apply Ponytail to noncoding tasks; instead prefer the shortest complete deliverable that satisfies the acceptance criteria.

In review mode, stop here and return the review. Do not imply approval or continue automatically in the same turn.

## Ship

Execute the selected approach end to end. Stay within the user's authority and scope. Do not pause for routine implementation choices that the working spec already resolves. If execution reveals a material fork, destructive action, or expanded scope, ask before crossing it; otherwise adapt and continue.

Verify in proportion to risk:

- run relevant existing checks for code;
- inspect or render documents and visual artifacts when layout matters;
- validate facts, calculations, links, or required structure for noncoding deliverables;
- leave one focused regression check for non-trivial new logic when practical.

Finish with the outcome, verification performed, important assumptions, and deliberate omissions or remaining limitations. Keep the handoff concise unless the user requested a report or spec.
