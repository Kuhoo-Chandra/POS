# Vault dashboard (Dataview)

These queries turn the frontmatter into a live queryable interface inside Obsidian.
They require the **Dataview** community plugin (Settings → Community plugins →
Browse → Dataview → Install & Enable). This file is intentionally outside `notes/`
— it is tooling, not canonical knowledge, so it carries no frontmatter schema.

## All canonical notes by type / domain / status

```dataview
TABLE type, domain, status, confidence, updated
FROM "notes"
SORT type ASC, domain ASC, updated DESC
```

## Orphan detector — canonical notes with zero relationships

The orphan rate is a North Star secondary metric and should trend to zero.

```dataview
TABLE domain, status, created
FROM "notes"
WHERE length(related) = 0 AND length(depends_on) = 0
SORT created ASC
```

## Derived inverse: what depends on the current note

Inverse relationships are never hand-authored — they are always derived by
querying forward edges. Paste this block into any note (or use it from a note
you have open) and it lists every note whose `related` or `depends_on` points here.

```dataview
TABLE type, domain, status
FROM "notes"
WHERE contains(related, this.file.link) OR contains(depends_on, this.file.link)
```

## Active work by domain

```dataview
TABLE type, updated
FROM "notes"
WHERE status = "active"
GROUP BY domain
```
