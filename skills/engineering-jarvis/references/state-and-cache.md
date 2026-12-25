# Persistent state and cache

Use 'scripts/jarvis_state.py' with Python 3.10 or later. It uses only the standard library, accepts UTF-8 JSON files, emits concise JSON, and makes no network/model/desktop calls. Every command receives an explicit database path.

## Storage boundaries

- Project tasks, private research, checkpoints, and metrics: a project-local '.jarvis/state.sqlite3', or the project's existing designated local-state location.
- General, reusable, non-private research: '$CODEX_HOME/engineering-jarvis/knowledge.sqlite3', falling back to '~/.codex/engineering-jarvis/knowledge.sqlite3'.
- Full logs, baselines, downloaded documents, and output artifacts: separate local files, referenced by path.

Create task state only after the skill is activated for an actual task. Keep machine-local databases/private evidence out of tracked commits and external uploads using the project's established exclusion mechanism. Do not change shared ignore rules without need. This cache is separate from the host's generated memory system.

The helper's task status/phase is separate from the live DesktopOwnershipController states in [desktop-control-p0.md](desktop-control-p0.md). Never use a restored SQLite row as an active input lease. This helper supplies no IPC event stream, message delivery acknowledgment, host steering, input monitoring, native panel, or emergency-stop service. Product orchestration must implement those components and may reference these durable checkpoints; its acceptance evidence is defined in [desktop-acceptance.md](desktop-acceptance.md).

## Commands

In PowerShell, use actual verified paths. These examples assume the installed skill and the current project folder:

~~~powershell
$jarvisScript = 'C:\Users\irans\.codex\skills\engineering-jarvis\scripts\jarvis_state.py'
$jarvisProject = (Get-Location).Path
$jarvisDb = Join-Path $jarvisProject '.jarvis\state.sqlite3'
python $jarvisScript task-init --db $jarvisDb --task-id 'engineering-task' --project $jarvisProject --title 'Engineering task' --input '.jarvis\task.json'
python $jarvisScript status --db $jarvisDb --task-id 'engineering-task' --history 3
python $jarvisScript checkpoint --db $jarvisDb --task-id 'engineering-task' --input '.jarvis\checkpoint.json'
python $jarvisScript record-metrics --db $jarvisDb --task-id 'engineering-task' --input '.jarvis\metrics.json'
python $jarvisScript metrics --db $jarvisDb --task-id 'engineering-task'
~~~

Create the input JSON with normal file tools. Do not concatenate untrusted text into shell commands. Replace the example objective, criteria, project paths, and evidence with the user's actual task.

## Task initialization

~~~json
{
  "objective": "Complete the requested model modification",
  "environment": {},
  "acceptance": [
    {
      "id": "model-validation",
      "requirement": "The final model compiles, simulates, and satisfies the user's specified properties",
      "method": "Run the actual model and check the supplied numerical criteria",
      "tolerance": null
    }
  ],
  "roadmap": [
    {"id": "discovery", "title": "Identify environment and research interfaces", "state": "pending"},
    {"id": "implementation", "title": "Implement the requested change", "state": "pending"},
    {"id": "validation", "title": "Verify criteria and reopen outputs", "state": "pending"}
  ],
  "next_action": "Identify installed product version and build"
}
~~~

An empty initial environment represents unfinished observation. Research cache queries require a full environment fingerprint. A null tolerance is unresolved, not a license to choose one.

Task IDs must be unique within their database. Reinitializing an existing task is rejected; retrieve 'status' and continue with a checkpoint.

## Checkpoints

'phase' and 'summary' are required. Other fields retain their previous values unless provided. 'roadmap' and 'verification', when supplied, replace their entire corresponding lists; include every still-current result. Suitable fields:

~~~json
{
  "status": "active",
  "phase": "verify",
  "summary": "The requested edit is saved; numerical validation remains",
  "latest_action": "Saved the revised model",
  "automation_method": "script",
  "next_action": "Run simulation and evaluate the specified output properties",
  "user_question": null,
  "invalidate_verification": true
}
~~~

Statuses: active, paused, stopped, awaiting_user, failed, complete. Phases: observe, research, plan, execute, verify, checkpoint. Roadmap states: pending, active, blocked, complete, skipped; skipped steps require a reason.

Supply 'invalidate_verification: true' after modifying previously checked outputs. Environment or acceptance changes also invalidate earlier results. Updating acceptance requires 'decision_evidence' recording the user's actual scope decision; this is an audit note, not manufactured authorization.

Verification entries use 'criterion_id', 'result' (passed/failed/unverified), and an 'evidence' list of actual command results, log/artifact paths, or measured observations. Passed/failed checks require evidence. The helper does not execute those checks or prove the contents of the evidence.

Completion requires a passed result for every acceptance criterion, no unfinished roadmap steps, 'next_action: null', and no pending user question. Invalid completion updates are rejected atomically, preserving the previous checkpoint. Be truthful about underlying tests; a database gate cannot substitute for engineering validation.

## Research records and lookup

'research-add' creates a cache database when necessary. 'lookup' is read-only: a missing cache returns an empty result and is not created.

~~~powershell
$jarvisCache = 'C:\Users\irans\.codex\engineering-jarvis\knowledge.sqlite3'
python $jarvisScript research-add --db $jarvisCache --input '.jarvis\research-record.json'
python $jarvisScript lookup --db $jarvisCache --input '.jarvis\research-query.json' --limit 5
~~~

Research JSON contains:

- 'environment': strings for vendor, product, version, build, os, architecture, configuration; 'extensions' is a list of identifiers including versions. Include license/runtime prerequisites in configuration and a separate prerequisites list where useful.
- 'task_category', 'automation_method' (api/script/cli/document/accessibility/visual/hybrid), and 'scope' (general/project).
- 'source_kind' (official/upstream/publication/community/local) and 'verification_status' (documented/locally_verified/hypothesis/failed/deprecated).
- 'summary', 'verification_strategy', 'sources' with actual http(s) URL and 'accessed_at' in YYYY-MM-DD form, and optional limitations/uncertainties/prerequisites.
- 'procedure' describing the reproducible successful steps, 'evidence' containing real validation references, and 'validated_at' as a timezone-aware ISO timestamp for locally_verified records.
- 'ttl_days': an explicit positive expiration policy selected for the source/task; no universal expiration is assumed.

A query contains only environment, task_category, automation_method, and scope. Empty extensions means none; use the literal 'unknown' if extension discovery is unfinished.

'reusable' includes only locally_verified, unexpired entries with an exact normalized environment match. Unknown prerequisites prevent automatic reuse. 'advisory' includes related entries and reuse blockers such as environment_mismatch, not_locally_verified, expired, and unknown_environment_prerequisite.

Sorting extension identifiers makes order irrelevant; extension/version, build, OS/architecture, configuration, and category/method changes remain material. Manually revalidate changed documentation and prerequisites even if the helper still matches.

## Metrics

'record-metrics' accepts a run_id, optional benchmark variant (screenshot_first/api_first/hybrid_cached), and a measurements list. Each entry requires name, value, unit, source, kind, and aggregation:

~~~json
{
  "run_id": "validation-01",
  "measurements": [
    {"name": "api_operations", "value": 3, "unit": "count", "source": "local operation log", "kind": "measured", "aggregation": "sum"},
    {"name": "input_tokens", "value": null, "unit": "tokens", "source": "provider telemetry unavailable", "kind": "unavailable", "aggregation": "latest"}
  ]
}
~~~

Use 'sum' for independent increments and 'latest' for cumulative counters or gauges. Keep elapsed task time separate from overlapping phase durations. Record input/output/cached tokens, requests, searches, screenshots, GUI/API operations, retries, interventions, pass rate, and API cost where available.

'metrics' keeps measured, estimated, and unavailable values, runs, variants, units, and aggregation modes separate. Missing telemetry stays null rather than zero. Use a currency unit for cost and record its actual pricing/billing source.

## Helper verification

Run 'python -B scripts/verify_jarvis_state.py' after helper changes. Its isolated temporary workspace checks actual restart recovery, rejected false completion, verification invalidation, cache matching/expiry, read-only cache behavior, and metric provenance. It performs no engineering simulation or desktop-control benchmark.
