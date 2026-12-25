---
name: rf-spectrum-resume-check
description: Recover the RF Spectrum Studio checkpoint on “ادامه بده” or “continue”; distinguish MATLAB test results, real RTL-SDR reception and a saved App Designer app.
---

## When to use

Use for a read-only handoff or as the first step of an explicitly requested RF project continuation. It does not resume a paused job, take desktop control, change a driver, or test a receiver. A request to update the Engineering JARVIS skill is a different task.

## Inputs

- Use `$ARGUMENTS` as the project root, e.g. `D:\PrjMokhaberat`. Confirm both `.jarvis` and `RF_Spectrum_Studio` exist there. The root need not be a Git repository.
- Note the user's current request, any cited chat/spec, and whether they explicitly named Engineering JARVIS and Computer Use. A checkpoint is not a live input lease.

## Procedure

1. Read `.jarvis/checkpoint-current.json`, then `.jarvis/task.json` for the roadmap and R-01 through R-10. Cross-check task `rf-spectrum-studio` in `.jarvis/state.sqlite3` if the records disagree. Check `.jarvis/continuation.json` and any `.jarvis/pause.json` for handoff or stop conditions. Do not switch to `jarvis_desktop`.
2. For a spec question, use the cited PDF or a targeted read of the cited chat (`read_thread` accepted `turnLimit: 10`). Label what was read this time versus what the earlier PDF review reported; keep examples and phase-two work out of phase-one acceptance.
3. Classify the evidence under `RF_Spectrum_Studio`, rather than treating the last green check as the project status:
   - Offline DSP/controller: inspect `results/tests/dsp-results.csv` and the dated run output. `CONTROLLER_SMOKE_OK` covers construction and shutdown of a hidden `uifigure`; `results/controller-verification-log.txt` was from an earlier run. The [handbook](../../MEMORY.md#task-group-rf-spectrum-studio-matlab-continuation-and-rtl-sdr-acceptance) has the exact batch command if a fresh test is requested.
   - Installer/receiver: `.jarvis/installation-job.json` is relative to the project root. Check its exit status separately from MATLAB recognition and a successful real complex I/Q frame. Read `results/post-install-and-acquisition-log.txt` and the relevant `results/live/real-iq-*.json` outcome, not just the filename. `tests/prove_real_acquisition.m` is a test entrypoint, not a result.
   - App Designer: enumerate on-disk `*.mlapp` under `RF_Spectrum_Studio`. Look for evidence that the project app was saved, reopened and run from a clean workspace. A blank `app1.mlapp`, a Callbacks-tab click, or a programmatic figure does not satisfy this gate.
4. Report each gate as last verified, failed, or not verified, with an evidence path/date where available. Identify the next missing check and whether it needs the user at the desktop. Do not advance a checkpoint during this read-only check.

## Efficiency and stop rules

- Start with the checkpoint and the evidence for the gate in question; do not dump the SQLite database or an image-heavy chat. If a later run lacks a final checkpoint, compare its dated evidence before repeating work.
- If the log says `sdrr:driver:PossibleDriverError` / `-12`, consult `results/research/rtl-sdr-driver-r2023b.json`. The recorded binding concern was `RTL2838UHIDIR`, not the two Bulk-In child interfaces. If elevated Zadig rejects input, stop and report the manual prerequisite; do not retry blind input or infer a driver change.

## Pitfalls and fixes

- `Unrecognized function or variable 'populateRFStudioApp'` → check `addpath('core','app','tests')` from the project subfolder before diagnosing the controller.
- A handoff mentions an open modal or old element ID → on an authorized GUI continuation, enumerate current windows (`sky.list_apps()`) and observe the returned target (`sky.get_window_state()`) and focus again. Do not type into the remembered window.

## Verification checklist

- Root, task ID and latest stop/continue instruction agree.
- Offline tests, installer/MATLAB recognition, real frames and saved/reopened app have separate evidence or explicit gaps.
- Historical logs, unrun checks and anything requiring physical input are identified as such; a simulated frame is never reported as reception.
