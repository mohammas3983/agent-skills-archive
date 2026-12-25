# Direct Windows control for JARVIS

This reference documents the real mouse/keyboard, UI Automation, and screenshot backend used by Computer Use. The user does not have to invoke a second skill. Read [desktop-control-p0.md](desktop-control-p0.md) when checking or implementing the required native visible session. Backend connection/observation is not proof of a panel, overlay, enforced input gate, or live agent chat.

## Execution mode and input gate

JARVIS engineering execution directly uses the installed Computer Use host runtime and its mandatory restrictions. Explicit JARVIS app-control authorization includes this integration; no second invocation or custom panel is required. Use the sky APIs below and respect their input gate. Do not claim that host control passes the separate standalone product P0 acceptance.

For an explicitly selected standalone JARVIS product session, confirm its actual launch/integration path, live native panel, persisted roadmap, ownership controller, and event/command channel before GUI input. Dispatch ALL mutations and focus-changing operations through that controller's documented backend integration. It must validate the session, live lease/generation, target, cancellation, and observation at injection, with cancellable bounded input chunks. Never fabricate controller APIs or treat instructions alone as enforcement.

The discovery/observation examples below are read operations. The sky signatures are the direct engineering execution APIs. A selected standalone product session routes them through its verified controller integration. If JARVIS components are missing, report that specific gap and continue independent work. Ordinary engineering execution uses the host Computer Use integration by default, with actual capabilities stated. The custom product gateway is required only for a selected standalone product session. Never call that full JARVIS completion or bypass a host-reported takeover.

## Load the installed runtime instructions

Read the installed 'computer-use' skill's complete SKILL.md once before Windows automation. Resolve its current location from the host skill catalog. At the time of integration, the available entry point was:

'C:/Users/irans/.codex/plugins/cache/openai-bundled/computer-use/26.1106.51428/skills/computer-use/SKILL.md'

From that skill's directory:

- Read '../../docs/guidance.md' before app control: target selection, screenshot handling, input freshness, recovery, and mandatory Windows boundaries.
- Read '../../docs/confirmations.md' before deciding whether an actual UI action requires confirmation.
- Read '../../docs/api.md' when signatures/object shapes are needed.

If the plugin version/path changes, resolve and read the current installed copy. Do not treat a stale path as proof that Computer Use is unavailable. The supported package entry point is '@oai/sky'; do not search for or spawn a helper executable or build a custom protocol client.

## Initialize in node_repl

Use the host's persistent JavaScript tool, currently 'mcp__node_repl__js'. In a fresh session, run this setup before app discovery:

~~~javascript
if (!globalThis.sky) {
  const { sky } = await import("@oai/sky");
  globalThis.sky = sky;
}
~~~

Store cross-cell state on 'globalThis' to avoid redeclaration problems. Use 'nodeRepl.write(...)' for concise text. Runtime screenshots are displayed automatically: inspect the returned images directly and do not repeatedly emit, decode, or save their payload merely to inspect them.

## Discover and bind the actual target

~~~javascript
globalThis.jarvisApps = await sky.list_apps();
nodeRepl.write(JSON.stringify(jarvisApps.map(app => ({
  id: app.id,
  displayName: app.displayName,
  windows: app.windows
})), null, 2));
~~~

Inspect the returned list and select the user-requested app and exactly one of its returned windows. Use 'sky.list_windows()' for open-window discovery/recovery. Avoid printing unrelated application details when a targeted summary is sufficient.

If the requested app is not running, launch it with the documented sky API and refresh discovery; a standalone product session additionally uses its ownership integration. The backend supports 'sky.launch_app({ app: returnedApp.id })' and an explicit verified '.exe' path when absent from inventory. Never fabricate identifiers, window handles, or installed paths.

Bind with 'sky.get_window({ id: returnedWindow.id, app: returnedWindow.app })'. Window activation uses the host input gate in engineering execution; its method is 'sky.activate_window({ window: jarvisWindow })'. If multiple windows remain ambiguous, inspect their returned titles/states or obtain the one material user decision; do not guess.

## Observe, act once, refresh

Observe and stop so the model can inspect the result before choosing an input. For screenshot-led apps:

~~~javascript
globalThis.jarvisUiState = await sky.get_window_state({
  window: jarvisWindow,
  include_screenshot: true,
  include_text: false
});
globalThis.jarvisWindow = jarvisUiState.window;
~~~

For semantic controls, request 'include_screenshot: false, include_text: true' and print the returned accessibility tree. Request both only when needed. Confirm the observed image/control belongs to the intended app. A capture showing an unrelated foreground app is not a valid coordinate target.

In a separate tool cell, execute exactly one state-derived sky action under the host input gate and refresh immediately. A standalone product session additionally uses its verified gateway. Choose the action from the observation; these are direct host APIs for engineering execution:

| Operation | Supported sky method and fields |
| --- | --- |
| Click/double-click | 'click({ window, element_index })' or 'click({ window, screenshotId, x, y, click_count })' |
| Keyboard shortcut | 'press_key({ window, key })' |
| Literal typing | 'type_text({ window, text })' after observed focus |
| Set editable value | 'set_value({ window, element_index, value })' |
| Scroll a pane | 'scroll({ window, screenshotId, x, y, scrollX, scrollY })' |
| Drag on model/canvas | 'drag({ window, screenshotId, from_x, from_y, to_x, to_y })' |
| Supported secondary action | 'perform_secondary_action({ window, element_index, action })' |

Coordinates are window-relative and derived from the inspected current screenshot; use its returned 'screenshotId'. Element indexes belong to the latest inspected accessibility tree. Never use guessed example coordinates, old indexes, or a handle from another app.

Keep the current observation locally, invalidate the shared observation before input, execute one action, then obtain a fresh 'get_window_state'. If input or refresh fails, the outcome is unknown; reobserve before considering a retry. Do not repeat a potentially completed action blindly.

For typing, click/focus the observed editable work surface, refresh, inspect the focused element, and only then type in another cell. Use 'press_key' for Return/Tab/Escape/shortcuts instead of inserting control characters into text. Follow the documented keysym names and supported aliases.

Continue actual engineering work through this loop. For Simulink or other canvases, use real 'drag' operations when the user requests visible model/canvas interaction, then validate the underlying model with the appropriate engineering checks.

## Human control, recovery, and completion

Treat a report of user input or a changed foreground window as invalidating the prior observation. Never bypass the host or JARVIS input gate. Physical input and panel interaction must be detected by runtime code and revoke ownership independently of the model; this text is not a physical-input listener. Refreshing is observation, not permission to resume after takeover. On takeover, pause/stop, or a report that Computer Use was stopped, stop app input and await explicit resume/control grant, then reconcile fresh state before a new lease.

Use the installed guidance's bounded recovery for timeouts, lost windows, modal dialogs, and stale captures. If the target remains ambiguous or the desktop is locked, report the specific blocker. Before declaring the underlying backend unavailable, initialize it and try permitted discovery/observation. Do not attempt GUI input merely to prove a connection when the required live ownership gate is absent or revoked.

Follow the installed mandatory restrictions and confirmation policy. Use normal authorized task operations without redundant permission questions. Preserve unrelated user windows and unsaved work; end task-owned input activity when finished.

Keep user-facing progress action-led: identify what was actually opened, clicked, typed, or verified. Report blocked/failed actions accurately. A successfully read window is evidence of observation; it does not prove a click or model edit succeeded.

## Integration evidence

The pre-P0 skill recorded a 2026-11-20 '@oai/sky' import, MATLAB R2023b window discovery, binding, and capture. It also recorded a mouse action rejected after reported user input. Retain this as a historical observation claim, not current verification: it does not establish the physical input source, a successful click, native panel/overlay, real chat, physical takeover acceptance, or an engineering/performance benchmark. Recheck the installed integration for each consequential task.
