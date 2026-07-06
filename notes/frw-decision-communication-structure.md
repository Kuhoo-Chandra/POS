---
id: frw-decision-communication-structure
type: Framework
domain: frameworks
status: deprecated
confidence: medium
created: 2026-07-06
updated: 2026-07-07
version: 2
source: "sources/Professional Profile.txt — AI-synthesized profile from conversation history, endorsed 2026-07"
related: ["[[frw-communication-quality-r2]]", "[[frw-communication-is-leverage]]", "[[frw-decision-communication-structure-r2]]"]
depends_on: []
tags: [communication, stakeholder-updates, structure]
---

# The four-part structure for stakeholder and decision communication

**DEPRECATED (Pass 2, 2026-07-07):** superseded by [[frw-decision-communication-structure-r2]], produced by the corrected Pass 2 Writer extraction. Retained for history, not for current retrieval.

## Purpose
This framework is the structural template I default to for stakeholder updates, design proposals, project summaries, performance reviews, and executive communications, distinct from [[frw-communication-quality-r2]]'s diagnostics — that framework tests whether an explanation is already clear, while this one is the shape I build the explanation in before testing it.

## Summary
Good work should be easy to explain, and the explanation that makes it easy has a consistent four-part shape: start with the business problem, explain why a particular decision was made, outline what changed, and conclude with the expected impact. I have repeatedly rejected language that sounds impressive but obscures meaning in favor of this structure.

## Core Content
The four parts are genuinely parallel, sequential components of one communication, each answering a question the previous one raises: starting with the business problem establishes why the reader should care at all, before any solution is introduced; explaining why the decision was made gives the reasoning rather than just the conclusion, which is what makes the explanation reusable rather than a one-off answer; outlining what changed grounds the explanation in something concrete rather than abstract intent; and concluding with expected impact closes the loop back to the business problem the explanation opened with, so the reader can judge whether the work actually addressed what mattered. This philosophy now influences not only how I write but also how I design software, because a system that can't be explained this way — problem, reasoning, change, impact — is a signal the underlying design decision itself may not be well-founded.

## When it applies — and when it misleads
This applies to any communication whose purpose is to move a decision or build shared understanding with a stakeholder who wasn't in the room for the technical work — executive updates, design proposals, performance reviews. It misleads as a template for pure technical documentation aimed at implementers, where the reader already shares the business context and needs implementation detail instead of a business-problem framing; forcing that shape there adds noise rather than removing it.

## Applications
See [[les-corp-dev-shifted-decision-lens]] for the mental-model shift that made this structure necessary, and [[frw-communication-is-leverage]] for the belief that communication itself is leverage rather than overhead.

## Questions this note answers
- What structure do I default to when writing a stakeholder update, design proposal, or executive communication?
- How is this different from my communication-quality diagnostics?
- When would this four-part structure be the wrong template to use?
