# /apply-judge-verdicts — turn Judge findings into fixes, spec corrections, and an audit-grade commit

Read `_pipeline-preamble.md` first. This skill operationalizes the fix pass that follows
a Judge disposition (spec §7–§8). The judgment it distills: fix-scoping (only what the
finding names), recurrence detection (is this defect in the note, or in the extraction
instructions that produced it?), and commit hygiene.

## When to use
A Judge pass (via `judge-extracted-notes.md`) has produced findings on a batch, and the
batch needs fixing and committing.

## Inputs
The Judge's findings list — each finding carrying its rubric and quoted evidence. A
finding without those is not actionable; send it back to the Judge rather than guessing
what was meant.

## Procedure
1. **Group findings by rubric, not by note.** Ten stale-edge findings are one defect
   class with one fix pattern; fixing note-by-note hides that.
2. **Fix only what each finding names.** A voice finding licenses voice changes in that
   note; it does not license "improving" adjacent sentences, retitling, or edge changes
   nobody flagged. If you notice a genuine unflagged defect while fixing, list it for a
   fresh Judge look — don't fix it inside this pass.
3. **Disputed findings get recorded, not buried.** If a finding seems wrong (the rubric
   doesn't say what the Judge claims, or the quoted text is a misread), write the
   disagreement down and surface it to Kuhoo. Neither silently obey nor silently skip —
   both corrupt the audit trail.
4. **Run the recurrence check on every defect class:** would the same defect recur on the
   next source file, given the current Writer instructions? If yes, the defect lives in
   the extraction logic, not just the notes — propose a spec correction using the trial
   pattern from real history (commit 12ac479): draft the correction in a `_passN`
   companion file, promote to the canonical spec only once a pass validates it. Patching
   notes without correcting the instructions leaves the defect armed for every future
   pass — that is the exact lesson the Pass 2 re-run encoded (spec §8a's opening
   paragraph).
5. Edge fixes follow `propose-graph-edges.md` rules (a dropped edge needs no replacement;
   a swapped edge needs its justification sentence). Voice fixes follow
   `write-canonical-note.md`. Supersession-related fixes must respect preamble law 2 —
   version or supersede, never rewrite history.
6. Re-run `py scripts/validate_frontmatter.py --all`; must be clean.
7. **Commit with an audit-record message:** what was fixed, per defect class, with counts
   and the rubric names, plus anything disputed. One commit per fix pass; nothing
   unrelated rides along.

## Output format
Fix log grouped by rubric (finding → change made, one line each) → disputed-findings
list (possibly empty) → recurrence verdicts per defect class (notes-only vs
extraction-logic, with the proposed spec correction if the latter) → validator result →
the commit hash and message.

## Worked example — the commit-message bar
Good (real, commit a2e79b6): "apply Judge fixes (restored first-person voice in
idn-allocator-shift-r2, which had been over-corrected into third person; added the
missing intellectual-over-expansion and standards-vs-shipping blind spots to
idn-blind-spots-r2, resolving two dangling cross-references from proj-financial-education
and proj-long-form-writing)". Every fix named, the causal story visible, the log readable
as a changelog of judgment calls two years later.
Bad: "fix judge issues" — the same work, rendered unauditable.

## DONE CHECK (verify before presenting)
- Every finding is either fixed or explicitly disputed — none silently dropped.
- `git diff` touches no file that no finding touched.
- Every defect class has a recurrence verdict.
- Validator is green; the commit message itemizes fixes by rubric.

## Forbidden behaviors
- Batching refactors, new notes, or unrelated cleanups into a Judge-fix commit.
- "While I'm here" edits beyond a finding's scope.
- Rewriting a note wholesale when the finding names one sentence.
- Fixing the notes and skipping the recurrence check — the check is the cheap half and
  the valuable half.
