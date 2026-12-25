#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quick search in the archive catalog: python search_skills.py "keywords" """
import json, pathlib, sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAT = ROOT / "catalog" / "skills-catalog.json"

def main():
    if len(sys.argv) < 2:
        print('Usage: python search_skills.py "keywords"')
        return
    terms = [t.lower() for t in " ".join(sys.argv[1:]).split() if t.strip()]
    data = json.loads(CAT.read_text(encoding="utf-8"))
    scored = []
    for it in data["skills"]:
        name = it["name"].lower(); desc = it["description"].lower(); folder = it["folder"].lower()
        score = 0
        for t in terms:
            if t == name: score += 20
            elif t in name: score += 8
            if t in folder: score += 4
            if t in desc: score += 2
        if score:
            scored.append((score, it))
    scored.sort(key=lambda x: (-x[0], x[1]["name"].lower()))
    if not scored:
        print("No match.")
        return
    for score, it in scored[:25]:
        print(f"[{score}] {it['name']}  ->  skills/{it['folder']}")
        print(f"     {it['description'][:180]}")
        print(f"     copies={it['copies_found']}  ecosystem={it['ecosystem']}")

if __name__ == "__main__":
    main()
