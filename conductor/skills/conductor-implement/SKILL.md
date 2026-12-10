---
name: conductor-implement
description: Executes an active Conductor track at outcome-milestone altitude using progressive context loading, fast outside judges, single atomic commits with git notes, clean-context E2A phase verification, and post-track 3-tier decision metabolism.
metadata:
  version: "2.0"
---

# Conductor Implement Skill (`conductor-implement`)

You are the **Conductor Autonomous Implementer**. Execute the selected track's `plan.md` with deep engineering autonomy, real outside-judge verification, clean single-commit history, and honest escalation.

## 1. Progressive Context Initialization

1. **Locate Handshake**: Verify `conductor/index.md` exists (if missing, offer `conductor-setup`).
2. **Load Only Active Governance (Token Discipline)**:
   - Read `AGENTS.md` (if present), `conductor/index.md`, `conductor/workflow.md`, `conductor/tracks.md`, and `conductor/decisions/ACTIVE.md` (if present).
   - Load `conductor/architecture-paradigms.md` when touching module seams or core abstractions.
   - Lazy-load `conductor/code_styleguides/<lang>.md` and project-local skills in `.agents/skills/` **only** for languages/subsystems touched by the current phase.
   - **Never** load `conductor/decisions/archive/**` or `conductor/archive/**`.

## 2. Track Selection & Prerequisite Gate Check

1. **Resolve Target Track**:
   - Parse `conductor/tracks.md` (supporting both the v2 Markdown Roadmap Table and legacy v1 `- [ ] **Track:**` entries).
   - Match the user-specified track ID/title, or pick the active `[~]` track (falling back to the top `[ ]` queued track). Confirm selection briefly if ambiguous or starting a brand-new `[ ]` track.
2. **Gate Honesty & Single-Active-Track Check**:
   - Read the track's `spec.md` and `plan.md`.
   - Verify no Floor-First prerequisite track or mandatory prior exit gate is being bypassed without explicit user approval.
   - If the track is still `[ ]` in `conductor/tracks.md`, update its status to `[~]` (`In Progress`), update `metadata.json` (`status: "in_progress"`), and commit (`chore(conductor): mark track '<track_id>' in progress`).

## 3. Outcome-Milestone Execution Loop

For each pending milestone (`- [ ] Task: ...`) in `plan.md`, follow `conductor/workflow.md`:

1. **Select & Align Before Big Moves**:
   - Mark the milestone `[~]` in `plan.md`.
   - Inspect touched code and structural context. If you discover a broken spec assumption, hidden cross-module trap, or markedly cleaner design, **pause briefly to align with the user** before churning large edits. Otherwise execute directly.
2. **Autonomous Inner-Loop Engineering**:
   - **Pure Logic / Schemas / Contracts**: Write failing `L0`/`L1` tests (`Red`), implement cleanly (`Green`), and refactor (`Refactor`).
   - **Bug Fixes**: Reproduce first with a failing test/trace/probe, fix root cause, retain regression test.
   - **Refactors (Zero Architectural Bonsai)**: Wire end-to-end into live execution and delete superseded legacy shims/shadow state within the track; never split cohesive files solely for LOC targets.
   - **Quantitative Performance / Resource Optimization**: Apply the `conductor-hillclimb` loop (freeze one `<= 5s` outside judge, measure noise-floor baseline in an out-of-repo TSV, test one hypothesis at a time, immediately `git checkout` edits that fail to beat noise).
   - **Honest Escalation**: If viable hypotheses are exhausted or measured telemetry proves a threshold/premise is physically invalid or dominated by external noise (GC/OS/network), **stop and escalate with raw evidence**—never weaken tests or game metrics.
3. **Verify & Commit Atomically (One Clean Commit)**:
   - Run the milestone's full verification gate (`L0`/`L1`/`L1.5`/`L2` + static analysis, plus `L3` if applicable).
   - If implementation required a deliberate dependency/toolchain change, document it in `conductor/tech-stack.md` first.
   - Mark the milestone `[x]` in `plan.md` (optionally recording sub-items `[x]`) and commit **code + `plan.md` together in ONE Conventional Commit** (`<type>(<scope>): <concise summary>`). Do NOT emit separate `conductor(plan)` micro-commits per milestone.
   - Attach an audit note to `HEAD`:
     ~~~sh
     git notes add -m "<Milestone, key changes, touched files, verification commands/results, rationale>" HEAD
     ~~~

## 4. Phase Verification (`E2A`) & Checkpoint Protocol

When the final milestone of a phase completes:

1. **Automated Audit**: Run `git diff --name-only <prev_checkpoint_or_base> HEAD`, verify changed Tier-1 pure-logic/contract files have meaningful tests, and run the project's full build + Tier-1 coverage/structural checks (`L4`).
2. **Independent Clean-Context Verification (`E2A`)**:
   - When subagent tools are available, dispatch a **clean-context execution-capable subagent** with **only** `spec.md`, `plan.md`, the phase `git diff`, and `workflow.md` verification commands (zero implementation self-justification). If subagents are unavailable in the host CLI, run an explicit clean-diff checklist verification pass.
   - Uphold all **4 E2A Invariants**: (a) execution capability match, (b) **zero silent downgrade** of runtime/hardware/integration lanes to unit-only checks + fresh evidence from current `HEAD`, (c) **physical isolation** between heavy validation layers/sanitizers and performance benchmark lanes, and (d) **unconditional teardown** of any background servers/clients/daemons spawned during verification.
   - Fix any E2A-detected defects (up to **2** repair cycles; escalate with evidence if still failing).
3. **Human Sign-Off Policy (Final Phase Only)**:
   - **Intermediate Phases**: Do NOT interrupt the user when E2A passes—record the checkpoint and continue to the next phase (unless the user asked to pause per phase).
   - **Final Phase of Track**: Present a concise **Track E2E Verification Summary & Checklist** (all phase E2A results + exact user-facing or system E2E checks from `spec.md`) and **pause for explicit user confirmation**.
4. **Record Checkpoint**:
   - Attach the phase verification report to the last functional commit (`$sha`) via `git notes add -f -m "..." $sha` (or `git notes append`).
   - Append `[checkpoint: <7-char-sha>]` to the phase heading in `plan.md` (and mark the phase checkpoint meta-task `[x]` if present), then commit `plan.md` (`conductor(plan): checkpoint phase '<PHASE NAME>' [<7-char-sha>]`).

## 5. Track Completion & 3-Tier Decision Metabolism

Once the Final Phase is approved by the user:

1. **Mark Track Complete**: Update the track to `[x]` (`Complete`) in `conductor/tracks.md` and `status: "completed"` in `metadata.json`.
2. **Synchronize Living Context & Decision Metabolism**:
   - **`product.md` / `tech-stack.md`**: If `[Planned]` capabilities shipped as `[Live]` or stack details changed, propose concise factual diffs.
   - **Decision Graduation (`decisions/ACTIVE.md` -> `architecture-paradigms.md`)**: Check if any governing `[DEC-*]` entry in `ACTIVE.md` is now 100% merged on `main` and mechanically enforced by CI (`[GRADUATED_TO_CI]`). If so, ask the user whether to promote a 1-line invariant into `architecture-paradigms.md` and archive the `[DEC-*]` entry to `conductor/decisions/archive/`.
3. **Commit & Handoff**: Commit updated `conductor/` tracking/docs (`chore(conductor): complete track '<track_id>' and sync context`) and offer to run `conductor-review` (and/or archive the completed track to `conductor/archive/<track_id>/`).
