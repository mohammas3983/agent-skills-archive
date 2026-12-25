# P0: Real Windows panel and visible AI ownership

Read for JARVIS runtime implementation/repair or to check that an installed integration supports the complete desktop experience. This is an implementation contract, not evidence that its components already exist. The exact user request is [user-corrective-specification.md](user-corrective-specification.md). Use [desktop-acceptance.md](desktop-acceptance.md) for demonstration and evidence.

## Inspect and repair the existing product

Find the owning project, original requirements, instructions, current source, working-tree changes, build/run workflow, and integration configuration. Identify the panel, overlay, orchestrator, input backend, ownership gate, host adapter, and IPC implementations. Record each as implemented and tested, implemented but unverified, absent, or unavailable. Do not infer an implementation from a Markdown description, SQLite record, frontend component, or dependency declaration.

Preserve working modules, existing Computer Use, version-aware research/cache, persistent planning, chat, engineering adapters, verification, and token optimization. Extend the existing architecture; do not start over or add frameworks merely to match an example. If no product source is found, report that finding instead of pretending a previous implementation was audited.

Follow the user's corrective order: audit, gap list, short plan, native panel, blue overlay, ownership synchronization, physical takeover, working controls, real agent chat, question/manual flow, Windows end-to-end tests, fixes, verified report. Defer unrelated features until these P0 requirements work. Keep GUI input disabled while the partially integrated system cannot enforce ownership.

## One authoritative control path

Implement and exercise both paths:

~~~text
Agent Host <-> JARVIS Integration Adapter <-> Task Orchestrator
Task Orchestrator <-> DesktopOwnershipController <-> Windows Input Runtime
Task Orchestrator <-> Authenticated Local Event/Command Channel <-> Floating Panel
DesktopOwnershipController -> AI Overlay and cursor halo
~~~

The panel and overlay are separate OS windows. The panel accepts normal user interaction; the overlay is non-activating and click-through. Neither may bypass the controller to inject input. All adapters share the same authority gate, including mouse, keyboard, accessibility mutations, and focus-changing operations. Keep controls responsive independently of model reasoning, web requests, and long simulation jobs.

## DesktopOwnershipController

Implement a real component named 'DesktopOwnershipController', or retain a functioning equivalent with an explicit mapping. Use these observable states, separate from engineering phase and persisted task status:

| State | Input authority and behavior |
| --- | --- |
| USER_CONTROL | User owns the desktop; no AI GUI dispatch or overlay |
| AI_CONTROL | Current session and lease permit input to the verified target; overlay/halo visible |
| PAUSING | Lease already revoked; cancel pending dispatch and release owned held input |
| PAUSED | No AI input; checkpoint preserved; Resume is an explicit request |
| WAITING_FOR_USER | No AI input; question/manual card active |
| STOPPING | Dispatch permanently blocked for this generation; task cleanup underway |
| STOPPED | No lease, automation, overlay, input monitoring, or task workers remain |

Physical takeover revokes authority first, then enters USER_CONTROL with reason 'human_takeover' and a paused task. Display 'HUMAN_CONTROL' / 'Paused — Human Control' in the panel as this state's user-facing label. Do not invent an eighth incompatible controller state to satisfy the label. PAUSED without takeover can have a different pause reason. Startup, crash recovery, reconnect, and checkpoint restoration never restore AI_CONTROL from disk.

For every action validate the active session identity, live state, current lease generation/fencing token, cancellation status, current target window identity, and valid observation. Reject old-session, canceled, expired, wrong-target, or stale-generation requests even if previously queued. Recheck inside the backend immediately before injection, with cancellation between bounded chunks of typing/drag/scroll operations. A JavaScript wrapper that checks once and then starts an uninterruptible batch cannot enforce the requirement.

On physical takeover, panel intervention, pause, stop, emergency stop, disconnect, or controller failure: atomically revoke the lease and advance its generation, reject queued work, interrupt in-flight input where supported, safely release only keys/buttons injected and held by this session, hide the overlay/halo, notify the orchestrator/panel, and persist a checkpoint. Do not release unrelated user-held inputs or terminate the user's applications. Cleanup must remain possible after revocation without reopening general input dispatch.

Emergency stop must block injection locally even when a model/worker is hung; notifying the host can follow. Document any uninterruptible external jobs separately. Measure takeover-to-rejection/hide latency rather than inventing an engineering tolerance or promising an unsupported hard real-time bound.

Resume and return_control are explicit user requests, not timer transitions. Reload the checkpoint, observe current app/window/focus/layout/DPI and project changes, reconcile them with the roadmap, and acquire a new lease only when ready for GUI work. Ignore late worker responses from revoked generations. Silence, reconnection, successful research, a chat delivery ACK, or a stopped mouse is not authorization to regain control.

## Native overlay and cursor halo

Use a genuine transparent Windows overlay covering the relevant monitor's boundaries, with a subtle blue border/glow and 'AI CONTROL' label. Keep it topmost only while AI_CONTROL is held; it must not consume clicks, keyboard focus, or application hit targets. Display a small blue halo following the actual cursor, without a duplicate pointer or changing persistent system cursor settings. Hide both immediately on release.

Investigate documented Win32 layered, transparent, non-activating, and topmost behavior against the actual Windows build and capture backend. Native Win32 alongside an existing Tauri panel is a suggested implementation, not a requirement to replace working technology. Verify the actual combination of styles, hit testing, and activation behavior; listing style names alone proves nothing.

Handle per-monitor DPI, monitor origins including negative coordinates, moving the target across monitors, and display changes. Keep visual updates efficient and task-scoped; avoid busy polling or an opaque full-screen window. Exercise clicking and typing through the overlay in the safe test application.

Investigate 'SetWindowDisplayAffinity' / 'WDA_EXCLUDEFROMCAPTURE' and native capture support. Verify whether the actual model screenshot backend excludes the overlay/halo. If needed, suppress only indicators during capture and restore them only if the same lease is still active; screenshot suppression must never pause physical-input monitoring. Preserve separate real desktop evidence of the visible indicators. Do not assume capture-affinity flags are universally honored or edit screenshots to fabricate a working overlay.

## Physical input monitoring

Investigate Raw Input, low-level mouse/keyboard hooks, injected-event flags, and event metadata. Distinguish the runtime's own input as reliably as Windows and the chosen backend allow. Do not detect takeover only by comparing cursor coordinates, ignore all injected input indiscriminately, or classify the agent's own movement as physical intervention. Other automation, accessibility tools, remote input, elevation, and capture/input API limitations need explicit treatment and verification.

The listener must revoke authority independently of the LLM and the panel's rendering loop. It must not block or swallow ordinary human input, fight pointer movement, or steal focus. Panel clicks/drags/typing count as deliberate intervention; also gate panel handlers so synthetic tests cannot bypass revocation.

Monitor only while an authorized active session needs takeover detection. Store event categories, ownership changes, timestamps, and measured response latency; never store user key content. Dispose hooks, timers, handlers, and task-owned processes on close/inactive state. A synthetic hook test does not prove physical takeover; retain the human test requirement.

## Engineering JARVIS Control Panel

Create or repair a real native desktop executable/window titled 'Engineering JARVIS Control Panel'. Tauri 2 + React + TypeScript is the user's suggested stack; reuse a working native stack when suitable. A React UI is acceptable inside a native shell, with real runtime integration and a runnable executable/development launch workflow. A browser tab or IDE webview alone is insufficient.

Launch on explicit task invocation, initially near a monitor corner. Provide topmost floating visibility over engineering apps, user repositioning, dragging, resizing, collapse, minimization, light/dark themes, Persian RTL and English, multi-monitor placement and DPI support, and minimal focus stealing. Initial dimensions around 340–400 by 480–650 logical pixels are design starting points; include a smaller collapsed mode and keep controls accessible.

Display task title/session, current app, ownership and engineering phase, roadmap/current step/progress, actual current action, latest confirmed action, error/question, and selected automation method. Progress comes from actual step completion and an explicit calculation; distinguish queued action, executing action, and confirmed result. Never hardcode progress or invent agent messages. Token/research telemetry is optional and must distinguish measured values, estimates, and unavailable data.

## Event/command channel

Use authenticated loopback IPC or supported local IPC with an appropriate local-user access boundary. Validate the session, payload schema, message/command IDs, and generation; avoid logging authentication secrets. Preserve ordered events with sequence IDs and reconnect snapshots, so duplicate or late messages cannot regress UI state or replay actions. UI availability/connection errors must be visible.

Required runtime events:

~~~text
SESSION_STARTED, ROADMAP_CREATED
STEP_STARTED, STEP_COMPLETED, STEP_FAILED
GUI_OWNERSHIP_ACQUIRED, GUI_OWNERSHIP_RELEASED, HUMAN_TAKEOVER
USER_QUESTION, CHAT_MESSAGE_RECEIVED, CHAT_MESSAGE_APPLIED, AGENT_MESSAGE
TASK_PAUSED, TASK_RESUMED, TASK_STOPPED, TASK_COMPLETED
~~~

Implement real handlers for every required command; commands request orchestrator actions and report results, rather than merely changing frontend text:

| Command | Required runtime behavior |
| --- | --- |
| pause_task | Revoke GUI authority, stop subsequent task dispatch, checkpoint |
| resume_task | Explicitly request reconciliation and safe continuation from checkpoint |
| stop_task | Cancel pending task/input work, revoke lease, persist, clean up owned resources |
| emergency_stop | Immediately block local injection and release input without waiting for the agent |
| take_control | Enter user/manual ownership and suspend conflicting execution |
| return_control | Request a fresh observation and new lease after explicit user action |
| send_user_message | Persist and deliver the human message to this executing agent; expose status/errors |
| submit_user_answer | Correlate answer with the outstanding question and deliver it to the executing agent |
| manual_action_completed | Reobserve and reconcile the manual change before continuation |
| hide_panel | Change the actual native window visibility; do not imply the task stopped |
| close_session | Stop automation, persist result, dispose task controls/hooks/IPC, close task UI |

Enable/disable controls from authoritative state. Closing or hiding UI cannot leave an abandoned AI input lease; define and test the behavior. A minimized/collapsed active panel must leave an accessible control route. No unsupported command may show a successful outcome.

## Real chat and host integration

Bind to the actual executing host session; persist message IDs, text, origin, task/session/turn identity, timestamps, delivery acknowledgment, processing status, real agent replies, and errors. Support scrollable history. Delivery to IPC, acceptance by the host, and application to the task are distinct outcomes. Emit CHAT_MESSAGE_APPLIED only with agent/orchestrator evidence that the correction affected the plan or action.

On a correction, revoke conflicting GUI authority first, acknowledge actual receipt, route it to the agent, update the persisted roadmap, apply the requested correction, and render its real response. Preserve any explicit pause/takeover and obtain proper authorization before returning input ownership. Transport retry must not duplicate application of a message.

Investigate the current documented host interface and prove a connection to this session. For Codex App Server, the [official interface](https://learn.chatgpt.com/docs/app-server) describes connection initialization, 'turn/steer' for an active turn with 'expectedTurnId', and 'turn/interrupt' for cancellation; an accepted steering request is not proof a correction was applied. Check the installed version/schema and integration access before using them. These APIs do not by themselves prove access to an existing desktop-app session. Use the same standard of documented support for Antigravity; do not invent an equivalent endpoint or launch an unrelated chatbot and call it the executing agent.

An MCP inbox or polling loop alone does not guarantee live host interruption. If live steering/session attachment is unsupported, record the precise unavailable capability and keep affected acceptance criteria unresolved. Do not automate Codex/ChatGPT UI, read credentials, or bypass host permissions to emulate an integration.

## Question and manual input

Enter WAITING_FOR_USER and release AI GUI authority before presenting the question. Include question text, explanation, correlated answer field/Submit, 'I'll Do It Myself', and 'Done — Continue' in manual mode. Deliver the answer to the actual agent with processing status. Manual takeover forbids AI movement, typing, and focus changes; the user must be able to work normally in either the panel or the engineering app.

An answer resolves the outstanding decision; it does not erase a separate explicit stop or takeover. 'Done — Continue' is an explicit request to inspect and reconcile manual work. Reacquire only when that inspection and the applicable authorization succeed.

## Completion and resources

Verify the underlying engineering result and the required desktop acceptance checks. On completion release input, remove overlay/halo, persist evidence and the verified final outcome, allow result review, and close task-specific hooks/workers/control sessions. Close the final panel/session to return fully inactive. Preserve deliverables and the user's engineering application unless closing it was authorized.
