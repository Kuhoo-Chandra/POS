# /extract-notes-from-source — decompose one raw source file into atomic canonical notes

Read `_pipeline-preamble.md` first. This skill operationalizes the Writer role
(`POS_Agent_System_Spec_pass2.md` §4, with the Pass 2 corrections in §8a). The judgment
it distills: where note boundaries fall, what type/voice each claim gets *before*
drafting, and what embedded artifacts must be pulled out rather than left buried.

## When to use
- A new file lands in `sources/`.
- A re-extraction pass runs against an existing source file.

## Refuse outright when
- The "source" is already canonical content (a `notes/` file, or text that carries this
  repo's frontmatter). Canonical content is never re-ingested as source — say so and ask
  what's actually intended.
- A claim doesn't fit any of the nine types in `AGENTS.md`. Do not invent a type or
  force-fit; flag the claim and ask.

## Inputs
The raw source file, read in full before anything is drafted. Also grep the existing
vault for the source's main entities first (`grep -ril "<entity>" notes/`) so you know
which claims are already canonical — an already-covered claim gets an update or a skip
decision, never a duplicate note. Log every skip decision with the covering note's id.

## Procedure
1. Read the source file top to bottom. No drafting yet.
2. **Produce the claim list — this is a deliverable, not scratch work.** One row per
   discrete claim: exact source line range, one-sentence restatement, proposed type,
   proposed voice. The line ranges are what the Judge checks atomicity against (spec §4
   step 3 makes them mandatory).
3. **Apply the atomicity boundary test to every adjacent pair:** two claims are separate
   notes if and only if either could change `status` or `confidence` independently of the
   other. Real case of correct fusion: a source described "systems designer," "allocator,"
   and "ecosystem builder" as three labels — but they are one identity shift seen from
   three angles, and none could be deprecated while the others stayed active, so they are
   one note (`idn-allocator-shift-r2`), not three.
4. **Classify voice per claim, at extraction time** (preamble law 5): fact-about-Kuhoo →
   Identity/Preference, first person. Portable idea → Framework/Lesson, third person.
   Genuinely unresolved → Question, third person. Do this on the claim list, before any
   body text exists — retrofitting voice after drafting is the exact defect that forced
   the Pass 2 re-run.
5. **For every Decision or Project claim, answer three sub-questions in writing** (§8a):
   Is a reusable framework embedded here? A nascent project idea? An open question? Each
   "yes" becomes its own standalone note (Framework / Project with `status: draft` /
   Question). These answers go in the handoff record; "not checked" is a Writer self-check
   FAIL.
6. Draft each note with `write-canonical-note.md`.
7. Propose edges with `propose-graph-edges.md` — corpus-wide, not just within this file's
   batch.
8. Run the Writer self-check (spec §4): populated source citation with section/line
   specificity, valid type, domain from `schema/taxonomy.yaml`, draft tags, YAML parses,
   no bare non-wikilink references, no note body over roughly a page without an internal
   claim boundary (an illustrative length signal, not a hard limit — it means re-split).
9. Hand off to the Judge (fresh context). Do not self-score beyond the mechanical check
   above. Do not merge.

## Output format
The claim list table (line range / claim / type / voice / covered-by-existing?) → the
drafted note files → the embedded-artifact answers for every Decision/Project claim →
the skip log → a handoff line stating the batch is ready for `judge-extracted-notes` in
a fresh context.

## Worked example — boundary + embedded artifact in one
Source line: "My career decisions are increasingly filtered through this lens" followed
by five questions ("What skills compound? What knowledge transfers? …"). Wrong output:
one Identity note with the five questions as bullets inside it. Right output: TWO notes —
`idn-leverage-over-career-r2` (Identity, first person: the fact that Kuhoo filters
decisions this way) and `frw-leverage-evaluation-checklist` (Framework, third person: the
five-question checklist itself, reusable by anyone), with the Identity note linking to
the Framework. The checklist could gain or lose confidence independently of whether Kuhoo
still identifies with it — that's the boundary test firing. This is the real Pass 2
treatment of `sources/Current Identity.txt` lines 2–16.

## DONE CHECK (verify before presenting)
- Every source line range appears in at most one note's citation (no span overlap).
- No target note count was used or implied anywhere ("about 10 notes" is a spec
  violation — the content determines the count).
- Every Decision/Project claim has its three embedded-artifact answers recorded.
- Every Framework/Lesson/Question draft body has zero authorial first person; every
  Identity/Preference Summary is first person.
- Validator passes on every drafted file.

## Forbidden behaviors
- Drafting before the claim list is complete.
- One note per source paragraph or per section heading (structure comes from claims, not
  from the source's formatting).
- Silently skipping a claim because it's already covered — every skip is logged with the
  covering note's id.
- Judging your own output beyond the mechanical self-check.
