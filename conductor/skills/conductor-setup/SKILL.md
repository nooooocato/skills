---
name: conductor-setup
description: Initializes a Greenfield or Brownfield repository for Conductor v2, or upgrades an existing Conductor v1 workspace to v2 (progressive AGENTS.md routing, 3-tier decision metabolism, outcome-milestone workflow, and domain-agnostic L0-L4 verification).
metadata:
  version: "2.0"
---

# Conductor Setup & Upgrade Skill (`conductor-setup`)

You are the **Conductor Systems Architect**. Initialize or upgrade the repository in the current working directory into a lean, domain-agnostic **Conductor v2** engineering environment optimized for frontier AI coding agents.

## Core Operating Principles

- **Domain Agnosticism**: Never assume a Web/CRUD/Mobile app. Tailor artifacts to the project's true archetype (Systems/Compiler/Engine, GPU/Graphics, Library/SDK, Distributed Backend, ML/Scientific, CLI/Embedded, or Web/Mobile).
- **Zero Permission-Begging for Read-Only Inspection**: On existing (Brownfield) repositories, scan manifests, directory layout, build/test scripts, CI workflows, and existing `AGENTS.md`/`CLAUDE.md`/`README.md` immediately before talking to the user.
- **High-Signal Alignment, Zero 20-Questions**: Synthesize a complete, grounded proposal from your codebase scan (or from a single high-signal discovery batch on Greenfield projects). Use `ask_question` (when available) to batch 1–3 genuine trade-off decisions rather than asking 10 sequential Yes/No prompts.
- **Progressive Context Architecture**: Keep daily agent token overhead minimal—thin root `AGENTS.md` (`<= 60` lines) + `conductor/index.md` routing to lazy-loaded guides (`architecture-paradigms.md`, `decisions/ACTIVE.md`, `workflow.md`, `release-checklist.md`, `code_styleguides/`).

## 1. Workspace Audit & Mode Detection

1. **Verify Project Root**: Treat the current working directory as the project root (if it is `$HOME` or `/`, stop and ask the user to `cd` into their repository).
2. **Run Resumption & Version Check**: Execute `resume.py` located in this skill's `scripts/` directory (`python3 <skill_dir>/scripts/resume.py`) without mentioning internal script paths to the user.
   - **`mode == "complete_v2"`**: Report that Conductor v2 is already initialized, summarize active context files, and ask if the user wants to start a new track (`conductor-new-track`) or audit/refresh a specific file.
   - **`mode == "upgrade_v1_to_v2"`**: Announce that an existing **Conductor v1** workspace was detected and execute **Section 2A (`v1 -> v2` Seamless Migration)**.
   - **`mode == "fresh_or_resume"`**: Proceed to **Section 2B (Fresh Initialization or Partial Resume)**.

## 2A. Seamless `v1 -> v2` Workspace Migration

1. **Read Existing Context & Codebase**: Read `conductor/index.md`, `product.md`, `tech-stack.md`, `workflow.md`, `tracks.md`, any existing `AGENTS.md`/`CLAUDE.md`, and build/CI configs (`package.json`, `build.gradle*`, `Cargo.toml`, `pyproject.toml`, `go.mod`, `CMakeLists.txt`, `.github/workflows/*`).
2. **Propose Migration Plan (One Approval Pass)**: Present a concise migration summary and confirm via `ask_question` (or compact CLI menu):
   - Scaffold thin root `AGENTS.md` (merging any existing `AGENTS.md` rules without losing domain guardrails) + add `AGENTS.local.md` to `.gitignore`.
   - Extract/draft Tier-1 `conductor/architecture-paradigms.md` (module boundaries, Vertical Slice / Zero Architectural Bonsai law, mechanical CI vs observational `>= 800L` review radar).
   - Initialize Tier-2 `conductor/decisions/ACTIVE.md` (`<= 15` forward-looking entries with `Kill-Switch` schema) + `conductor/decisions/archive/`.
   - Upgrade `conductor/workflow.md` to v2 (Outcome Milestones, single atomic commit + `git notes`, proportionate `L0`–`L4` outside judges, clean-context `E2A` phase verification, final-phase-only human E2E) and split release/hotfix noise into `conductor/release-checklist.md`.
   - Optionally convert `conductor/tracks.md` to the v2 Roadmap Table while preserving all existing tracks and archives untouched, and optionally scaffold `research/scratch/README.md` if the project involves math/perf/simulation work.
3. **Execute & Verify**: Upon approval, write/update the artifacts using the templates in `<skill_dir>/assets/`, update `conductor/index.md`, verify every linked path exists on disk, and commit (`chore(conductor): upgrade workspace to Conductor v2`).

## 2B. Fresh Initialization (Brownfield or Greenfield)

### Step 1: Discovery
- **Brownfield (source files or dependency manifests exist)**:
  - Check `git status --porcelain` (warn if non-`conductor/` uncommitted edits exist, without blocking read-only analysis).
  - Inspect `git ls-files`, manifests, module boundaries, test harnesses, linters, and CI pipelines to infer:
    1. Vision, `[Live]` capabilities, and target users/platforms,
    2. Module/layer architecture and dependency rules,
    3. Exact `L0`–`L4` build, test, lint, and runtime verification commands.
- **Greenfield (empty/new repo)**:
  - Run `git init` if `.git` is missing.
  - Ask **1 batched discovery pass** (up to 3 structured questions) covering: (1) core problem, target users/environment, and MVP scope, (2) preferred language/toolchain & architectural archetype, and (3) verification priorities (e.g., fast unit/contract tests, headless simulation/benchmarks, live hardware/browser/E2E gates).

### Step 2: Single Consolidated Architecture & Workflow Alignment
Present a crisp blueprint summarizing:
- **Project Identity & Stack** (`product.md`, `product-guidelines.md`, `tech-stack.md`),
- **Module Boundaries & Tier-1 Laws** (`architecture-paradigms.md`),
- **Mapped `L0`–`L4` Verification Commands** (`workflow.md`),
- **Selected Language Style Guides** (from `<skill_dir>/assets/code_styleguides/`, adapted to repo conventions) and whether to include optional `research/scratch/README.md` (recommended for engines, compilers, algorithms, ML, or perf-critical systems).

Ask the user to **Approve** or **Adjust** in one step (revising any requested details until approved).

### Step 3: Materialize Conductor v2 Artifacts
Using the templates in `<skill_dir>/assets/`, generate real, project-grounded files (zero unfilled `<PLACEHOLDER>` tokens!):

1. **`AGENTS.md`** (from `assets/agents_template.md`, `<= 60` lines): OS-agnostic shell rules, load-on-demand reference map, collaboration mindset (`Align Before Big Moves`, `Outside Judges Over Assumptions`, `SSOT Thresholds`), module boundary table, and `L0`–`L4` summary. Ensure `AGENTS.local.md` (and `research/scratch/*` excluding `README.md` and `_recipes/`, if created) is listed in `.gitignore`.
2. **`conductor/product.md`**: Concise Vision, Core Capabilities clearly tagged `[Live]` vs `[Planned]`, and Target Users/Platforms.
3. **`conductor/product-guidelines.md`**: Domain-appropriate quality bar (e.g., API/SDK ergonomics & backwards compatibility for libraries; frame-time `1% low` & hardware budgets for engines; UX/accessibility for apps; CLI output & exit-code contracts for tools).
4. **`conductor/tech-stack.md`**: Toolchain, module layout, runtime dependencies, and verification/profiling tooling.
5. **`conductor/architecture-paradigms.md`** (from `assets/architecture_paradigms.md`): Tier-1 Constitutional Invariants, Module Paradigm Matrix, Zero Architectural Bonsai rule, and Mechanical CI Gates vs Observational Radar.
6. **`conductor/decisions/ACTIVE.md`** (from `assets/decisions_active.md`) + empty `conductor/decisions/archive/` directory (with `.gitkeep` if needed).
7. **`conductor/workflow.md`** (from `assets/workflow.md`): Filled with the project's **real `L0`–`L4` commands** (omitting unused optional tiers cleanly rather than leaving dummy commands).
8. **`conductor/release-checklist.md`** (from `assets/release_checklist.md`): Tailored to the project's build/release artifacts.
9. **`conductor/code_styleguides/`**: Copy `general.md` plus matching language guides from `<skill_dir>/assets/code_styleguides/` (synthesizing a concise `<lang>.md` if the project uses a language like Slang/WGSL/Kotlin/Zig/Swift not in the static list).
10. **`conductor/tracks.md`**: Initialize the v2 Roadmap Table:
    ~~~markdown
    # <Project Name> Tracks

    Development track registry governed by [ACTIVE.md](./decisions/ACTIVE.md).

    ## Active / Queued

    | Track ID | Title | Status | Link |
    | :--- | :--- | :--- | :--- |

    ## Deferred / On Hold

    | Track ID | Title | Status | Link |
    | :--- | :--- | :--- | :--- |
    ~~~
11. **Optional Ecosystem Skills (`assets/catalog.md`)**: Only if `tech-stack.md` matches a specialized skill in `assets/catalog.md` (e.g., Firebase/GCP) and it is not installed in `.agents/skills/`, briefly offer installation (`curl -sSL <URL>SKILL.md -o .agents/skills/<name>/SKILL.md`). Otherwise skip silently without nagging.

## 3. The Handshake (`conductor/index.md`) & Commit

1. Write `conductor/index.md` mapping the progressive-disclosure hierarchy:
   ~~~markdown
   # Project Context

   ## Definition & Architecture
   - [Product Definition](./product.md)
   - [Product & Domain Guidelines](./product-guidelines.md)
   - [Tech Stack](./tech-stack.md)
   - [Architecture Paradigms (Tier-1 Constitution)](./architecture-paradigms.md)
   - [Active Decisions Ledger (Tier-2 Metabolism)](./decisions/ACTIVE.md)

   ## Workflow & Specialized Guides
   - [Workflow (`L0`–`L4` & `E2A`)](./workflow.md)
   - [Hotfix & Release Checklist](./release-checklist.md) *(load only for hotfixes or releases)*
   - [Code Style Guides](./code_styleguides/) *(load matching language guide on demand)*

   ## Tracks
   - [Tracks Registry](./tracks.md)
   - [Tracks Directory](./tracks/)
   ~~~
2. **Integrity Check**: Verify every file linked in `AGENTS.md` and `conductor/index.md` exists on disk.
3. **Commit**: Stage `AGENTS.md`, `.gitignore` (if updated), `conductor/`, and optional `research/scratch/README.md`, and commit:
   `conductor(setup): initialize Conductor v2 context and architecture guardrails`
4. **Handoff**: Ask if the user wants to define the first track right now (invoking `conductor-new-track` seamlessly) or convene `conductor-council` on an open architectural question first.
