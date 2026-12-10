# <PROJECT_NAME> Agent & Contributor Rules

## Environment & Toolchain (OS-Agnostic)
- **Host Shell Adaptation**: Detect the active OS/shell at runtime rather than assuming a single host:
  - *Linux / macOS (POSIX)*: `./<wrapper>` and `VAR=val <cmd>`.
  - *Windows (PowerShell)*: `.\<wrapper>` and `$env:VAR="val"; <cmd>` — never invoke Linux `timeout <sec>` on Windows (it launches interactive `timeout.exe`).
  - Keep machine-local hardware specs, paths, and worker-count overrides in personal agent memory or gitignored `AGENTS.local.md`, never hardcoded in shared repo docs.
- **Toolchain**: <PRIMARY_TOOLCHAIN_SUMMARY>. Never commit machine-local paths, secrets, or large scratch outputs.

## Project Context & Reference Map (Load On Demand)
- **Architecture & Active Decisions**: Read [conductor/index.md](conductor/index.md), [conductor/architecture-paradigms.md](conductor/architecture-paradigms.md), and [conductor/decisions/ACTIVE.md](conductor/decisions/ACTIVE.md) before architectural, cross-module, or new-track work.
- **Execution & Verification**: [conductor/workflow.md](conductor/workflow.md) is the single source of truth for outcome-milestone lifecycle, `L0`–`L4` verification commands, and clean-context `E2A` phase checkpoints.
- **Lazy-Loaded Guides & Skills** *(load ONLY when relevant; never load `conductor/decisions/archive/` in daily coding)*:
  - Code Style Guides: [conductor/code_styleguides/](conductor/code_styleguides/)
  - Hotfixes & Releases: [conductor/release-checklist.md](conductor/release-checklist.md)
  - Scientific Performance/Metric Tuning: `conductor-hillclimb` skill
  - Multi-Agent Architecture & Product Decision Council *(user-triggered only)*: `conductor-council` skill

## Collaboration & Engineering Mindset
- **Align Before Big Moves**: Before non-trivial, ambiguous, or structurally risky changes—or when you spot a flawed premise or cleaner cross-layer design—pause briefly to share trade-offs. Keep bounded, well-specified tasks fast and autonomous.
- **Autonomous Depth, Honest Escalation**: Investigate and iterate using real evidence (logs, traces, outside judges, disposable out-of-repo scratch scripts). Escalate only when viable hypotheses are exhausted or measured data invalidates a spec premise or threshold. Never game a metric.
- **Outside Judges Over Assumptions**: Treat "compiles" or "mocks pass" as necessary, not sufficient. Prefer fast, repeatable outside judges (`L0`/`L1` contract guards, `L1.5` headless traces/simulations, real `L2`/`L3` execution) and inspect actual outputs.
- **Single-Source Thresholds (SSOT)**: Keep volatile numeric gate thresholds and benchmark presets strictly in the active track's `spec.md` and executable evaluator rather than duplicating numbers across global docs.

## Hard Architectural & Contract Guardrails
<MODULE_BOUNDARY_TABLE_OR_CORE_INVARIANTS>

- **Zero Architectural Bonsai**: Wire every new abstraction end-to-end into the live data/control plane and retire replaced legacy shims or shadow state within the same track.
- **Invariants Over Line Counts**: Do not split cohesive modules solely to chase arbitrary LOC caps; treat large files (`>= 800` lines) as soft review signals while enforcing boundaries, complexity, and duplication mechanically.

## Verification Cadence (Summary — Full Commands in `conductor/workflow.md`)
- **Fast inner loops (`< 1–5s`)**: `<L0_OR_L1_5_SUMMARY>`
- **Pre-commit gate**: `<PRE_COMMIT_BUILD_AND_LINT_SUMMARY>`
- **Live / Runtime / Perf (`L3`, physically isolated validation vs. perf)**: `<L3_SUMMARY>`
- **Coverage & Structural Radar (`L4`, on-demand at phase/review)**: `<L4_SUMMARY>`
