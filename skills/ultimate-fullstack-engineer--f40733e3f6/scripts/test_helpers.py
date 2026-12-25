#!/usr/bin/env python3
"""Offline, standard-library regression tests for all five script entrypoints."""
import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent


def module(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    if spec is None or spec.loader is None:
        raise RuntimeError(name)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


class HelpersTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = pathlib.Path(self.tmp.name)

    def test_repository_inspector(self):
        (self.root / "package.json").write_text('{"name":"fixture"}', encoding="utf-8")
        data = module("repository_inspector").inspect(self.root)
        self.assertIn("package.json", data["markers"])
        self.assertIn("limitations", data)

    def test_dependency_audit_defaults_to_not_run(self):
        (self.root / "requirements.txt").write_text("django==5.2", encoding="utf-8")
        data = module("dependency_audit").collect(self.root)
        self.assertEqual(data["checks"][0]["verdict"], "NOT RUN")
        self.assertEqual(data["manifests"], ["requirements.txt"])

    def test_api_contract_positive_negative(self):
        m = module("api_contract_checker")
        schema = {"paths": {"/api/v1/items/": {"get": {"responses": {"200": {}}}}}}
        result = m.compare(schema, [
            {"feature": "list", "path": "/api/v1/items/", "method": "GET"},
            {"feature": "delete", "path": "/api/v1/items/", "method": "DELETE"},
        ])
        self.assertEqual((result["declared"], result["missing"]), (1, 1))
        with self.assertRaises(ValueError):
            m.compare(schema, [{"path": "not-a-url", "method": "get"}])

    def test_security_runner_never_executes_by_default(self):
        data = module("security_check_runner").check(self.root)
        self.assertEqual(data["checks"][0]["status"], "NOT RUN")

    def test_report_generator_explicit_no_invented_pass(self):
        m = module("report_generator")
        result = m.render({"scope": "fixture", "findings": [], "tests": [
            {"name": "E2E", "result": "NOT RUN", "evidence": "not scheduled"}
        ]})
        self.assertIn("NOT ASSESSED", result)
        self.assertIn("NOT RUN", result)
        with self.assertRaises(ValueError):
            m.render({"decision": "READY", "findings": [{"severity": "unknown"}]})

    def test_commandline_contract_missing_returns_nonzero(self):
        schema = self.root / "schema.json"
        matrix = self.root / "matrix.json"
        schema.write_text(json.dumps({"paths": {}}), encoding="utf-8")
        matrix.write_text(json.dumps([{"path": "/missing", "method": "GET"}]), encoding="utf-8")
        p = subprocess.run([sys.executable, str(HERE / "api_contract_checker.py"),
                            "--openapi", str(schema), "--matrix", str(matrix), "--json"],
                           capture_output=True, text=True, timeout=15)
        self.assertEqual(p.returncode, 1)
        self.assertEqual(json.loads(p.stdout)["missing"], 1)


if __name__ == "__main__":
    unittest.main()
