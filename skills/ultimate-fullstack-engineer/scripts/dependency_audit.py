#!/usr/bin/env python3
"""Offline manifest inventory and explicitly optional locally available scan."""
import argparse
import json
import pathlib
import shutil
import subprocess

MANIFESTS = ("package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock",
             "pyproject.toml", "requirements.txt", "requirements-dev.txt", "poetry.lock", "Pipfile.lock")


def collect(root: pathlib.Path, run_installed: bool = False) -> dict:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected directory")
    found = [name for name in MANIFESTS if (root / name).is_file()]
    data = {"repository": str(root), "manifests": found, "scanners": {
        "npm": bool(shutil.which("npm")), "pip-audit": bool(shutil.which("pip-audit")),
        "osv-scanner": bool(shutil.which("osv-scanner"))
    }, "checks": [], "limitations": ["Presence of dependencies is not a vulnerability assessment"]}
    if run_installed:
        if "package-lock.json" in found and shutil.which("npm"):
            try:
                # npm --offline prevents outbound lookups, but cache may lack advisory data.
                p = subprocess.run(["npm", "audit", "--offline", "--json", "--ignore-scripts"],
                                   cwd=root, capture_output=True, text=True, timeout=55, check=False)
                data["checks"].append({
                    "tool": "npm audit --offline", "exit_code": p.returncode,
                    "verdict": "PASS" if p.returncode == 0 else "FAIL_OR_UNAVAILABLE",
                    "note": "Offline advisory cache may be incomplete; output intentionally not persisted"
                })
            except (OSError, subprocess.TimeoutExpired) as exc:
                data["checks"].append({"tool": "npm audit --offline", "verdict": "NOT RUN", "reason": type(exc).__name__})
        else:
            data["checks"].append({"tool": "npm audit --offline", "verdict": "NOT RUN", "reason": "npm or lockfile missing"})
        data["checks"].append({"tool": "pip-audit", "verdict": "NOT RUN", "reason":
            "Provider inventory requires trusted local audit DB/environment; no external queries initiated"})
    else:
        data["checks"].append({"tool": "vulnerability scans", "verdict": "NOT RUN", "reason": "Not requested"})
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository")
    parser.add_argument("--run-installed", action="store_true", help="Use npm audit in offline mode only, when available")
    parser.add_argument("--json", action="store_true")
    a = parser.parse_args()
    try:
        value = collect(pathlib.Path(a.repository), a.run_installed)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"AUDIT_ERROR: {exc}\n")
    print(json.dumps(value, ensure_ascii=False, indent=2) if a.json else
          f"Manifests: {value['manifests']}\nChecks: {value['checks']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
