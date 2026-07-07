# Life-Execution Skills

Portable playbooks that make any AI model — in any tool, any chat — execute Kuhoo's
highest-vision work the way a frontier model would. Written by Claude Fable 5 (2026-07) as
a distillation of its own implicit behavior, for use by cheaper/weaker models.

These are **not** POS vault canonical notes. They are operating instructions for AI
assistants. They live in this repo for the same reason everything else does: open format,
git-versioned, accessible from anywhere, zero vendor lock-in.

## How to use from ANY tool
1. Paste (or attach, or point the tool at) **`_preamble.md` + the one skill file** into
   any AI chat: ChatGPT, Gemini, Claude.ai, a local model — anything that reads text.
2. Then state your request. The skill file is the system prompt; the preamble is the brain.
3. In Claude Code, this repo also exposes them as slash commands via `.claude/skills/`.

The preamble is mandatory. A skill without the preamble loses the blind-spot checks and
the shipping bias, which are the whole point.

## The suite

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

## Maintenance rules
- Skills version through git like everything else; edit rather than fork, and let history
  hold the old versions.
- When a skill misfires (a model following it produced something wrong), fix the
  instruction that allowed it — the skill is the bug, not the model.
- `financial-floor.md` parameters are owner-edited only, ideally in a calm session not
  attached to any specific deal.
- `deal-log.md` is append-only.
