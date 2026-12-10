---
name: conductor-hillclimb
description: >-
  Single-variable scientific optimization loop (autonomous hillclimbing) backed by a
  frozen fast outside judge, an out-of-repo TSV experiment ledger with dual-run
  noise-floor calibration, strict keep/immediate-revert discipline, and a 3-strike
  architectural circuit-breaker. Use whenever tuning latency, throughput, memory/GC
  allocations, GPU/compiler registers, binary/bundle size, or quantitative eval metrics.
metadata:
  version: "2.0"
---

# Conductor Single-Variable Scientific Hillclimb (`conductor-hillclimb`)

Use this workflow whenever optimizing a **concrete, measurable engineering metric** (p50/p99 latency, throughput, frame/pass ms, memory/GC/VRAM footprint, compiler ISA/VGPR/spill counts, bundle/binary size, or deterministic accuracy/eval score)—never guess in prose or stack unmeasured "optimizations".

## 1. Freeze One Fast, Honest Outside Judge First

Select (or extract a minimal `L1.5` headless harness for) the **fastest honest outside judge** that directly measures the target bottleneck alongside non-regression guardrails (target `<= 5s`–`15s` per iteration):

- **Validation vs. Performance Isolation**: Never benchmark runtime latency/FPS/throughput with heavy debug validation layers, sanitizers (`ASan`/`TSan`/VVL/SyncVal), or throttled caps enabled; verify correctness guards separately or via zero-overhead counters.
- Freeze the **exact command**, workload inputs, warmup iterations, target metric(s), and hard non-regression invariants (e.g., `0` correctness errors, `0` spills/leaks, passing scoped `L0`/`L1` tests) for the entire session.

## 2. Out-of-Repo TSV Experiment Ledger & Noise-Floor Calibration

1. Place the experiment ledger **outside the git working tree** (e.g., `/tmp/conductor-hillclimb-<slug>.tsv` on POSIX or `$env:TEMP\conductor-hillclimb-<slug>.tsv` on Windows) so `git status` stays clean:
   `exp_id	hypothesis	primary_metric	secondary_metrics	guardrails	verdict`
2. **Mandatory Dual-Baseline Noise Floor**: Run the untouched `baseline` **twice back-to-back** (`baseline_1`, `baseline_2`) before changing a single line of code. The spread `|baseline_1 - baseline_2|` (plus reported intra-run p50/p90 variance) defines your **minimum noise floor**—any change within noise counts as `0` gain.

## 3. Single-Variable Iteration & Strict Keep / Revert Discipline

Iterate within a bounded budget (typically `5–12` focused hypotheses):

1. **One Hypothesis at a Time**: State *what single mechanism* you are changing and *why* hardware/runtime/algorithm physics predicts it will move the primary metric. Never bundle 3 unrelated tweaks in one experiment.
2. **Measure Against the Frozen Judge**: Run the exact frozen judge command and append the row to the out-of-repo TSV ledger.
3. **Ruthless Keep / Immediate Revert**:
   - **KEEP**: Beats the current best metric **clearly above the noise floor** AND passes 100% of correctness/contract guardrails (`L0`/`L1`). Advance your clean checkpoint baseline.
   - **REVERT IMMEDIATELY**: Neutral (within noise), noisy, or regressive edits MUST be reverted immediately (`git checkout -- <touched-files>`), while keeping the failed row in the TSV ledger so dead ends are never re-tested. **Never retain extra code complexity that failed to measurably pay for itself.**

## 4. Circuit-Breaker (Know When to Stop Grinding & Zoom Out)

Halt the local hillclimb loop and step back to architectural analysis (or escalate to the user / suggest `conductor-council` with the full TSV ledger) when:

1. **3-Strike Ceiling**: `3+` consecutive distinct hypotheses fail to beat the noise floor (signaling a structural, algorithmic, memory-bandwidth, I/O, or external runtime ceiling rather than a local tuning opportunity),
2. **Premise Invalidated**: Telemetry proves the bottleneck lives outside the targeted module (e.g., external GC/OS/driver/network floor) or breaches a hard contract invariant, or
3. **Target Achieved Cleanly**: Run the full pre-commit and phase verification gates (`conductor/workflow.md`) on the surviving minimal diff, record the before/after metrics from the TSV ledger in `git notes` (and `spec.md` if applicable), and commit cleanly.
