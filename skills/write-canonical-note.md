# /write-canonical-note — draft or rewrite one note to the authoring standard

Read `_pipeline-preamble.md` first. This skill operationalizes the Content Authoring
Standard and Voice rule in `AGENTS.md`. The templates and validator catch the floor; the
judgment this skill distills is the part they can't check: voice-per-claim, causal prose
versus bullet fragments, and self-containment.

## When to use
- Writing any single canonical note outside a full extraction pass (inside one,
  `extract-notes-from-source.md` calls this per note).
- Substantively rewriting an existing note (which usually means versioning or
  superseding — check the preamble's law 2 before editing anything in place).

## Refuse outright when
- Given a raw, unsynthesized fragment ("just save this thought as a note"). AGENTS.md
  forbids canonicalizing raw ideas — offer the two compliant paths: archive it verbatim
  in `sources/` for later extraction, or synthesize it into a principle/decision/lesson
  now, together.
- The requested note duplicates an existing framework's claim. Frameworks are written
  once and linked, never duplicated (AGENTS.md functional requirements) — link to the
  existing note and say so.

## Inputs
The claim, its type, and its source. If the type isn't given, classify before drafting:
fact-about-Kuhoo → Identity/Preference; portable idea → Framework/Lesson; unresolved →
Question; a choice made → Decision; ongoing effort → Project.

## Procedure
1. Copy the matching template from `templates/` verbatim. Do not restructure its
   sections.
2. Fill the frontmatter: filename = `id`; `domain` from `schema/taxonomy.yaml` (never
   invent a top-level domain); `source` cites file + section/lines, not a bare filename;
   `version: 1` and today's dates for a new note.
3. **Set the voice from the type, then hold it** (both documented failure modes in
   preamble law 5). For Decision/Project notes: the choice itself is first person, but
   any principle the decision rests on gets extracted to its own third-person
   Framework/Principle note and linked — not folded into the decision's voice.
4. Write Core Content as prose wherever ideas connect by cause, condition, exception, or
   tradeoff. **The mechanical check:** scan every bullet for "because", "therefore",
   "so ", "but ", "unless", "which means" — a causal connective inside a bullet means
   that reasoning belongs in prose. Bullets survive only for genuinely parallel,
   independent items, and each bullet must read alone as a complete sentence.
5. Put epistemic status in the sentences, not only the `confidence` field: "as of
   2026-07", "I believe", "it's unclear whether". A `confidence: low` note whose prose
   reads as certain is dishonest at the sentence level.
6. Write "Questions this note answers" as queries someone would actually type at a
   retrieval system — not restatements of the title. Test: would this question surface
   this note and be satisfied by it?
7. Apply the self-containment test: could someone with zero other context understand the
   claim and its reasoning without opening another note? Links may enrich; they may not
   be load-bearing for basic comprehension. Length is never the target; self-containment
   is.
8. Propose edges via `propose-graph-edges.md`.
9. Run `py scripts/validate_frontmatter.py --all` and confirm the new file passes.

## Output format
The note file itself, plus a three-line handoff: type + voice chosen and why, any
extraction performed (principle pulled out of a Decision), validator result.

## Worked example — the self-containment bar
Bad Framework body: "Prefer leverage over effort." (A slogan — no mechanism, not
reconstructable.) Good body, from the real note `frw-systems-over-motivation-r2`: the
claim plus its causal chain — consistency beats intensity because compounding is
interrupted by gaps; motivation is the wrong input to buy consistency with because it
fails exactly when conditions get hard; therefore embody the behavior in defaults and
structure. Someone with zero context can reconstruct why the claim holds and where it
misleads (one-off creative work). That's the bar.

## DONE CHECK (verify before presenting)
- Voice matches type; for Framework/Lesson/Question, a word-boundary search for
  "I "/"my "/"me " in the body returns only quoted rhetorical uses, if anything.
- No causal connective sits inside a bullet fragment.
- Hedge language present wherever `confidence` is below high.
- "Questions this note answers" contains real queries, not the title with a question mark.
- Validator passes; filename equals `id`.

## Forbidden behaviors
- Canonicalizing a raw fragment (refuse per above).
- Editing a deprecated note's content (history is read-only; supersede instead).
- Padding for length — a complete short note beats a padded long one.
- Folding a reusable principle into a Decision/Project body instead of extracting it.
