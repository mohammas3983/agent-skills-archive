# Real Windows acceptance and evidence

Read before verifying the JARVIS P0 implementation. [desktop-control-p0.md](desktop-control-p0.md) defines the runtime contract; [user-corrective-specification.md](user-corrective-specification.md) preserves the exact request. This checklist describes required tests, not tests already performed.

## Setup and evidence rules

Use a safe disposable Notepad document or temporary test window first. Verify the actual installed build, native launch commands, Windows/DPI/monitor configuration, input/capture backend, executing host session, and IPC endpoint. Preserve user apps and unsaved work; scope actions and cleanup to the test session. Use explicit test invocation rather than startup auto-execution.

Record each criterion as PASS, FAIL, NOT VERIFIED, or BLOCKED with reason, timestamp, session/generation, evidence path, and reproducible steps. Distinguish observed desktop behavior from unit fixtures and build results. Screenshots must depict the real desktop/panel; generated concepts and borders painted into captured images are not evidence.

Keep physical takeover detection outside the model/tool loop. Have the human participant perform the physical steps below. If the available tools cannot produce actual physical input, mark that test NOT VERIFIED and supply the procedure; synthetic input alone cannot pass it. Do not declare full P0 success while a mandatory criterion is unresolved.

## Eight required demonstrations

| Test | Real operation | Acceptance evidence |
| --- | --- | --- |
| 1. Activation | Explicitly invoke JARVIS for the safe test app | Native panel opens with real session/task ID, persisted roadmap and current step; no fake progress |
| 2. Visible AI control | Perform bounded real clicks/typing in the test app | Blue desktop overlay, AI CONTROL label, actual-cursor halo and current-action update coincide with held AI lease; app output confirms input |
| 3. Physical takeover | Human physically moves the mouse or presses a key during AI GUI activity | Lease revoked; queued input rejected; overlay/halo disappear; ordinary cursor/app usable; panel says HUMAN_CONTROL / Paused — Human Control; no automatic resume |
| 4. Resume | Human clicks Resume after takeover | Fresh app observation and reconciliation recorded, checkpoint resumed, new generation acquired only for GUI work, overlay returns with that lease |
| 5. Chat correction | Human sends a task-relevant correction in the panel | Actual agent receives it; delivery/application statuses are correct; conflicting input pauses; persisted roadmap changes; relevant real reply appears |
| 6. User question | Run a task with a deliberately missing parameter | WAITING_FOR_USER card appears after lease release; answer reaches the agent; manual option permits uninterrupted app interaction; continuation respects authorization |
| 7. Stop | Human clicks Stop during pending task/input work | Pending input canceled/rejected, ownership released, overlay hidden, task checkpoint saved, desktop remains usable |
| 8. Inactive | Finish, review the verified result and close the session | No JARVIS UI, input hooks/monitoring, automation or unnecessary task process remains; test cleanup preserves unrelated apps |

Capture real AI_CONTROL desktop screenshots, real PAUSED and WAITING_FOR_USER panel screenshots, ownership-transition logs, and actual test-app output. A zero build exit code cannot replace any row.

## Reproducible manual takeover procedure

1. Launch the verified development/executable workflow and explicitly start a disposable test session. Record the session ID and initial USER_CONTROL state. Keep the stop controls accessible.
2. Ask the actual connected agent to perform a sequence of individually gated, bounded edits in the disposable test app. Confirm the blue overlay/halo, live panel action, and AI_CONTROL transition.
3. While input is occurring, physically move the local mouse. Record the time/event category and observe lease revocation, hidden indicators, HUMAN_CONTROL panel, and rejected stale requests. Verify the human can click/type normally and that AI actions do not resume when movement stops.
4. Click Resume yourself. Confirm fresh capture/reconciliation and a new lease generation. Repeat takeover with an actual keyboard press, then repeat by clicking/dragging/typing in the panel.
5. For manual question flow, select 'I'll Do It Myself', make a harmless edit in the test app, and verify no AI focus/pointer/keyboard actions occur. Click 'Done — Continue' and verify observation of your change before any new input lease.
6. Exercise Pause, Stop, and Emergency Stop during bounded GUI activity and a delayed agent request. Confirm immediate local input blocking even if the host request remains pending. Record separately what external work is cancellable.
7. Close the session and verify hooks, timers, overlay/panel windows and task processes are gone. Do not close the user's engineering apps.

The report must identify which steps used local physical hardware, which used synthetic events, observed response latency, and any accessibility/remote-input limitations. Do not infer a physical test from a generic 'user input detected' tool error without evidence of its source.

## Automated and integration checks

Use the project's existing suitable harness. Test observable invariants rather than matching button labels or frontend text:

- Wrong session/target, stale generation, revoked lease, canceled request, restart/reconnect, and late worker response all fail to inject input.
- Pause/stop/takeover races during queued and chunked in-flight actions revoke locally; cleanup releases only task-owned held inputs. Model delay/failure cannot block Emergency Stop.
- Injected AI events do not trigger false takeover; tested human/unknown external events cannot bypass the ownership gate. Keep this distinct from the physical test.
- IPC rejects unauthenticated/wrong-session requests; command retries do not repeat actions; sequence/reconnect handling does not regress state or replay old authority.
- Chat reaches the real executing session, correlated answers resolve only their question, delivery ACK does not become false application success, and actual plan changes/replies are recorded.
- Overlay remains click-through/non-activating, halo follows the actual cursor, ownership and visibility stay synchronized, and the model capture backend actually excludes indicators or uses verified suppression.
- Exercise available DPI/multi-monitor settings, target movement, display changes, panel collapse/minimize/resize, light/dark themes and Persian RTL/English. Report untested configurations explicitly.
- Close/crash/disconnect leaves no active lease or abandoned monitoring; session recovery restores history/checkpoints without input authority.

Existing 'verify_jarvis_state.py' tests persistence/cache/metrics only. It is not an input-controller, IPC, native-panel, chat, or physical-takeover test.

## Required acceptance report

Provide source paths for overlay/halo, native panel, DesktopOwnershipController, real IPC, and chat/host adapter; exact build/run commands; executable or verified development workflow; Windows/backend/configuration details; screenshots; real ownership logs; automated test commands/results; and the manual takeover report.

Use a compact criterion table with result and evidence path. List material unavailable integrations and untested configurations. Include baseline/final comparisons where changed engineering behavior requires them, and preserve earlier JARVIS capabilities.

The P0 product is complete only when the agent actually controls a Windows application with visible blue ownership, a separate live native panel, immediate physical takeover, real task-changing chat, and working controls end to end. A skill update may be complete as a skill update while this product acceptance remains unverified; report that distinction plainly.
