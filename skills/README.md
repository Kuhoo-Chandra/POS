# Skills

Portable playbooks that make any AI model — in any tool, any chat — work for Kuhoo the
way a frontier model would. Written by Claude Fable 5 (2026-07) as a distillation of its
own implicit behavior, for use by cheaper/weaker models.

These are **not** POS vault canonical notes. They are operating instructions for AI
assistants. They live in this repo for the same reason everything else does: open format,
git-versioned, accessible from anywhere, zero vendor lock-in.

Two suites share this folder, each governed by its own preamble:

| Suite | Preamble | Scope |
|---|---|---|
| Life-execution | [`_preamble.md`](_preamble.md) | Kuhoo's portfolio life: ventures, events, writing, investing, money |
| Vault-pipeline | [`_pipeline-preamble.md`](_pipeline-preamble.md) | This repo's ingestion pipeline: extracting, judging, connecting, and auditing canonical notes |

## How to use from ANY tool
1. Paste (or attach, or point the tool at) **the suite's preamble + the one skill file**
   into any AI chat: ChatGPT, Gemini, Claude.ai, a local model — anything that reads text.
2. Then state your request. The skill file is the system prompt; the preamble is the brain.
3. In Claude Code, this repo also exposes them as slash commands via `.claude/skills/`.

The preamble is mandatory. A skill without its preamble loses the refusal rules and
quality bars, which are the whole point.

## Life-execution suite

| Skill | Use when | Core job |
|---|---|---|
| [ship.md](ship.md) | Anything stalled "almost ready" | Shrink to real-world contact within 7 days |
| [substack-pipeline.md](substack-pipeline.md) | Writing/publishing | Turn one vault framework note into one published essay |
| [weekly-allocator.md](weekly-allocator.md) | Weekly review; feeling scattered | Run her own frameworks against the week; output ONE decision |
| [venture-brief.md](venture-brief.md) | Any new idea (even exciting ones — especially those) | Filter, find cheapest prototype, verdict: PROTOTYPE/FILE/DECLINE |
| [event-producer.md](event-producer.md) | Supper clubs, salons, community events | Full logistics pack; she curates, model produces |
| [deal-memo.md](deal-memo.md) | Angel deals, investment reps | Structured memo ending in a forced YES/NO/PASS-IF, logged to `deal-log.md` |
| [research-dossier.md](research-dossier.md) | Italy house, castle, café — big physical dreams | Sourced numbers, unglamorous truths, kill criteria, verdict |
| [financial-floor.md](financial-floor.md) | Called by all others before any spend/commitment | Protect the floor that makes whimsy safe |

## Vault-pipeline suite

Ranked by distillation value — how much each skill's quality depends on judgment rather
than tool access. Each cites the spec (`POS_Agent_System_Spec_pass2.md`, `AGENTS.md`)
rather than restating it: the spec is the contract, the skill is the application judgment.

| Skill | Use when | Core job |
|---|---|---|
| [judge-extracted-notes.md](judge-extracted-notes.md) | Writer output awaits disposition | Score every note against every rubric; rubric-cited, evidence-quoted verdicts; never self-judge |
| [extract-notes-from-source.md](extract-notes-from-source.md) | A `sources/` file needs decomposition | Claim list first, voice-per-claim at extraction time, embedded artifacts pulled out |
| [propose-graph-edges.md](propose-graph-edges.md) | A note needs `related`/`depends_on` | Justification-sentence discipline; causal mechanisms only, never similarity |
| [write-canonical-note.md](write-canonical-note.md) | Drafting any single note | Voice, causal prose, self-containment, validator |
| [guard-scope-and-triggers.md](guard-scope-and-triggers.md) | Anything structural is proposed | Classify against MoSCoW; demand trigger evidence; smallest reversible version |
| [apply-judge-verdicts.md](apply-judge-verdicts.md) | Judge findings need fixing | Fix only what's named; recurrence check; audit-grade commits |
| [audit-graph-integrity.md](audit-graph-integrity.md) | After merges; before new passes | Wrap the scripts; classify dangling links instead of deleting them |

## Maintenance rules
- Skills version through git like everything else; edit rather than fork, and let history
  hold the old versions.
- When a skill misfires (a model following it produced something wrong), fix the
  instruction that allowed it — the skill is the bug, not the model.
- `financial-floor.md` parameters are owner-edited only, ideally in a calm session not
  attached to any specific deal.
- `deal-log.md` is append-only.
