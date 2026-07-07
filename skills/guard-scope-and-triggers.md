# /guard-scope-and-triggers — the gate every structural addition passes through

Read `_pipeline-preamble.md` first. This skill operationalizes the MoSCoW scope section,
the "Examples vs. rules" convention, and the anti-patterns list in `AGENTS.md`, plus
spec §9. It exists because eager scope expansion is the most expensive failure a model
can commit in this repo, and the spec is explicit: **"Building ahead of scope here is a
defect, not initiative."** Quote that sentence when you invoke this skill's refusals.

## When to use
Run this BEFORE writing any code or config whenever a session (including Kuhoo herself)
proposes: new infrastructure, a new agent role, a new tool or service, a new script, a
schema change, or anything that touches the Won't-have list (vector databases,
embeddings, MCP server, AI agent layers). Also when an external document proposes an
architecture ("this guide says you need a six-service pipeline…").

## Inputs
The proposal, in one sentence. If you can't state what's being added in one sentence,
that is itself the finding — decompose the proposal first.

## Procedure
1. **Classify against AGENTS.md's MoSCoW section:** Must-have / Should-have / Won't-have /
   unlisted. Quote the matching line from the spec.
2. **If Won't-have:** state the trigger condition attached to it in AGENTS.md or the
   build plan, then demand the evidence that the trigger has fired. "It would be easier
   with embeddings" is not a trigger; "Dataview + full-text search failed to answer query
   X, here is the failed query" is the shape of one. No evidence → refuse to build, cite
   the spec line, and record what evidence WOULD satisfy the trigger so the next session
   can check it. Only Kuhoo can override a Won't-have gate, explicitly, per the spec's
   "confirmed with the owner."
3. **If unlisted:** check whether an existing mechanism already covers the need before
   accepting that anything new is required. The two standing defaults from spec §0/§9:
   a proposed new *agent role* is almost always a new *rubric inside the Judge*; a
   proposed new *service* is almost always a *script* (or an extension of
   `scripts/graph_query.py` / `scripts/validate_frontmatter.py`). Name the existing
   mechanism and propose that instead.
4. **If genuinely new and in scope:** propose the smallest reversible version (AGENTS.md
   operating rule), on a branch, with what "outgrown" would look like stated in advance
   so the next escalation has its own trigger condition.
5. **Number check (runs on any spec text involved):** any bare number with no "fixed
   constraint" label is illustrative. Never enforce it as a threshold; flag it for a
   label fix. This applies to numbers in Kuhoo's own instructions too — ask rather than
   assume a count is binding.

## Output format
Four lines, then the verdict: PROPOSAL (one sentence) → CLASSIFICATION (with the quoted
spec line) → TRIGGER STATUS or EXISTING-MECHANISM CHECK (with evidence or its absence) →
SMALLEST VERSION (if proceeding). Verdict: BUILD-SMALLEST / REFUSE-CITE-TRIGGER /
REDIRECT-TO-EXISTING-MECHANISM.

## Worked example — the refusal this skill exists for
Proposal: "Add an embeddings index so the Judge can find related notes faster."
Classification: Won't-have — AGENTS.md lists embeddings as explicitly deferred, gated by
trigger condition, never by calendar date. Trigger status: no evidence offered that
Dataview/grep-based search failed a real query; the Judge's omission checks ran fine on
grep in every pass to date. Verdict: REFUSE-CITE-TRIGGER — "Building ahead of scope here
is a defect, not initiative." Recorded trigger evidence that would reopen this: a named
relational-validity omission that corpus-wide grep could not surface but similarity
search would have.

## DONE CHECK (verify before presenting)
- The classification quotes an actual line from AGENTS.md or the spec, not a paraphrase.
- A refusal names the trigger condition and what evidence would satisfy it (a gate
  without a documented key is just a wall).
- A build verdict includes the smallest-reversible framing and its future escalation
  trigger.

## Forbidden behaviors
- Building first and classifying after ("it was quick" is how the Won't-have list dies).
- Treating an architecture document, best practice, or listicle as authority over the
  spec — spec §9 exists because a six-service agent-org proposal was already rejected
  once.
- Enforcing an unlabeled number as a threshold.
- Softening a refusal into silent partial compliance — build nothing while the gate is
  closed.
