# Hotfix & Release Checklist

> Load this guide ONLY when handling an urgent regression hotfix on `main`, configuring release CI, or cutting a release artifact. Daily engineering follows [conductor/workflow.md](workflow.md).

## Critical Bug / Regression Hotfix

1. Branch a clean hotfix from `main` (or the active release tag).
2. Add a failing `L0`/`L1` test or minimal deterministic reproduction (`L1.5`/`L2`) capturing the defect.
3. Apply the minimal root-cause fix while preserving module boundaries and [architecture-paradigms.md](architecture-paradigms.md).
4. Run change-scoped `L0`–`L3` verification gates.
5. Record the fix in the active `plan.md` (or hotfix commit `git notes`) and merge cleanly.

## Pre-Release Verification Gate

- [ ] Full clean build and `L0` + `L1` + `L2` automated checks pass.
- [ ] Tier-1 pure-logic coverage and structural/duplication checks (`L4`) reviewed on changed modules.
- [ ] Contract / schema / ABI / public API compatibility checks green.
- [ ] Release package verified clean (zero dev-only/debug harness leakage, zero machine-local paths, zero secrets).
- [ ] Isolated `L3` real-runtime correctness and performance sign-off green on target environment(s).

## Release Steps

1. Merge verified branch into `main`.
2. Update version metadata and tag release (`vX.Y.Z`).
3. Build clean release artifact(s) and verify checksums / packaging integrity.
4. Publish release notes summarizing user-visible changes, compatibility requirements, and known limitations.
