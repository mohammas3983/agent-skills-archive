#!/usr/bin/env python3
"""Local-only task checkpoints, versioned research, and provenance-aware metrics."""

import argparse
from contextlib import contextmanager
from datetime import date, datetime, timedelta, timezone
import hashlib
import json
import math
from pathlib import Path
import sqlite3
import sys
import uuid

SCHEMA_VERSION = 1
PHASES = {"observe", "research", "plan", "execute", "verify", "checkpoint"}
TASK_STATES = {"active", "paused", "stopped", "awaiting_user", "failed", "complete"}
STEP_STATES = {"pending", "active", "blocked", "complete", "skipped"}
RESULTS = {"passed", "failed", "unverified"}
RESEARCH_STATES = {"documented", "locally_verified", "hypothesis", "failed", "deprecated"}
SOURCE_KINDS = {"official", "upstream", "publication", "community", "local"}
METHODS = {"api", "script", "cli", "document", "accessibility", "visual", "hybrid"}
ENV_FIELDS = ("vendor", "product", "version", "build", "os", "architecture", "configuration")
UNKNOWN = {"unknown", "unspecified", "unverified", "?"}
SCHEMA = """
CREATE TABLE tasks (
    id TEXT PRIMARY KEY, title TEXT NOT NULL, project TEXT NOT NULL,
    created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
    manifest TEXT NOT NULL, snapshot TEXT NOT NULL
);
CREATE TABLE checkpoints (
    id INTEGER PRIMARY KEY, task_id TEXT NOT NULL REFERENCES tasks(id),
    recorded_at TEXT NOT NULL, snapshot TEXT NOT NULL
);
CREATE TABLE research (
    id TEXT PRIMARY KEY, vendor TEXT NOT NULL, product TEXT NOT NULL,
    category TEXT NOT NULL, method TEXT NOT NULL, scope TEXT NOT NULL,
    fingerprint TEXT NOT NULL, verification_status TEXT NOT NULL,
    expires_at TEXT NOT NULL, recorded_at TEXT NOT NULL, payload TEXT NOT NULL
);
CREATE INDEX research_lookup ON research(vendor, product, category, method, scope);
CREATE TABLE metric_batches (
    id INTEGER PRIMARY KEY, task_id TEXT NOT NULL REFERENCES tasks(id),
    recorded_at TEXT NOT NULL, payload TEXT NOT NULL
);
"""


def utc_now():
    return datetime.now(timezone.utc)


def timestamp(value=None):
    return (value or utc_now()).isoformat(timespec="seconds").replace("+00:00", "Z")


def parse_time(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Timestamps must be non-empty ISO strings with a timezone")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("Timestamps must include a timezone")
    return parsed.astimezone(timezone.utc)


def text_field(data, name):
    value = data.get(name)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")
    return value.strip()


def choice(data, name, allowed):
    value = text_field(data, name)
    if value not in allowed:
        raise ValueError(f"{name} must be one of: {', '.join(sorted(allowed))}")
    return value


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def read_input(path):
    source = Path(path).expanduser().resolve()
    if source.stat().st_size > 1024 * 1024:
        raise ValueError("Input exceeds 1 MiB; store detailed logs outside the database")
    data = json.loads(source.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError("Input JSON must be an object")
    return data


@contextmanager
def database(path, *, write=False, initialize=False):
    target = Path(path).expanduser().resolve()
    if not target.exists() and not initialize:
        raise FileNotFoundError(f"Database does not exist: {target}")
    if initialize:
        target.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(
        str(target) if write else target.as_uri() + "?mode=ro",
        uri=not write, timeout=5,
    )
    connection.row_factory = sqlite3.Row
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        version = connection.execute("PRAGMA user_version").fetchone()[0]
        if initialize and version == 0:
            tables = connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
            if tables:
                raise ValueError("Existing unversioned database is not a JARVIS database")
            connection.executescript(SCHEMA)
            connection.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
            connection.commit()
            version = SCHEMA_VERSION
        if version != SCHEMA_VERSION:
            raise ValueError(f"Unsupported database schema version: {version}")
        if write:
            connection.execute("PRAGMA journal_mode = WAL")
            connection.execute("BEGIN IMMEDIATE")
        yield connection
        if write:
            connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def criteria(items):
    if not isinstance(items, list) or not items:
        raise ValueError("acceptance must contain at least one explicit criterion")
    seen = set()
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Each acceptance criterion must be an object")
        identifier = text_field(item, "id")
        text_field(item, "requirement")
        text_field(item, "method")
        if identifier in seen:
            raise ValueError(f"Duplicate acceptance criterion: {identifier}")
        seen.add(identifier)
    return items


def roadmap(items):
    if not isinstance(items, list) or not items:
        raise ValueError("roadmap must contain at least one step")
    seen = set()
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Each roadmap step must be an object")
        identifier = text_field(item, "id")
        text_field(item, "title")
        state = choice(item, "state", STEP_STATES)
        if identifier in seen:
            raise ValueError(f"Duplicate roadmap step: {identifier}")
        if state == "skipped":
            text_field(item, "reason")
        seen.add(identifier)
    return items


def verification(items, acceptance):
    if not isinstance(items, list):
        raise ValueError("verification must be a list")
    accepted = {item["id"] for item in acceptance}
    seen = set()
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Each verification result must be an object")
        identifier = text_field(item, "criterion_id")
        result = choice(item, "result", RESULTS)
        if identifier not in accepted or identifier in seen:
            raise ValueError(f"Unknown or duplicate verification criterion: {identifier}")
        evidence = item.get("evidence", [])
        if not isinstance(evidence, list) or any(
            not isinstance(entry, str) or not entry.strip() for entry in evidence
        ):
            raise ValueError("evidence must be a list of non-empty references or observations")
        if result in {"passed", "failed"} and not evidence:
            raise ValueError("Passed/failed checks require recorded evidence")
        seen.add(identifier)
    return items


def task_row(connection, task_id):
    row = connection.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if row is None:
        raise ValueError(f"Unknown task: {task_id}")
    return row


def task_init(connection, task_id, project, title, data):
    project_path = Path(project).expanduser().resolve()
    if not project_path.is_dir():
        raise ValueError("project must be an existing directory")
    text_field(data, "objective")
    criteria(data.get("acceptance"))
    roadmap(data.get("roadmap"))
    if not isinstance(data.get("environment", {}), dict):
        raise ValueError("environment must be an object")
    if connection.execute("SELECT 1 FROM tasks WHERE id = ?", (task_id,)).fetchone():
        raise ValueError("Task already exists; use status and checkpoint instead of reinitializing")
    created = timestamp()
    snapshot = {
        "status": "active", "phase": "observe", "summary": "Task initialized",
        "roadmap": data["roadmap"], "verification": [],
        "next_action": data.get("next_action", data["roadmap"][0]["title"]),
        "latest_action": "Initialized persistent task state",
        "automation_method": None, "user_question": None,
    }
    connection.execute(
        "INSERT INTO tasks VALUES (?, ?, ?, ?, ?, ?, ?)",
        (task_id, title, str(project_path), created, created, encode(data), encode(snapshot)),
    )
    connection.execute(
        "INSERT INTO checkpoints(task_id, recorded_at, snapshot) VALUES (?, ?, ?)",
        (task_id, created, encode({**snapshot, "acceptance": data["acceptance"],
                                  "environment": data.get("environment", {})})),
    )
    return {"task_id": task_id, "status": "active", "criteria": len(data["acceptance"])}


def checkpoint(connection, task_id, data):
    row = task_row(connection, task_id)
    manifest, snapshot = json.loads(row["manifest"]), json.loads(row["snapshot"])
    text_field(data, "summary")
    choice(data, "phase", PHASES)
    allowed = {
        "status", "phase", "summary", "roadmap", "verification", "next_action",
        "latest_action", "automation_method", "user_question", "environment",
        "acceptance", "decision_evidence", "invalidate_verification",
    }
    unexpected = set(data) - allowed
    if unexpected:
        raise ValueError(f"Unknown checkpoint fields: {', '.join(sorted(unexpected))}")
    invalidate = data.get("invalidate_verification", False)
    if not isinstance(invalidate, bool):
        raise ValueError("invalidate_verification must be boolean")
    if "acceptance" in data and data["acceptance"] != manifest["acceptance"]:
        text_field(data, "decision_evidence")
        manifest["acceptance"] = criteria(data["acceptance"])
        invalidate = True
    if "environment" in data:
        if not isinstance(data["environment"], dict):
            raise ValueError("environment must be an object")
        if data["environment"] != manifest.get("environment", {}):
            invalidate = True
        manifest["environment"] = data["environment"]
    if invalidate:
        snapshot["verification"] = []
    snapshot.update({key: value for key, value in data.items()
                     if key not in {"acceptance", "environment", "invalidate_verification"}})
    choice(snapshot, "status", TASK_STATES)
    roadmap(snapshot["roadmap"])
    verification(snapshot["verification"], manifest["acceptance"])
    if snapshot.get("automation_method") is not None:
        choice(snapshot, "automation_method", METHODS)
    if snapshot["status"] == "complete":
        passed = {item["criterion_id"] for item in snapshot["verification"]
                  if item["result"] == "passed"}
        missing = {item["id"] for item in manifest["acceptance"]} - passed
        if missing:
            raise ValueError(f"Completion rejected; unresolved criteria: {', '.join(sorted(missing))}")
        if any(step["state"] not in {"complete", "skipped"} for step in snapshot["roadmap"]):
            raise ValueError("Completion rejected; unfinished roadmap steps")
        if snapshot.get("next_action") is not None or snapshot.get("user_question"):
            raise ValueError("Completion rejected; next_action or user_question remains unresolved")
    recorded = timestamp()
    connection.execute(
        "UPDATE tasks SET updated_at = ?, manifest = ?, snapshot = ? WHERE id = ?",
        (recorded, encode(manifest), encode(snapshot), task_id),
    )
    cursor = connection.execute(
        "INSERT INTO checkpoints(task_id, recorded_at, snapshot) VALUES (?, ?, ?)",
        (task_id, recorded, encode({**snapshot, "acceptance": manifest["acceptance"],
                                   "environment": manifest.get("environment", {})})),
    )
    return {"task_id": task_id, "checkpoint_id": cursor.lastrowid,
            "status": snapshot["status"], "phase": snapshot["phase"]}


def status(connection, task_id, history=0):
    row = task_row(connection, task_id)
    manifest = json.loads(row["manifest"])
    result = {
        "task_id": task_id, "title": row["title"], "project": row["project"],
        "objective": manifest["objective"], "updated_at": row["updated_at"],
        "environment": manifest.get("environment", {}),
        "acceptance": manifest["acceptance"], **json.loads(row["snapshot"]),
    }
    if history:
        rows = connection.execute(
            "SELECT id, recorded_at, snapshot FROM checkpoints WHERE task_id = ? "
            "ORDER BY id DESC LIMIT ?", (task_id, history),
        ).fetchall()
        result["recent_checkpoints"] = [
            {"id": item["id"], "recorded_at": item["recorded_at"],
             "status": json.loads(item["snapshot"])["status"],
             "summary": json.loads(item["snapshot"])["summary"]} for item in rows
        ]
    return result


def environment(data):
    if not isinstance(data, dict):
        raise ValueError("environment must be an object")
    normalized = {field: text_field(data, field) for field in ENV_FIELDS}
    extensions = data.get("extensions")
    if not isinstance(extensions, list) or any(
        not isinstance(item, str) or not item.strip() for item in extensions
    ):
        raise ValueError("extensions must be a list; include extension versions where relevant")
    normalized["extensions"] = sorted(set(item.strip() for item in extensions))
    return normalized


def fingerprint(data):
    return hashlib.sha256(encode(environment(data)).encode("utf-8")).hexdigest()


def research_add(connection, data):
    app = environment(data.get("environment"))
    category = text_field(data, "task_category")
    method = choice(data, "automation_method", METHODS)
    scope = choice(data, "scope", {"general", "project"})
    source_kind = choice(data, "source_kind", SOURCE_KINDS)
    verified = choice(data, "verification_status", RESEARCH_STATES)
    text_field(data, "summary")
    text_field(data, "verification_strategy")
    sources = data.get("sources", [])
    if not isinstance(sources, list):
        raise ValueError("sources must be a list")
    for source in sources:
        if not isinstance(source, dict):
            raise ValueError("Each source must be an object")
        url = text_field(source, "url")
        if not url.startswith(("https://", "http://")):
            raise ValueError("Web source URLs must use http or https; use evidence for local paths")
        date.fromisoformat(text_field(source, "accessed_at"))
    if source_kind != "local" and not sources:
        raise ValueError("Non-local research requires actual source URLs and access dates")
    evidence = data.get("evidence", [])
    if not isinstance(evidence, list) or any(
        not isinstance(item, str) or not item.strip() for item in evidence
    ):
        raise ValueError("research evidence must be a list of non-empty references")
    if verified == "locally_verified" and not evidence:
        raise ValueError("Local verification requires recorded test evidence")
    if verified == "locally_verified":
        text_field(data, "procedure")
    ttl = data.get("ttl_days")
    if isinstance(ttl, bool) or not isinstance(ttl, (int, float)) or not math.isfinite(ttl) or ttl <= 0:
        raise ValueError("ttl_days must be an explicit finite positive number")
    now = utc_now()
    validation = data.get("validated_at")
    if verified == "locally_verified" and not validation:
        raise ValueError("Local verification requires validated_at")
    validated_at = parse_time(validation) if validation else None
    if validated_at and validated_at > now + timedelta(minutes=5):
        raise ValueError("Validation timestamp cannot be in the future")
    payload = {
        **data, "environment": app, "recorded_at": timestamp(now),
        "expires_at": timestamp((validated_at or now) + timedelta(days=ttl)),
    }
    identifier = str(uuid.uuid4())
    connection.execute(
        "INSERT INTO research VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (identifier, app["vendor"], app["product"], category, method, scope,
         fingerprint(app), verified, payload["expires_at"], timestamp(now), encode(payload)),
    )
    return {"research_id": identifier, "verification_status": verified,
            "expires_at": payload["expires_at"]}


def lookup(connection, data, limit=5):
    app = environment(data.get("environment"))
    category = text_field(data, "task_category")
    method = choice(data, "automation_method", METHODS)
    scope = choice(data, "scope", {"general", "project"})
    requested = fingerprint(app)
    unknown = any(value.casefold() in UNKNOWN for field, value in app.items()
                  if field != "extensions") or any(item.casefold() in UNKNOWN for item in app["extensions"])
    rows = connection.execute(
        "SELECT * FROM research WHERE vendor = ? AND product = ? AND category = ? "
        "AND method = ? AND scope = ? "
        "ORDER BY (fingerprint = ? AND verification_status = 'locally_verified' "
        "AND expires_at > ?) DESC, (fingerprint = ?) DESC, recorded_at DESC, rowid DESC LIMIT ?",
        (app["vendor"], app["product"], category, method, scope,
         requested, timestamp(), requested, limit),
    ).fetchall()
    result = {"cache_available": True, "reusable": [], "advisory": []}
    for row in rows:
        payload = json.loads(row["payload"])
        reasons = []
        if row["fingerprint"] != requested:
            reasons.append("environment_mismatch")
        if unknown:
            reasons.append("unknown_environment_prerequisite")
        if payload["verification_status"] != "locally_verified":
            reasons.append("not_locally_verified")
        if parse_time(payload["expires_at"]) <= utc_now():
            reasons.append("expired")
        item = {"research_id": row["id"], "summary": payload["summary"],
                "verification_status": payload["verification_status"],
                "sources": payload.get("sources", []), "evidence": payload.get("evidence", []),
                "expires_at": payload["expires_at"],
                "limitations": payload.get("limitations", []),
                "uncertainties": payload.get("uncertainties", []),
                "prerequisites": payload.get("prerequisites", []),
                "procedure": payload.get("procedure"),
                "verification_strategy": payload["verification_strategy"],
                "environment": payload["environment"]}
        if reasons:
            result["advisory"].append({**item, "reuse_blockers": reasons})
        else:
            result["reusable"].append(item)
    return result


def record_metrics(connection, task_id, data):
    task_row(connection, task_id)
    text_field(data, "run_id")
    if data.get("variant") is not None:
        choice(data, "variant", {"screenshot_first", "api_first", "hybrid_cached"})
    measurements = data.get("measurements")
    if not isinstance(measurements, list) or not measurements:
        raise ValueError("measurements must be a non-empty list")
    for item in measurements:
        if not isinstance(item, dict):
            raise ValueError("Each measurement must be an object")
        text_field(item, "name")
        text_field(item, "unit")
        text_field(item, "source")
        kind = choice(item, "kind", {"measured", "estimated", "unavailable"})
        choice(item, "aggregation", {"sum", "latest"})
        value = item.get("value")
        if kind == "unavailable":
            if value is not None:
                raise ValueError("Unavailable measurements must have a null value")
        elif isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
            raise ValueError("Measured/estimated values must be finite non-negative numbers")
        if item["unit"] == "ratio" and value is not None and value > 1:
            raise ValueError("Ratio values must be between zero and one")
    recorded = timestamp()
    cursor = connection.execute(
        "INSERT INTO metric_batches(task_id, recorded_at, payload) VALUES (?, ?, ?)",
        (task_id, recorded, encode(data)),
    )
    return {"task_id": task_id, "batch_id": cursor.lastrowid, "measurements": len(measurements)}


def metrics(connection, task_id):
    task_row(connection, task_id)
    groups = {}
    rows = connection.execute(
        "SELECT * FROM metric_batches WHERE task_id = ? ORDER BY id", (task_id,),
    ).fetchall()
    for row in rows:
        batch = json.loads(row["payload"])
        for item in batch["measurements"]:
            key = (batch["run_id"], batch.get("variant"), item["name"], item["kind"],
                   item["unit"], item["aggregation"])
            if key not in groups:
                groups[key] = {
                    "run_id": key[0], "variant": key[1], "name": key[2], "kind": key[3],
                    "unit": key[4], "aggregation": key[5], "value": item.get("value"),
                    "observations": 0, "sources": [],
                }
            group = groups[key]
            if group["observations"] and item["kind"] != "unavailable" and item["aggregation"] == "sum":
                group["value"] += item["value"]
            elif item["aggregation"] == "latest":
                group["value"] = item.get("value")
            group["observations"] += 1
            group["last_recorded_at"] = row["recorded_at"]
            if item["source"] not in group["sources"]:
                group["sources"].append(item["source"])
    return {"task_id": task_id, "metrics": list(groups.values()),
            "note": "Kinds, runs, variants, units, and aggregation modes are kept separate."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command in ("task-init", "checkpoint", "status", "research-add", "lookup",
                    "record-metrics", "metrics"):
        sub = subparsers.add_parser(command)
        sub.add_argument("--db", required=True, help="Explicit local SQLite path")
        if command in {"task-init", "checkpoint", "status", "record-metrics", "metrics"}:
            sub.add_argument("--task-id", required=True)
        if command in {"task-init", "checkpoint", "research-add", "lookup", "record-metrics"}:
            sub.add_argument("--input", required=True, help="UTF-8 JSON file")
        if command == "task-init":
            sub.add_argument("--project", required=True)
            sub.add_argument("--title", required=True)
        if command == "status":
            sub.add_argument("--history", type=int, default=0, choices=range(0, 21))
        if command == "lookup":
            sub.add_argument("--limit", type=int, default=5, choices=range(1, 26))
    args = parser.parse_args(argv)
    data = read_input(args.input) if hasattr(args, "input") else None
    write = args.command not in {"status", "lookup", "metrics"}
    initialize = args.command in {"task-init", "research-add"}
    if args.command == "lookup" and not Path(args.db).expanduser().resolve().exists():
        environment(data.get("environment"))
        choice(data, "automation_method", METHODS)
        choice(data, "scope", {"general", "project"})
        text_field(data, "task_category")
        return {"cache_available": False, "reusable": [], "advisory": []}
    with database(args.db, write=write, initialize=initialize) as connection:
        if args.command == "task-init":
            return task_init(connection, args.task_id, args.project, args.title, data)
        if args.command == "checkpoint":
            return checkpoint(connection, args.task_id, data)
        if args.command == "status":
            return status(connection, args.task_id, args.history)
        if args.command == "research-add":
            return research_add(connection, data)
        if args.command == "lookup":
            return lookup(connection, data, args.limit)
        if args.command == "record-metrics":
            return record_metrics(connection, args.task_id, data)
        return metrics(connection, args.task_id)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(encode(main()))
    except (ValueError, OSError, sqlite3.Error, OverflowError, TypeError) as error:
        print(encode({"error": str(error)}))
        sys.exit(2)
