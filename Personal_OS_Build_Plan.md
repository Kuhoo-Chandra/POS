# Personal Operating System — Build Plan
*A technical build plan, written in PM/tech-spec format*

---

## 0. Framing

This is a **1-user, 1-stakeholder product**. That changes the rules:
- No alignment overhead — you are PM, eng, and the only customer.
- The main risk isn't scope creep from stakeholders — it's **scope creep from yourself** (over-engineering the retrieval/agent layer before you have enough canonical notes to retrieve). Guard against this explicitly.
- Treat it like any real product: **problem statement → MVP → phased roadmap → backlog → tech stack decision matrix**.

---

## 1. Problem Statement

**Job to be Done:** *"When I need to recall or reason about something I've already thought through — a decision, a framework, a lesson — I want to retrieve it with full context and confidence, without re-deriving it or relying on memory."*

**North Star Metric:** % of past decisions/frameworks that are retrievable with full context in under 30 seconds.
**Secondary metrics (leading indicators):**
- Weekly capture→canonical conversion rate (raw notes processed into permanent knowledge)
- Orphan-note rate (canonical notes with zero relationships) — should trend to 0
- Time-to-context for a cold restart on a dormant project

---

## 2. MVP Definition (Walking Skeleton)

The MVP is **not** the AI agent. The MVP is: *can I create a note, classify it with metadata, link it to another note, and retrieve it — end to end — with zero proprietary lock-in.*

**MoSCoW for v0.1:**
| Priority | Item |
|---|---|
| Must | Metadata schema (frontmatter fields finalized) |
| Must | Git repo + private GitHub remote |
| Must | Obsidian vault pointed at repo |
| Must | Note templates covering each structural type defined in the taxonomy (illustrative count — the constraint is coverage, not a specific number) |
| Must | Category taxonomy (life domains) defined |
| Should | Dataview plugin installed + 2 working queries |
| Should | Pre-commit schema validation script |
| Could | Mobile capture path (Working Copy / Obsidian mobile) |
| Won't (yet) | Vector DB, embeddings, MCP server, agent layer |

**Definition of Done for v0.1:** You can create a note from a template, it appears correctly in graph view, it's queryable via Dataview by domain/type/status, and it's version-controlled in Git — all without needing any AI in the loop.

This matters because it de-risks the expensive layers (retrieval, agent) — you don't build a RAG pipeline against an empty or badly-schema'd vault. That's a classic build-order mistake: people reach for the vector DB before they have anything worth vectorizing.

---

## 3. Tech Stack — Decision Matrix (Build vs Buy)

| Layer | Decision | Chosen | Rejected alternatives | Rationale |
|---|---|---|---|---|
| Storage | Buy (open standard) | Markdown + YAML frontmatter | Proprietary DB, Notion | Zero lock-in, human+machine readable, greppable |
| Authoring | Buy | Obsidian | Notion, Roam, Logseq | Local-first, plugin ecosystem, files stay yours if you ever quit the app |
| Graph/Query | Buy (plugin) | Dataview | Manual index files | Turns frontmatter into a live queryable DB with zero extra infra |
| Version control | Build (standard tooling) | Git | Obsidian's built-in history | Full diff/branch/rollback; industry-standard, future-proof |
| Remote | Buy | Private GitHub repo | Self-hosted Gitea | Free, reliable, zero maintenance |
| Sync (device independence) | **Spike required** | TBD: Git+mobile client vs Obsidian Sync | — | Trade-off: Obsidian Sync = zero friction but paid + proprietary; Git-based mobile (Working Copy on iOS) = free + open but more friction. Time-box a 1-week trial of each. |
| Retrieval (v0.1–v1) | Build | Dataview queries + full-text search | Vector DB (premature) | At personal scale (hundreds–low thousands of notes), metadata filtering + full-text search outperforms embeddings on cost/complexity. Don't build retrieval infra ahead of retrieval need. |
| Retrieval (v2+, once scale demands it) | **Spike required** | TBD: local embeddings (Ollama + Chroma/LanceDB) vs hosted (Voyage AI, which Anthropic has an embeddings relationship with) | Pinecone (adds a hard external dependency) | Local-first preserves the "no dependency" principle; only move to hosted if retrieval quality demonstrably requires it |
| Agent/reasoning layer | Build (thin) | MCP server exposing the vault as tools (`search_notes`, `get_note`, `list_related`) → connected to Claude | Custom RAG app from scratch | MCP is the standardized, future-compatible way to expose your data to *any* LLM, not just one vendor — matches your "vendor independent" design philosophy directly |

**Key principle governing every "Buy" above:** the underlying data (markdown files in a git repo) is portable regardless of which tool sits on top. You can delete Obsidian tomorrow and lose nothing. That's the actual dependency test — not "is this free" but "if this tool disappeared, does my data survive intact."

---

## 4. Metadata Schema (the actual API contract for every note)

This is the piece that makes the system AI-indexable and relational — not folders.

```yaml
---
id: dec-2026-07-05-precompute-queue-design       # stable, human-readable, never reused
type: Decision                                    # Identity | Decision | Framework | Project | Lesson | Preference | Person | Reference
domain: career.sae-hub                            # dot-namespaced life domain, see taxonomy below
status: active                                    # draft | active | archived | deprecated
confidence: high                                  # low | medium | high
created: 2026-07-05
updated: 2026-07-05
version: 1
source: "conversation with Claude, precompute pipeline redesign"
related: ["[[proj-sae-hub]]", "[[frw-single-writer-invariant]]"]   # wikilink syntax — see note below
depends_on: ["[[dec-2026-06-mvp-scope]]"]                           # wikilink syntax — see note below
tags: [architecture, queueing]
---
```

**Schema rule, locked in now to avoid retrofitting later:** `related`/`depends_on` values must use `[[wikilink]]` syntax, not bare ID strings. Bare strings are still Dataview-queryable, but only wikilinks register in Obsidian's native Graph view and backlinks panel. There's no trade-off to taking the wikilink form — it gives both capabilities for the same cost, so it's the only form Fable should ever write.

- `related` / `depends_on` are the **graph edges** — this is what makes it relational instead of a folder tree.
- `depended_on_by` is deliberately *not* a field you maintain by hand — generate it via a Dataview inverse query (`related` fields pointing at this note's `id`). Manually-maintained back-references rot; derived ones don't.
- Folder structure becomes cosmetic. You can put everything in one flat `/notes/` directory if you want — `domain` and `type` carry the actual organization. This satisfies design principle #4 (metadata-driven, not folder-driven) exactly as you specified it.

---

## 5. Category Taxonomy (life domains — the second axis, orthogonal to `type`)

Two independent axes, kept MECE:

**Axis 1 — `type`** (structural kind of knowledge): Identity, Decision, Framework, Project, Lesson, Preference, Person, Reference
**Axis 2 — `domain`** (life category, dot-namespaced so it nests):

- `identity` — values, cognitive style, writing voice
- `career.*` — e.g. `career.sae-hub`, `career.ldp-rotation`, `career.corp-dev-track`
- `finance` — investing frameworks, tax filings, mental models on capital structure
- `health`
- `relationships`
- `philosophy` — worldview, epistemics
- `learning` — skills you're building, credentials
- `frameworks` — cross-cutting mental models that don't belong to one domain (e.g. MECE, Pyramid Principle, Bayesian priors — these get referenced *from* multiple domains rather than duplicated)

Because `frameworks` and `decisions` are cross-cutting `type`s rather than domains, a single mental model (say, MECE) lives in exactly one note and gets `related`-linked from every domain that uses it — atomicity (design principle #10) preserved, no duplication.

---

## 6. Roadmap (Now / Next / Later)

### Now — Phase 0: Foundation (1–2 weeks)
- Finalize schema above, set up vault + git + GitHub remote
- Build 5 templates (Templater plugin enforces schema on note creation)
- Migrate 10–15 seed notes across domains to validate the schema holds up under real content
- **Acceptance criteria (illustrative shape, not a target count):** the seed batch has at least a small number of schema-valid notes with real cross-links between them and zero orphans — the actual constraint is "schema-valid and relationally connected," not any specific note or link count.

### Next — Phase 1–2: Capture Discipline + Relational Integrity (ongoing, 4–6 weeks)
- Stand up a `/inbox/` capture zone (type: Capture, explicitly out-of-scope for canonical per your own System Boundaries section)
- Weekly synthesis ritual: promote inbox → canonical (treat this like a **PR review** — draft on a branch, review before merging to main, exactly mirroring your Git version layer)
- Write a pre-commit hook that rejects commits with malformed frontmatter
- **Acceptance criteria:** capture→canonical weekly conversion rate tracked; 0% schema-invalid notes reach main branch

### Later — Phase 3: Retrieval Spike (time-boxed, 1 week)
- Only trigger this phase once note count or "I couldn't find it" incidents justify it — don't pull it forward
- Build a small indexing script, test retrieval against 10 known queries, compare Dataview-only vs embedding-augmented
- **Acceptance criteria:** embedding approach beats Dataview-only on recall for at least 7/10 test queries, or you don't adopt it

### Later — Phase 4: Agent/Reasoning Layer
- Stand up an MCP server exposing the vault (search/get/list-related tools)
- Connect via Claude Code or Claude Desktop (both already do local file + git + MCP natively — this is the natural home for it rather than a custom app)
- Test on real reasoning tasks: "what have I already decided about X, and why" — answer must cite source note IDs
- **Acceptance criteria:** agent answers are traceable to specific note IDs 100% of the time (this is your Explainability NFR from the original spec, made testable)

---

## 7. Backlog (Epics)

1. **EPIC — Schema & Templates** (Phase 0)
2. **EPIC — Taxonomy & Seed Migration** (Phase 0)
3. **EPIC — Capture Ritual & Validation Tooling** (Phase 1–2)
4. **EPIC — Relational Integrity (backlinks, orphan detection)** (Phase 2)
5. **EPIC — Retrieval Spike** (Phase 3, gated by trigger condition, not calendar date)
6. **EPIC — MCP Agent Layer** (Phase 4)

Each epic should get its own note (`type: Project`) once you start — dogfooding the system to build the system.

---

## 8. Device & Access Architecture (NFR: Device Independence)

This graduated from a preference to a **hard constraint** once scoped: the system cannot depend on employer-owned hardware. That's a legitimate NFR — if you change jobs or lose laptop access, your Personal OS should not go with it. It also changes the Must/Won't split from Section 2: **AI/LLM access (Claude, Fable, or anything else) moves from "nice to have now" to explicitly Later-horizon.** That's a simplification, not a loss — it means v0.1 has zero AI runtime dependency at all, which is exactly in line with the "data survives if AI disappears" principle from your own design philosophy.

**Reference architecture:**

| Layer | Tool | Notes |
|---|---|---|
| Canonical + remote | Private GitHub repo | Source of truth, backup, version history — device-agnostic by design |
| Desktop client (personal hardware only) | Obsidian desktop + Git CLI or the Obsidian Git community plugin | Auto commit/pull/push on a schedule or on close |
| Mobile — iOS | Obsidian mobile + Working Copy (git client), using Working Copy's shared-folder integration | Edit in Obsidian, commit/push from Working Copy |
| Mobile — Android | Fewer mature git+Obsidian pairings; either Termux+git (more manual) or fall back to Obsidian Sync/Syncthing as a convenience layer, with periodic git snapshots taken from desktop | **Flag as a Phase 0 spike** if Android is your primary phone — don't assume the iOS path transfers |
| Fallback if git-on-mobile friction is too high | Obsidian Sync (paid, proprietary) as a sync convenience layer *on top of* the same markdown files | Not mutually exclusive with GitHub — GitHub stays canonical either way |

**Key distinction to hold onto:** Claude/Fable is a **build-time and optional-retrieval-time tool**, never a runtime dependency for reading or writing your own knowledge. The system must work with Obsidian + Git alone, with or without any AI in the loop. This is the same canonical-vs-derived separation from the design philosophy, just applied to the access layer instead of the knowledge layer.

---

## 9. Execution: Getting Fable to Actually Build This

**The mechanism, precisely:** Claude Code, running on your personal machine (not the work laptop — this is where the device-independence NFR actually bites), with the model set to Fable 5. Fable is the right model for this specific build because it's built for exactly this shape of task: long-running, asynchronous execution across multi-stage work, planning across stages, delegating to sub-agents, and checking its own work with minimal oversight — as opposed to a single one-shot prompt.

**Step-by-step:**
1. Install Claude Code on personal hardware. Init a fresh git repo there, add the GitHub remote.
2. Drop a brief into the repo root (see `AGENTS.md`, provided as a companion file) — this is what Fable reads at the start of every session so scope doesn't drift across sessions.
3. In Claude Code, set the model to Fable 5 (`claude-fable-5`) for this build.
4. Run **Phase 0 as one sprint**: ask Fable to scaffold the folder structure, one note template per structural type, the YAML schema enforcement, and the pre-commit validation script — committed to a feature branch, not `main`.
5. **You review the branch before merge.** This is the actual data-quality gate — not a 4th QA agent, a human PR review, exactly like your Git version layer already implies. Fable checking its own work is a first pass, not a replacement for this.
6. Repeat per phase/epic from the roadmap in Section 6 — each phase is a sprint Fable executes, checkpointed by commits, gated by your review before merge.

**Definition of Done for the build itself:** every phase's acceptance criteria (Section 6) is met *and* verifiable by the validation script without your needing to manually inspect frontmatter — if you're still eyeballing YAML by hand at Phase 2, the tooling isn't done yet.

---

## 11. Layer Responsibilities — What Each Tool Actually Does

Worth stating explicitly, because it's an easy thing to blur: **GitHub has no concept of notes, frontmatter, or relationships.** It stores text files and version history — nothing more. The relational graph has only ever been rendered/parsed by the *client* — Obsidian's Graph view and the Dataview plugin, which read the `related`/`depends_on` fields as structured data. GitHub is the canonical + remote layer only.

**Obsidian has no official web app**, by deliberate local-first design choice — the same philosophy this whole system is built on, applied to their product instead of yours. Don't treat browser-from-anywhere access as blocked; treat it as explicitly out of scope for v0.1, same reasoning as the AI layer. If it's ever needed: **Quartz** (static site generator for Obsidian-style vaults, deploys free via GitHub Pages, reads the same repo) is the zero-maintenance option, worth a spike *after* the data underneath is trustworthy — not before.

---

## 12. Relationship Model: Authored (Tier 1) vs. Inferred (Tier 2)

Two tiers, not a migration from one to the other:

| Tier | Mechanism | Precision/Recall | Role |
|---|---|---|---|
| Tier 1 — Authored graph | Typed edges (`related`, `depends_on`) proposed by Fable during the linking stage, confirmed by human before merge | High precision, low volume | What the AI reasoning layer trusts for "why" questions |
| Tier 2 — Inferred/similarity graph | Embedding similarity (Phase 3, gated behind its own acceptance criteria) | High recall, lower precision, higher volume | Discovery surface only ("what else touches this") — never treated as a dependency claim |

Conflating these tiers violates the Accuracy NFR (no speculation presented as fact) — semantic similarity is not a causal or dependency claim. Manual effort reduces over time not by automating away human review, but by the human's role shifting from *authoring* relationships to *approving proposed* ones — a flywheel where proposal quality improves as the corpus of correctly-typed precedent grows.

---

**Clarification on sequencing:** Tier 2 (embeddings) *augments* Tier 1, it never redesigns or replaces it — this is a phased rollout, not a migration. Authored edges stay authoritative permanently; Fable should never overwrite a Tier 1 edge with a Tier 2 similarity result.

## 12a. Correcting the Requirement: Cloud + Queryable, Not Necessarily Visual

The relationship graph is already graph-based and already cloud-resident the moment it's committed to GitHub — a graph is a data model (typed nodes + typed edges), not a rendering. The actual gap is narrower and more specific than "no browser access": **the only thing that can currently traverse the graph is Dataview, which only runs inside Obsidian, on a device with the vault open.** That's an app-independence problem, a sibling of the device-independence NFR already in Section 8.

**Now (Phase 0–1 deliverable, not deferred):** a small, stateless query script that reads the GitHub repo directly (via the GitHub API or a clone), parses the YAML relationships, and answers traversal queries on demand. Zero new infrastructure, callable from anywhere with GitHub access. Eventually wrappable as a tool Fable/Claude can call via the GitHub connector.

**Later, trigger-gated:** escalate to **Neo4j Aura** (free tier) only once re-parsing everything per query is actually too slow, or graph algorithms (path-finding, centrality) are genuinely needed — synced from GitHub via a GitHub Action on push, queried via Cypher from anywhere.

**Already solved, no extra work:** "improve/change them later" — every edit to a relationship field is a git commit, so the relationship graph's evolution is versioned automatically. This is the Evolution requirement from Section 1, satisfied by the Version layer already in place.

## 12b. If a Visual Rendering Is Also Wanted Later (separate from the above)

| Tool | Role | Trade-off |
|---|---|---|
| Quartz | Static site, interactive graph, free via GitHub Pages, reads canonical repo as-is | Read-only; recommended first move |
| Neo4j Aura (Free) + Bloom/Browser | Real graph DB, Cypher traversal (path-finding, N-hop queries) | Needs an ETL script; only escalate here once Dataview's query power genuinely runs out |
| Kumu.io | Lightweight web-based relationship mapping for human/stakeholder-facing views | Presentation only, not a query engine |
| github.dev | Zero-install browser access to the raw repo (not graph-specific) | Best fallback if mobile git gets painful — no server to maintain |

Rejected as full Obsidian replacements (named for completeness): Roam Research and Tana (cloud-hosted, proprietary, subscription — data leaves your control by default); Logseq is a genuine browser-native option (File System Access API, no install) but **only the "OG" file-based version** — the newer "DB version" stores data in browser storage by default, which breaks the open-format principle unless filesystem backups are explicitly enabled.

---

## 13. Content Authoring Standard — How Information Is Actually Written Inside a Note

Form is a function of what's inside the note, not one global style choice. Two risks govern this: information loss (over-compressing reasoning into fragments) and noise (random, unresolved context sitting in canonical knowledge). Both are solved by the same discipline already used elsewhere in this build — atomicity plus completeness — applied at the sentence level instead of the note level.

Use complete, precise sentences wherever ideas have a logical relationship — cause, condition, exception, or tradeoff. This covers most Decision, Lesson, and Core Content writing. Never fragment causal reasoning into bullets; a bullet list silently deletes the "because," "therefore," and "but" that make a claim reconstructable later — exactly the information loss this system exists to prevent.

Use bullet lists only when items are genuinely parallel and independent — a Framework's set of principles, a Reference note's set of facts. Even then, every bullet must be a complete, self-contained sentence, not a fragment: "reusable systems over one-off solutions" isn't retrievable on its own; "Optimize for reusable systems over one-off solutions, because without that discipline a personal system degrades into ad hoc scripts within a year" is.

Every canonical note carries a short, separate field — "Questions this note answers" — natural-language questions a person or an AI might actually ask that this note should surface for. This sits alongside Purpose and Summary in the Canonical Structure (Section 12 of the original vision document); it is a retrieval aid, not the note's content.

Confidence and epistemic status belong in the prose itself, not only in the `confidence` metadata field. Hedge language ("I believe," "as of mid-2026," "it's unclear whether") is what keeps the Accuracy requirement honest at the sentence level.

Raw ideas and fragments never reach canonical form directly. They live in the capture/inbox tier and get synthesized into a principle, decision, lesson, or framework before promotion — per the System Boundaries and Information Lifecycle already defined.

Length is not the target metric; self-containment is. A note is complete when someone with zero other context could understand the claim and its reasoning without opening another note — even though related notes exist and are linked.

---

## 14. Anti-patterns to explicitly avoid

- **Building the agent layer before you have canonical content.** No amount of retrieval sophistication fixes an empty or badly-schema'd vault.
- **Manually maintained inverse relationships.** Derive them or they rot.
- **Folder-based categorization creeping back in.** The moment you're deciding "which folder does this go in," you've slipped back to design philosophy you explicitly rejected (#6, metadata-driven).
- **Skipping the review gate on capture→canonical promotion.** This is where "no speculation presented as fact" (your own Accuracy requirement) actually gets enforced or doesn't.
- **Fragmenting causal reasoning into bullets.** This deletes the connective logic (because/therefore/but) that makes a claim reconstructable later.
- **Canonicalizing raw ideas.** Unsynthesized fragments in canonical knowledge are exactly the "random context" this system is designed to prevent.
