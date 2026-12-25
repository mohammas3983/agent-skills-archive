# CRITICAL CORRECTIVE TASK
## Engineering JARVIS — Real Desktop AI Control & Floating Window

### Priority: P0 — Mandatory Implementation and Repair

Your previous implementation did not correctly deliver two fundamental Engineering JARVIS features:

1. **Visible AI Desktop Control Mode**
2. **Real Floating Desktop Control Panel**

These are not optional visual decorations. They are central product features.

You must inspect the current project, identify what is missing, and implement both features as real, functioning, integrated Windows components.

Do not start the project again from scratch.

Do not replace the existing architecture unnecessarily.

Preserve all previously specified requirements, including Computer Use, persistent planning, user chat, research, engineering software support, and token optimization.

**Focus your current work on making these two features fully functional.**

---

# PART A — UNDERSTAND THE REQUIRED USER EXPERIENCE

Imagine the following real scenario on Windows 11.

The user is working with MATLAB, Simulink, or another desktop engineering application.

The user tells Codex or Antigravity:

"Use Engineering JARVIS to open MATLAB, inspect my project, run the simulation, and fix the errors."

The expected behavior is:

### Stage 1 — Activation

1. Engineering JARVIS receives the explicit task.
2. The JARVIS runtime launches.
3. A small floating panel appears in a corner of the Windows desktop.
4. The panel displays the task title.
5. The agent creates and saves its roadmap.
6. The panel shows the roadmap and current step.

The panel is a separate operating-system window, NOT a webpage inside the IDE, NOT terminal text, and NOT merely a React component rendered in a browser tab.

### Stage 2 — AI Takes Desktop Control

When the AI starts operating MATLAB through the graphical interface:

1. A visible blue border/glow appears around the controlled screen.
2. A small "AI CONTROL" indicator becomes visible.
3. The AI pointer has a distinctive visual halo.
4. The floating panel displays the actual current action.
5. The AI moves the real desktop pointer and interacts with MATLAB.
6. The roadmap updates based on real completed operations.

The blue border must be an actual transparent desktop overlay.

It must not be drawn inside a screenshot, an IDE panel, or a fake application preview.

### Stage 3 — Human Takes Control

While the AI is controlling MATLAB, the user physically moves the mouse.

Immediately:

1. New AI mouse and keyboard actions are blocked.
2. The AI releases desktop input ownership.
3. The blue border disappears.
4. The AI cursor halo disappears.
5. The ordinary Windows cursor remains usable.
6. The floating panel changes to "Paused — Human Control".
7. The AI stops interfering with the user's desktop.

The AI must not fight the user's mouse movement.

The AI must not automatically resume when the user stops moving the mouse.

### Stage 4 — Resume

The user clicks Resume in the floating panel.

The agent:

1. Checks the current application state.
2. Reconciles any user-made changes.
3. Reacquires desktop ownership.
4. Restores the blue AI-control border.
5. Continues from its persisted roadmap.

### Stage 5 — Chat

The user types in the floating panel:

"You selected the wrong Simulink block. Use a different block."

The message must reach the actual executing agent.

The agent must:

1. Acknowledge the message.
2. Pause conflicting actions.
3. Update its roadmap.
4. Apply the correction.
5. Reply in the floating chat.
6. Resume appropriately after authorization.

A chat input that merely displays user messages locally is NOT acceptable.

### Stage 6 — User Input Required

The agent needs a missing parameter.

The floating panel displays:

"Required input: What should the output voltage be?"

The user can either:

- Answer in the chat.
- Click "I'll Do It Myself" to take full desktop control and enter the value manually.

In manual mode, the AI must not move the mouse, type, or steal focus.

### Stage 7 — Completion

When the task finishes:

1. The blue border disappears.
2. AI input ownership is released.
3. The panel displays the verified final outcome.
4. The user can review the result.
5. Task-specific processes and hooks shut down.
6. JARVIS returns to its inactive state.

The user's MATLAB or other engineering application must remain open unless explicitly authorized otherwise.

---

# PART B — IMPLEMENT REAL AI DESKTOP CONTROL

Create a dedicated Windows component named:

`DesktopOwnershipController`

This must be an actual runtime component, not merely instructions written in SKILL.md.

## B1. Ownership states

Implement:

- USER_CONTROL
- AI_CONTROL
- PAUSING
- PAUSED
- WAITING_FOR_USER
- STOPPING
- STOPPED

The states must be synchronized with the persistent task orchestrator.

## B2. Real blue screen overlay

Create a separate transparent, click-through Windows overlay.

Requirements:

- Covers the boundaries of the relevant monitor.
- Displays a subtle blue border or glow.
- Is always on top while active.
- Does not intercept normal application clicks.
- Does not steal keyboard focus.
- Handles Windows display scaling.
- Supports multiple monitors.
- Can be immediately hidden.
- Has minimal CPU/GPU overhead.

Suggested implementation:

- Native Win32 window for the overlay.
- Use documented extended window styles where appropriate.
- Coordinate with the existing Tauri desktop panel.
- Avoid unnecessary additional frameworks.

Research the correct combination of layered, transparent, non-activating, and topmost window behavior.

Do not create a full-screen opaque window.

Do not prevent the user from clicking application controls.

## B3. AI cursor indicator

When AI_CONTROL is active:

- Show a small blue visual halo around the pointer.
- Follow the actual cursor position.
- Avoid replacing the user's system cursor settings when possible.
- Remove the halo immediately when ownership is released.

The visual indicator must not create duplicate mouse pointers.

## B4. Physical input detection

Implement detection of actual user interaction.

Investigate Windows APIs including:

- Raw Input.
- Low-level mouse hooks.
- Low-level keyboard hooks.
- Injected-input flags.
- Input event metadata.

Distinguish AI-generated input from external physical input as reliably as supported by Windows.

Do not simply compare cursor coordinates.

Do not interpret the agent's own injected mouse movements as human takeover.

Account for Windows limitations, accessibility software, and remote input where possible.

The input monitoring subsystem must exist only while an authorized session requires it.

Do not implement a persistent background keylogger.

Do not record the content of user keystrokes.

## B5. Enforce input ownership

ALL AI-generated GUI actions must go through an authorized input gateway.

For each action:

- Validate active session.
- Validate ownership state.
- Validate a current ownership token.
- Check cancellation status.
- Verify the target window when applicable.
- Reject stale requests.

Use a generation counter or fencing token to prevent queued actions from executing after ownership changes.

This logic must be enforced in runtime code rather than relying exclusively on LLM instructions.

## B6. Human takeover

When physical input is detected:

- Revoke the AI input lease immediately.
- Reject queued GUI input.
- Release injected keys/buttons when safe.
- Remove the blue overlay.
- Remove the AI cursor halo.
- Notify the orchestrator.
- Update the floating panel.
- Preserve the task checkpoint.

Do not rely on the LLM to notice that the user moved the mouse.

Do not automatically reclaim ownership.

## B7. Screenshot behavior

The overlay should not contaminate screenshots used for model reasoning.

Investigate:

- Windows `SetWindowDisplayAffinity`.
- `WDA_EXCLUDEFROMCAPTURE`.
- Native capture mechanisms.
- Temporary overlay suppression during capture.

Verify actual behavior with the chosen screenshot implementation.

Do not assume display-affinity flags are universally effective.

---

# PART C — IMPLEMENT A REAL FLOATING WINDOWS APPLICATION

Create a genuine desktop executable named:

`Engineering JARVIS Control Panel`

Suggested technology:

Tauri 2 + React + TypeScript.

It must be launched on demand by the JARVIS runtime.

It must not be a static HTML mockup.

It must not depend on the user keeping a web browser tab open.

## C1. Window requirements

The panel must:

- Appear automatically on task invocation.
- Start near a screen corner.
- Remain visible over MATLAB, Simulink, VS Code, and other applications.
- Be draggable.
- Be resizable.
- Be collapsible.
- Support minimization.
- Support Light/Dark themes.
- Support Persian RTL and English.
- Work at different DPI scaling settings.
- Work with multiple monitors.
- Avoid unnecessary focus stealing.

Allow the user to reposition the panel.

## C2. Default dimensions

Use sensible initial dimensions, approximately:

- Width: 340–400 pixels.
- Height: 480–650 pixels.
- Rounded corners.
- Compact spacing.
- Clean modern styling.

These are design starting points, not rigid physical pixel requirements.

Provide a smaller collapsed mode.

## C3. Floating panel layout

The panel should approximately contain:

ENGINEERING JARVIS

Session: MATLAB Simulation  
Status: AI CONTROL

Current Step: 3 / 8  
Progress: 37%

Current Action:
"Running Simulink model validation"

ROADMAP

✓ Inspect project  
✓ Research MATLAB API  
● Validate model  
○ Run simulation  
○ Analyze errors  
○ Fix problems  
○ Verify results  
○ Generate report

CONTROLS

[ Pause ] [ Resume ] [ Stop ]

[ Take Control ] [ Emergency Stop ]

CHAT WITH AGENT

Agent:
"Model validation detected a missing parameter."

User:
"Ask me before changing the solver."

[ Type your message... ] [ Send ]

The visual design can be improved, but every displayed component must represent real runtime state.

## C4. Live updates

The panel must connect to the real orchestration runtime.

Implement an authenticated localhost event channel or supported local IPC.

Events should include:

- SESSION_STARTED
- ROADMAP_CREATED
- STEP_STARTED
- STEP_COMPLETED
- STEP_FAILED
- GUI_OWNERSHIP_ACQUIRED
- GUI_OWNERSHIP_RELEASED
- HUMAN_TAKEOVER
- USER_QUESTION
- CHAT_MESSAGE_RECEIVED
- CHAT_MESSAGE_APPLIED
- AGENT_MESSAGE
- TASK_PAUSED
- TASK_RESUMED
- TASK_STOPPED
- TASK_COMPLETED

The panel must update from actual events.

Do not hardcode "3/8" or "Running Simulation".

Do not fake agent replies.

## C5. Working buttons

Implement actual runtime commands:

- `pause_task`
- `resume_task`
- `stop_task`
- `emergency_stop`
- `take_control`
- `return_control`
- `send_user_message`
- `submit_user_answer`
- `manual_action_completed`
- `hide_panel`
- `close_session`

Every button must connect to a real handler.

Disabled controls must reflect the current state.

A button that only changes frontend text is a failed implementation.

## C6. Real chat

Chat must communicate with the actual agent execution session.

Implement:

- Persistent message storage.
- Message IDs.
- Delivery acknowledgment.
- Message processing status.
- Agent replies.
- Task correction handling.
- Error reporting.
- Scrollable history.

Do not create a separate fake chatbot unrelated to the executing Codex/Antigravity agent.

Investigate the documented host integration and implement supported live steering.

If a host cannot support live steering, clearly report the limitation.

## C7. Questions and manual takeover

Implement a dedicated user-input card.

Include:

- Question text.
- Explanation.
- Answer field.
- Submit button.
- "I'll Do It Myself" button.
- "Done — Continue" button for manual mode.

The runtime must release AI desktop control before requesting manual input.

## C8. Panel interaction during AI control

When the user clicks, drags, or types into the floating panel while AI_CONTROL is active:

- Treat it as deliberate human intervention.
- Revoke desktop automation ownership.
- Preserve the current task.
- Allow uninterrupted interaction with the panel.

The user must not struggle against the AI for keyboard focus.

---

# PART D — CORRECT RUNTIME INTEGRATION

The architecture must contain two different visible Windows components:

1. **AI Overlay:** A transparent, click-through indicator used only during real AI GUI ownership.
2. **Floating Panel:** An interactive desktop window used for monitoring, chat, roadmap, and controls.

These are separate components with different input behavior.

The overlay must not capture clicks.

The panel must capture normal user interactions.

Both must be synchronized through real orchestration state.

Implement a working communication path:

Agent Host  
↕  
JARVIS Integration Adapter  
↕  
Task Orchestrator  
↕  
Desktop Ownership Controller  
↕  
Windows Input Runtime

And:

Task Orchestrator  
↕  
Local Event/Command Channel  
↕  
Floating Desktop Panel

Do not build these as disconnected demonstrations.

Do not have the UI directly inject mouse input without passing through the ownership controller.

Do not assume MCP alone guarantees real-time interruption of an executing host agent.

Use official host interfaces where supported.

Document any unavailable integration.

---

# PART E — REAL DEMONSTRATION AND ACCEPTANCE

Do not declare success based on compilation alone.

Run a real Windows end-to-end demonstration.

Use a safe test application such as Notepad or a temporary test window first.

## Test 1 — Activation

Explicitly invoke Engineering JARVIS.

Verify:

- The native panel opens.
- The roadmap appears.
- A real session is established.

## Test 2 — Visible AI control

Command the agent to interact with the test application.

Verify:

- Real mouse/keyboard automation occurs.
- Blue screen border appears.
- AI cursor indicator appears.
- The panel reports the real operation.

Capture evidence.

## Test 3 — Human takeover

During AI GUI activity, physically move the mouse or press a key.

Verify:

- AI input stops.
- The border disappears.
- The cursor returns to its ordinary appearance.
- The panel shows HUMAN_CONTROL.
- The user can interact normally.

This must be tested with actual physical input.

A synthetic test alone does not prove physical takeover works.

## Test 4 — Resume

Click Resume.

Verify:

- The runtime checks current state.
- The agent resumes from a valid checkpoint.
- The blue overlay returns only when GUI ownership is acquired.

## Test 5 — Chat

Send a user correction through the panel.

Verify:

- The real agent receives it.
- Message status changes correctly.
- The agent updates its roadmap.
- The agent provides a relevant reply.

## Test 6 — User question

Force a task requiring missing information.

Verify:

- The agent asks the question.
- GUI ownership is released.
- The user can type an answer.
- The answer reaches the real agent.
- Execution resumes only with proper authorization.

## Test 7 — Stop

Click Stop.

Verify:

- Pending input is canceled.
- AI desktop ownership is released.
- The overlay disappears.
- The task state is persisted.
- The desktop remains usable.

## Test 8 — Inactive state

Finish and close the session.

Verify:

- No visible JARVIS UI remains.
- No active desktop input monitoring remains.
- No automation continues.
- No unnecessary task-specific process remains.

---

# PART F — EVIDENCE REQUIREMENTS

Provide:

1. Source files implementing the overlay.
2. Source files implementing the floating panel.
3. Source files implementing the ownership controller.
4. Real IPC integration code.
5. Real chat-to-agent integration.
6. Build and run commands.
7. A runnable Windows executable or development launch workflow.
8. Screenshots of the real desktop in AI_CONTROL.
9. Screenshots of the real panel in PAUSED and WAITING_FOR_USER.
10. Logs of actual ownership transitions.
11. Automated test results.
12. A real manual takeover test report.

Do not substitute generated concept images for screenshots of the real implementation.

If physical input testing cannot be performed through your available tools, explicitly mark it NOT VERIFIED and provide a reproducible manual test procedure.

---

# PART G — EXECUTION ORDER

Proceed in the following order:

1. Inspect existing implementation.
2. Identify missing components and broken connections.
3. Write a short corrective implementation plan.
4. Implement the native floating panel.
5. Implement the real blue desktop overlay.
6. Implement ownership synchronization.
7. Implement physical-input takeover.
8. Connect all panel controls to runtime actions.
9. Connect chat to the real agent.
10. Implement question/manual input flow.
11. Run Windows end-to-end tests.
12. Fix failures.
13. Produce a verified acceptance report.

Do not spend time on unrelated features until these P0 requirements are operational.

Do not rewrite functioning modules unnecessarily.

Preserve all existing Engineering JARVIS features.

---

# FINAL DEFINITION OF DONE

The corrective task is complete only when:

**The agent can actually control a Windows application while a blue border indicates AI ownership, a separate native floating panel shows live activity, the user can instantly interrupt with physical input, chat can modify the real task, and all controls work end to end.**

A SKILL.md file alone is NOT sufficient.

A static React preview is NOT sufficient.

A web page is NOT sufficient.

A fake blue border inside a screenshot is NOT sufficient.

A panel with disconnected buttons is NOT sufficient.

A chat interface without real agent communication is NOT sufficient.

**Build it, run it on Windows, demonstrate it, test it, and report what is genuinely verified.**

Begin by auditing the existing project and fixing these two P0 features now.