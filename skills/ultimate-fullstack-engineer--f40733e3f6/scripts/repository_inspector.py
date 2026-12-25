#!/usr/bin/env python3
"""Read-only, content-free inspection of a project workspace."""
import argparse
import json
import pathlib
import subprocess

MARKERS = (
    "package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock",
    "pyproject.toml", "requirements.txt", "Pipfile.lock", "manage.py",
    "tsconfig.json", "next.config.ts", "docker-compose.yml",
    "compose.yaml", "AGENTS.md", "pytest.ini", "playwright.config.ts",
)


def inspect(root: pathlib.Path) -> dict:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Repository path must be a directory")
    markers = [name for name in MARKERS if (root / name).is_file()]
    top_level = sorted(
        item.name for item in root.iterdir()
        if not item.name.startswith(".") and item.name not in {"node_modules", "__pycache__", ".venv"}
    )[:60]
    status = {"available": False, "dirty": None, "entries": []}
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "status", "--short", "--untracked-files=no"],
            capture_output=True, text=True, timeout=8, check=False
        )
        if proc.returncode == 0:
            lines = [s for s in proc.stdout.splitlines() if s.strip()]
            # No untracked content, no secret-containing diffs; just counts.
            status = {"available": True, "dirty": bool(lines), "tracked_modified_count": len(lines)}
    except (OSError, subprocess.TimeoutExpired):
        pass
    return {
        "root": str(root), "markers": markers,
        "top_level": top_level, "git": status,
        "limitations": ["Static discovery only", "Does not evaluate security or API behavior"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        data = inspect(pathlib.Path(args.repository))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"INSPECTION_ERROR: {exc}\n")
    print(json.dumps(data, ensure_ascii=False, indent=2) if args.json else
          f"Root: {data['root']}\nMarkers: {', '.join(data['markers'])}\nGit: {data['git']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
