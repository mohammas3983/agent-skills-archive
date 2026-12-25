#!/usr/bin/env python3
"""Verify declared OpenAPI path and HTTP method coverage against a JSON matrix.

Matrix format: [{"feature":"list orders","method":"GET","path":"/api/v1/orders/"}].
This does not validate response schemas or prove runtime integration.
"""
import argparse
import json
import pathlib


def load_schema(path: pathlib.Path) -> dict:
    content = path.read_text(encoding="utf-8")
    if path.suffix.lower() in {".yaml", ".yml"}:
        try:
            import yaml  # type: ignore
        except ImportError as exc:
            raise ValueError("YAML requires installed PyYAML; export OpenAPI as JSON") from exc
        value = yaml.safe_load(content)
    else:
        value = json.loads(content)
    if not isinstance(value, dict) or not isinstance(value.get("paths"), dict):
        raise ValueError("OpenAPI object requires paths dictionary")
    return value


def compare(schema: dict, matrix: list) -> dict:
    results = []
    for idx, row in enumerate(matrix):
        if not isinstance(row, dict):
            raise ValueError(f"matrix[{idx}] must be an object")
        path = row.get("path")
        method = str(row.get("method", "")).lower()
        if not isinstance(path, str) or not path.startswith("/") or method not in {
            "get", "post", "put", "patch", "delete", "head", "options"
        }:
            raise ValueError(f"matrix[{idx}] missing valid path/method")
        exists = method in schema["paths"].get(path, {})
        results.append({"feature": row.get("feature", path), "method": method.upper(),
                        "path": path, "status": "DECLARED" if exists else "MISSING"})
    return {"declared": sum(x["status"] == "DECLARED" for x in results),
            "missing": sum(x["status"] == "MISSING" for x in results),
            "results": results, "limitations": ["Static path/method only; runtime, auth and payload NOT VERIFIED"]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--openapi", required=True)
    parser.add_argument("--matrix", required=True)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        schema = load_schema(pathlib.Path(args.openapi))
        matrix = json.loads(pathlib.Path(args.matrix).read_text(encoding="utf-8"))
        if not isinstance(matrix, list):
            raise ValueError("Matrix root must be an array")
        data = compare(schema, matrix)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.exit(2, f"CONTRACT_ERROR: {exc}\n")
    print(json.dumps(data, ensure_ascii=False, indent=2) if args.json else
          f"Declared {data['declared']}, missing {data['missing']}")
    return 1 if data["missing"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
