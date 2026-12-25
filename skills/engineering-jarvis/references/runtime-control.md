# Implementing the JARVIS Windows runtime

Read this reference when the user asks to build, extend, or repair the JARVIS Windows agent. Read [desktop-control-p0.md](desktop-control-p0.md) for the mandatory native panel, overlay, ownership controller, IPC, chat, and manual-input contract; [desktop-acceptance.md](desktop-acceptance.md) defines the real Windows acceptance gate. [windows-computer-use.md](windows-computer-use.md) documents the existing input backend, not a substitute for those components.

The research/efficiency extension and newer [P0 corrective specification](user-corrective-specification.md) extend the original project. Find its requirements and source before changing an existing implementation. Preserve Computer Use, explicit activation, the blue desktop-control overlay, human takeover, floating controls, roadmap, real chat, Pause/Resume/Stop, engineering-software support, research/cache, and efficiency. Audit and repair working architecture; do not start again from scratch. A skill-only update does not authorize resuming a paused engineering task or establish product completion.

## Separate durable state from action authority

Persist roadmap/checkpoints, research, decisions, verification evidence, and metrics. Treat desktop-control authorization as live state: never restore an active control grant solely from a database after restart or reconnect.

The SQLite helper records evidence and task state; it does not supply a native panel, event channel, chat delivery, input lease, or emergency-stop service. Use the existing '@oai/sky' backend where supported, with a real runtime ownership gateway for all GUI input. Availability of the backend alone is not complete JARVIS integration. Implement missing product components during authorized product work, and disclose any explicitly selected limited fallback as failing complete P0 acceptance.

## Control architecture

Keep a responsive event-driven control plane independent of model reasoning, web research, and long engineering jobs. Every input-producing adapter must pass the same control gate. Model output is a proposed action, not a direct bypass around that gate.

Separate task phase/status from desktop ownership. Map existing names to USER_CONTROL, AI_CONTROL, PAUSING, PAUSED, WAITING_FOR_USER, STOPPING, and STOPPED as specified in [desktop-control-p0.md](desktop-control-p0.md). At startup remain inactive without an input lease. Explicit activation permits the specified task; input still requires the current live grant. The panel's HUMAN_CONTROL label represents USER_CONTROL with a human-takeover reason and a paused task.

Before acquiring input and at backend dispatch, check active session, live grant, cancellation/generation token, target window, and current observed state. Prevent stale responses from prior generations from reacquiring input or dispatching queued actions. Recheck between bounded input chunks; a wrapper-only check before an uninterruptible batch is insufficient. Focus-changing and accessibility actions share this gate.

Pause revokes the lease before stopping subsequent dispatch. Stop cancels queued/in-flight task work where supported and releases control. Emergency stop blocks local input independently of the host/worker. Physical mouse/keyboard input and deliberate panel interaction revoke desktop authority, reject queued actions, safely release task-owned held inputs, and hide overlay/halo without swallowing human input. Detect takeover in runtime code, with task-scoped monitoring and no stored keystroke content. Resume after takeover requires an explicit user grant, a fresh observation of window/focus/layout/DPI and project state, reconciliation, and a new lease; never use an inactivity timer to resume.

Use cancellable operations or bounded adapter steps so the control plane stays responsive. For non-cancellable third-party simulations, separate the job process from desktop input authority and accurately report what continues. Do not kill unrelated user-owned processes or discard unsaved work.

If the user intervenes during research, prevent subsequent execution until the correction is processed. Research alone must not activate the blue overlay. Display it only for an actually held active desktop-control session; remove it on release.

## Native floating panel and host integration

Implement a genuine Engineering JARVIS Control Panel executable/native window plus a separate transparent, non-activating, click-through overlay and actual-cursor halo. Honor themes, Persian RTL/English, DPI, multi-monitor behavior, dragging/resizing/collapse/minimize, and on-demand launch. Apply the command/event and question/manual flow contract in [desktop-control-p0.md](desktop-control-p0.md).

Show current application, execution phase, research/planning/execution/verification state, current task/roadmap progress, latest confirmed action, current error or user decision, and active automation method. Optionally show measured research/token statistics.

Drive updates from authenticated local events with sequence/generation identifiers and reconnect snapshots. Represent latest confirmed actions separately from queued proposals. Connect every control to a real runtime handler. Persist chat IDs/statuses, deliver corrections and correlated answers to the executing agent, and show its actual replies; host receipt is different from task application. Verify a documented host steering/cancellation interface for the actual session. MCP alone does not guarantee live interruption. Disclose unavailable host integration rather than inventing a successful connection.

Chat, Pause, Resume, Stop, Emergency Stop, and human takeover must work while a model request, web lookup, or engineering process is delayed or failed. Asking a question or entering manual mode releases GUI ownership first; the agent must not type, move the pointer, or steal focus until the appropriate explicit continuation and reconciliation.

Restore persisted roadmap/chat as appropriate without restarting execution or claiming desktop authority. Finish by releasing task-owned input sessions, handles, overlays, timers, and processes, while preserving results and unrelated applications.

## Research, strategy, and efficiency engines

Implement actual search/page retrieval with source preservation and version-aware cache matching. Keep private project data out of external queries unless explicitly authorized. Missing web capability is a visible state, not a simulated successful search.

Choose methods through capability discovery and compatibility/reliability/risk/verification assessment. Provide generic discovery for a previously unsupported application. Use existing official APIs/scripts/CLIs when reliable; support a justified visual fallback.

Integrate prompt caching or model routing only when the connected provider actually supports it. Keep user-selected model constraints and disclose material routing changes. Distinguish measured tokens/costs from estimates and unavailable telemetry.

## Product acceptance evidence

The user's P0 gate requires all eight Windows demonstrations and artifacts in [desktop-acceptance.md](desktop-acceptance.md): activation, visible real input, actual physical takeover, reconciled resume, real task-changing chat, question/manual flow, stop, and complete inactivity. Include native source/IPC/host adapter paths, build/run workflow, real desktop/panel screenshots, ownership logs, automated results, and a manual physical test report. Mark unavailable physical testing NOT VERIFIED; compilation and SQLite tests do not complete this gate.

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

Include emergency-stop and takeover scenarios during active research and execution, plus stale worker responses after stop. Reuse the project's own suitable harness and functioning architecture; make any state-name mapping explicit and preserve the required observable semantics.

Use [efficiency-and-benchmarks.md](efficiency-and-benchmarks.md) for the three required benchmark variants. Report missing base requirements or external prerequisites as unresolved; never invent an original JARVIS implementation.
