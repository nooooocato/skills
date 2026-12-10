# Project Workflow

> Global agent rules, module boundaries, and progressive context routing live in [AGENTS.md](../AGENTS.md).
> Load specialized guides only when needed: [release-checklist.md](release-checklist.md) (hotfixes & releases) and domain guides in [index.md](index.md).

## Guiding Principles

1. **Plan & Decisions Are the Source of Truth**: Track active execution in `plan.md`. Reordering or inserting a track in `conductor/tracks.md` ahead of an active `[DEC-*]` roadmap contract requires citing or updating `conductor/decisions/ACTIVE.md`.
2. **Outcome-Milestone Granularity (`spec.md` + `plan.md`)**: Keep `spec.md` as the macro contract (requirements, invariants, budgets, kill-switches, deferred scope) and `plan.md` as independently rollbackable phases and milestones. Frame each milestone around its **observable outcome, invariants, and verification gate** rather than micromanaging internal helper names or forcing ceremonial micro-commits.
3. **Proportionate Verification & Outside Judges**: Match verification to the change surface—pure logic, parsers, and data/ABI contracts use red-first `L0`/`L1` tests; hot algorithms/allocators/pipelines use fast `L1.5` headless traces or outside judges; runtime/hardware/UI/integration edges are proven through real `L2`/`L3` runs rather than brittle mocks.
4. **Deliberate Tech Stack & SSOT Thresholds**: Record dependency or toolchain changes in `tech-stack.md` before adopting them. Keep volatile numeric gate thresholds in the active track's `spec.md` and executable evaluator—never duplicate magic numbers across global docs.
5. **Tiered Coverage & Structural Radar**: Target high (`>80%`) line/branch coverage on **Tier-1 pure-logic & contract modules** at phase/review checkpoints; keep thin Tier-2 FFI / UI / framework adapter glue observational and proven by `L2`/`L3` integration gates.
6. **Cross-Platform Non-Interactive Execution**: Adapt commands to the active host OS/shell (`CI=true` on POSIX; `$env:CI="true"` on Windows PowerShell; never invoke Linux `timeout <sec>` on Windows).

## Milestone Task Lifecycle

1. **Select & Align**:
   - Pick the next pending milestone from `plan.md` and mark it `[~]`.
   - **Align Before Big Moves**: If requirements are ambiguous, premises look flawed, or a cleaner cross-layer design exists, pause briefly to share trade-offs with the user before coding. Keep clear, bounded tasks fast and autonomous.
2. **Iterate Fast Inside the Milestone**:
   - **New Logic / Contracts / Schemas**: Lock down data representation and invariants first; write failing `L0`/`L1` tests (`Red`), implement cleanly (`Green`), and simplify (`Refactor`).
   - **Bug Fixes & Regressions**: Reproduce the failure first (test, trace, or probe), fix the root cause rather than masking symptoms, and retain the regression guard.
   - **Refactors (Zero Architectural Bonsai)**: Pin down observable behavior first, wire new abstractions end-to-end into live execution, and delete replaced legacy paths/shadow state within the same track. Never split cohesive files solely to chase line-count targets.
   - **Performance / Resource / Quality Tuning**: Freeze one fast outside judge first, record a noise-floor baseline, iterate one hypothesis at a time, and immediately revert neutral/regressive edits (use `conductor-hillclimb`).
   - **Honest Escalation Boundary**: Debug autonomously using real evidence (logs, traces, diagnostics, disposable out-of-repo scratch scripts). Escalate only when viable hypotheses are exhausted or measured data proves a spec premise/threshold is invalid or dominated by external noise. Never game a metric.
3. **Gate & Commit Atomically (Zero Ceremonial Double-Commits)**:
   - Use fast `< 5s` scoped checks (`L0` / `L1.5`) during inner-loop iteration.
   - When the milestone is complete, run the matching pre-commit gate (`L0` + `L1` + `L2` + static analysis/duplication checks, plus `L3` runtime lanes if touched).
   - Mark the milestone `[x]` (with short summary if needed) in `plan.md` and commit **code + `plan.md` together in ONE clean Conventional Commit** (`<type>(<scope>): <description>` — `feat`, `fix`, `refactor`, `test`, `docs`, `chore`). Do NOT create a separate `conductor(plan)` micro-commit per task.
   - Attach a concise audit note for future review agents:
     ~~~sh
     git notes add -m "<Milestone, summary of changes, touched files, verification evidence, rationale>" HEAD
     ~~~

### Corrections, Evidence-Backed Reviews & Reversions

- **In-Flight Adjustments**: Fix minor gaps directly while a milestone is `[~]` and re-verify before committing.
- **Evidence-First Review (`conductor-review`)**: Audit changes against `spec.md`, `architecture-paradigms.md`, `decisions/ACTIVE.md`, structural hotspots, and `git notes`. Back every reported defect with a concrete code path, counterexample, failing check, or measured metric. Track approved fixes in a `Review Fixes` phase in `plan.md`.
- **Logical Reversion (`conductor-revert`)**: Roll back flawed milestone/phase commits cleanly and reset affected `plan.md` entries to `[ ]`.

## Phase Completion Verification & Checkpointing Protocol

Runs immediately after completing the final milestone of a phase in `plan.md`.

1. **Scope & Proportionate Test Audit**:
   - Inspect files changed since the previous `[checkpoint: <sha>]` (`git diff --name-only <prev_sha> HEAD`).
   - Confirm changed **Tier-1 pure-logic and contract code** has meaningful automated tests matching repo conventions without manufacturing brittle mocks for Tier-2 adapter/runtime glue.
2. **Automated Build & Structural Checks**:
   - Run the full build, linter/static analysis, and Tier-1 coverage/structural checks configured below.
   - Debug autonomously if checks fail (up to **2** distinct fix cycles; escalate with evidence if still blocked).
3. **Independent Agentic Verification (`E2A`)**:
   - When subagents are available, delegate phase verification to a **clean-context execution-capable subagent** passing **only** `spec.md`, `plan.md`, the phase `git diff`, and verification commands (zero implementation commentary). Otherwise, execute an explicit clean-diff verification pass against every phase criterion.
   - **Hard E2A Invariants**:
     1. **Capability Match**: Never delegate live runtime, hardware, browser, or integration verification to a read-only subagent.
     2. **No Silent Downgrade & Fresh Evidence**: Never silently downgrade runtime/integration verification to static/unit-only checks (waivers require explicit user approval or concrete host-environment error proof). Cite fresh command outputs or artifacts from the current `HEAD`.
     3. **Validation vs. Performance Physical Isolation**: Never measure latency, FPS, or throughput benchmarks while heavy debug validation layers, sanitizers (`ASan`/`TSan`/VVL/SyncVal), or artificial throttling are active. Validate correctness in validation lanes and measure performance in clean release/perf lanes.
     4. **Guaranteed Anti-Zombie Teardown**: Unconditionally shut down every background server, client, container, or daemon spawned during verification on pass, failure, or timeout.
   - Fix defects surfaced by E2A and re-verify (up to **2** attempts); escalate with concrete evidence if blocked.
4. **Human E2E Sign-Off (Final Phase Only)**:
   - **Intermediate Phases**: Once E2A passes, proceed directly to Step 5 without interrupting the user.
   - **Final Phase of Track**: Roll up E2A evidence across all phases and present a concise **Track E2E Verification Checklist** grounded in `product.md`, `spec.md`, and `plan.md` (exact commands, user/system flows, and expected outcomes). Pause for explicit user confirmation (`yes` or requested adjustments).
5. **Checkpoint Note & Plan Record**:
   - Attach the phase verification report (commands run, E2A results/artifacts, and Final-Phase user sign-off when applicable) to the last functional commit (`$sha`) via `git notes add -f -m "..." $sha` (or `git notes append`).
   - Append `[checkpoint: <7-char-sha>]` to the completed phase heading in `plan.md` and commit (`conductor(plan): Checkpoint phase '<PHASE NAME>'`).

## Tiered Quality Gates

| Gate | Required Checks |
| :--- | :--- |
| **Per Milestone** | Matching `L0`/`L1`/`L1.5`/`L2` checks green; build + static/duplication checks clean; boundaries & contracts intact; **single atomic commit** (code + `plan.md`) with `git notes`. |
| **Per Phase** | Changed Tier-1 coverage & structural radar reviewed; clean-context `E2A` green across triggered lanes; daemon teardown verified; checkpoint `git note` + `[checkpoint: <sha>]` recorded. |
| **Track End / Release** | Final-phase human E2E checklist approved; `[DEC-*]` metabolism checked; for hotfixes or releases, follow [conductor/release-checklist.md](release-checklist.md). |

## Canonical Commands (`L0`–`L4` — Adapt to Project Toolchain)

~~~sh
# L0: Fast inner-loop unit / property tests (target < 1-5s scoped)
<PROJECT_L0_FAST_TEST_CMD>

# L1: Contract, schema, ABI parity & architecture boundary fitness guards
<PROJECT_L1_CONTRACT_CMD>

# L1.5 (Optional): Headless trace replay / simulation / warm hot-eval outside judge
<PROJECT_L1_5_JUDGE_CMD>

# L2: Integration, concurrency, resource/allocation leak & static analysis gate
<PROJECT_L2_INTEGRATION_AND_LINT_CMD>

# L3: Isolated live runtime / hardware / E2E correctness & clean performance lanes
<PROJECT_L3_RUNTIME_AND_PERF_CMD>

# L4 (On-Demand at Phase/Review): Structural atlas, duplication & Tier-1 coverage radar
<PROJECT_L4_COVERAGE_AND_ATLAS_CMD>
~~~
