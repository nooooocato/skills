# 3-Tier Decision Metabolism Protocol ("决策落盘与三态新陈代谢协议")

Loaded in **Phase 5** after user ruling (and referenced during post-track graduation) so architectural decisions neither evaporate across sessions, ossify into unchallengeable dogma, nor bloat `./conductor/decisions/ACTIVE.md` for daily coding agents.

## 1. The Three Metabolic Tiers

| Tier | Canonical Location | Lifespan & Audience | What Belongs Here |
| :--- | :--- | :--- | :--- |
| **Tier 1: Constitutional Invariant (`架构宪法铁律`)** | `./conductor/architecture-paradigms.md` (+ mechanical `L1`/`L2` CI fitness guard) | Long-lived; read on architectural/boundary work | Cross-module boundaries, data-plane ownership laws, and hard runtime invariants already merged on `main` and mechanically enforced by CI. |
| **Tier 2: Active Stage Decision (`活跃阶段契约`)** | `./conductor/decisions/ACTIVE.md` (**Hard Cap: `<= 15` entries, `<= 6` lines each**) | Forward-looking only; bounded by `Kill-Switch` & `Graduation` | Active cross-track architectural, product-vs-platform, or roadmap staging contracts **not yet fully enforced by CI**. |
| **Tier 3: Track-Scoped Tactic (`局部战术权衡`)** | `./conductor/tracks/<track_id>/spec.md` | Auto-retires when the Track archives | Implementation tactics, reused dependencies, deferred hooks, and `Provisional` / SSOT numeric gate thresholds scoped to one Track. |

## 2. Compact Forward-Looking Schema for `./conductor/decisions/ACTIVE.md`

- **Hard Cap (`<= 15` entries, `<= 6` lines per entry)**: Daily coding agents read `ACTIVE.md`; exceeding 15 entries dilutes instruction adherence. Update the `## Active Decisions (N / 15)` counter whenever entries change.
- **Forward-Looking Constraints Only**: Never append `"Delivery Status"` battle reports or completed track logs into `ACTIVE.md`.
- **Mandatory `Kill-Switch / Revisit When`**: Every entry MUST cite a concrete quantitative threshold breach, track milestone, or structural event that unlocks re-evaluation.

~~~markdown
### [DEC-YYYYMMDD-XX] <Concise Decision Title>
- **Decision (定案结论)**: <1–2 sentences of forward-looking active constraints: what MUST be upheld and what is forbidden>
- **Why & Rejected Alternatives (核心取舍)**: <What is protected, what trade-off is accepted, and which alternatives were rejected>
- **Assumptions (成立前提)**: <Current stage, workload, hardware, or product premises this relies on>
- **Kill-Switch / Revisit When (失效与重审触发器)**: <Concrete quantitative threshold, milestone, or architectural event>
~~~

## 3. Scaled 3-State Scan & User-Confirmed Pruning Rules

### Step A — Pre-Audit Scan (`fact-checker` or `conductor-review`)
1. **Topic-Scoped Scan (Every Session)**: Flag entries touching `<TOPIC>` whose assumption or threshold broke (`[KILL_SWITCH_HIT]`, unlocked for redesign) or that overlap `<TOPIC>` / cite completed milestones (`[PARTIALLY_STALE]`, candidate for in-place refresh or merge).
2. **Full Sweep (`Whole-Brain` / `Deep-5` OR `ACTIVE.md >= 10` entries)**: Audit all entries to also flag `[GRADUATED_TO_CI]` (100% merged on `main`, codified in `architecture-paradigms.md`, and mechanically guarded by automated checks).

### Step B — User-Confirmed Execution (`scribe`)
Execute **ONLY actions explicitly confirmed by the user**:
1. **Graduate & Archive (`[GRADUATED_TO_CI]`)**: Confirm/insert the crisp 1-line law in `./conductor/architecture-paradigms.md` and move the retired `ACTIVE.md` block to `./conductor/decisions/archive/DEC-YYYYMMDD-XX-<slug>.md` prefixed with:
   `RETIREMENT_REASON: GRADUATED_TO_CONSTITUTION_AND_CI (<paradigm section + CI check>)`
2. **Consolidate In Place (`[PARTIALLY_STALE]` & Superseded)**: Refresh or merge overlapping entries in place inside `ACTIVE.md` rather than stacking duplicate `[DEC-*]` blocks. When superseded by a new DEC ID, archive the old snapshot to `./conductor/decisions/archive/` with `RETIREMENT_REASON: SUPERSEDED_BY DEC-YYYYMMDD-YY (<reason>)`.
3. **Track Handoff & SSOT Threshold Discipline (Tier 3)**: When confirmed, sync chosen data structures, reused workspace libraries, explicitly forbidden premature hooks, and `Provisional` / SSOT numeric thresholds into `./conductor/tracks/<track_id>/spec.md` (and `conductor/tracks.md` roadmap order if updated)—never duplicating volatile numeric threshold tables across `ACTIVE.md` and `architecture-paradigms.md`.
