#!/usr/bin/env python3
"""Behavior checks in isolated local fixtures; no web, model, or desktop calls."""

from copy import deepcopy
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().with_name("jarvis_state.py")


class StateBehavior(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="engineering-jarvis-check-")
        self.root = Path(self.temporary.name).resolve()
        self.project = self.root / "engineering-project"
        self.project.mkdir()
        self.db = self.project / "state.sqlite3"
        self.cache = self.root / "knowledge.sqlite3"
        self.sequence = 0
        self.artifact = self.project / "verified-fixture.txt"
        self.artifact.write_text("fixture output verified", encoding="utf-8")
        self.assertEqual(self.artifact.read_text(encoding="utf-8"), "fixture output verified")

    def tearDown(self):
        # Resolve and check the exact temporary target before recursive cleanup.
        if self.root.parent != Path(tempfile.gettempdir()).resolve() or not self.root.name.startswith(
            "engineering-jarvis-check-"
        ):
            raise RuntimeError("Unexpected temporary cleanup target")
        self.temporary.cleanup()

    def invoke(self, command, data=None, *, db=None, expected=0, extra=()):
        argv = [sys.executable, "-B", str(SCRIPT), command, "--db", str(db or self.db)]
        if command in {"task-init", "checkpoint", "status", "record-metrics", "metrics"}:
            argv.extend(["--task-id", "fixture-task"])
        if command == "task-init":
            argv.extend(["--project", str(self.project), "--title", "Engineering fixture"])
        if data is not None:
            self.sequence += 1
            source = self.root / f"input-{self.sequence}.json"
            source.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            argv.extend(["--input", str(source)])
        argv.extend(extra)
        result = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8",
                                cwd=self.root, timeout=10)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def init(self):
        return self.invoke("task-init", {
            "objective": "بررسی بازیابی وضعیت پروژه",
            "environment": {},
            "acceptance": [
                {"id": "file-check", "requirement": "The fixture file can be reopened",
                 "method": "Read the saved fixture and compare its content"}
            ],
            "roadmap": [{"id": "read", "title": "Read fixture", "state": "pending"}],
            "next_action": "Read saved fixture",
        })

    def passed(self):
        return [{"criterion_id": "file-check", "result": "passed",
                 "evidence": [str(self.artifact), "Read content: fixture output verified"]}]

    def research(self):
        return {
            "environment": {
                "vendor": "Local fixture", "product": "Research cache fixture",
                "version": "1.0", "build": "fixture-1", "os": "Windows fixture",
                "architecture": "x64", "configuration": "fixture-default",
                "extensions": ["Extension B@1", "Extension A@2"],
            },
            "task_category": "local-file-validation", "automation_method": "script",
            "scope": "general", "source_kind": "local",
            "verification_status": "locally_verified",
            "summary": "A synthetic fixture for cache behavior verification",
            "procedure": "Read the fixture and compare its saved content",
            "verification_strategy": "Reopen the local fixture and compare its content",
            "evidence": [str(self.artifact)], "sources": [],
            "validated_at": datetime.now(timezone.utc).isoformat(), "ttl_days": 2,
        }

    @staticmethod
    def query(record):
        return {key: deepcopy(record[key]) for key in
                ("environment", "task_category", "automation_method", "scope")}

    def test_state_survives_a_new_process_and_reinitialization_is_rejected(self):
        self.init()
        self.invoke("checkpoint", {
            "status": "paused", "phase": "plan", "summary": "User paused this fixture",
            "next_action": "Resume fixture verification",
        })
        restored = self.invoke("status", extra=("--history", "2"))
        self.assertEqual(restored["status"], "paused")
        self.assertEqual(restored["objective"], "بررسی بازیابی وضعیت پروژه")
        self.assertEqual(restored["next_action"], "Resume fixture verification")
        self.assertEqual(len(restored["recent_checkpoints"]), 2)
        self.invoke("task-init", {
            "objective": "Replacement", "acceptance": restored["acceptance"],
            "roadmap": restored["roadmap"],
        }, expected=2)
        self.assertEqual(self.invoke("status")["objective"], restored["objective"])

    def test_false_completion_is_rejected_without_losing_prior_state(self):
        self.init()
        rejected = self.invoke("checkpoint", {
            "status": "complete", "phase": "checkpoint", "summary": "Premature completion",
            "roadmap": [{"id": "read", "title": "Read fixture", "state": "complete"}],
            "next_action": None, "verification": [],
        }, expected=2)
        self.assertIn("unresolved criteria", rejected["error"])
        restored = self.invoke("status", extra=("--history", "20"))
        self.assertEqual(restored["status"], "active")
        self.assertEqual(len(restored["recent_checkpoints"]), 1)

    def test_recorded_evidence_and_finished_work_allow_completion(self):
        self.init()
        completed = self.invoke("checkpoint", {
            "status": "complete", "phase": "checkpoint", "summary": "Fixture check passed",
            "roadmap": [{"id": "read", "title": "Read fixture", "state": "complete"}],
            "next_action": None, "verification": self.passed(),
        })
        self.assertEqual(completed["status"], "complete")
        self.assertEqual(self.invoke("status")["verification"][0]["evidence"][0],
                         str(self.artifact))

    def test_changed_environment_invalidates_earlier_verification(self):
        self.init()
        self.invoke("checkpoint", {
            "phase": "verify", "summary": "Fixture passed", "verification": self.passed(),
        })
        self.invoke("checkpoint", {
            "status": "active", "phase": "research", "summary": "Environment changed",
            "environment": {"version": "2.0"},
        })
        self.assertEqual(self.invoke("status")["verification"], [])

    def test_acceptance_change_requires_a_recorded_user_decision(self):
        self.init()
        changed = {
            "phase": "plan", "summary": "Changed fixture criteria",
            "acceptance": [{"id": "new-check", "requirement": "New fixture behavior",
                            "method": "Verify new fixture behavior"}],
        }
        self.invoke("checkpoint", changed, expected=2)
        self.assertEqual(self.invoke("status")["acceptance"][0]["id"], "file-check")
        changed["decision_evidence"] = "Synthetic user decision in this isolated test"
        self.invoke("checkpoint", changed)
        self.assertEqual(self.invoke("status")["acceptance"][0]["id"], "new-check")
        self.assertEqual(self.invoke("status")["verification"], [])

    def test_read_only_operations_do_not_create_missing_databases(self):
        record = self.research()
        empty = self.invoke("lookup", self.query(record), db=self.cache)
        self.assertFalse(empty["cache_available"])
        self.assertFalse(self.cache.exists())
        self.invoke("status", expected=2)
        self.assertFalse(self.db.exists())

    def test_cache_reuse_requires_exact_compatible_prerequisites(self):
        record = self.research()
        self.invoke("research-add", record, db=self.cache)
        query = self.query(record)
        query["environment"]["extensions"].reverse()
        reused = self.invoke("lookup", query, db=self.cache)
        self.assertEqual(len(reused["reusable"]), 1)
        self.assertEqual(reused["reusable"][0]["procedure"], record["procedure"])
        for field, value in (
            ("version", "2.0"), ("build", "fixture-2"), ("architecture", "arm64"),
            ("configuration", "changed-config"), ("extensions", ["Extension A@3"]),
        ):
            incompatible = self.query(record)
            incompatible["environment"][field] = value
            with self.subTest(field=field):
                result = self.invoke("lookup", incompatible, db=self.cache)
                self.assertEqual(result["reusable"], [])
                self.assertIn("environment_mismatch", result["advisory"][0]["reuse_blockers"])

    def test_expired_and_unverified_cache_entries_remain_advisory(self):
        record = self.research()
        record["validated_at"] = (datetime.now(timezone.utc) - timedelta(days=3)).isoformat()
        self.invoke("research-add", record, db=self.cache)
        result = self.invoke("lookup", self.query(record), db=self.cache)
        self.assertEqual(result["reusable"], [])
        self.assertIn("expired", result["advisory"][0]["reuse_blockers"])
        documented = self.research()
        documented["verification_status"] = "documented"
        documented["validated_at"] = None
        self.invoke("research-add", documented, db=self.cache)
        result = self.invoke("lookup", self.query(documented), db=self.cache)
        self.assertEqual(result["reusable"], [])
        self.assertTrue(any("not_locally_verified" in item["reuse_blockers"]
                            for item in result["advisory"]))

    def test_unknown_prerequisites_prevent_reuse(self):
        record = self.research()
        record["environment"]["build"] = "unknown"
        self.invoke("research-add", record, db=self.cache)
        result = self.invoke("lookup", self.query(record), db=self.cache)
        self.assertEqual(result["reusable"], [])
        self.assertIn("unknown_environment_prerequisite",
                      result["advisory"][0]["reuse_blockers"])

    def test_malformed_validation_dates_are_rejected_cleanly(self):
        record = self.research()
        record["validated_at"] = 123
        rejected = self.invoke("research-add", record, db=self.cache, expected=2)
        self.assertIn("Timestamps", rejected["error"])
        self.assertEqual(self.invoke("lookup", self.query(record), db=self.cache)["reusable"], [])

    def test_valid_reuse_has_priority_over_newer_advisory_entries(self):
        record = self.research()
        saved = self.invoke("research-add", record, db=self.cache)
        for _ in range(3):
            advisory = self.research()
            advisory["verification_status"] = "documented"
            advisory["validated_at"] = None
            self.invoke("research-add", advisory, db=self.cache)
        result = self.invoke("lookup", self.query(record), db=self.cache,
                             extra=("--limit", "1"))
        self.assertEqual(result["reusable"][0]["research_id"], saved["research_id"])

    def test_metrics_keep_estimates_unknowns_and_aggregation_separate(self):
        self.init()
        def measurement(name, value, kind, aggregation="sum"):
            return {"name": name, "value": value, "kind": kind,
                    "unit": "count", "source": "isolated fixture", "aggregation": aggregation}
        for value in (3, 5):
            self.invoke("record-metrics", {
                "run_id": "fixture-run", "measurements": [
                    measurement("operations", value, "measured"),
                    measurement("counter", value, "measured", "latest"),
                    measurement("operations", 7, "estimated"),
                    measurement("provider_tokens", None, "unavailable", "latest"),
                ],
            })
        result = self.invoke("metrics")
        values = {(item["name"], item["kind"]): item["value"] for item in result["metrics"]}
        self.assertEqual(values[("operations", "measured")], 8)
        self.assertEqual(values[("operations", "estimated")], 14)
        self.assertEqual(values[("counter", "measured")], 5)
        self.assertIsNone(values[("provider_tokens", "unavailable")])
        self.invoke("record-metrics", {
            "run_id": "fixture-run",
            "measurements": [measurement("provider_tokens", 0, "unavailable")],
        }, expected=2)
        self.assertEqual(self.invoke("metrics")["metrics"], result["metrics"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
