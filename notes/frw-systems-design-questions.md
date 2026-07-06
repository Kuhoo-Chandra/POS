---
id: frw-systems-design-questions
type: Framework
domain: frameworks
status: active
confidence: medium
created: 2026-07-07
updated: 2026-07-07
version: 1
source: "sources/Personal Ventures & Thought-Process.txt, section 7 'Systems-design questions' (lines 242-249), endorsed 2026-07"
related: ["[[idn-allocator-shift-r2]]"]
depends_on: []
tags: [product-design, systems, decision-support]
---

# The systems-design checklist: five questions for shaping a product or system rather than executing a task

## Purpose
This framework extracts a reusable set of design questions as its own portable claim, distinct from the allocator-mindset checklist in [[frw-allocator-mindset-questions]], which governs where attention goes rather than how a specific system should be shaped once attention lands on it.

## Summary
Shaping a product or system, rather than just building a piece of it, can be run through five questions: how should this evolve, what metrics matter, how should this be positioned, how should information flow through it, and how do the pieces reinforce each other.

## Core Content
These five questions mark a distinct mode from execution questions like "how do I build this component": they treat the system as the unit of design rather than the task as the unit of work, and each targets a different systemic failure — without "what metrics matter," a system optimizes for whatever happens to be measured by default; without "how should information flow," pieces get built correctly in isolation but fail to compose. Asking these five before or during a build is what distinguishes designing a system from executing inside one that someone else already designed.

## Questions this note answers
- What questions distinguish system-level design thinking from task-level execution thinking?
- How is this checklist different from the allocator-mindset checklist?
- What happens to a build when these questions are skipped?
