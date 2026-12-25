#!/usr/bin/env python3
"""Read-only local security-tool discovery; execute bounded Bandit only by opt-in."""
import argparse
import json
import pathlib
import shutil
import subprocess

TOOLS = ("bandit", "semgrep", "gitleaks", "trivy", "codeql", "pip-audit")


def check(root: pathlib.Path, execute: bool = False) -> dict:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected directory")
    available = {tool: shutil.which(tool) is not None for tool in TOOLS}
    checks = []
    if execute:
        if available["bandit"]:
            # Only tracked source-like children are scanned, never .runtime/env.
            targets = [str(root / p) for p in ("accounts", "config", "common", "src", "app")
                       if (root / p).is_dir()]
            if targets:
                try:
                    proc = subprocess.run(["bandit", "-q", "-r", *targets, "-x",
                                           "tests,migrations,.venv,node_modules"],
                                          capture_output=True, text=True, timeout=90, check=False)
                    checks.append({"tool": "bandit", "exit_code": proc.returncode,
                                   "status": "PASS" if proc.returncode == 0 else "FINDINGS_OR_TOOL_ERROR",
                                   "note": "Review original tool output securely; do not assume no issues"})
                except (OSError, subprocess.TimeoutExpired) as exc:
                    checks.append({"tool": "bandit", "status": "NOT RUN", "reason": type(exc).__name__})
            else:
                checks.append({"tool": "bandit", "status": "NOT RUN", "reason": "no source directories found"})
        else:
            checks.append({"tool": "bandit", "status": "NOT RUN", "reason": "not installed"})
        checks.append({"tool": "other active/external scanners", "status": "NOT RUN",
                       "reason": "separate target authorization and scanning policy required"})
    else:
        checks.append({"tool": "security scanners", "status": "NOT RUN", "reason": "read-only inventory"})
    return {"repository": str(root), "tools_available": available, "checks": checks,
            "limitations": ["No code exploitability analysis", "No dynamic penetration test"]}


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("repository")
    p.add_argument("--json", action="store_true")
    p.add_argument("--execute", action="store_true", help="Opt in to locally installed Bandit only")
    a = p.parse_args()
    try:
        result = check(pathlib.Path(a.repository), a.execute)
    except (ValueError, OSError) as exc:
        p.exit(2, f"SECURITY_ERROR: {exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2) if a.json else
          f"Available: {result['tools_available']}\nChecks: {result['checks']}")
    return 0 if all(x["status"] in {"PASS", "NOT RUN"} for x in result["checks"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
