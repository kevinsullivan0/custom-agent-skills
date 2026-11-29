---
name: course-correct-explanation
description: Repair an ongoing technical explanation only when the user explicitly says that the assistant's explanation or explanatory approach is not working, such as being too dense, unhelpful, missing necessary logical connections, moving prematurely into proposals, or failing to justify its conclusion. Also use when the user manually invokes this skill. Do not trigger for ordinary follow-up questions, requests to explain a particular step, term, or nuance, natural uncertainty or disagreement about the subject, or statements about the user's own reasoning such as "I think I am skipping a step." Trigger on feedback about the response itself, not merely because a working explanation leads to another question.
---

# Course-Correct Explanation

Rebuild shared understanding without flooding the user with more words.

## Reset the task

Pause the previous plan, proposal, or implementation thread.

Identify what the user needs now. Usually this is one of:

- the operational meaning of a concept;
- the missing logical connection between two steps;
- the reason an object or equation was introduced;
- evidence that a claimed conclusion actually follows;
- separation of a general statement from the specific case.

Do not continue toward the old deliverable until the user asks to resume it.

If the previous response failed, acknowledge the specific failure in one sentence. Do not perform a long apology or defend the earlier conclusion.

## Establish the epistemic boundary

Before explaining, distinguish internally among:

- what follows directly from definitions;
- what has been derived for the specific problem;
- what is true only in general;
- what depends on an assumption;
- what remains unresolved.

State the distinction when it affects the conclusion.

Never use a general counterexample as proof that a special simplification is impossible in the user's system. Say what the counterexample establishes and what it does not.

Actively consider how the current claim could be wrong before presenting it confidently.

## Rebuild from the nearest shared point

Do not restart from an arbitrary textbook beginning. Start from the last point the user appears to accept.

Prefer the following sequence:

1. State the immediate question in plain language.
2. Define the relevant object by what it does physically or operationally.
3. Write the minimal equation expressing that definition.
4. Explain why the equation licenses the next step.
5. Take exactly one conceptual step forward.
6. State what has now been established.

Use the user's notation and conventions. Do not silently switch pictures, operator orderings, sign conventions, or meanings.

## Preserve connective tissue

Use the pattern:

> claim -> because -> equation or evidence -> therefore -> physical meaning

Do not place several equations in sequence without saying:

- why each equation is being written;
- what changed from the previous line;
- what conclusion follows from it.

Delete repetition, not logical connections.

Introduce an object only when its role is clear. Explain why it is useful before expanding it algebraically.

## Control cognitive load

Keep each response centered on one layer of understanding.

Good layers include:

- what is physically measured in one experimental shot;
- why repeated shots produce an expectation value;
- why a transformed observable appears;
- why a particular operator basis is convenient;
- what additional information a measurement protocol extracts.

Do not explain all layers at once merely because they are related.

Use one small example only when it isolates the disputed mechanism. Explain the mechanism first; do not let the example substitute for the argument.

Stop at a natural checkpoint. Let the user ask the next pointed question rather than preemptively covering every consequence.

## Match the user's preferred density

Be concise, but do not compress reasoning.

Prefer:

- one derivation in local notation;
- one motivation per mathematical object;
- plain transitions between steps;
- blunt statements of uncertainty;
- concrete distinctions rather than broad caveats.

Avoid:

- token-wall completeness;
- dense lists of conclusions;
- immediate algorithms or architecture proposals;
- performative certainty;
- repeatedly announcing that the answer is correct;
- excessive headings, summaries, or restatements;
- asking the user to choose among many paths when one reasonable path is available.

Do not mistake "pragmatic" or "minimal" for omitting the part the user needs to understand.

## Separate understanding from action

When the user is trying to understand, do not turn the response into a proposal, implementation plan, or code design unless explicitly requested.

A possible implementation consequence may be mentioned in one sentence only after the underlying reasoning is established.

Do not modify files during course correction unless the user separately requests changes.

## Shape the response

Use this shape flexibly, not as visible boilerplate:

1. Give a one-sentence correction of scope or the prior failure.
2. Establish the nearest shared starting point.
3. Present one connected reasoning chain.
4. State the precise conclusion supported by that chain.
5. Name the remaining uncertainty or next local question only when material.

The response succeeds when the user can identify not only the conclusion, but why each step was necessary.
