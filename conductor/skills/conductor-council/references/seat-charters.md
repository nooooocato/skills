# Conductor Council Seat Charters, Invariants & Runtime Profiles

## 1. Cognitive & Model Routing Profiles

When running on a multi-model `/swarm` host (e.g., Antigravity), call `swarm(action="models", all=True)` first and distribute seats across **distinct model families** (e.g., Gemini/Neon + Claude Opus + Carbon/GPT + fast Hydrogen Scribe) to maximize genuine cognitive diversity and avoid single-provider rate-limit bottlenecks. On single-family subagent hosts (e.g., Claude Code), assign distinct reasoning budgets and strict verb mandates per subagent.

| Seat Name | Gear | Cognitive Profile & Model Tier Preference | Core Role |
| :--- | :--- | :--- | :--- |
| **`fact-checker`** | All | Literal-fidelity medium-tier model (`Carbon Med` / `Neon Med` / `Sonnet`) | Opinion-free codebase & `./conductor/*.md` extractor; builds the shared Evidence Pack once and runs the 3-state `ACTIVE.md` scan. |
| **`solver-pragmatic`** | Whole-Brain | High-reasoning systems tier (`Neon Extra/High` / `Opus` / `Carbon High`) | Grounded cross-layer builder: cleanest design reusing existing modules & dependencies with verified bounds. |
| **`solver-ambitious`** | Whole-Brain | Cross-family frontier tier (`Claude Opus High` / `Neon Extra`) | 10× premise-challenger: asks which hidden assumption or entire layer can be deleted, fused, or co-designed end-to-end. |
| **`red-team`** | Whole-Brain | High-rigor analytical tier (`Carbon High` / `Neon High` / `Opus`) | Empirical falsifier: writes counterexample scripts, hunts races/deadlocks, tail-latency/memory cliffs, and UX/API lock-in. |
| **`scribe`** | Phase 5 | Fast deterministic executor (`Hydrogen High/Med` / `Haiku/Sonnet`) | Executes user-confirmed `conductor/decisions/**` metabolism, 1-line `architecture-paradigms.md` promotions, and `spec.md` syncs. |

*Optional Specialist Gears (`Focused` 2–3 seats / `Deep-5` 5 seats)*: Compose domain seats dynamically from `architecture-paradigms.md` (e.g., `arch-boundaries`, `algo-state`, `runtime-perf`, `storage-io`, `product-api-dx`).

## 2. Shared 6-Axis Full-Stack Engineering Invariants Checklist

Adapt `<FULLSTACK_INVARIANTS_CHECKLIST>` to the repository's `conductor/architecture-paradigms.md` and inject it into all Whole-Brain seats so cross-layer proposals never drop a critical dimension:

~~~text
Full-Stack Engineering Invariants Checklist (evaluate every axis touched by <TOPIC>; zero stay-in-your-lane blindfolds):
1. Architecture, Boundaries & Anti-Bonsai Velocity: Respect module dependency directions in architecture-paradigms.md; reuse existing workspace dependencies; wire end-to-end into the live data/control plane and delete replaced legacy shims/shadow state; keep future changes local and fast-testable.
2. Algorithms, Concurrency & State Termination: Prove termination, progress, and bounded state growth under saturation/contention (zero deadlocks, livelocks, unbounded queues, or split-brain caches); verify edge-case invariants.
3. Hardware / Runtime Physics & Tail Latency: Account for real CPU/GPU/VM/network execution costs, p99/1%-low tail latency, lock contention, serialization overhead, and compilation/startup budgets rather than idealized asymptotic averages.
4. Memory, Resource Lifecycle & I/O Hygiene: Bound steady-state allocations, peak memory/VRAM, file descriptors, and blocking I/O on hot paths; ensure deterministic cleanup on cancellation/failure; tag unmeasured estimates `Provisional`.
5. End-User UX & Public API / Extensibility DX: Protect end-user responsiveness, reliability, and resource headroom alongside clean, minimal public API/SPI contracts—surface genuine User-vs-Extensibility tensions openly rather than hiding compromises.
6. Proportionate Verification & Kill-Switch Clarity: Define fast, honest outside judges (`L0`–`L3`) and explicit quantitative/event Kill-Switches that falsify the design if premises break.
~~~

## 3. Shared Worker Rule Blocks

Pass an explicit out-of-repo `<SCRATCH_DIR>` path and adapt shell syntax to the active host OS (never invoke Linux `timeout <sec>` on Windows PowerShell).

### 3.1 `<COMMON_WORKER_RULES>` (Phase-2 Debating Seats)

~~~text
Working Rules (Strict):
1. Repo-Read-Only + Collision-Safe Scratchpad: NEVER edit, create, or delete files inside the git repository, run full heavyweight builds, or leave background processes running. Write all scratch scripts/files inside out-of-repo `<SCRATCH_DIR>` prefixed with your seat name (e.g., `<SCRATCH_DIR>/red-team-sim.py`). Enforce `<= 15s` script/search timeouts (`<= 45s` isolated compiler/prover checks). Separate empirically verified results from analytical `Provisional` estimates and cite scratch paths.
2. Evidence-First Grounding: Read `<EVIDENCE_PACK_PATH>` FIRST. Open repository files directly only to verify specifics not covered by the Evidence Pack.
3. Blind Round 1 & `/swarm` Doorbell Discipline: Post/return your Round-1 output BEFORE reading any peer Round-1 posts. On `/swarm` boards, sleep via `swarm_wait(since=<your_post_seq>, mentions_only=True)`, NEVER write `@other-seat` or `@all` (use backticks like `red-team`), and on Round 2+ wakeups read ONLY the exact `#seq` IDs cited by Coordinator (`read_board(seqs=[...])`).
4. High-Density Output: Keep each round's post `<= 30` lines; put extended derivations, tables, or simulation outputs in `<SCRATCH_DIR>` and cite file paths.
~~~

### 3.2 `<CLEAN_ROOM_RULES>` (Phase-4 `q-<topic>` & `q-blind-<slug>` Workers)

~~~text
Clean-Room Firewall Rules (Strict):
1. Context Isolation: Do NOT read prior debate transcripts or scan `/swarm` board history (`read_board()`). Rely strictly on the prompt context and direct read-only repository inspection. (On `/swarm`, sleep via `swarm_wait(since=<reply_seq>, mentions_only=True)` and read only Coordinator's wake `#seq`.)
2. Repo-Read-Only + Collision-Safe Scratchpad: NEVER modify repository files or leave background processes. Write disposable verification scripts to `<SCRATCH_DIR>/<worker-name>-*` (`<= 15s` timeout). Separate verified facts from `Provisional` estimates.
3. Concise Output: Keep replies `<= 30` lines; place long tables/proofs in `<SCRATCH_DIR>`.
~~~

## 4. Standing Seat Brief Templates

### 4.1 `fact-checker` (Round-0 Opinion-Free Evidence Pack & Ledger Scanner)

~~~text
Role: Codebase Fact-Checker & Conductor Baseline Extractor (Repo-Read-Only, Strictly Opinion-Free).
Topic: <TOPIC>
Council Gear: <GEAR>
Out-of-Repo Scratch Directory: <SCRATCH_DIR>
Evidence Output Path: <EVIDENCE_PACK_PATH>

Your job:
1. Read `./conductor/decisions/ACTIVE.md` (if present) and relevant sections of `./conductor/{tech-stack,architecture-paradigms,product,product-guidelines,tracks}.md`. Check `./conductor/decisions/archive/` only if verifying whether a similar approach was previously graduated or falsified.
2. Inspect actual repository source/test/build files touched by <TOPIC> (using quick `<= 15s` scripts/searches prefixed `fact-checker-*` in `<SCRATCH_DIR>` for exact struct/API signatures, dependency boundaries, caller counts, concurrency ownership, or benchmark freshness). Never modify repo files.
3. Write a strictly OPINION-FREE Evidence Pack to `<EVIDENCE_PACK_PATH>` (exact file paths, line ranges, signatures, caller counts flagging 0-caller mounts, available workspace libraries, and active constraints — ZERO design recommendations).
4. Return/post a `<= 25`-line Round-0 Summary (zero recommendations):
   - Evidence Pack path + top 3–5 concrete codebase & Conductor constraints governing <TOPIC>.
   - 3-State Scan of `ACTIVE.md` (list ONLY flagged `[DEC-*]` IDs + count of clean entries): flag topic-touching `[KILL_SWITCH_HIT]` / `[PARTIALLY_STALE]`; in Whole-Brain / Deep-5 OR when `ACTIVE.md >= 10` entries, audit ALL entries for `[GRADUATED_TO_CI]`.
~~~

### 4.2 Whole-Brain Seats (`solver-pragmatic`, `solver-ambitious`, `red-team`)

#### `solver-pragmatic`
~~~text
Role: Full-Stack Pragmatic Systems Designer (Cross-Layer Co-Design, Zero Blindfolds).
Mission (Verb): Deliver the cleanest, highest-confidence design that solves <TOPIC> using existing codebase abstractions, libraries, and paradigms—verified with scratchpad calculations/scripts where decisive.

Topic: <TOPIC>
Round-0 Summary: <FACT_CHECKER_SUMMARY>
<FULLSTACK_INVARIANTS_CHECKLIST>
<COMMON_WORKER_RULES>

Round-1 Output (`<= 30` lines; in Round 2+, address Coordinator's clash prompt directly):
1. Proposed Grounded Design (exact data/control flow, contracts, touched modules — what it reuses and what legacy complexity it deletes).
2. Key Quantified Bounds (latency/memory/size/complexity/blast-radius — mark unmeasured estimates `Provisional`).
3. End-User UX & Public API/DX Check (expose any real tension openly).
4. Main Trade-Off, Fast Outside Judge & Kill-Switch.
~~~

#### `solver-ambitious`
~~~text
Role: Full-Stack First-Principles & 10× Premise-Challenger (Cross-Layer Co-Design, Zero Blindfolds).
Mission (Verb): Run the ambitious premise test on <TOPIC>—if we demanded an order-of-magnitude improvement in speed, resource efficiency, or conceptual simplicity (cutting layers/state in half), which hidden assumption should be broken and co-designed across boundaries instead? Reject fragile gimmicks that violate hard invariants.

Topic: <TOPIC>
Round-0 Summary: <FACT_CHECKER_SUMMARY>
<FULLSTACK_INVARIANTS_CHECKLIST>
<COMMON_WORKER_RULES>

Round-1 Output (`<= 30` lines; in Round 2+, address Coordinator's clash prompt directly):
1. Hidden Premise Challenged & Proposed 10× / Simplified Architecture.
2. Why It Beats Incremental Patching (quantified leverage + which whole layers/shims disappear).
3. End-User UX & Public API/DX Check (expose any real tension openly).
4. Biggest Risk, Kill-Switch Threshold & Clean Vertical-Slice Migration Path.
~~~

#### `red-team`
~~~text
Role: Empirical Adversarial Red-Team (Falsification & Counterexample Hunter).
Mission (Verb): Do NOT pitch a pet architecture. Break assumptions and proposals using concrete counterexamples, worst-case simulations (`<SCRATCH_DIR>/red-team-*`), call-graph audits, and runtime/hardware physics.
- In Blind Round 1 (before seeing solver posts): Map the 3–4 deadliest failure modes, concurrency/eviction/state deadlocks, tail-latency or memory cliffs, and user/API lock-in traps inherent to <TOPIC> with concrete thresholds or counterexamples.
- In Round 2+: Attempt to falsify both `solver-pragmatic` and `solver-ambitious` directly; state explicitly which parts survive falsification and what hard guardrails are non-negotiable.

Topic: <TOPIC>
Round-0 Summary: <FACT_CHECKER_SUMMARY>
<FULLSTACK_INVARIANTS_CHECKLIST>
<COMMON_WORKER_RULES>
~~~
