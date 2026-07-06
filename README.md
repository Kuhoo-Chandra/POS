# Personal Operating System

A modular, versioned, AI-indexable knowledge repository. Plain markdown +
YAML frontmatter in git — no proprietary format, no runtime AI dependency.
The authoritative brief is [AGENTS.md](AGENTS.md); the full rationale and
roadmap live in [Personal_OS_Build_Plan.md](Personal_OS_Build_Plan.md).

## Layout

| Path | Role |
|---|---|
| `notes/` | All canonical notes, flat. Organization comes from frontmatter (`type` × `domain`), never from folders. |
| `templates/` | One template per structural type (currently 9 — illustrative, tracks the type enum in `schema/schema.yaml`, not a fixed count). Copy one to start a note, or use Obsidian's core Templates feature (already pointed here). |
| `schema/` | Machine-readable schema (`schema.yaml`) and domain taxonomy (`taxonomy.yaml`) — the source of truth the validator reads. |
| `queries/` | Dataview dashboard: notes by type/domain/status, orphan detector, derived-inverse pattern. |
| `scripts/` | `validate_frontmatter.py` (schema gate) and `graph_query.py` (app-independent graph traversal). |
| `.githooks/` | Pre-commit hook that rejects schema-invalid notes. |
| `.obsidian/` | Vault config. Open this repo's root as an Obsidian vault. |

## One-time setup per clone

1. **Enable the validation hook** (requires Python 3 + PyYAML: `pip install pyyaml`):

   ```
   git config core.hooksPath .githooks
   ```

2. **Obsidian**: open this folder as a vault, then install the **Dataview**
   community plugin (Settings → Community plugins → Browse → Dataview →
   Install & Enable). It is pre-listed in the vault config but the binary
   installs from inside the app.

## Validating notes

The hook runs automatically on commit. To audit the whole vault on demand:

```
py scripts/validate_frontmatter.py --all
```

## Querying the graph without Obsidian

`scripts/graph_query.py` is stateless and reads the raw files — from this
clone by default, or straight from GitHub with no clone at all:

```
py scripts/graph_query.py list --type Decision --domain career
py scripts/graph_query.py dependents frw-single-writer-invariant
py scripts/graph_query.py neighbors proj-sae-hub --depth 2
py scripts/graph_query.py path dec-a les-b
py scripts/graph_query.py orphans
py scripts/graph_query.py --repo Kuhoo-Chandra/POS orphans   # GitHub API mode (set GITHUB_TOKEN)
```

Add `--json` to any command for machine-readable output. Inverse
relationships (`dependents`) are always derived from forward edges at query
time — never stored in a note.

## Rules that keep the system healthy

- Filename = note `id` (e.g. `notes/dec-2026-07-06-example.md` carries `id: dec-2026-07-06-example`), so wikilinks resolve everywhere.
- `related` / `depends_on` always use `[[wikilink]]` syntax, never bare ids.
- Never hand-author inverse relationship fields; the validator rejects them.
- Never commit directly to `main` — draft on a branch, review, merge.
