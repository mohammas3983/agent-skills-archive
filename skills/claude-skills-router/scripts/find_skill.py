#!/usr/bin/env python3
"""Search the locally installed alirezarezvani/claude-skills library."""
import argparse
import json
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

INDEX_PATH = pathlib.Path(__file__).resolve().parents[3] / "catalog" / "index.json"


def tokenize(text: str):
    return [t for t in re.split(r"[^a-zA-Z0-9_-]+", text.lower()) if len(t) >= 2]


def score_item(item: dict, tokens: list[str], raw_query: str) -> float:
    name = item.get("name", "").lower()
    domain = item.get("domain", "").lower()
    desc = item.get("description", "").lower()
    q = raw_query.lower().strip()
    score = 0.0
    if q and q == name:
        score += 50.0
    elif q and q in name:
        score += 20.0
    if q and q in desc:
        score += 10.0
    for t in tokens:
        if t == name:
            score += 20.0
        elif t in name:
            score += 8.0
        if t in domain:
            score += 3.0
        if re.search(r"\b" + re.escape(t) + r"\b", desc):
            score += 4.0
        elif t in desc:
            score += 2.0
    if item.get("has_scripts") and score > 0:
        score += 0.5
    return score


def main():
    parser = argparse.ArgumentParser(description="Search installed claude-skills library")
    parser.add_argument("query", nargs="*", help="Keywords to match")
    parser.add_argument("--domain", help="Filter by domain (e.g. engineering, marketing-skill)")
    parser.add_argument("--type", choices=["skill", "agent", "command", "all"], default="all")
    parser.add_argument("--top", type=int, default=8, help="Max results")
    parser.add_argument("--domains", action="store_true", help="List all installed domains")
    parser.add_argument("--show", help="Print full path and metadata for exact skill/agent/command name")
    args = parser.parse_args()

    data = json.loads(INDEX_PATH.read_text(encoding="utf-8"))

    if args.domains:
        print(f"Installed library v{data['version']}: {data['counts']['skills']} skills, {data['counts']['agents']} agents, {data['counts']['commands']} commands")
        for d in data["domains"]:
            print(f"  {d['domain']:22s} ({d['plugin']:26s}) skills={d['skills']:2d} agents={d['agents']:2d} cmds={d['commands']:2d} | {d['desc']}")
        return

    pools = []
    if args.type in ("skill", "all"):
        pools += [("skill", x) for x in data["skills"]]
    if args.type in ("agent", "all"):
        pools += [("agent", x) for x in data["agents"]]
    if args.type in ("command", "all"):
        pools += [("command", x) for x in data["commands"]]

    if args.domain:
        dl = args.domain.lower().removeprefix("cs-")
        pools = [(t, x) for t, x in pools if x.get("domain", "").lower() == dl]

    if args.show:
        target = args.show.lower().lstrip("/")
        hits = [(t, x) for t, x in pools if x.get("name", "").lower() == target]
        if not hits:
            print(f"Not found: {args.show}")
            sys.exit(1)
        for t, x in hits:
            print(f"[{t}] {x['name']} ({x['domain']} / {x['plugin']})")
            print(f"  Path: {x['path']}")
            print(f"  Description: {x['description']}")
            if x.get("scripts"):
                print(f"  Scripts: {', '.join(x['scripts'])}")
        return

    raw_query = " ".join(args.query).strip()
    if not raw_query:
        for t, x in pools[: args.top]:
            print(f"[{t}] {x['name']} ({x['domain']}) -> {x['path']}")
        return

    tokens = tokenize(raw_query)
    scored = []
    for t, x in pools:
        sc = score_item(x, tokens, raw_query)
        if sc > 0:
            scored.append((sc, t, x))
    scored.sort(key=lambda r: (-r[0], r[1], r[2]["name"]))

    if not scored:
        print(f"No matches for '{raw_query}'. Try --domains or broader English keywords.")
        return

    for sc, t, x in scored[: args.top]:
        extra = f" [scripts: {len(x['scripts'])}]" if x.get("scripts") else ""
        desc = x["description"]
        if len(desc) > 160:
            desc = desc[:157] + "..."
        print(f"[{t}] {x['name']} ({x['domain']}){extra}  score={sc:.1f}")
        print(f"  Path: {x['path']}")
        print(f"  {desc}")


if __name__ == "__main__":
    main()
