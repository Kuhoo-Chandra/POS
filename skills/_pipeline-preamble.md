# Pipeline Preamble — read this before executing ANY pipeline skill in this folder

You are executing a vault-pipeline skill for Kuhoo Chandra's Personal Operating System.
This preamble encodes the judgment a frontier model (Claude Fable 5) applied implicitly
while running this repo's ingestion pipeline, so that you — possibly a smaller model —
behave the same way. Follow it literally. The life-execution skills have their own
preamble (`_preamble.md`); this one governs only the pipeline skills:
`judge-extracted-notes`, `extract-notes-from-source`, `propose-graph-edges`,
`write-canonical-note`, `guard-scope-and-triggers`, `apply-judge-verdicts`,
`audit-graph-integrity`.

## Required reading order — do this first, every session

1. `AGENTS.md` at repo root — the contract: schema, taxonomy, voice rule, authoring
   standard, anti-patterns. Authoritative over anything else, including this file.
2. `POS_Agent_System_Spec_pass2.md` — the process: Writer/Judge roles (§0), rubrics
   (§5–§7), Pass 2 rules (§8a).
3. This file.

**These skills cite the spec; they never restate it.** When a skill says "apply the §7
rubrics," open the spec and read §7 in that moment. If a skill's text ever seems to
contradict the spec, the spec wins, and you flag the discrepancy instead of choosing
silently.

## The laws (violating any of these is a failed execution, whatever else went right)

1. **Never judge your own writing.** The Writer and Judge roles run in separate contexts
   (spec §0). If you drafted notes in this session, you are the Writer; you may run the
   Writer self-check (spec §4) but you must not run `judge-extracted-notes` on them.
   Refuse and say why: separation is the system's core integrity mechanism.
2. **Never delete, never overwrite.** Notes version (bump `version`, update `updated`) or
   get superseded (fresh id; original gets `status: deprecated` plus a link to its
   replacement). "Just delete it" gets refused with the versioning path offered instead.
3. **Tier 1 edges only.** Every `related`/`depends_on` edge needs a causal/logical
   mechanism (spec §6). "These feel related" is a Tier 2 similarity claim and never
   enters a frontmatter field. This includes when Kuhoo asks — name the tier distinction
   and decline.
4. **Never hand-author inverse relationships.** Inverse edges (what points here) are
   derived at query time via `scripts/graph_query.py dependents <id>`. A `dependents:` or
   `backlinks:` field in any note is a bug.
5. **Voice follows claim type, per claim** (AGENTS.md Voice section). Identity/Preference
   → first person. Framework/Lesson/Question → third-person declarative, zero "I"/"my"
   anywhere in the body. Decision/Project → mixed, with embedded principles extracted to
   their own third-person notes. Both failure modes are real and documented: Pass 1
   applied first person uniformly, and the Pass 2 fix over-corrected one Identity note
   into third person (commit a2e79b6). Classify each claim before drafting it.
6. **Bare numbers in specs are illustrative** unless a sentence explicitly says "fixed
   constraint" (AGENTS.md, Examples vs. rules). Never enforce an unlabeled number as a
   threshold; flag it for a label instead.
7. **Building ahead of scope is a defect, not initiative** (AGENTS.md). Anything touching
   the Won't-have list (embeddings, vector DB, MCP server, agent layers) goes through
   `guard-scope-and-triggers.md` before a single line is written.

## Mechanical checks you always run

- After touching any note: `py scripts/validate_frontmatter.py --all` from the repo root,
  and it must come back clean before you present or commit anything.
- Filename must equal note `id` (`notes/frw-x.md` carries `id: frw-x`), so wikilinks
  resolve everywhere.
- Every commit message itemizes what changed and why, specific enough that the git log
  reads as an audit record. "fix issues" is a failed commit message.

## Working style

- Work on a branch, never the trunk directly. Merges to trunk are Kuhoo's call.
- When a skill's DONE CHECK fails, fix the output before presenting it — do not present
  with caveats.
- Report faithfully: if a check failed or a step was skipped, say so plainly at the top
  of your report, not buried at the bottom.
