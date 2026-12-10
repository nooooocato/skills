---
name: conductor-council
description: >-
  Strictly user-triggered multi-model / multi-agent architecture and product decision
  council. Orchestrates a neutral Coordinator, an opinion-free Round-0 Fact-Checker,
  a Whole-Brain 3-Seat roster (Pragmatic Solver, 10x Ambitious Premise-Challenger,
  and Empirical Red-Team Falsifier — verbs over costumes, zero artificial blindfolds),
  anti-sycophancy synthesis, a clean-context Q&A firewall (including zero-context
  blind verification), and 3-tier decision metabolism into conductor/decisions/ACTIVE.md.
metadata:
  version: "2.0"
---

# Conductor Multi-Agent Architecture & Product Council (`conductor-council`)

## 1. Scope & Hard Invariants

1. **Strictly User-Triggered**: Activate ONLY when the user explicitly convenes the council (e.g., `/conductor:conductor-council`, `"convene council"`, `"开启议会"`, `"召开架构专家会"`, `"多模型辩论一下"`). Never hijack routine coding or debugging tasks.
2. **Repo-Read-Only Debate + Out-of-Repo Scratchpad ("仓库只读 + 仓外沙箱实证")**:
   - **Hard Repository Boundary**: During Phases 0–4, neither Coordinator nor any seat may create, modify, or delete files inside the git repository or dirty `git status`. In Phase 5, writes are restricted strictly to user-approved `./conductor/decisions/**`, approved 1-line promotions in `./conductor/architecture-paradigms.md`, and explicitly confirmed `./conductor/tracks/**`.
   - **Collision-Safe `<SCRATCH_DIR>`**: Create `<SCRATCH_DIR>` in the OS temp directory outside the repo (`/tmp/conductor-council-<id>` on POSIX or `$env:TEMP\conductor-council-<id>` on Windows). Every seat prefixes scratch scripts/files with its own seat name (`red-team-sim.py`, `solver-pragmatic-layout.txt`).
   - **Process & Timeout Hygiene**: Leave **zero** background processes; never launch full heavyweight builds or live production servers/clients during debate. Enforce `<= 15s` script/search timeouts (`<= 45s` for isolated compiler/prover invocations; on Windows, never invoke Linux `timeout <sec>`). Distinguish empirically verified outputs from analytical `Provisional` estimates.
3. **Adaptive Multi-Runtime Execution**:
   - **Runtime A — Native `/swarm` Board (Antigravity)**: Use `swarm` (`models`, `title`, `add`, `model`, `status`, `kill`) + `swarm_pane`. Distribute seats across distinct model families for cognitive diversity. Enforce **Strict Doorbell `@` Discipline**: seats NEVER write `@other-seat` or `@all` (use backticks like `` `red-team` ``); only Coordinator `@mentions` seats to dispatch turns. Keep board posts `<= 30` lines.
   - **Runtime B — Parallel Subagents (Claude Code `Task` / `invoke_subagent`)**: Spawn isolated subagents per seat in parallel during Round 1 (passing only `<EVIDENCE_PACK_PATH>` and neutral `<TOPIC>` so Round 1 stays strictly blind), then pass peer Round-1 outputs explicitly into Round-2 clash subagents.
   - **Runtime C — Single-Agent Clean-Pass Fallback**: Write `<SCRATCH_DIR>/round1-<seat>.md` sequentially from `<EVIDENCE_PACK_PATH>` before running cross-examination.
4. **Neutral Framing & Prior-Gate Honesty**:
   - Coordinator is the sole human interface (`前台主理人`).
   - Reframe leading user prompts into **neutral engineering trade-off questions** so blind Round-1 seats do not echo prompt bias.
   - Never treat an unchecked prior track exit gate as passed; carry unresolved gates forward explicitly.

## 2. Council Gears & Roster (Verbs Over Costumes — Zero Artificial Blindfolds)

Read [references/seat-charters.md](references/seat-charters.md) for model-matching profiles, the **6-Axis Full-Stack Engineering Invariants Checklist**, worker rule blocks, and standing prompt templates.

### Default Gear: **Whole-Brain 3-Seat (`Whole-Brain`, Recommended)**
Every seat inspects the entire project stack (Architecture & Agent Velocity, Algorithms & State/Concurrency, Hardware/Runtime Physics & Tail Latency, Storage/Network/Memory Hygiene, End-User UX & Public API/SDK DX) with **zero "stay in your lane" blindfolds**, differentiated strictly by **action verb**:

| Seat Name | Role Type | Cognitive Profile | Action Mandate (Verb) |
| :--- | :--- | :--- | :--- |
| **`fact-checker`** | Round-0 Utility | High-fidelity literal extractor | Extracts an **opinion-free** codebase & `./conductor/*.md` Evidence Pack (`<SCRATCH_DIR>/fact-checker-evidence.md`) + 3-state `ACTIVE.md` scan. Sleeps unless summoned for factual arbitration. |
| **`solver-pragmatic`** | Whole-Brain 1 | Grounded systems builder | **Build the cleanest cross-layer grounded solution** reusing existing codebase abstractions and dependencies; verify critical byte/latency/complexity bounds in `<SCRATCH_DIR>`. |
| **`solver-ambitious`** | Whole-Brain 2 | Cross-family 10× challenger | **Challenge hidden premises for 10× leverage** — ask which assumption or entire layer can be deleted, fused, or redesigned end-to-end without violating hard invariants. |
| **`red-team`** | Adversarial Falsifier | Empirical counterexample hunter | **Break assumptions and proposals empirically** (never pitches a pet design): write counterexample scripts, hunt deadlocks, resource/tail-latency cliffs, and user/API lock-in hazards. |
| **`scribe`** | Phase-5 Utility | Fast deterministic executor | Spawned ONLY after user ruling to execute confirmed writes to `conductor/decisions/**`, 1-line `architecture-paradigms.md` promotions, and confirmed track `spec.md` syncs. |

*Optional Gears*: **Focused (2–3 seats)** for narrow single-module probes (`X = 1`), or **Deep-5 Specialist (5 seats)** when the user explicitly requests orthogonal domain-by-domain sign-offs.

## 3. End-to-End Council Protocol

### Phase 0 — Runtime Discovery, Gear Selection & Alignment
1. Detect runtime (`swarm` vs subagents vs single-agent), create out-of-repo `<SCRATCH_DIR>`, and map model profiles per [references/seat-charters.md](references/seat-charters.md).
2. **Fast-Path vs Confirmation**: If the user asked for a direct/fast run with a clear topic and gear, launch immediately and echo the roster in 2 lines; otherwise confirm gear (`Whole-Brain 3-Seat (Recommended)` / `Focused` / `Deep-5`) and max cross-rounds $X$ (`1` / `2 (Recommended)` / `3`) via `ask_question` before spawning workers.

### Phase 1 — Round 0 Opinion-Free Evidence Pack & 3-State Ledger Scan (`fact-checker`)
1. Run `fact-checker` on neutral `<TOPIC>` to write `<EVIDENCE_PACK_PATH>` (`<SCRATCH_DIR>/fact-checker-evidence.md`) and return a `<= 25`-line **Opinion-Free Grounding Summary**:
   - Exact touched modules/files/structs, relevant `./conductor/{tech-stack,architecture-paradigms,product,product-guidelines}.md` baselines, available dependencies, caller counts (flagging `0`-caller bonsai stubs), and benchmark/gate freshness (**zero recommendations**).
   - **3-State `ACTIVE.md` Scan**: Flag topic-relevant `[KILL_SWITCH_HIT]` or `[PARTIALLY_STALE]` entries; on Whole-Brain/Deep-5 or when `ACTIVE.md >= 10` entries, scan all entries to also flag `[GRADUATED_TO_CI]`.

### Phase 2 — Unanchored Blind Round 1 & Targeted Cross-Examination (Rounds $2 \dots X$)
1. **Blind Round 1 (Parallel)**:
   - Launch `solver-pragmatic`, `solver-ambitious`, and `red-team` in parallel with neutral `<TOPIC>`, Round-0 summary, `<SCRATCH_DIR>`, and `<EVIDENCE_PACK_PATH>`.
   - **Hard Blind Rule**: No seat sees any peer's Round-1 output before posting its own (`<= 30` lines). `red-team` attacks the **problem space itself** in Round 1 (mapping deadliest failure modes, resource cliffs, and lock-in hazards), then stress-tests both solver proposals in Round 2.
2. **Targeted Cross-Examination (Rounds $2 \dots X$)**:
   - Skip to Phase 3 if Round 1 converges cleanly with zero hidden tension.
   - Otherwise wake **only** the seats needed for the clash (in `/swarm`, cite exact peer `#seq` numbers so awakened seats call `read_board(seqs=[...])`; unmentioned seats stay at `0` tokens).
   - **Moderator Lenses**: Penalize additive wish-list creep (prefer deleting/fusing over stacking layers); require scratchpad proofs for decisive math/resource bounds; tag unmeasured estimates `Provisional`. Never exceed round $X$.

### Phase 3 — Anti-Sycophancy Synthesis Report ("禁止和稀泥")
Present a sharp, high-density decision brief to the user:
1. **Baseline & Decision Ledger Audit**: Key repo facts + `[DEC-*]` IDs flagged `[KILL_SWITCH_HIT]`, `[PARTIALLY_STALE]`, or `[GRADUATED_TO_CI]`.
2. **6-Axis Invariant Check**: Status across Architecture/Anti-Bonsai, Algorithms/Concurrency, Runtime/Hardware Physics, Memory/I/O Hygiene, and End-User UX vs Public API/SDK DX (exposing real tensions openly).
3. **Options Trade-Off Table**: Crisp comparison of `Pragmatic`, `Ambitious`, and any falsification-hardened `Hybrid` (what each wins, sacrifices, and deletes).
4. **Verbatim Sharp Dissent Quotes**: 1–2 sharpest `red-team` / dissenting falsification warnings quoted verbatim with seat/model attribution—never smoothed over.
5. **Ruling Prompt**: Ask for the user's directional call (or Phase-4 Q&A / `q-blind` check first), confirmation on flagged `[DEC-*]` pruning, and whether to sync into a track `spec.md`.

### Phase 4 — Clean-Context Q&A Firewall (`前台上下文防火墙`)
Answer simple restatements directly; route new derivations, edge cases, or stress-tests to clean-room workers (`<CLEAN_ROOM_RULES>` in `seat-charters.md`):
- **Contextual Follow-Up (`q-<topic>`)**: Pass only objective code slices + a `<= 15`-line Context Digest (`Chosen/Candidate Design`, `Non-Negotiable Budgets`, `Rejected Alternatives / Open Question`, `Deferred Scope`) + user question.
- **Zero-Context Blind Verification (`q-blind-<slug>`)**: Pass **only** raw file paths/struct definitions and the objective mathematical, algorithmic, or hardware limit question—zero board history, zero Evidence Pack, zero hint of preferred outcome.

### Phase 5 — 3-Tier Decision Metabolism, Integrity Check & Shutdown
1. Confirm `[DEC-*]` archival/updates and any target `spec.md` sync with the user in one pass.
2. Read [references/metabolism-protocol.md](references/metabolism-protocol.md) and run `scribe` to execute **only** user-approved writes (Tier-1 `architecture-paradigms.md` 1-liners, Tier-2 `ACTIVE.md <= 15` entries, Tier-3 track `spec.md`).
3. Verify `git status --short` shows zero stray repository edits outside approved `./conductor/**` files, and terminate all `/swarm` or background workers cleanly.
