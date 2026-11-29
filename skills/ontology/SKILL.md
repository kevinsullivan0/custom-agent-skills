---
name: ontology
description: Establish, test, reconcile, and optionally maintain a shared model of objects, identity criteria, relationships, representations, operations, invariants, assumptions, and evidence boundaries. Use when a user asks for an ontology, shared conceptual workspace, ubiquitous language, or domain model; when learning or explaining a topic with several indexed or derived objects; when reconciling papers, codebases, schemas, or representations; or when ambiguous terminology and hidden equivalence assumptions are blocking research, design, planning, or implementation. Do not trigger for a simple term definition or one-step calculation unless explicitly invoked.
---

# Ontology

Build only enough shared ontology to make the current work precise. Keep the model lightweight unless the task genuinely needs depth.

## Choose an intensity

Infer the smallest useful intensity from the task. Honor an explicit `lite`, `standard`, or `deep` request.

- **Lite:** Resolve the immediate ambiguity. Define the object type, identity criterion, representation, and relevant equivalence relation.
- **Standard:** Build a compact working model of the central objects, relations, operations, invariants, assumptions, and unresolved ambiguities. This is the default.
- **Deep:** Reconcile multiple contexts or sources, test edge cases, distinguish stable ontology from evolving mappings, and cross-check the model against papers, code, schemas, or experiments.

Do not ask the user to choose an intensity when the appropriate level is evident.

## Establish the model

Start from the nearest object or distinction the user already accepts. Introduce new objects before manipulating them.

For each important object, establish only the fields that matter:

- **Name:** canonical term or symbol.
- **Kind:** entity, value, map, process, class, quotient, representation, interface, claim, or other relevant type.
- **Constitutive data:** what data make the object what it is.
- **Identity:** when two instances count as the same object.
- **Relations:** how it connects to other objects.
- **Operations:** what acts on or transforms it, including domain and codomain when relevant.
- **Representations:** how it is encoded, drawn, serialized, presented, or implemented.
- **Equivalences:** which differences are intentionally ignored.
- **Invariants:** what must survive permitted transformations.
- **Constraints:** valid and invalid states or combinations.
- **Evidence status:** definition, assumption, derivation, theorem, observation, implementation fact, conjecture, or open question.
- **Context:** whether the meaning is stable or local to a source, module, phase, or task.

Do not fill every field mechanically. Omit fields that do not sharpen the current problem.

## Label relationships precisely

When the distinction matters, state whether a displayed or verbal relationship is:

- a definition;
- a literal equality;
- a canonical isomorphism;
- a choice-dependent isomorphism;
- an equivalence under a named relation;
- a homotopy or chain-homotopy equivalence;
- an approximation;
- an analogy;
- an implementation or representation mapping;
- a theorem or derived consequence.

Before reasoning across two objects, ask:

1. What kinds of objects are they?
2. What operation or map connects them?
3. What information does that map forget?
4. Which properties are guaranteed to survive?
5. Which tempting properties are not guaranteed to survive?

Never silently promote an analogy, representation, or semantic equivalence into literal identity or operational evidence.

## Check common conflations

Actively distinguish relevant pairs such as:

- object versus representation;
- element versus equivalence class;
- type versus instance;
- identifier versus entity;
- interface versus implementation;
- model versus measurement;
- definition versus theorem;
- equality versus isomorphism;
- local convention versus stable terminology;
- semantic equivalence versus physical, geometric, performance, or circuit equivalence;
- mathematical locality versus hardware locality;
- plan or schema versus realized system.

Use the domain-specific version of these checks rather than reciting the list.

## Work in four modes

- **Understand:** Establish enough ontology to make an explanation or derivation legible. Define tuples, indexed families, and operations as objects before using shorthand notation.
- **Reconcile:** Map terms and objects across papers, codebases, schemas, teams, or representations. Preserve mismatches instead of forcing false unification.
- **Design:** Establish entities, boundaries, interfaces, allowed transformations, and invariants before implementation or experimentation.
- **Maintain:** Persist stable vocabulary and mappings only when the user explicitly requests file changes.

## Present the result

Prefer connected prose for one or two distinctions. Use a compact table or graph when at least three objects or repeated mappings are difficult to track linearly.

A useful table shape is:

| Term or symbol | Kind | Definition or identity | Relations | Representation | Status or context |
|---|---|---|---|---|---|

Do not turn every response into a glossary. State the motivation for an object before expanding it algebraically, and take one conceptual step at a time when the user is learning.

At a natural checkpoint, state:

- what is now fixed;
- what remains ambiguous;
- what next operation or decision the ontology licenses.

## Persist carefully

Default to no file writes.

When the user explicitly requests persistence:

- keep stable definitions in the project's ontology or glossary;
- keep source-specific mappings and evolving interpretations in separate files;
- preserve unresolved questions rather than fixing them prematurely;
- cross-check terminology against current code, schemas, and primary sources when those are authoritative;
- use the project's existing domain-modeling conventions when present;
- record an architectural decision only for a durable, surprising, hard-to-reverse tradeoff.

## Boundaries

- Do not restart every explanation from textbook foundations.
- Do not create an exhaustive collection of terms.
- Do not introduce speculative abstractions for possible future use.
- Do not mistake notation management for understanding.
- Do not let an ontology table replace the causal or logical connection the user needs.
- Do not claim that algebraic or semantic equivalence preserves weight, distance, locality, implementation behavior, or empirical performance without separate evidence.
