# AI Development Workflow

**Give one prompt. Get a coordinated team of specialized AI agents that automatically plans, critiques, builds, reviews, and verifies the work.**

AI Development Workflow is a portable multi-agent engineering skill for **ChatGPT, Codex, Claude, DeepSeek**, and any compatible host that can load its instruction bundle and dispatch workers. Describe what you want in plain English—the workflow inspects your request and codebase, **automatically picks the right execution mode, selects the best specialist agents, loads the exact domain expertise for your stack**, and enforces independent verification before anything is called done.

- **Automatic AI routing and specialist discovery:** No memorizing 41 commands or picking between dozens of internal roles. The workflow searches its catalog of **6 core agent families**, **21 specialist domain lenses**, **26 internal operations**, and **10 task recipes**, then refines its picks after reading your actual code.
- **Never an AI grading its own homework:** Every new task—even small fixes, planning passes, and read-only reviews—uses at least **two distinct, real sub-agents** (excluding the coordinator). One agent builds; an independent agent critiques the plan before edits start and verifies the integrated result before delivery.
- **Autonomous Review → Fix → Re-Review loops:** Run `loop` to put separate Reviewer and Executor agents to work until a fresh independent reviewer signs off on the latest revision.
- **Built-in UI and visual direction:** Mention layout, spacing, typography, colors, motion, or a reference rebuild, and full UI Director expertise engages automatically against real rendered states.
- **One portable package:** Works across major AI hosts with full resumable task records and zero third-party Python dependencies.

---

## Contents

- [Quick start](#quick-start)
- [How the AI picks the right specialists automatically](#how-the-ai-picks-the-right-specialists-automatically)
- [Five modes and one simple interface](#five-modes-and-one-simple-interface)
- [The AI team of 6 core families and 21 specialist lenses](#the-ai-team-of-6-core-families-and-21-specialist-lenses)
- [How tasks map to agent teams](#how-tasks-map-to-agent-teams)
- [Loop for autonomous execute and review](#loop-for-autonomous-execute-and-review)
- [The workflow contract and zero self-review](#the-workflow-contract-and-zero-self-review)
- [Resumable task records](#resumable-task-records)
- [What is included](#what-is-included)
- [Install the complete package](#install-the-complete-package)
- [Validate and build releases](#validate-and-build-releases)
- [Capabilities, privacy and rights](#capabilities-privacy-and-rights)
- [Support and security reports](#support-and-security-reports)

---

## Quick start

Install or load the **complete package** through your host's supported skill or plugin interface, then just tell it what to do in `auto` mode.

**In ChatGPT:** type `@`, start typing `AI`, wait for autocomplete, select **AI Development Workflow**, and write `auto` followed by your task:

```text
@ai-development-workflow auto Fix the reported save error, preserve the existing editor behavior, and verify the result.
```

*(Typing `@ai-development-workflow` as plain text without selecting the autocomplete entry does not attach the plugin. If you attach the main skill and just describe the task, `auto` is the default.)*

**In Codex, Claude, DeepSeek, or another local `SKILL.md` host:** select the installed skill through your host's interface—for example, with dollar-prefixed selection where supported:

```text
$ai-development-workflow auto Fix the reported save error and verify the existing flow.
```

> **Host note:** The package ships a portable router for explicit controls, while autocomplete, slash shortcuts, worker dispatch, and browser/shell tools come from your host. Loading instructions does not invent missing host APIs, and parsing a command describes work without executing it.

---

## How the AI picks the right specialists automatically

Most AI setups dump a giant generic prompt on a single model and hope for the best. This workflow treats routing and expertise as a real engineering step.

Before locking in a mode, operation chain, or agent team, the workflow queries its packaged `references/workflow-search-index.json` in two passes:

1. **Initial match:** Searches directly from your request to surface candidate recipes, specialists, operations, and references.
2. **Code-aware refinement:** When the stack, file ownership, or affected surface isn't clear from the prompt alone, it reads your project instructions and relevant source files first, then runs a refined search.

For each Auto task, a real Investigator outside the coordinator assesses the request and relevant source. The host checks that worker's returned result before choosing the mode and specialists; the full task still requires two distinct useful workers.

Results are bounded separately across recipes, specialists, operations/capabilities, and references so general workflow prose never drowns out specialized domain knowledge.

```bash
python3 scripts/workflow_catalog.py \
  --search "Improve a portable skill router from observed usage failures" \
  --refined-query "Python skill catalogue and package router; specialists are not selected" \
  --format json
```

Instead of blindly auto-attaching everything, the coordinator inspects the scored shortlist, loads only the exact files that apply, and briefs each dispatched worker with its specialist instructions, concrete questions, and acceptance criteria. A compact versioned receipt logs the queries, fingerprint, candidates, selections, paths, and recipe dispositions—and an independent reviewer verifies that the chosen expertise actually shaped the plan and result. *(If Python isn't available, compatible hosts can query the shipped JSON directly with standard file tools.)*

---

## Five modes and one simple interface

You only need five words to drive the entire system. `auto` chooses and announces the right execution mode for you, or you can call any mode directly:

| Mode | What the AI team does | Where it stops |
| --- | --- | --- |
| **`auto`** | Inspects impact, selects **`plan`**, **`build`**, **`review`**, or **`loop`**, explains the route, assigns real workers, and runs that mode. | The requested outcome or an explicit blocker. Unresolved `auto` never slips into unauthorized edits. |
| **`plan`** | Captures or reuses the task record, investigates relevant source, writes a concrete plan, then independently critiques and revises it. | A reviewed plan. Product code, tests, and project docs remain untouched. |
| **`build`** | Prepares or reuses the approved plan and completed critique, implements authorized changes, and verifies the result. | Implemented work backed by observed evidence and any remaining limits. |
| **`review`** | Plans a targeted inspection, examines the specified plan, code, UI, or artifact, and reports findings. | Evidence and findings—never silently rewrites the work it was asked to audit. |
| **`loop`** | Runs separate Reviewer and Executor workers through repeated review, checklist repair, and fresh independent re-review. | Current-revision reviewer acceptance, cancellation, interruption, or a real resumable blocker. |

```text
@ai-development-workflow plan Plan the account migration, criticize it, and stop before changing code.
@ai-development-workflow build Implement the adopted migration plan and run the relevant checks.
@ai-development-workflow review Compare the delivered page with the original, including navigation, tabs, buttons and responsive states.
@ai-development-workflow loop Compare the original and current implementation, repair the complete findings checklist, and repeat independent review.
```

See [public mode contracts](references/public-modes.md) for exact boundaries. **`XR`** remains supported as a compatibility alias for `loop`. The word `plan` always includes capture and completed criticism (while advanced numeric `1` retains its historical planning-only behavior on existing records).

---

## The AI team of 6 core families and 21 specialist lenses

Under the hood, the active roster runs on **six focused worker families**. Instead of forcing you to pick from dozens of narrow bots, the workflow dynamically loads the right domain lenses and capabilities into the workers assigned to your task.

| Core family | What it delivers |
| --- | --- |
| **Investigator** | Source-backed research, codebase assessment, root-cause evidence, behavior/invariant extraction, and discovery. |
| **Architect and Planner** | System design, dependency and migration decisions, concrete implementation plans, and test strategy. |
| **Builder** | Admitted implementation, Fast/Ponytail builds, TDD, cleanup, documentation, and delivery prep. |
| **UI Director** | Reference and state inventories, UI audits and specs, and visual/interaction direction grounded in existing code owners. |
| **Reviewer** | Independent plan criticism, source and output review, coverage checks, and substantive acceptance. |
| **Verification Engineer** | Real tests, browser journeys, accessibility, security, performance, and lifecycle evidence. |

### Built-in UI and visual intelligence

Whenever a task touches layout, websites, colors, typography, spacing, components, assets, animation, or visual polish—including quick follow-ups like *"the spacing is still wrong"*—the **UI Director's full expertise** kicks in automatically.

- Inspects real approved references, existing components/tokens, requested pages/states, and live interactions rather than guessing from a build log or a single screenshot.
- Local mechanical tweaks (like an approved label or token adjustment) pair UI expertise with a Fast Builder and UI-aware Reviewer; new design decisions or reference reconstructions bring in a dedicated UI Director before the plan is approved; shared UI changes also bring in the Architect.
- Preserves existing editor kits, image tools, and domain plugins without altering their formats or tool ownership. *(Does not use UIUX Pro Max.)*

### 21 domain specialist lenses

Every worker family can draw from **21 source-grounded specialist lenses** covering:

`React` · `Editor Schema` · `WordPress / WooCommerce` · `WHMCS` · `Plugins / MCP` · `Browser Extraction` · `Native Editable YAML` · `Content / SEO` · `Python / Data` · `Databases` · `Infrastructure` · `Migration / Release` · `Realtime / Native Apps` · `Reference Fidelity` · `Design Systems` · `Image Direction` · `Motion` · `Media Libraries` · `Delivery` · `Usage Analysis` · `Full UI Design`

See the [complete specialist table](references/advanced-reference.md#all-21-specialist-lenses).

> **Profiles vs. real workers:** A **profile** is an instruction body; a **worker** is a separately dispatched agent returning real output. Stacking two profiles onto one agent still counts as one worker. The package maintains **37 internal capability selectors** and preserves all **38 original role paths** (2 reused core paths + 36 meaningful compatibility entries across 42 physical files), while keeping the active roster to six clean families. `agents/openai.yaml` is skill-list metadata only.

---

## How tasks map to agent teams

Agent selection is driven by real codebase impact and affected consumers—not diff size. Changing one button label stays fast; changing one shared header used across ten pages triggers architectural review even if only one file changes.

| Task evidence | Required contributors (excluding coordinator) |
| --- | --- |
| Known localized change with no shared side effects | **Fast Builder + Reviewer** (`Build → GB / Fast full build / Ponytail`) |
| Multiple pages/features, shared components/services/tokens/APIs/schemas, or architectural/migration decisions | **Architect + Builder + Reviewer** (architectural advice precedes finalized planning and critique) |
| Unknown root cause, ownership, or blast radius | **Investigator first**; findings determine the repair team (investigation-only still gets a **Reviewer**) |
| Planning only | **Architect/Planner + Reviewer** (adds fact or UI contributors as needed; zero code changes) |
| Research, assessment, or diagnosis only | **Investigator + Reviewer** (independently examines claims, omissions, or counterexamples) |
| Standalone plan, code, or spec review (including `GPR`/`GVR`) | **Primary Reviewer + second Reviewer or Verification Engineer** for bounded corroboration |
| Verification only | **Verification Engineer + Reviewer** (checks never silently patch or weaken tests) |
| Mechanical approved local UI correction | **Fast Builder (with full UI expertise) + UI-aware Reviewer** verifying real rendered output |
| Layout, palette, typography, responsive/interaction design, or reference rebuild | **UI Director + Builder + Reviewer** (distinct design contribution before plan approval) |
| Shared UI or design-system build | **Architect + UI Director + Builder + Reviewer** (dispatched in waves when worker slots are limited) |
| Multi-family verification, specialized benchmarks, lifecycle checks, major browser journeys, or independent verification | **Adds a distinct Verification Engineer** alongside separate author-run checks |
| Documentation or packaging | **Builder (with relevant capability) + Reviewer** (+ Verification Engineer for lifecycle checks when needed) |

See the [complete routing matrix](references/task-routing.md#which-roles-to-assign) for full rules, including `G0` compact quick tasks (which still enforce the two-worker minimum) and preserved legacy execution boundaries (`TDD RED/GREEN`, `GCA`, `GEA`, docs-only, audit-only, check-only).

---

## Loop for autonomous execute and review

When quality matters—like rebuilding a reference UI, squashing regressions, or polishing a complex feature—`loop` runs a disciplined, self-correcting review cycle with strict role separation:

| Role | Responsibility |
| --- | --- |
| **Manager** | Holds context, dispatches workers, turns every in-scope finding into tracked checklist items, reconciles IDs/status/evidence, monitors active runs, and maintains checkpoints. Never grades product quality or edits product code. |
| **Reviewer** | Compares originals against current work, exercises live behavior, documents every structural/visual/functional finding, confirms the derived repair plan, and holds final acceptance authority. |
| **Executor** | Implements the approved checklist, runs relevant checks, and returns evidence per item. Completed items stay pending until independently verified. |

### How each cycle runs

1. **Initial independent review** inspects the existing work and documents every finding.
2. **Plan lock:** The Manager builds the stable checklist and repair plan; the Reviewer confirms that exact plan before the Executor writes a single line.
3. **Execution:** The Executor resolves every checklist item and reports evidence.
4. **Fresh eyes:** A **brand-new Reviewer with a new agent identity** audits the updated revision.
5. **Repeat until accepted:** Cycles continue until the Reviewer accepts the current revision or hits a real resumable blocker. *(If an initial review comes back clean, a separate **Verification Engineer** corroborates the exact same scope and the original Reviewer acknowledges it before acceptance—no fake empty repair pass is invented.)*

During active runs, the Manager checks in every **5 minutes (300 seconds)** using a host wait/mailbox tool first, falling back to a real host timer if available, or explicitly reporting active-session monitoring limits if neither exists. See [Loop mode](references/loop-mode.md), [artifact/accounting contracts](references/loop-artifacts.md), and [monitoring](references/loop-timers.md). Legacy `xr-*` schemas and `artifacts/xr/` paths remain fully compatible.

---

## The workflow contract and zero self-review

Before substantive work begins, the coordinator tells you the exact **scope and deliverable**, **chosen workflow and why**, **numbered phases and live status**, **phase owners**, and the **real numeric headcount** (keeping required contributors, returned contributions, currently active agents, planned workers, and applied profiles strictly separate).

Every build scales proportionally through five gates:

1. **Capture scope:** Lock in the real request, adopted corrections, source references, protected behavior, and acceptance criteria.
2. **Plan:** Map real code owners, concrete edits, dependency order, and decisive checks (compact plan for small fixes).
3. **Criticize and revise:** Independently test scope, feasibility, sequencing, verification, and protected behavior against the real source. Resolve material issues before editing.
4. **Implement authorized work:** No product, test, or project-doc write happens without current plan/criticism coverage, a visible briefing, and execution admission.
5. **Verify and report:** Close requirements with observed evidence. Failed, blocked, and unverified items stay explicitly visible.

### Hard independence rules

- **Real separation:** Every product, test, or project-doc change requires a **real Builder and a distinct independent Reviewer**. An agent cannot swap profiles to review its own architecture, plan, code, tests, docs, or integration.
- **No exemptions:** `G0`, `G1`, `GB`, planning-only, and read-only tasks all require at least two useful, distinct contributors. Coordinator self-checks, status pings, failed spawns, or copied summaries never count.
- **Sequential friendly:** Limited to one child slot at a time? Workers run sequentially—complete one, then dispatch a different worker—without inflating active counts or spawning recursive sub-teams.
- **Honest enforcement:** These rules are backed by checks on supported admission paths, not a universal interceptor over arbitrary host tools. If a host cannot spawn required independent workers, the workflow reports the capability boundary honestly instead of faking self-review.

See [routing and delegation policy](references/task-routing.md), [workflow contract](references/workflow-contract.md), and [admission records](references/workflow-contract-records.md).

---

## Resumable task records

Substantial work lives in a dedicated `documents/tasks/development/<record>/` folder so nothing gets lost across long sessions or follow-up corrections:

| File | Purpose |
| --- | --- |
| `record.json` | Source provenance, scope, requirement/step/check mappings, revisions, and readiness declarations |
| `checklist.md` | Stable requirement IDs and actual completion status |
| `fix-plan.md` | Concrete edits, file owners, dependencies, protected behavior, and decisions |
| `test-plan.md` | Decisive verification checks mapped directly to requirements |
| `critique.md` | Independent plan critique, findings/dispositions, and reviewed revision |
| `results.md` | Observed changes/checks, worker outcomes, delivery notes, and remaining work |

New executable tasks use **workflow contract-v2** (recording assignment bindings, substantive authors, useful contributions, and exact final-result revisions). Archived v1 records keep their original bytes intact. When you correct scope or resume later, the workflow amends only affected items, preserves untouched work, and reconciles real source and worker state without blindly replaying finished phases. See the [record contract](references/record-contract.md).

---

## What is included

| Layer | Included resources |
| --- | --- |
| **Core skill and 5 modes** | [SKILL.md](SKILL.md), [mode descriptors](modes/catalog.json), public mode and Auto instructions |
| **41 advanced `G` commands** | Real [command handlers and launcher mappings](references/advanced-reference.md#all-41-g-commands) covering full builds and atomic planning, execution, and verification |
| **Numeric compatibility** | Capture/plan/criticize/execute sequences (`0123`, etc.), revise/resume, and conversation-time scope anchors |
| **26 internal operations** | [Neutral operation catalogue](workflows/catalog.json) with explicit input, output, and write-scope contracts |
| **10 task recipes** | Reference rebuild, visual correction, design-system rollout, native YAML conversion, asset production, motion reconstruction, media-library extension, content-site delivery, artifact handoff, and plugin evolution |
| **21 specialist lenses** | Source-grounded domain expertise applied within selected operation scope |
| **6 core worker families** | Canonical instruction bodies, 37 capability selectors, and full compatibility mapping across all 38 original role paths |
| **Runtime helpers** | Family/capability resolution, task routing, source-bound search/selection, authorship and admission checks, record reconciliation, Loop corroboration/accounting, and optional local diagnostics |

Power users can call advanced handlers directly after selecting the skill:

```text
@ai-development-workflow G1 Implement the scoped change with planning, criticism and verification.
@ai-development-workflow GAS Assess the existing code and document its owners without editing it.
@ai-development-workflow GPR Independently criticize the selected plan.
@ai-development-workflow recipe visual-correction Repair the listed layout mismatches and preserve approved styling.
@ai-development-workflow 0123 Implement the adopted checklist in a new development record.
```

Explore every command, alias, phase, operation, recipe, and specialist in the [advanced reference](references/advanced-reference.md) or the generated [workflow index](references/workflow-index.md). *(Advanced `G` words are compatibility handlers, not separate skill registrations; don't chain multiple `G` words in one string—let `auto` compose multi-step work or run separate calls against the active record. Removed native `stage`/`pipeline` selectors are unsupported.)*

---

## Install the complete package

Pick the archive that matches your host and extract the **entire package**—copying only `SKILL.md` or `agents/openai.yaml` will break discovery, specialists, and runtime checks.

| Distribution | Archive layout | How to use |
| --- | --- | --- |
| `ai-development-workflow-2.0-plugin.zip` | Plugin metadata/artwork at root; single canonical skill under `skills/ai-development-workflow/` | Install or import through your host's supported plugin interface. |
| `ai-development-workflow-2.0-local-skill.zip` | `SKILL.md` and complete runtime directories directly at the archive root | Extract into a folder named `ai-development-workflow` inside your local host's supported skill directory. |
| **Source checkout** | Canonical skill at repo root plus dev/build/test tools | Inspect, customize, test, and build both release archives from one source. |

Download the published 2.0 archives: [local skill ZIP](https://github.com/aipieksel/ai-development-workflow/raw/main/dist/ai-development-workflow-2.0-local-skill.zip), [plugin ZIP](https://github.com/aipieksel/ai-development-workflow/raw/main/dist/ai-development-workflow-2.0-plugin.zip), and [SHA-256 checksums](https://github.com/aipieksel/ai-development-workflow/raw/main/dist/SHA256SUMS.txt).

- Both exports ship complete fresh builds—including README, CHANGELOG, 41 command handlers, 6 core role families, 37 capability selectors, legacy role compatibility entries, 21 specialist lenses, references, catalogues, runtime helpers, and a `PACKAGE-CONTENTS.json` manifest with byte sizes and SHA-256 hashes.
- The builder outputs machine-versioned archives (`ai-development-workflow-v2.0.0-plugin.zip` and `ai-development-workflow-v2.0.0-local-skill.zip`). Release staging keeps those exact verified bytes, stages public filenames with `2.0`, and writes `SHA256SUMS.txt`.
- **Requirements:** Python **3.10+** (standard library only) for helper scripts. Core instructions can be read without Python, though missing required execution helpers cannot be reported as passed admission gates.
- Keep private task records, chat transcripts, credentials, and debug logs outside the installed reusable package.

---

## Validate and build releases

From a **source checkout**:

```bash
python3 -m unittest discover -s scripts/tests
python3 tools/build_release.py --check
python3 tools/build_release.py --output-dir dist
```

The release builder validates runtime files, the six-family registry, compatibility and capability mappings, command/operation dependencies, internal links, version alignment, single-entry plugin boundaries, and archive-vs-source integrity before emitting manifests. *(`tools/`, `packaging/`, and `scripts/tests/` are dev-only and excluded from runtime zips.)*

To inspect routing or catalog discovery locally from any complete runtime:

```bash
python3 scripts/route_workflow.py --text '/ai-development-workflow auto Fix the scoped issue.'
python3 scripts/workflow_catalog.py --format json
```

- **Optional diagnostics:** See [debug logging](references/debug-logging.md). Logging is **off by default** and installs no telemetry or background watchers.
- **Versioning:** Presented publicly as `2.0` (machine version `2.0.0`, next patch `2.0.1`) under the [versioning policy](references/versioning-policy.md). See [CHANGELOG.md](CHANGELOG.md) for full release notes.

---

## Capabilities, privacy and rights

- **Real tools only:** The workflow operates strictly within your host's real tools and active permissions. Browser recovery uses the **current user's explicit session opt-in** and supported host operations—see [host access](references/chatgpt-host.md) and [browser recovery](references/browser-recovery.md).
- **Privacy:** The public package contains zero personal chat history, private defaults, account identifiers, or task-specific permissions. Optional log redaction is best-effort—always inspect logs before sharing.
- **License and attribution:** Maintained by [aipieksel](https://github.com/aipieksel) under the [MIT License](LICENSE). Preserve [NOTICE.md](NOTICE.md) and bundled upstream credits for [Ponytail](references/licenses/ponytail-MIT.txt) and [Ruflo](references/licenses/ruflo-MIT.txt).

---

## Support and security reports

- **Bugs, features, and docs:** [Open a GitHub issue](https://github.com/aipieksel/ai-development-workflow/issues) with your package version, host, reproduction steps, and sanitized output (never include private task records, transcripts, or credentials).
- **Security reports:** Request a private reporting route in an issue first without posting exploit details or private data publicly.
