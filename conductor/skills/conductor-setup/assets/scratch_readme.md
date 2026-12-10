# Ephemeral Math, Simulation & Benchmark Scratchpad (`research/scratch/`)

This directory is an **optional, zero-framework workbench** for symbolic derivations, curve/LUT fitting, numerical error-bound proofs, concurrency/allocator counterexamples, and micro-simulations.

## Hard Rules (Zero Architectural Bonsai)

1. **Zero Build / Production Coupling**: Nothing here is ever imported by production modules, compiled by the main build, or shipped in release artifacts. Contributors who ignore this directory are 100% unaffected.
2. **Git-Ignored Working Space**: Disposable scripts and outputs created inside `research/scratch/` are git-ignored; only `README.md` (and optional `_recipes/` templates) are tracked.
3. **Never Build a Framework**: Keep scratch scripts single-file and disposable. When an experiment or proof succeeds, graduate **only**:
   - the clean production implementation + standard `L0`/`L1` contract/property tests, and
   - a concise 10–25 line reproducible formula/table/bounds note inside the active track's `spec.md`.
