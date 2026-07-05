#!/usr/bin/env python3
"""Stateless traversal queries over the vault's relationship graph.

Reads the raw markdown files directly — no Obsidian, no database, no state
between runs. Two read modes:

  local clone (default):
      py scripts/graph_query.py related dec-2026-06-mvp-scope
      py scripts/graph_query.py --vault /path/to/clone orphans

  GitHub API (callable from any machine, no clone needed):
      py scripts/graph_query.py --repo Kuhoo-Chandra/POS --branch main orphans
      (auth: --token or the GITHUB_TOKEN environment variable; required for
       private repos)

Commands:
  list [--type T] [--domain D] [--status S]   filter notes by metadata
  related <id>                                forward `related` edges
  depends-on <id>                             forward `depends_on` edges
  dependents <id>                             derived inverse: notes pointing here
  neighbors <id> [--depth N]                  N-hop neighborhood (default 1)
  path <id-a> <id-b>                          shortest link path between two notes
  orphans                                     notes with zero edges in or out

Add --json to any command for machine-readable output.

Inverse relationships are always computed here from forward edges — they are
never stored in any note, per the system's data model rules.
"""

import argparse
import base64
import json
import os
import re
import sys
import urllib.request
from collections import deque
from pathlib import Path

import yaml

WIKILINK_RE = re.compile(r"\[\[([^\[\]|#]+)")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)


# ---------------------------------------------------------------- loading

def parse_note(name, text):
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None
    try:
        fm = yaml.safe_load(match.group(1))
    except yaml.YAMLError:
        return None
    if not isinstance(fm, dict) or not isinstance(fm.get("id"), str):
        return None

    def targets(field):
        out = []
        for entry in fm.get(field) or []:
            if isinstance(entry, str):
                m = WIKILINK_RE.search(entry)
                if m:
                    out.append(m.group(1).strip())
        return out

    return {
        "id": fm["id"],
        "file": name,
        "type": fm.get("type"),
        "domain": fm.get("domain"),
        "status": fm.get("status"),
        "confidence": fm.get("confidence"),
        "related": targets("related"),
        "depends_on": targets("depends_on"),
    }


def load_local(vault_path):
    notes_dir = Path(vault_path) / "notes"
    if not notes_dir.exists():
        sys.exit(f"graph_query: no notes/ directory under {vault_path}")
    docs = []
    for path in sorted(notes_dir.rglob("*.md")):
        docs.append((path.stem, path.read_text(encoding="utf-8")))
    return docs


def load_github(repo, branch, token):
    def api(url):
        req = urllib.request.Request(url)
        req.add_header("Accept", "application/vnd.github+json")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req) as resp:
            return json.load(resp)

    tree = api(
        f"https://api.github.com/repos/{repo}/git/trees/{branch}?recursive=1"
    )
    docs = []
    for entry in tree.get("tree", []):
        p = entry["path"]
        if entry["type"] == "blob" and p.startswith("notes/") and p.endswith(".md"):
            blob = api(f"https://api.github.com/repos/{repo}/git/blobs/{entry['sha']}")
            text = base64.b64decode(blob["content"]).decode("utf-8")
            docs.append((Path(p).stem, text))
    return docs


def build_graph(docs):
    """Nodes keyed by note id; wikilink targets resolve against both note ids
    and file stems (the convention is filename == id, but tolerate either)."""
    nodes, by_stem = {}, {}
    for stem, text in docs:
        note = parse_note(stem, text)
        if note:
            nodes[note["id"]] = note
            by_stem[stem] = note["id"]

    def resolve(target):
        if target in nodes:
            return target
        return by_stem.get(target)

    for note in nodes.values():
        note["related"] = [r for r in (resolve(t) for t in note["related"]) if r]
        note["depends_on"] = [r for r in (resolve(t) for t in note["depends_on"]) if r]
    return nodes


# ---------------------------------------------------------------- queries

def edges_out(note):
    return sorted(set(note["related"]) | set(note["depends_on"]))


def dependents_of(nodes, target_id):
    """Derived inverse: every note whose forward edges point at target_id."""
    hits = []
    for note in nodes.values():
        via = []
        if target_id in note["related"]:
            via.append("related")
        if target_id in note["depends_on"]:
            via.append("depends_on")
        if via:
            hits.append({"id": note["id"], "via": via})
    return sorted(hits, key=lambda h: h["id"])


def neighbors(nodes, start, depth):
    """Undirected BFS to `depth` hops, using forward + derived inverse edges."""
    inverse = {nid: [] for nid in nodes}
    for note in nodes.values():
        for tgt in edges_out(note):
            if tgt in inverse:
                inverse[tgt].append(note["id"])
    seen, frontier, out = {start}, [start], {}
    for hop in range(1, depth + 1):
        nxt = []
        for nid in frontier:
            for adj in edges_out(nodes[nid]) + inverse.get(nid, []):
                if adj in nodes and adj not in seen:
                    seen.add(adj)
                    out[adj] = hop
                    nxt.append(adj)
        frontier = nxt
    return [{"id": nid, "hops": hop} for nid, hop in sorted(out.items(), key=lambda kv: (kv[1], kv[0]))]


def shortest_path(nodes, a, b):
    inverse = {nid: [] for nid in nodes}
    for note in nodes.values():
        for tgt in edges_out(note):
            if tgt in inverse:
                inverse[tgt].append(note["id"])
    prev, queue, seen = {}, deque([a]), {a}
    while queue:
        cur = queue.popleft()
        if cur == b:
            path = [b]
            while path[-1] != a:
                path.append(prev[path[-1]])
            return list(reversed(path))
        for adj in edges_out(nodes[cur]) + inverse.get(cur, []):
            if adj in nodes and adj not in seen:
                seen.add(adj)
                prev[adj] = cur
                queue.append(adj)
    return None


def brief(note):
    return {k: note[k] for k in ("id", "type", "domain", "status")}


# ---------------------------------------------------------------- CLI

def emit(result, as_json):
    if as_json:
        print(json.dumps(result, indent=2))
        return
    if isinstance(result, list):
        if not result:
            print("(no results)")
        for item in result:
            if isinstance(item, dict):
                print("  ".join(f"{v}" for v in item.values()))
            else:
                print(item)
    else:
        print(result)


def require(nodes, note_id):
    if note_id not in nodes:
        sys.exit(f"graph_query: no note with id '{note_id}'")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--vault", default=str(Path(__file__).resolve().parent.parent),
                        help="path to a local clone (default: this repo)")
    parser.add_argument("--repo", help="owner/name — read via the GitHub API instead of a local clone")
    parser.add_argument("--branch", default="main", help="branch for --repo mode (default: main)")
    parser.add_argument("--token", help="GitHub token (or set GITHUB_TOKEN)")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("list")
    p.add_argument("--type"); p.add_argument("--domain"); p.add_argument("--status")
    for name in ("related", "depends-on", "dependents"):
        sub.add_parser(name).add_argument("id")
    p = sub.add_parser("neighbors")
    p.add_argument("id"); p.add_argument("--depth", type=int, default=1)
    p = sub.add_parser("path")
    p.add_argument("id_a"); p.add_argument("id_b")
    sub.add_parser("orphans")

    args = parser.parse_args()

    if args.repo:
        docs = load_github(args.repo, args.branch, args.token or os.environ.get("GITHUB_TOKEN"))
    else:
        docs = load_local(args.vault)
    nodes = build_graph(docs)

    if args.command == "list":
        hits = [
            brief(n) for n in nodes.values()
            if (not args.type or n["type"] == args.type)
            and (not args.domain or (n["domain"] or "").startswith(args.domain))
            and (not args.status or n["status"] == args.status)
        ]
        emit(sorted(hits, key=lambda h: h["id"]), args.json)
    elif args.command == "related":
        require(nodes, args.id)
        emit([brief(nodes[t]) if t in nodes else {"id": t} for t in nodes[args.id]["related"]], args.json)
    elif args.command == "depends-on":
        require(nodes, args.id)
        emit([brief(nodes[t]) if t in nodes else {"id": t} for t in nodes[args.id]["depends_on"]], args.json)
    elif args.command == "dependents":
        require(nodes, args.id)
        emit(dependents_of(nodes, args.id), args.json)
    elif args.command == "neighbors":
        require(nodes, args.id)
        emit(neighbors(nodes, args.id, args.depth), args.json)
    elif args.command == "path":
        require(nodes, args.id_a)
        require(nodes, args.id_b)
        result = shortest_path(nodes, args.id_a, args.id_b)
        emit(result if result else "(no path)", args.json)
    elif args.command == "orphans":
        orphan_ids = {
            n["id"] for n in nodes.values() if not edges_out(n)
        } - {t for n in nodes.values() for t in edges_out(n)}
        emit([brief(nodes[i]) for i in sorted(orphan_ids)], args.json)


if __name__ == "__main__":
    main()
