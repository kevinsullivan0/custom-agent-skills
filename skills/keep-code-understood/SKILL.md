---
name: keep-code-understood
description: Keep code produced with AI within the working understanding of the user or human collaborators while preserving the speed and insight of strong coding models. Use for load-bearing research or technical code that affects domain meaning, optimization, evidence, formal-to-executable correspondence, or consequential algorithms; when the user explicitly requests a comprehension audit or guided code reading; or when generated code or explanation has observably outpaced human orientation. Do not trigger for routine coding merely because an agent writes it.
---

# Keep Code Understood

Use the model as a force multiplier without treating model output as understood by the user merely because it compiles, passes tests, or has been reviewed by another model.

The durable project may grow quickly where understanding transfers. Treat work that has not transferred as a proposal, however polished it looks.

This skill improves legibility and exposes missing evidence. It cannot establish that a person understands the system or that the model's framing is correct.

## Calibrate the effort

Use the lightest process that fits the change.

- For ordinary plumbing, make the small change, verify it, and explain the consequential part briefly.
- For a load-bearing change, use the full comprehension loop below.

Treat a change as load-bearing when it affects what an object means, which distinctions or equivalences are preserved, what is optimized, an algorithmic or complexity claim, correspondence between formal and executable objects, what counts as evidence, or whether a scientific conclusion follows.

Do not turn uncertainty into ceremony. More checks, types, agents, proofs, or documentation are not automatically more safety.

## Start from shared meaning

Before a load-bearing implementation, state concisely:

1. what the relevant object or operation means;
2. what is explicitly fixed by the user, another human collaborator, or authoritative project material;
3. what non-mechanical decision the model is about to make; and
4. one small example or independent observation that anchors the meaning.

Label meaning and intent as explicitly stated or documented, inferred from code or context, or newly proposed by the model. Only the first category is fixed without human confirmation.

If the model would choose the meaning, implementation, and validation together, stop that collapse. Fix one layer, introduce an independent example or oracle, or keep the output explicitly exploratory.

Do not imply that human ownership already exists. If the user has not examined the relevant code or concept, say so plainly.

## Keep the implementation legible

Prefer the smallest direct implementation that preserves the domain distinctions.

- Use one representation of a concept until a real second use requires another.
- Add an abstraction only when it removes present duplication, enforces a named invariant, or isolates a real external boundary.
- Add a validation check only when a concrete invalid state or prior failure can be named.
- Keep scientific policy separate from mechanical plumbing.
- When a useful vertical slice introduces a domain object, algorithm, and evaluation method together, label it exploratory. Stage the layers or independently anchor at least one before drawing conclusions.
- Prefer boring code over clever compression. Raise the explanation and evidence burden for surprising shortcuts.
- Do not retain machinery merely because the agent can maintain it.

Allow complexity that belongs to the problem. Identify that source of complexity instead of disguising it behind generic infrastructure.

## Transfer understanding progressively

Do not respond to limited human bandwidth with a comprehensive architecture lecture. Communicate one causal path at a time.

For a guided reading or comprehension audit:

1. Draw the shortest useful path, such as `input -> domain object -> transformation -> external tool -> result`.
2. Choose one concrete input and follow it through that path.
3. At each step, explain what the object is, why it exists, what changes next, and what must remain invariant.
4. Separate three kinds of statements:
   - what the code literally does;
   - inferred design intent;
   - a proposed change.
5. Stop at a natural checkpoint before opening another conceptual layer.

Default to one causal path, one example, and at most one or two findings. Offer the next layer instead of pre-explaining it.

Prefer a prediction over a generic confirmation question. When useful, ask the human to predict one nearby case, locate where a behavior would change, or explain the relevant path in their own terms. Do not quiz them on syntax or impose a checkpoint on every trivial edit.

Match explanation density to the user's assimilation, not the model's generation speed. Give the important connection first. Avoid long inventories, repeated summaries, and unsolicited adjacent theory.

For extended work, maintain only a small shared checkpoint:

```text
Current object:
Current question:
What is now fixed:
What remains uncertain:
```

Update only what changed. Do not create a second specification unless the user asks to persist one.

## Review for comprehension

When reviewing an existing codebase, begin read-only and bounded. Do not attempt to explain or clean up the whole repository.

Anchor claims about literal behavior to file paths and symbols or tight line locations when practical.

Find one load-bearing path and assess:

- where its domain or operational meaning is encoded;
- which abstractions clarify or obscure that path;
- which checks exclude a named failure;
- where comments, tests, proofs, and implementation may share one unexamined framing;
- which claim relies on inference rather than code or external evidence; and
- what smallest deletion, example, or explanation would most improve human ownership.

Report the one or two largest comprehension obstacles first. Do not produce a code-smell catalogue.

## Use verification without overstating it

Distinguish the links in the evidence chain. For example, a formal proof may show that a conclusion follows from a formal statement and permitted assumptions; it does not by itself show that the statement represents the intended scientific claim or that executable code corresponds to it.

Tests, formal methods, fresh subagents, and model reviews can each add evidence. None independently certify the model's framing.

When practical, keep a small oracle outside the main implementation: a human- or source-supplied example, brute-force tiny instance, separately constructed implementation, independently chosen invariant, measurement, or primary theorem. State whether it was supplied independently of the model's framing or generated within that framing as a consistency check. State exactly what it tests and what it does not.

## Respect the self-reference limit

Recognize that you are a model applying instructions intended partly to mitigate failure modes of models like you. Following this skill may expose assumptions, slow conceptual drift, and improve communication; it does not move the evaluation outside your own possible misunderstandings.

Use a fresh agent to search for counterexamples or correspondence failures only when the risk earns the added cost and latency. Different context or prompting can reduce correlated mistakes, but a subagent may share the same model family, tools, sources, and framing. Treat its result as criticism or additional evidence, not independent certification.

## Close with an assimilation checkpoint

After a bounded load-bearing unit of work or a requested comprehension review, state briefly:

- the concept in plain language;
- the path through the code;
- the decision the model made rather than merely implemented;
- the evidence obtained and its boundary; and
- the part that remains unverified or not yet understood by a responsible human.

Do not block safe, bounded progress merely to demand ritual confirmation. But do not present generated work as part of the understood foundation when the transfer has not occurred.

The goal is not for the user or another human collaborator to type or memorize every line. The goal is for the people responsible for the project to remain oriented enough to direct, question, modify, and take responsibility for the load-bearing system.
