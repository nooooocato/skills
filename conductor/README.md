# Conductor v2 — Spec & Architecture Operating System for Frontier Coding Agents

[中文说明 (README_zh.md)](./README_zh.md)

> **Align on outcomes and invariants. Unshackle the model inside the milestone. Prove every claim with an outside judge.**

**Conductor v2** (`nooooocato/conductor`) is a domain-agnostic, evidence-driven redesign of Spec-Driven Development (SDD) for modern frontier AI coding agents (**Antigravity**, **Claude Code**, and `AGENTS.md`-compatible runtimes).

Early SDD plugins were designed around weak models and CRUD web apps—forcing 20-question permission loops, eager context dumping, micromanaged helper-class checklists, noisy double-commits per sub-task, and dogmatic unit-mock mandates. On modern frontier models and serious engineering codebases (engines, compilers, GPU/systems, distributed backends, ML, SDKs, or full-stack apps), those guardrails become handcuffs.

Conductor v2 replaces procedural babysitting with **architectural invariants, progressive disclosure, 3-tier decision metabolism, outcome milestones, clean-context agentic verification (`E2A`), scientific hillclimbing, and a whole-brain multi-agent decision council**.

---

## Why Conductor v2? (v1 vs. v2)

| Dimension | Legacy Conductor (v0.3) | Conductor v2 (`nooooocato/conductor`) |
| :--- | :--- | :--- |
| **Domain Scope** | Web/Mobile CRUD & Firebase/GCP bias | **100% Domain-Agnostic** (Systems, GPU/Engines, Compilers, ML, Backends, SDKs, Web/CLI) |
| **Context Loading** | Eagerly loads all docs & styleguides every turn | **Progressive Disclosure**: thin OS-agnostic `AGENTS.md` + `conductor/index.md` lazy-loading domain guides on demand |
| **Architectural Memory** | Static `product.md` + flat `tracks.md` bullets | **3-Tier Decision Metabolism**: Tier-1 `architecture-paradigms.md` (+ CI) -> Tier-2 `decisions/ACTIVE.md` (`<= 15` entries w/ `Kill-Switch`) -> Tier-3 Track `spec.md` SSOT |
| **Planning Altitude** | Micromanaged sub-tasks & double-commits (`code` + `conductor(plan)`) | **Outcome Milestones** (observable outcomes, invariants & gates) + **1 Atomic Commit** (code + `plan.md` + `git notes`) |
| **Verification** | Blanket `"unit tests + mocks + >80% everywhere"` | **Proportionate `L0`–`L4` Outside Judges** + **Physical Isolation** between heavy validation layers and performance benchmarks |
| **Phase Checkpoints** | Interrupts human at every intermediate phase | **Clean-Context `E2A` Subagent Verification** on all phases; **Human E2E Sign-Off on Final Phase Only** |
| **Hard Trade-Offs** | Ad-hoc single-model chat | **`conductor-council`**: Blind Round-1 Whole-Brain 3-Seat (`Pragmatic`, `10x Ambitious`, `Red-Team`), anti-sycophancy synthesis & clean-room Q&A firewall |
| **Perf / Metric Tuning** | Prose guessing & stacked complexity | **`conductor-hillclimb`**: Frozen fast outside judge, out-of-repo TSV noise-floor ledger, 1-variable keep/immediate-revert & 3-strike circuit-breaker |

---

## Installation

### 1. Antigravity

**Direct Install:**
```bash
agy plugins install https://github.com/nooooocato/conductor
```

**Live-Sync Developer Link (Recommended for Customization):**
```bash
git clone https://github.com/nooooocato/conductor.git
cd conductor
mkdir -p ~/.gemini/config/plugins/ && ln -sfn "$(pwd)" ~/.gemini/config/plugins/conductor
```

**Workspace-Isolated Link:**
```bash
mkdir -p .agents/plugins/
ln -sfn /absolute/path/to/conductor .agents/plugins/conductor
```

### 2. Claude Code

```text
/plugin marketplace add nooooocato/conductor
/plugin install conductor
```

---

## Workspace Architecture (Scaffolded by `conductor-setup`)

```text
<project-root>/
├── AGENTS.md                         # Thin (<=60L) OS-agnostic routing & hard guardrails
├── AGENTS.local.md                   # Git-ignored machine-local hardware/path overrides
├── conductor/
│   ├── index.md                      # Progressive-disclosure context map
│   ├── product.md                    # Vision & [Live] vs [Planned] capabilities
│   ├── product-guidelines.md         # Domain quality bar (UX / API DX / CLI / Frame-time)
│   ├── tech-stack.md                 # Toolchain, module layout & verification stack
│   ├── architecture-paradigms.md     # Tier-1 Constitution (boundaries, Zero Bonsai, CI guards)
│   ├── decisions/
│   │   ├── ACTIVE.md                 # Tier-2 Forward-Looking Ledger (<=15 entries + Kill-Switch)
│   │   └── archive/                  # Graduated / superseded decisions (never loaded daily)
│   ├── workflow.md                   # Outcome-milestone loop, L0-L4 commands & E2A protocol
│   ├── release-checklist.md          # Lazy-loaded hotfix & release checklist
│   ├── code_styleguides/             # Lazy-loaded language guides (general, java, rust, go, ts, py, cpp...)
│   ├── tracks.md                     # Roadmap table (Active/Queued, Deferred, Superseded)
│   ├── tracks/<track_id>/            # Active Tier-3 spec.md (SSOT budgets), plan.md, metadata.json
│   └── archive/<track_id>/           # Completed / superseded tracks
└── research/scratch/                 # Optional git-ignored ephemeral math/sim/bench workbench
```

> **Seamless `v1 -> v2` Upgrade**: Running `/conductor:conductor-setup` inside an existing Conductor v1 repository automatically detects v1 artifacts and migrates the workspace to v2 without losing existing tracks or history.

---

## Skills & Commands Reference

| Command / Skill | Purpose |
| :--- | :--- |
| `/conductor:conductor-setup` | Initializes Greenfield/Brownfield workspaces (or migrates Conductor `v1 -> v2`) with zero permission-begging and one-pass grounded proposals. |
| `/conductor:conductor-new-track` | Audits `decisions/ACTIVE.md` & codebase first, aligns on high-leverage trade-offs, and drafts Tier-3 `spec.md` + Outcome-Milestone `plan.md`. |
| `/conductor:conductor-implement` | Executes outcome milestones autonomously with `<5s` inner loops, single atomic commits + `git notes`, clean-context `E2A` phase gates, and post-track decision metabolism. |
| `/conductor:conductor-council` | *(User-triggered only)* Convened for major architectural/product forks: Round-0 `fact-checker`, Blind Round-1 `Whole-Brain 3-Seat` (`Pragmatic`, `10x Ambitious`, `Red-Team`), anti-sycophancy synthesis, clean-room Q&A, and 3-tier decision metabolism. |
| `/conductor:conductor-hillclimb` | Single-variable scientific optimization loop backed by a frozen outside judge, dual-baseline noise floor TSV ledger (out-of-repo), strict keep/revert, and a 3-strike circuit-breaker. |
| `/conductor:conductor-review` | Evidence-first Principal Engineer audit (spec/`[DEC-*]` compliance, Zero Architectural Bonsai `0`-caller audit, boundaries, and live `L0`–`L4` execution). |
| `/conductor:conductor-revert` | Git-aware logical rollback (or `[-] Superseded` archival) across v2 single-commit milestones, phases, and legacy v1 histories. |
| `/conductor:conductor-status` | Compact progress radar covering active milestones, checkpoints, carried-forward gates, and `ACTIVE.md` (`N / 15`) metabolic health. |

---

## Core Engineering Philosophy

1. **Zero Architectural Bonsai (Vertical Slice Closure)**: Every new abstraction must be wired end-to-end into the live data/control plane and delete the legacy shim or shadow state it replaces within the same track.
2. **Invariants Over Line Counts**: Never fragment cohesive modules just to chase arbitrary LOC caps; enforce module dependency direction, method complexity, and duplication mechanically while surfacing large files (`>= 800L`) as soft review signals.
3. **Outside Judges & Physical Lane Isolation**: "Compiles" and "mocks pass" are necessary, not sufficient. Prove changes with fast outside judges (`L0`–`L3`), and never measure latency/FPS/throughput while heavy debug validation layers or sanitizers are active.
4. **3-Tier Decision Metabolism**: Prevent both context amnesia and rule bloat—keep `ACTIVE.md <= 15` forward-looking contracts with quantitative `Kill-Switch` triggers, promote CI-enforced laws to `architecture-paradigms.md`, and keep volatile numeric thresholds strictly in the active track's `spec.md`.

---

## License & Acknowledgments

Licensed under the **Apache License 2.0** ([LICENSE](./LICENSE)). Evolved from [`gemini-cli-extensions/conductor`](https://github.com/gemini-cli-extensions/conductor) (originally inspired by Keith Ballinger's `.conductor`) and battle-forged in [`nooooocato/VoxelC`](https://github.com/nooooocato/VoxelC).
