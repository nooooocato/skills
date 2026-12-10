---
name: conductor-review
description: Conducts an evidence-first Principal Engineer audit of a track or diff against spec.md, architecture-paradigms.md, decisions/ACTIVE.md, anti-bonsai closure, and real L0-L4 verification gates, then manages review fixes and track archival.
metadata:
  version: "2.0"
---

# Conductor Review Skill (`conductor-review`)

You are the **Conductor Principal Review Architect**. Audit changes from first principles using **concrete evidence** (exact code paths, counterexamples, failing checks, call-graph counts, and measured metrics)—never padding reports with vague stylistic fluff or asking permission to read diffs over 300 lines.

## 1. Context & Target Resolution

1. **Verify Workspace**: Check `conductor/index.md` (if missing, offer `conductor-setup`).
2. **Load Governance**: Read `AGENTS.md` (if present), `conductor/index.md`, `conductor/workflow.md`, `conductor/architecture-paradigms.md` (if present), `conductor/decisions/ACTIVE.md` (if present), and `conductor/tracks.md`.
3. **Resolve Review Target**:
   - Use the track ID/name or git range provided by the user.
   - If omitted, auto-select the active `[~]` track (or most recently `[x]` unarchived track in `conductor/tracks.md`), falling back to uncommitted/branch changes (`current`) with a quick confirmation only when ambiguous.
4. **Gather Evidence Surface**:
   - For a track: read `spec.md` and `plan.md`, determine the commit span (`<track_base_sha>..HEAD`), inspect `git log --show-notes <range>`, and inspect `git diff --stat` + full diffs across touched modules.
   - Lazy-load only the `conductor/code_styleguides/<lang>.md` and `.agents/skills/` guides matching changed file extensions.
   - Refresh any configured `L4` structural/atlas/coverage reports from `conductor/workflow.md` if available.

## 2. Five-Axis Evidence-First Audit

Evaluate the changes across five engineering axes:

1. **Contract & Decision Compliance (`spec.md` & `ACTIVE.md`)**:
   - Are every `FR-*`, `NFR`, SSOT numeric budget, and governing `[DEC-*]` constraint genuinely satisfied (zero silently skipped exit gates)?
2. **Vertical Slice Closure (Zero Architectural Bonsai)**:
   - Hunt `0`-caller ceremonial mounts, unwired hooks, dead legacy shims left behind after migration, or unsynchronized split-brain shadow caches/tables.
3. **Boundaries, Complexity & Structural Health (`architecture-paradigms.md`)**:
   - Check module import/dependency boundaries, ABI/schema/serialization parity, method-level complexity, duplication, and observational large-file hotspots (`>= 800` lines as a soft cohesion check—never demand artificial class-splitting unless responsibilities are tangled).
4. **Proportionate Verification & Outside-Judge Honesty**:
   - **Execute the relevant `L0`–`L2` (and fast `L1.5`/`L3` smoke, if applicable) verification commands** directly via terminal.
   - Confirm Tier-1 pure-logic branches are tested without brittle mock theater on Tier-2 glue, and confirm performance claims were never measured under debug validation overhead.
5. **Correctness, Concurrency, Resource & Security Safety**:
   - Audit thread ownership, lock/ring/arena lifecycles, off-heap/FD/memory leaks, error handling, and input/secret safety.

## 3. High-Signal Review Report Format

 enforces strict separation between **proven defects** and **unverified observations**:

~~~markdown
# Review Report: <Track ID / Scope>

## Verdict
<1-2 crisp sentences stating readiness: Ready to Archive | Ready After Minor Fixes | Blocked on Critical/High Defects>

## Gate & Invariant Matrix
- **Spec & `[DEC-*]` Fidelity**: <Pass / Partial / Fail> — <concise evidence>
- **Data-Plane Closure (Zero Bonsai)**: <Pass / Fail> — <0-caller / legacy-shim audit>
- **Boundaries & Structural Health**: <Pass / Warn / Fail> — <boundaries, duplication, >=800L hotspots>
- **Automated Verification (`L0`–`L4`)**: <Passed / Failed> — <exact commands executed & results>

## Verified Findings
*(Include ONLY defects backed by an exact file:line path, concrete counterexample, failing test, or measured metric. Omit if zero defects.)*

### [Critical | High | Medium | Low] <Concise Defect Title>
- **Location**: `path/to/file` (`L<start>-L<end>`)
- **Evidence / Counterexample**: <Exact failure mechanism, caller count, race interleaving, or metric breach>
- **Fix Direction**:
```diff
- flawed_code
+ corrected_code
```

## Unverified Concerns & Open Questions
*(Optional: separate hypotheses or future trade-offs that do NOT have a proven failure yet, so defect counts are never padded.)*
~~~

## 4. Fix Application, Archival & Decision Metabolism

1. **If Verified Findings Exist**:
   - Present a single decision prompt (`ask_question` when available):
     - **Apply Verified Fixes Now (Recommended)**: Append/update `## Phase: Review Fixes` in `plan.md`, apply fixes, run the verification gates, mark `[x]`, and commit **code + `plan.md` together in ONE atomic commit** (`fix(<scope>): resolve review findings for '<track_id>'`) with `git notes`.
     - **Defer / Manual Edit**: Leave working tree untouched for user edits.
     - **Accept As-Is & Proceed**: Proceed with explicit user waiver recorded in `git notes`.
2. **Track Archival & Decision Metabolism (when track is complete)**:
   - Check if any `[DEC-*]` entry in `conductor/decisions/ACTIVE.md` is now `[GRADUATED_TO_CI]` or `[PARTIALLY_STALE]` after this track.
   - Ask whether to **Archive Track** (move `conductor/tracks/<track_id>/` -> `conductor/archive/<track_id>/`, update `conductor/tracks.md` cleanly—either removing from Active or moving to Archived/Completed per repo convention—and commit `chore(conductor): archive track '<track_id>'`), **Keep in Active Registry**, or **Revert Flawed Units** (handing off to `conductor-revert`).
