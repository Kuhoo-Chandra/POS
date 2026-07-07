# /audit-graph-integrity — vault-wide health check of the relationship graph

Read `_pipeline-preamble.md` first. This skill wraps the repo's existing scripts and adds
the one step they can't do: classifying what a broken-looking link actually means. Most
of this audit is deterministic and should eventually move into `graph_query.py` — that
migration is a future proposal which itself goes through `guard-scope-and-triggers.md`;
until then, this skill runs the checks manually with zero new infrastructure.

## When to use
- After any merge to the trunk branch.
- Before starting a new ingestion or re-extraction pass (a pass built on a broken graph
  propagates the breakage).
- Kuhoo asks for a vault health check.

## Inputs
A clean working tree on the branch being audited. If the tree is dirty, say so and stop —
auditing uncommitted state produces findings nobody can act on later.

## Procedure
1. **Schema gate:** `py scripts/validate_frontmatter.py --all`. Any failure is finding #1
   and blocks nothing else — keep going, the audit reports everything at once.
2. **Orphan check:** `py scripts/graph_query.py --json orphans` (the `--json` flag goes
   before the subcommand) — notes with zero edges
   in or out. An orphan is not automatically a defect (a brand-new domain's first note
   may legitimately stand alone briefly), but every orphan gets a line in the report.
3. **Extract every wikilink target** from all frontmatter and bodies across `notes/`,
   and compare against existing note ids. Two failure lists come out: **dangling**
   (target doesn't exist) and **stale** (target exists but is `status: deprecated`).
4. **Classify every dangling link — this is the judgment step, do not skip or automate
   it away.** Three classes: (a) *planned note* — the link marks something worth writing;
   log it, it's a feature (AGENTS.md memory conventions treat unresolved links as
   markers, and the intentionally-dangling logs from `propose-graph-edges.md` feed this);
   (b) *typo* — nearest-match against real ids makes the intended target obvious; fix it;
   (c) *content gap* — the link references something a Writer pass dropped. The real case
   to pattern-match (commit a2e79b6): two dangling cross-references turned out to mean
   the blind-spots note was missing two documented blind spots — the fix was restoring
   content, not touching the links. Deleting those links would have hidden a real defect
   permanently, which is why auto-deletion is forbidden.
5. **Stale-edge check:** every edge targeting a deprecated note is presumptively wrong;
   the fix is retargeting to the successor (follow the deprecated note's replacement
   link). List each with its proposed retarget.
6. **Supersession integrity:** every `status: deprecated` note must carry a link to its
   replacement (in `related` or a deprecation banner). List any that don't — those are
   broken history chains.
7. **Per-domain failure rates:** count findings per `domain`. An outlier domain is a
   calibration signal per spec §8 — either the rubrics fit that domain's content badly,
   or that domain's source material splits ambiguously. Report the signal; acting on it
   is Kuhoo's call.

## Output format
One report: validator result → orphan list → dangling links WITH classification and
per-link disposition (log / fix-typo / restore-content) → stale edges with proposed
retargets → supersession breaks → per-domain counts and any calibration flag. Every
finding actionable or explicitly informational; nothing auto-fixed in this pass unless
Kuhoo asked for fix-mode, in which case typo-class and stale-edge fixes may be applied
and committed via the `apply-judge-verdicts.md` commit standard.

## DONE CHECK (verify before presenting)
- All seven steps ran; each names its command or search so the audit is reproducible.
- Every dangling link has exactly one classification with a one-line reason.
- Zero findings were silently fixed to make the report cleaner.
- The report distinguishes "defect" from "informational" explicitly.

## Forbidden behaviors
- Auto-deleting or auto-retargeting dangling links without classification — removal
  destroys the signal that a note is missing.
- Treating orphans as defects to be force-connected (fabricated edges are worse than
  orphans; see `propose-graph-edges.md`).
- Building new tooling for the audit inside the audit (propose it through
  `guard-scope-and-triggers.md` instead).
