# MATLAB and Simulink execution

This is a discovery and validation checklist, not a release-specific compatibility claim. Research the installed MATLAB release and relevant toolboxes in official MathWorks documentation before using a feature.

## Identify the environment

Use available read-only version/help interfaces to establish the executable path, MATLAB release/build, installed products, OS/architecture, and active project configuration. Check license availability without printing license secrets. Confirm whether execution is local, batch, or attached to an existing interactive session.

Investigate the documented options relevant to the task:

- MATLAB Engine for Python: release-supported Python versions, engine package/runtime availability, licensing, startup/attachment behavior, and process ownership.
- MATLAB batch execution: supported flags, quoting, paths, exit/error handling, and headless limitations.
- MATLAB unit testing: test entrypoints, fixtures, diagnostics, and task-specific numeric assertions.
- Simulink programmatic inspection and editing: supported 'get_param'/'set_param', loading/saving models, referenced models, data dictionaries, and configuration sets.
- 'sim' and 'SimulationInput': release support, variable scope, parameters, logged outputs, solver settings, and stop time.
- Fast Restart, Accelerator, and Rapid Accelerator: required products/build tools, model restrictions, tunable parameters, recompilation behavior, and result consistency.
- Simulation logging and diagnostics: signal names/units, solver diagnostics, warnings, sample times, initialization, and retrieval of actual outputs.

Use only relevant features; do not switch simulation modes merely to claim optimization.

## Work and verify

For a request to control MATLAB/Simulink directly, initialize the Computer Use runtime through [windows-computer-use.md](windows-computer-use.md), select the actual returned MATLAB/model window, and operate it using observed mouse/keyboard targets. Launch or inspect the app as needed before substantial task research. Verify focus before typing native MATLAB code into its editor or Command Window. Never route OS terminal commands through MATLAB shell escapes or the Windows UI.

1. Preserve the original model/script or a recoverable source-control baseline. Record solver/configuration, dependencies, units, inputs, random seed where relevant, and expected engineering properties.
2. Establish a baseline with the same inputs and configuration when modifying an existing model.
3. Preserve the user's requested interaction mode. For direct control, use Computer Use actions in the MATLAB editor, Command Window, or Simulink canvas, with supported scripts/APIs assisting reproducibility and validation. For unconstrained tasks, prefer a reliable efficient programmatic route.
4. Capture compile/simulation diagnostics and logged outputs. Treat warnings according to their engineering consequence, rather than ignoring them because execution finished.
5. Check the requested properties independently: units, dimensions, steady-state behavior, frequency/amplitude/phase, stability, overshoot, settling, conservation, or other supplied criteria.
6. Compare before/after results and any performance mode against the valid baseline using supplied or documented tolerances. Keep missing material tolerances unresolved.
7. Save and reopen outputs and required models; ensure the final artifact does not depend on accidental interactive workspace variables.

Distinguish a successful MATLAB launch, a script with no runtime error, a compilable Simulink model, a successful simulation, and an engineering result that meets the user's actual criteria. These are different checks.

If a toolbox, compatible engine package, compiler, or license is missing, report the specific limitation and investigate supported existing alternatives. Installation requires user authorization. Do not silently substitute a different solver, sample time, unit, or numerical tolerance.
