---
id: ref-domain-taxonomy
type: Reference
domain: frameworks
status: active
confidence: high
created: 2026-07-06
updated: 2026-07-06
version: 1
source: "AGENTS.md and Personal_OS_Build_Plan.md, Phase 0 build"
related: []
depends_on: []
tags: [meta, taxonomy]
---

# Life-domain taxonomy

## Purpose
This note is the human-readable definition of the `domain` axis — the second, independent categorization axis alongside the structural `type`. The machine-readable source of truth is `schema/taxonomy.yaml`, which the pre-commit validator reads; this note explains what each namespace means so the two never drift apart silently.

## Summary
Every canonical note carries a dot-namespaced `domain` whose top-level segment must be one of eight namespaces: `identity`, `career`, `finance`, `health`, `relationships`, `philosophy`, `learning`, and `frameworks`. Suffixes under a namespace are free-form and nest arbitrarily (for example `career.sae-hub`), so new sub-areas integrate without any schema change. Domains categorize areas of life; the `type` field categorizes kinds of knowledge — the two axes are kept mutually exclusive so a note's position in the graph is never ambiguous.

## Core Content
- `identity` covers values, cognitive style, and writing voice — the durable traits that other notes' reasoning ultimately rests on.
- `career` covers work in all forms, nested per engagement or track (for example `career.sae-hub`, `career.ldp-rotation`), because individual roles end while the namespace persists.
- `finance` covers investing frameworks, tax matters, and mental models on capital structure.
- `health` covers physical and mental health, because both feed constraints into decisions elsewhere.
- `relationships` covers the people in your life and the state of those relationships; individual Person notes default here.
- `philosophy` covers worldview and epistemics — how you decide what to believe.
- `learning` covers skills being built and credentials being pursued, distinct from `career` because learning often precedes or outlives any specific role.
- `frameworks` covers cross-cutting mental models (MECE, Bayesian priors, and the like) that would otherwise be duplicated across domains; each such model lives in exactly one note here and is `related`-linked from every domain that uses it.

## Provenance and reliability
The eight namespaces were fixed in the Phase 0 build (July 2026) from the taxonomy in `Personal_OS_Build_Plan.md` Section 5. Adding a namespace is a deliberate act: add a line to `schema/taxonomy.yaml`, describe it here, and bump this note's `version` and `updated` fields.

## Questions this note answers
- What are the valid top-level domains a note can carry?
- Where do cross-cutting mental models live so they aren't duplicated across domains?
- How do I add a new life domain to the system?
- What is the difference between the `type` and `domain` axes?
