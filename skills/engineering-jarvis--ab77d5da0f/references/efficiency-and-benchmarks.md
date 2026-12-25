# Efficiency and measured performance

## Context and local resources

Keep invariant instructions in a stable prefix when implementing a provider client. Use provider-side prompt caching only when actually supported; confirm cached-token telemetry rather than assuming savings.

Load only applicable skill references and retrieve only relevant checkpoints/research. Keep concise task summaries in SQLite and full logs/documents locally. Reuse valid findings and targeted repository searches. Delegate deterministic file processing to local code.

Record estimates separately from measurements. Do not impose model-request or search caps that prevent necessary engineering validation.

## Screenshots and operations

Prefer semantic UI state when available through approved tools. Capture visual evidence when needed for correctness. Use a relevant window/region when it provides enough context, and avoid retransmitting unchanged images.

Use differences or observed state changes to determine whether another capture is needed, within the actual tool's permitted capabilities. Reobserve full context after focus, layout, DPI, application, or session changes. Do not remove a required visual check to lower token use.

Use deterministic local scripts for repetition; batch safe independent reads, retain short structured tool output, and keep detailed logs locally. Use bounded retries/backoff for transient errors and events instead of repeated unchanged polling where available.

Do not start persistent background services or consume licenses/compute beyond the authorized task. Release task-owned resources when finished.

## Models

Preserve the user's selected model and the host's capabilities. If the provider supports authorized routing, deterministic work should use local code, simple classification may use a lower-cost model, complex reasoning should use a capable reasoning model, and ambiguous visual interactions need appropriate vision capability.

Safety-critical technical results require a suitable strong model plus independent checks. Never secretly reduce capabilities where engineering risk increases. Do not invent provider support, set unavailable controls, or spawn subagents merely for token optimization.

## Telemetry

Collect what the runtime exposes: elapsed task time, input/output tokens, cached tokens, model requests, web searches, screenshots, GUI/API operations, failed retries, human interventions, verification pass rate, and estimated/actual API cost.

Attach a source, timestamp, run/variant identifier, unit, and kind (measured, estimated, unavailable). Unknown values are null, never zero. A local operation counter can be measured without token telemetry. Token counts do not establish currency cost without applicable pricing/provider evidence.

Keep phase duration distinct from wall-clock duration; do not add overlapping worker durations and call the result elapsed time. Verification pass rate needs a defined denominator and does not override required failed criteria.

## Reproducible benchmarks

Compare:

- **A — screenshot_first:** screenshot-led automation.
- **B — api_first:** compatible programmatic automation.
- **C — hybrid_cached:** researched method selection with cache-aware hybrid execution.

Use the same task, inputs, installed version/configuration, acceptance criteria, and starting project state. Record hardware, provider/model, warm/cold cache state, trial count, excluded runs, and any unavoidable differences. Restore the baseline between trials.

Measure elapsed time, correctness/acceptance pass rate, tokens/cached tokens, call counts, resources where available, and recovery after comparable safe injected failures. Separate research/setup time from execution, and cold-cache from warm-cache trials. Label a variant unavailable when the application cannot support it.

Report actual observations and variability with raw evidence. Do not claim optimized speed, accuracy, or API cost from architecture alone or from one incomplete/unmatched run. Benchmark only when requested, required by the JARVIS implementation specification, or necessary to support a performance claim; ordinary project execution does not need all three variants.
