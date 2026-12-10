---
name: conductor-status
description: Reports high-signal project progress, active milestone/checkpoint state, carried-forward gates, and Tier-2 Decision Ledger (ACTIVE.md) metabolic health.
metadata:
  version: "2.0"
---

# Conductor Status & Health Radar (`conductor-status`)

Provide a concise, high-signal engineering status overview across active tracks, phase checkpoints, and architectural decision health.

## 1. Read Workspace State

1. Check `conductor/index.md` (if missing, offer `conductor-setup`).
2. Read `conductor/tracks.md` (parsing both the **v2 Markdown Roadmap Table**—`Active / Queued`, `Deferred / On Hold`, `Superseded`, `Dropped`—and legacy v1 `- [ ] **Track:**` lists).
3. For active `[~]` tracks (and the next queued `[ ]` track), read `spec.md` (header/governing decisions/carried-forward gates) and `plan.md` (phases, `[checkpoint: <sha>]` markers, and `[x]` / `[~]` / `[ ]` tasks).
4. If `conductor/decisions/ACTIVE.md` exists, count active `[DEC-*]` entries (`N / 15`) and note any governing `[DEC-*]` IDs cited by the active track.

## 2. Present High-Signal Status Report

Output a compact, scannable dashboard (no fluff):

- **Active Track**: `<track_id>` — `<Title>` (`<completed>/<total>` milestones complete, `<percent>%`; latest phase checkpoint `<sha>` if any)
- **Current Focus (`[~]` / Next `[ ]`)**: Active phase, current milestone, and immediate verification gate
- **Carried-Forward Gates & Blockers**: Any prerequisite/floor-first gates, unresolved prior exit gates, or explicit blockers noted in `tracks.md` / `spec.md` / `plan.md`
- **Roadmap Queue**: Compact summary of queued `[ ]`, deferred, and superseded `[-]` tracks
- **Decision Ledger Health (`ACTIVE.md`)**: `<N> / 15` active stage contracts (flag a metabolism/pruning reminder if `N >= 12` or if `git status --short` shows uncommitted workspace drift)
