#!/usr/bin/env python3
"""Render explicit, user-supplied findings into Persian Markdown without inventing evidence."""
import argparse
import json
import pathlib

VALID_DECISIONS = {"READY", "READY WITH ACCEPTED RISKS", "BLOCKED", "NOT ASSESSED"}
VALID_SEVERITY = {"CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"}


def cell(value: object) -> str:
    return str(value if value is not None else "—").replace("|", "\\|").replace("\n", " ")


def render(payload: dict) -> str:
    if not isinstance(payload, dict):
        raise ValueError("Report input must be an object")
    verdict = payload.get("decision", "NOT ASSESSED")
    if verdict not in VALID_DECISIONS:
        raise ValueError("Invalid release decision")
    findings = payload.get("findings", [])
    tests = payload.get("tests", [])
    if not isinstance(findings, list) or not isinstance(tests, list):
        raise ValueError("findings and tests must be arrays")
    lines = [
        "# گزارش مهندسی و امنیت نرم‌افزار", "",
        f"**دامنه:** {cell(payload.get('scope', 'نامشخص'))}",
        f"**تصمیم انتشار:** {verdict}", "",
        "## خلاصه و محدودیت‌ها",
        cell(payload.get("summary", "بررسی نشده؛ هیچ نتیجه‌ای فرض نمی‌شود.")), "",
        "## یافته‌های امنیتی",
        "| ID | Severity | Component | Finding | Evidence | Status |",
        "|---|---|---|---|---|---|",
    ]
    for f in findings:
        if not isinstance(f, dict) or f.get("severity") not in VALID_SEVERITY:
            raise ValueError("Each finding needs a valid severity")
        lines.append("| " + " | ".join(cell(f.get(k)) for k in
            ("id", "severity", "component", "finding", "evidence", "status")) + " |")
    for heading in ("Authentication Review", "Authorization and RBAC Review", "RCL / RLS Review",
                    "API Security Review", "Dependency Security Review", "Frontend Security Review",
                    "Django Security Review", "Infrastructure Security Review"):
        lines += ["", "## " + heading, cell(payload.get(heading, "NOT ASSESSED"))]
    lines += ["", "## Tests Executed",
              "| Name | Result | Evidence |",
              "|---|---|---|"]
    for t in tests:
        if not isinstance(t, dict) or t.get("result") not in {
            "PASS", "FAIL", "BLOCKED", "NOT RUN", "NOT APPLICABLE"
        }:
            raise ValueError("Each test needs an explicit result")
        lines.append("| " + " | ".join(cell(t.get(k)) for k in ("name", "result", "evidence")) + " |")
    lines += ["", "## Remaining Risks", cell(payload.get("remaining_risks", "NOT ASSESSED")),
              "", "## Remediation Plan", cell(payload.get("plan", "NOT ASSESSED")),
              "", "## Release Decision", verdict, ""]
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", required=True, help="JSON object, explicit findings/tests only")
    p.add_argument("--output", required=True)
    a = p.parse_args()
    try:
        raw = json.loads(pathlib.Path(a.input).read_text(encoding="utf-8"))
        report = render(raw)
        out = pathlib.Path(a.output)
        if out.exists():
            raise ValueError("Destination exists; refuse to overwrite an audit")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report, encoding="utf-8")
    except (OSError, ValueError) as exc:
        p.exit(2, f"REPORT_ERROR: {exc}\n")
    print(f"Report created: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
