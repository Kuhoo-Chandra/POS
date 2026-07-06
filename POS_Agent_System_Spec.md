# Personal Operating System — Agentic Pipeline Spec (End to End)

This is the authoritative spec for how raw text becomes canonical, tagged, related, self-checked notes — from repo setup through steady-state ingestion. It supersedes prior ad hoc kickoff messages. Read alongside `AGENTS.md` (schema, taxonomy, tech stack) and `Personal_OS_Build_Plan.md` (rationale, roadmap). This document defines the *process*; those define the *contract*.

---

## 0. Agent roster — two roles, not a services org

Two agents, run in separate context windows so neither grades its own output. Every additional "agent" some architectures propose (entity normalizer, redundancy checker, coverage analyzer, etc.) is folded in here as a **rubric inside the Judge**, not a separate role — a rubric is cheap to add and cheap to change; a new agent role is a new place for scope, cost, and failure surface to hide. Add rubrics liberally. Add agent roles only if a specific rubric proves it can't be checked without a fundamentally different kind of reasoning pass.

| Agent | Owns | Does not own |
|---|---|---|
| **Writer** | Reading source text, deciding note boundaries, drafting content, proposing tags and relationships | Deciding whether its own output is correct |
| **Judge** | Scoring every Writer output against explicit rubrics, pass/fail, no impressionistic quality calls | Generating or rewriting content — it flags, it doesn't fix |

---

## 1. End-to-end flow

```
App/repo setup
      ↓
You add raw text files to sources/
      ↓
WRITER PASS  — per file, per domain
      ↓
JUDGE PASS   — separate context, scores every proposed note
      ↓
Auto-pass → written to branch, queued, merged, no wait
Auto-fail → written to a flagged branch, untouched, for your review whenever
      ↓
Sampled audit (1-in-15 auto-passed notes) — non-blocking, visibility only
      ↓
Repeat per file until sources/ is exhausted
```

No step in this flow pauses for your approval. The two checkpoints that exist (flagged branch, sampled audit) are for your visibility, not your permission — per your explicit instruction, human-in-the-loop gating is deferred, not removed from existence; it's just moved to an optional, asynchronous review instead of a blocking one.

---

## 2. Setup (one-time, before any ingestion)

1. Private GitHub repo, on personal hardware, per the device-independence NFR.
2. Repo root contains: `AGENTS.md`, `Personal_OS_Build_Plan.md`, `CLAUDE.md` (the `@AGENTS.md` import wrapper), this file, and an empty `sources/` folder.
3. Open Claude Code in the repo directory, switch to Fable 5 (`/model fable`), confirm with `/status`.
4. First message to Fable: "Read AGENTS.md, Personal_OS_Build_Plan.md, and POS_Agent_System_Spec.md in full before taking any action." Confirm it has, before proceeding to ingestion.

**Definition of done for setup:** repo exists, all four spec files are present and read-confirmed, `sources/` exists and is empty, Fable is running on Fable 5.

---

## 3. You share context

Drop raw text files into `sources/`, one file per domain (career, health, finance, identity, relationships, etc.), named `sources/<domain>-profile.md`. No schema, no formatting requirement — paste your context as-is. Any number of files, any length. Nothing here is canonical yet; this folder is the permanent, verbatim traceability record every canonical note's `source` field will point back to.

---

## 4. WRITER agent

### Job
Convert one raw source file into a set of atomic canonical notes: correct type, correct domain, correct tags, proposed relationships, complete content per the Content Authoring Standard.

### Explicit instruction on note count
**There is no target number of notes per file — not 10, not 15, not any fixed figure.** A file decomposes into however many atomic notes its actual content contains. If a career profile contains 60 distinct decisions, principles, and lessons, it produces 60 notes. If it contains 8, it produces 8. The only constraint is atomicity (Section 5), never a count.

### Process, per file
1. Read the file in full.
2. Identify every discrete claim: a decision, a principle, an identity trait, a lesson, a fact, a goal, a preference. Each becomes exactly one candidate note.
3. For each candidate note, record the exact source sentence(s) or line range it was derived from — this is mandatory, not optional, and it's what the Judge checks atomicity against.
4. Assign `type` (per the eight structural types in `AGENTS.md`) and `domain` (dot-namespaced).
5. Assign `tags` — see Section 6.
6. Propose `related`/`depends_on` edges in `[[wikilink]]` syntax, each with a one-sentence causal justification (Section 7).
7. Write the note body per the Content Authoring Standard already in `AGENTS.md` — complete sentences for causal reasoning, bullets only for genuinely parallel items, a "Questions this note answers" field, hedge language for confidence.
8. Hand the full candidate note set to the Judge. Do not self-score. Do not proceed to merge.

### Writer pass/fail (self-check before handing off to Judge — cheap, mechanical, catches obvious errors early)
- **PASS** if every candidate note has: a populated source citation, a `type` from the defined set, a `domain` string, at least a draft `tags` list, valid YAML (parses without error), and a body containing no bare (non-wikilink) relationship references.
- **FAIL** — do not hand off — if: any required schema field is empty, the YAML fails to parse, or a note's body exceeds roughly one page with no internal claim boundary (a strong signal it's actually multiple notes still fused together — send back through step 2).

---

## 5. Tagging — rules the Writer follows, rubric the Judge checks

Tags are not a free-text dumping ground. Each tag must be one of:
- an **entity** the note is about (a project, a company, a tool, a person) — normalized to one canonical spelling (see normalization rule below)
- a **cross-cutting concept** the note instantiates (e.g. `expected-value-thinking`, `leverage`, `mece`) — reusable across domains, exactly like the `frameworks` domain notes they should also link back to
- a **process marker** if relevant (`decision-log`, `retrospective`, `playbook`)

**Normalization rule:** before assigning a tag, the Writer checks whether a variant of it already exists among tags used in previously written notes (e.g. `ion`, `ion-group`, `iongroup`) and uses the existing canonical form rather than creating a new variant. This is the one piece worth keeping from the "entity normalization" idea in the document you shared — folded in as a Writer discipline plus a Judge rubric, not a separate agent.

### Tagging pass/fail (Judge rubric)
- **PASS** if every tag maps to one of the three categories above, and no tag is a near-duplicate (case, pluralization, abbreviation) of an existing tag already in use elsewhere in the repo.
- **FAIL** if a tag is a vague catch-all (`misc`, `general`, `stuff`), or if a near-duplicate of an existing tag was created instead of reused.

---

## 6. Relationships — rules the Writer follows, rubric the Judge checks

Every `related`/`depends_on` edge must ship with a one-sentence justification of the form *"X depends_on Y because ___."* The blank must name an actual causal or logical mechanism — not shared domain, not shared tag, not "these are both about career."

### Relationship pass/fail (Judge rubric)
- **PASS** if the justification names a specific mechanism (temporal precedence, logical dependency, explicit causation, direct contradiction) that would still hold if the two notes were in different domains.
- **FAIL** — drop the edge, not the whole note — if the justification is reducible to "same domain," "same topic," or "seems related." A failed edge does not fail the note; it's simply removed and the note proceeds without it.

This is the direct enforcement mechanism for the Tier 1/Tier 2 distinction already in `AGENTS.md`: this whole pipeline only ever writes Tier 1 (authored) edges. Tier 2 (similarity-based) is explicitly out of scope until the embeddings phase is triggered — the Judge's job here is partly to make sure Tier 2 reasoning never sneaks into a Tier 1 field.

---

## 7. JUDGE agent

### Job
Score every note the Writer produced, in a separate context, against explicit rubrics. No impressionistic "this looks good" calls — every pass/fail traces to a specific, named rubric.

### Rubrics and pass/fail criteria

**Atomicity**
- PASS: this note's cited source span does not overlap with any sibling note's cited span.
- FAIL: any overlap. Action: flag for re-split, do not merge.

**Taxonomy fit**
- PASS: assigned `type` matches the definition of that type in `AGENTS.md`; `domain` follows the dot-namespaced convention and reuses an existing top-level domain rather than inventing a near-duplicate.
- FAIL: type/domain mismatch, or a new domain invented when an existing one already covers it. Action: flag with the correct type/domain suggested.

**Tagging** — per Section 5's rubric above.

**Relational validity** — per Section 6's rubric above. Applied edge-by-edge, not note-by-note.

**Source specificity**
- PASS: citation is a specific sentence or line range.
- FAIL: citation is just a filename with no location. Action: flag, do not merge.

**Schema compliance**
- PASS: note passes the pre-commit validation script (valid YAML, all required fields present, wikilink syntax used correctly).
- FAIL: script rejects it. Action: flag with the specific validation error.

**Content authoring compliance**
- PASS: causal/conditional reasoning is in complete sentences, not fragmented bullets; any bullet list present contains only genuinely parallel, independent, self-contained items.
- FAIL: causal reasoning was fragmented into disconnected bullets. Action: flag for rewrite as prose.

### Judge disposition rules
- **All rubrics pass** → write directly to `seed-<domain>-profile`, queue for merge, merge without waiting.
- **Any rubric fails** → write to `seed-<domain>-profile-flagged`, attach the specific failed rubric(s) and reason as a note-level comment, do not merge, do not block the rest of the pipeline.

---

## 8. Self-checking loop — what runs without you

After the Judge disposes of a domain's notes:
1. Auto-passed notes merge to `main` immediately.
2. Flagged notes sit untouched on their own branch, fully itemized with reasons, for whenever you choose to look.
3. A random 1-in-15 sample (round up) of auto-passed notes is surfaced to you as a non-blocking visibility log — not a gate, not a pause. You can ignore it entirely and the pipeline proceeds regardless.
4. The pipeline moves to the next file in `sources/` automatically. No approval required to continue.

### System-level self-check (run once per full pipeline pass, after all files are processed)
- Total notes written, split by auto-pass vs. flagged, per domain.
- Flagged-rate per domain — if any domain's flag rate is meaningfully higher than the others, that's a calibration signal (either the rubrics are miscalibrated for that domain's content, or the source content itself has more ambiguous splits) worth a five-minute look before the next ingestion run, not a mandatory gate before this one continues.

---

## 9. What this deliberately does not include, and why

- **No per-domain approval pause.** Removed per explicit instruction — replaced by the flagged-branch and sampled-audit visibility mechanisms instead of a blocking gate.
- **No fixed note-count target.** Removed entirely — atomicity is the only constraint on note count, per Section 4.
- **No six-service, nine-layer agent org.** Two roles, rubrics absorb everything else. Revisit only if real flag-rate or error-rate data from this run justifies a specific additional role — not on the strength of an architecture document alone.
- **No embeddings, vector DB, or Tier 2 relationships.** Still explicitly Later-horizon per `AGENTS.md`, gated by trigger condition, unaffected by this spec.
