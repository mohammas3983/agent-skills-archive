# Version-aware research and automation

## Research brief

Record a brief before committing to an unfamiliar substantial workflow:

- **Environment:** vendor/product, installed version/build, OS/architecture, extensions/toolboxes, relevant configuration, license/runtime limits, and project format. Include evidence for identification and keep unknowns visible.
- **Objective and acceptance:** requested behavior, engineering assumptions, units, criteria, and unresolved material decisions.
- **Method:** selected API, script, CLI, document editing, accessibility, visual control, or hybrid; evidence that its prerequisites exist.
- **Sources:** real page URLs, titles, access dates, relevant excerpts, applicable releases, and whether official/upstream/community/local.
- **Limitations:** confirmed unsupported features, licensing constraints, known bugs, and operational failure modes.
- **Implementation details:** only commands, API behavior, examples, and prerequisites needed for this task.
- **Uncertainties:** what remains unverified and how it affects the next action.
- **Verification:** independent numerical checks, diagnostics, rule checks, tests, and artifact reopen procedure.

Store the brief as a project-local artifact or a concise SQLite research record. Keep full manuals/downloads outside the model context. Cite the actual supporting source when reporting a researched technical claim.

## Adaptive research

Search with public product/version/task terms. Never embed private project text or credentials in queries. Match documentation to the installed release; inspect release selectors, compatibility tables, and release notes where behavior changed.

Investigate automation interfaces, relevant examples, limitations, common errors, validation techniques, and performance options. Prefer first-party examples. Inspect upstream examples before running them and validate community solutions locally.

There is no arbitrary small search quota. Continue while a material uncertainty has an actionable research path; stop when the selected method and checks are established and additional results add nothing relevant.

Reopen research after unexplained API behavior, unknown errors, conflicting documentation, uncertain compatibility, implausible simulation outputs, unreliable workflows, or an unfamiliar interface. First use local error messages, installed help, and deterministic diagnostics when they can identify the cause.

When search/page retrieval is unavailable, record that no fresh online research occurred. Use version-matched local documentation and existing verified evidence where adequate. Leave dependent work unresolved if these sources cannot establish correctness.

## Cache decisions

Match vendor, product, version, build, OS, architecture, sorted extension identifiers/versions, and relevant configuration. Also match task category, automation method, license requirements, and any recorded prerequisites.

Classify findings as:

| Verification status | Meaning | Use |
| --- | --- | --- |
| documented | A fetched source describes it | Plan a local check; not proof of local success |
| locally_verified | A local procedure passed with recorded evidence | Reuse only with matching prerequisites and a valid date |
| hypothesis | Unverified recommendation or inference | Verify before relying on it |
| failed | The attempted method failed in the recorded environment | Diagnose before retrying |
| deprecated | The method is obsolete or incompatible | Find a supported replacement |

Keep source kind separate from verification status: official, upstream, publication, community, or local. Official documentation can still describe an unavailable local feature.

Set an explicit, configurable TTL appropriate to source volatility and risk when recording research. A short TTL may be appropriate for active bug workarounds; a pinned procedure can have a longer one. The helper deliberately has no assumed universal TTL. Revalidate after environment or source changes even before TTL expiry.

Project-specific details belong in that project's database. Put only reusable, non-private findings in the general application cache. Do not treat the cache as global Codex memory or edit the host's generated memories.

## Strategy selector

Honor the user's interaction choice first. When the user asks JARVIS to control the Windows app or perform visible mouse/keyboard work, use [windows-computer-use.md](windows-computer-use.md) for direct control. APIs can support engineering efficiency and validation while preserving the requested interaction.

Assess available methods against the actual operation:

| Candidate | Confirm before use | Typical validation |
| --- | --- | --- |
| Official API/SDK | Installed-release support, license, supported data model | API result plus artifact/engineering checks |
| Application scripting | Documented commands, working directory, save behavior | Logs, model inspection, numerical checks |
| Supported CLI/batch | Release syntax, exit behavior, headless/license limits | Exit/logs plus output verification |
| Programmatic model/document edit | Format support, round-trip fidelity, ownership | Reopen in owning application and run diagnostics |
| Accessibility/UI Automation | Available tool interface, stable semantic controls | Reobserve properties and resulting artifact |
| Visual computer use | Authorized desktop session, observed focus/layout/DPI | Fresh visual state plus underlying result |

For work without an explicit interaction constraint, prefer a reliable API that performs the same action more efficiently. An unsupported API or lossy document writer does not beat a reliable supported UI route. Do not substitute a CLI-only workflow for an explicit request to operate the app's desktop interface.

Record a short decision: selected method, compatibility evidence, rejected material alternative, failure/recovery boundary, and independent verification. Avoid turning every trivial operation into a long scoring exercise.

When a method fails, record the exact error and environment, diagnose its cause, and change a relevant prerequisite or method before retrying. Use bounded retries and backoff for transient failures. Never blindly repeat the same GUI click or execute a downloaded command solely because a page recommends it.

For unfamiliar applications, discover product identity and official docs, inspect installed scripting/CLI/help/version interfaces, and probe a harmless read operation. A direct desktop-control request can start with app/window discovery and observation immediately; assess programmatic alternatives when they support the task. Do not install an adapter merely to complete discovery.
