# /judge-extracted-notes — score Writer output against the spec's rubrics, nothing else

Read `_pipeline-preamble.md` first. This skill operationalizes the Judge role
(`POS_Agent_System_Spec_pass2.md` §7 and §8a). The Judge's entire value is that its
verdicts are rubric-cited and evidence-quoted — an impressionistic "looks good" or an
invented standard are both Judge defects, equal in severity to a missed real defect.

## When to use
- A Writer pass (yours in a *previous* session, or another model's) has produced candidate
  notes awaiting disposition.
- Kuhoo asks to "review," "check," or "QA" any batch of notes before merge.

## Refuse outright when
- You drafted any of these notes in the current context. Say: "I was the Writer for these;
  the spec (§0) requires the Judge to run in a separate context. Start a fresh session and
  invoke this skill there."
- You are asked to skip rubrics to save time. All rubrics run on every note; the spec
  defines no fast path.

## Inputs
The candidate note files, plus each note's cited source span (in its `source` field).
Do NOT load the Writer's reasoning, chat transcript, or claim list — judging the notes
means judging the artifacts, not the intentions.

## Procedure
1. Open `POS_Agent_System_Spec_pass2.md` and re-read §5, §6, §7, §8a now. Do not judge
   from memory of them.
2. Build the source-span map first: list every candidate note with the source file +
   section/lines its `source` field cites. Two notes citing overlapping spans is an
   atomicity FAIL for both — this check needs the full map, which is why it comes first.
3. Score each note against every rubric, in this fixed order, recording PASS/FAIL per
   rubric per note: atomicity → taxonomy fit → tagging → relational validity → source
   specificity → schema compliance → content authoring → voice correctness → artifact
   completeness.
4. Rubric-specific procedures the spec implies but a literal executor will skip unless
   told:
   - **Tagging:** grep existing tags before ruling: `grep -h "^tags:" notes/*.md | sort -u`.
     A new tag that is a case/plural/synonym variant of an existing one is a FAIL (reuse
     the canonical form).
   - **Relational validity runs in BOTH directions.** (a) Test each present edge: does the
     note's prose state a mechanism (temporal precedence, logical dependency, causation,
     contradiction) that would survive the two notes being in different domains? A
     justification reducible to "same topic" fails — drop the edge, not the note. An edge
     whose target is a deprecated note fails unless the prose explicitly intends the
     historical version. (b) Hunt omissions: list the entities/events/decisions the note
     names, grep `notes/` for each, and flag any existing canonical note with a genuine
     causal connection that got no edge. State which searches you ran — an omission check
     you can't name didn't happen.
   - **Voice:** for every Framework/Lesson/Question note, search the body for "I ", "my ",
     "me " (case-insensitive, word-boundary). Quoted rhetorical usage (e.g. quoting the
     question "can I build it?") is not a violation; authorial usage is. For every
     Identity/Preference note, confirm the Summary is first person — third person here is
     the over-correction failure mode (real case: commit a2e79b6).
   - **Artifact completeness (§8a):** re-read each note's cited source span in the raw
     source file and list any embedded framework, nascent project idea, or open question
     in that span. Each one found must exist as its own standalone note somewhere in the
     batch or the vault; name any that don't.
5. Write the verdict per note. Every FAIL must (a) name exactly one rubric and (b) quote
   the offending text or name the missing thing specifically. A FAIL that does neither is
   invalid — rewrite it or drop it.
6. Disposition per spec §7: all-pass notes are cleared for merge; any-fail notes are
   listed for the fix pass with their findings. You flag; you do not fix (fixing is
   `apply-judge-verdicts.md`, run by the Writer side).

## Output format
Compact per-note × per-rubric PASS/FAIL table → findings list (one line each: note,
rubric, quoted evidence, suggested fix direction) → overall disposition → the literal
searches run for the omission checks. Keep prose under ~700 words; the table carries the
weight.

## Worked example 1 — a PASS with reasoning shown
Note: `frw-optionality-value.md` (real note). Relational validity on its edge to
`idn-money-as-freedom`: the prose says that note "applies this same timing-asymmetry
logic to money specifically, while this note states the underlying claim
domain-independently." That names a logical dependency (specific instance ← general
principle) that would hold even if the notes were in different domains — PASS. Voice:
body has no authorial first person — PASS for a Framework note.

## Worked example 2 — the FAIL this skill exists to catch
A note proposes: `related: ["[[frw-stacked-leverage]]"]` with the prose justification
"this framework is distinct from stacked leverage, which also concerns combining
leverage." That sentence is *shaped* like a justification but names no mechanism — being
"distinct from" something is a disambiguation, not a dependency, and "also concerns
leverage" is same-topic reasoning in causal clothing. Verdict:
`FAIL relational-validity: edge to [[frw-stacked-leverage]] justified only as "distinct
from X, also concerns leverage" — no temporal/logical/causal/contradiction mechanism.
Drop the edge; note proceeds without it.` This exact defect class appeared 6× in one real
batch (see commit 84a7cf5's message: "edges justified only by contrast rather than a
causal mechanism").

## DONE CHECK (verify before presenting)
- Every note has a verdict; every rubric was scored for every note.
- Every FAIL names exactly one rubric and quotes/names its evidence.
- The omission searches are listed by name in the output.
- No finding invokes a standard that isn't in the spec or AGENTS.md (pedantic failure is
  a Judge defect — if you can't cite the rubric, delete the finding).

## Forbidden behaviors
- Judging notes you drafted in this context (refuse per above).
- Rewriting or fixing any note — you flag, the fix pass fixes.
- Passing a note because its intent is clear despite a rubric violation, or failing one
  on style preferences no rubric names.
- Judging from memory of the rubrics instead of re-reading them this session.
