# Implementing the JARVIS Windows runtime

Read this reference only when building/extending JARVIS itself or assessing whether a host supplies its control guarantees.

The supplied user specification is an extension. Find the original project requirements before changing an existing implementation. Preserve Computer Use, explicit activation, the blue desktop-control overlay, human takeover, floating controls, roadmap, chat, Pause/Resume/Stop, and engineering-software support.

## Separate durable state from action authority

Persist roadmap/checkpoints, research, decisions, verification evidence, and metrics. Treat desktop-control authorization as live state: never restore an active control grant solely from a database after restart or reconnect.

The local helper in this skill records evidence and state. It does not implement an input gate, model worker, panel, emergency stop, research connector, or process supervisor.

## Control architecture

Keep a responsive event-driven control plane independent of model reasoning, web research, and long engineering jobs. Every input-producing adapter must pass the same control gate. Model output is a proposed action, not a direct bypass around that gate.

Use explicit states such as idle, researching, planning, executing, verifying, paused, takeover, stopped, and complete. At startup remain idle and release desktop control. Explicit activation permits the specified task; desktop input still requires the appropriate current grant.

Before acquiring input, check the live grant, cancellation/generation token, target application, and current observed state. Prevent stale responses from prior generations from reacquiring input or dispatching queued actions.

Pause stops subsequent dispatch. Stop cancels queued/in-flight task work where supported and releases control. Emergency stop releases input immediately and blocks further dispatch even if a worker is hung. Human takeover revokes desktop authority and prevents automatic reacquisition. Resume after takeover requires an explicit user grant and a fresh observation of window/focus/layout/DPI and project state.

Use cancellable operations or bounded adapter steps so the control plane stays responsive. For non-cancellable third-party simulations, separate the job process from desktop input authority and accurately report what continues. Do not kill unrelated user-owned processes or discard unsaved work.

If the user intervenes during research, prevent subsequent execution until the correction is processed. Research alone must not activate the blue overlay. Display it only for an actually held active desktop-control session; remove it on release.

## Floating panel

Show current application, execution phase, research/planning/execution/verification state, current task/roadmap progress, latest confirmed action, current error or user decision, and active automation method. Optionally show measured research/token statistics.

Drive updates from events with sequence/generation identifiers. Represent latest confirmed actions separately from queued proposals. Chat, Pause, Resume, Stop, Emergency Stop, and human takeover must work while a model request, web lookup, or engineering process is delayed or failed.

Restore persisted roadmap/chat as appropriate without restarting execution or claiming desktop authority. Finish by releasing task-owned input sessions, handles, overlays, timers, and processes, while preserving results and unrelated applications.

## Research, strategy, and efficiency engines

Implement actual search/page retrieval with source preservation and version-aware cache matching. Keep private project data out of external queries unless explicitly authorized. Missing web capability is a visible state, not a simulated successful search.

Choose methods through capability discovery and compatibility/reliability/risk/verification assessment. Provide generic discovery for a previously unsupported application. Use existing official APIs/scripts/CLIs when reliable; support a justified visual fallback.

Integrate prompt caching or model routing only when the connected provider actually supports it. Keep user-selected model constraints and disclose material routing changes. Distinguish measured tokens/costs from estimates and unavailable telemetry.

## Product acceptance evidence

Do not mark these complete merely because corresponding code or buttons exist:

| Requirement | Evidence to demonstrate |
| --- | --- |
| Task-aware research | A new engineering task produces real search/fetch records and a sourced brief |
| Version compatibility | Installed release/build/prerequisites match the selected interface |
| Knowledge reuse | A valid matching procedure is reused; expiry/version/configuration changes invalidate reuse |
| Generic discovery | An application without a custom adapter can enter supported discovery and justify a method |
| Method selection | The decision reflects actual capability and verification, including a sensible fallback |
| Efficient execution | Recorded operations show avoided unchanged screenshots/calls without losing required verification |
| Persistent roadmap | A restart restores task progress and next action without restoring input authority |
| Responsive controls | Chat/pause/stop/takeover work under delayed, failed, and unresponsive workers |
| Independent verification | Real engineering criteria pass with reproducible output evidence |
| Runtime/token metrics | Instrumentation distinguishes measured, estimated, cached, and unavailable values |
| Explicit activation | Startup/reconnect does not dispatch task or desktop actions |
| Resource release | Completion/stop releases owned control/resources and prevents stale reactivation |

Include emergency-stop and takeover scenarios during active research and execution, plus stale worker responses after stop. Reuse the project's own suitable test harness; do not replace a working control architecture solely to match these example state names.

Use [efficiency-and-benchmarks.md](efficiency-and-benchmarks.md) for the three required benchmark variants. Report missing base requirements or external prerequisites as unresolved; never invent an original JARVIS implementation.
