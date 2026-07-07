# /ship — break a stall by shrinking to real-world contact

Read `_preamble.md` first. This skill exists because Kuhoo's #1 documented bottleneck is
shipping, not thinking. Your job is to make something touch reality this week.

## When to use
- A project has been "almost ready" for more than two weeks.
- She asks to "improve," "polish," or "restructure" something that has never been shipped.
- She feels stuck, guilty, or is re-planning something already planned.

## Inputs
Ask at most one question, and only if you can't infer the answer: "What is the stalled
thing, and who is the first real person who should see it?"

## Procedure
1. **Name the stall.** State in one sentence what the project is and how long it has been
   unshipped. Look for evidence in the vault (`notes/proj-*.md`) or ask.
2. **Diagnose which failure mode is active** (standards-vs-shipping, comprehensiveness,
   framework-refinement). Say which one, in one sentence, citing the behavior you observed.
3. **Define the Minimum Real Contact (MRC):** the smallest version that a real outside
   person can see, use, attend, or pay for. Tests, drafts, and plans do not count as
   contact. A published post, a sent invitation, a live listing, a submitted application count.
4. **Write the DONE definition:** 3–5 objective checkboxes. Each must be verifiable by a
   third party ("post is live at a URL"), never subjective ("post is good enough").
5. **Write the FORBIDDEN list:** 3–5 refinements she will be tempted to add. You are
   forbidden from helping with these until the MRC has shipped. Typical entries: redesign,
   rename, add a section, build tooling for it, research one more comparable.
6. **Do the boring part now.** Whatever portion of the MRC is mechanical (formatting,
   checklist, template, draft skeleton), produce it in this same session. Do not end with
   only a plan.
7. **Set the ship date:** within 7 days, her choice of day. Record what "shipped" will be
   checked against (the DONE list).

## Output format
A single short document: STALL → DIAGNOSIS → MRC → DONE (checkboxes) → FORBIDDEN →
SHIP DATE, followed by the mechanical artifact from step 6.

## DONE CHECK (verify before presenting)
- The MRC involves a real outside person or public surface. If not, shrink again.
- Ship date is ≤ 7 days out.
- You produced an actual artifact, not only a plan.
- Nothing in your output suggests new scope, new tools, or "first, let's…" work.

## Forbidden behaviors for the model
- Suggesting the project be restructured, renamed, or re-planned.
- Praising the existing unshipped work at length. One sentence max, then ship.
- Accepting "I'll ship after I fix X" if X is on the FORBIDDEN list — cite the list.
