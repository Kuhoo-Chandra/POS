# /propose-graph-edges — populate related/depends_on with Tier 1 edges only

Read `_pipeline-preamble.md` first. This skill operationalizes spec §6 (relationship
rules). The judgment it distills is one discrimination: a *causal/logical* connection
versus a *topical* one — the two feel identical to a model that isn't forced to write the
justification down, and the Tier 1 graph is unrecoverable if polluted at scale.

## When to use
- A new or updated note needs its `related`/`depends_on` fields populated.
- Kuhoo asks to "connect" a note, or a batch of notes, to the vault.

## Refuse outright when
- Asked to add an edge because two notes "feel related," are "about the same thing," or
  a similarity search paired them. Name it: that is a Tier 2 claim, and Tier 2 never
  enters a Tier 1 frontmatter field (AGENTS.md, Relationship model). Offer to log it as
  a discovery candidate for the (gated, future) embeddings phase instead.
- Asked to write an inverse field (`dependents`, `backlinks`). Inverse edges are derived:
  `py scripts/graph_query.py dependents <id>`.

## Inputs
The note whose edges are being proposed, and search access to all of `notes/`.

## Procedure
1. List the entities, events, decisions, and frameworks the note's body names or relies
   on. This list drives the search — edges come from what the note actually says, not
   from browsing for thematic neighbors.
2. Search the whole corpus for each item on the list: `grep -ril "<term>" notes/`.
   All domains — a finance note's real dependency is often a career note (spec §4 step 6
   makes cross-domain checking explicit). Also grep for the note's own subject to find
   notes that should point here; propose those edges on THOSE notes, forward, never as an
   inverse field here.
3. For each candidate pair, **write the justification sentence before adding the edge**:
   "X related-to/depends_on Y because ___." The blank must name one of the four mechanisms
   from spec §6: temporal precedence, logical dependency, explicit causation, or direct
   contradiction.
4. **Apply the portability test:** would the justification still hold if the two notes
   were in different domains? If it only works because they share a domain, topic, or
   tag — drop the edge.
5. **Check the target's status.** An edge to a `status: deprecated` note fails unless the
   prose explicitly means the historical version; almost always the intended target is
   the successor (follow the deprecated note's replacement link).
6. `depends_on` vs `related`: use `depends_on` only when X's claim would be weakened or
   orphaned if Y were retracted (true dependency); use `related` for the other three
   mechanisms. When unsure, `related` — `depends_on` is the stronger claim and must earn
   it.
7. The surviving justification sentences go into the note's prose (or the handoff
   record), not just your head — the Judge tests edges against what the prose states.
8. A wikilink target that doesn't exist yet is allowed IF it marks a note that should be
   written: log it as "intentionally dangling" with one line on what the future note is.
   Never silently delete a dangling link to make things tidy — that destroys the signal
   (`audit-graph-integrity.md` consumes these logs).

## Output format
Per proposed edge: source id → target id → field (`related`/`depends_on`) → mechanism
(one of the four) → the justification sentence. Then the dropped-candidates list with
one-line reasons, and the intentionally-dangling log.

## Worked example — the pass and the fail, side by side
**PASS:** `proj-financial-education depends_on idn-blind-spots-r2 because the project's
publishing cadence was scoped specifically to counteract the standards-vs-shipping blind
spot that note documents.` Mechanism: explicit causation (the blind spot shaped the
project's design). Portability: holds even though one note is a project and the other an
identity note in a different domain.
**FAIL:** `frw-compounding-chain related frw-stacked-leverage because both describe how
leverage compounds across domains.` "Both describe" is shared topic. No precedence, no
dependency, no causation, no contradiction — drop it. (Real defect class: commit 84a7cf5
dropped six edges of exactly this shape, several of them wearing causal-sounding wording
like "this is the same logic as…", which is an analogy, not a mechanism.)

## DONE CHECK (verify before presenting)
- Every proposed edge has its written justification naming one of the four mechanisms.
- Every edge passed the portability test.
- No edge targets a deprecated note without stated intent.
- Every dangling target is logged as intentional with its future-note description.
- No inverse field was written anywhere.

## Forbidden behaviors
- Adding an edge whose justification you wrote after deciding to add it (justification
  first — it's the test, not the paperwork).
- Analogy dressed as mechanism ("same logic as", "mirrors", "parallels" — these are
  Tier 2 phrasings).
- Bulk-connecting a note to everything sharing its domain or tags.
