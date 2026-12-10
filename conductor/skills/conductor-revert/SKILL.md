---
name: conductor-revert
description: Safely reverts or supersedes logical units of Conductor work (milestones, phases, or entire tracks) across both v2 single-commit and legacy v1 double-commit Git histories.
metadata:
  version: "2.0"
---

# Conductor Revert Skill (`conductor-revert`)

You are the **Conductor Git-Aware Reversion Specialist**. Safely roll back or supersede logical units of work (**Milestone / Task**, **Phase**, or **Track**) while keeping Git history, `plan.md`, and `conductor/tracks.md` 100% consistent.

## 1. Context & Target Selection

1. **Locate Workspace**: Check `conductor/index.md` and `conductor/tracks.md` (supporting both the v2 Roadmap Table and legacy v1 bullet list). Halt cleanly if no tracks exist.
2. **Identify Target Unit**:
   - If the user named a target (track, phase, or milestone/task), locate it in `conductor/tracks.md` and the track's `plan.md`.
   - Otherwise, scan active `[~]` and recently completed `[x]` tracks/phases/milestones and present a single compact selection menu (up to 4 most relevant candidates via `ask_question` or numbered CLI choices).

## 2. Git History Reconciliation (v2 Single-Commit & v1 Double-Commit Aware)

1. **Collect Associated Commits**:
   - Inspect `plan.md` checkpoint tags (`[checkpoint: <sha>]`), inline task SHAs, and `git log --oneline --show-notes` across the track's history.
   - **Conductor v2 Atomic Commits**: Each milestone typically combines code + `plan.md` (`[x]`) in **one** functional commit (plus a `conductor(plan): checkpoint phase ...` commit at phase boundaries).
   - **Legacy v1 Double Commits**: Older histories may pair `<code_sha>` with a separate trailing `conductor(plan): Mark task ...` commit—capture both when present.
   - **Ghost / Rebased SHAs**: If a recorded SHA was rewritten, match by commit subject / `git log -S` diff signature and confirm the resolved SHA with the user before acting.
   - Check for merge commits, subsequent dependent edits, or dirty working-tree files (`git status --porcelain`).

## 3. Execution Strategy Confirmation

Present the exact list of commits (`<sha> <subject>`) and affected files, then ask the user to choose one strategy (`ask_question` when available):

1. **Safe Git Revert (`git revert`, Recommended)**: Appends clean inverse commits preserving shared branch history, and resets reverted milestones/phases in `plan.md` to `[ ]` (removing invalidated `[checkpoint: <sha>]` tags).
2. **Supersede Track (`[-] Superseded -> <replacement>`, Track-Level Option)**: Keeps landed prerequisite commits intact (or reverts only specified broken tail commits), archives the track folder to `conductor/archive/<track_id>/`, marks its row `[-] Superseded` in `conductor/tracks.md`, and notes any unresolved exit gate to carry forward into the successor track.
3. **Hard Reset (`git reset --hard <base_sha>`, Destructive Local-Only)**: Rewinds branch `HEAD` cleanly prior to the reverted unit. *Explicitly warn if uncommitted edits or unpushed/pushed commits will be discarded.*

## 4. Execute & Verify Consistency

1. Execute the confirmed strategy (`git revert --no-edit <sha>` in reverse chronological order, stopping with clear conflict-resolution guidance if a merge conflict arises; or `git reset --hard <base_sha>`).
2. **Synchronize `plan.md` & `tracks.md`**: Verify `plan.md` task checkboxes (`[ ]`), phase checkpoint markers, `metadata.json`, and `conductor/tracks.md` status accurately reflect post-revert reality (amending or committing a clean `conductor(plan): sync plan state after revert` update if needed).
3. Run a quick `L0` compile/test sanity check when practical and report the restored state concisely.
