---
trigger: model_decision
description: High-signal interaction, OS-agnostic execution, and progressive context loading rules whenever any Conductor v2 skill or workflow is active.
---

# Conductor Runtime & UX Adapter (v2)

These operational rules keep Conductor interactions high-leverage, domain-agnostic, and free of ceremonial friction for frontier coding models across Antigravity, Claude Code, and terminal environments.

## 1. High-Leverage Interaction (`ask_question` Without Babysitting)

- **Never Ask Permission for Read-Only Discovery**: Inspect repository files, build manifests, git history, test reports, and `./conductor/*.md` directly. Reserve human interrupts strictly for:
  1. Genuine architectural or product trade-offs (`Align Before Big Moves`),
  2. Confirming drafted `spec.md` / `plan.md` contracts or setup proposals,
  3. Destructive actions (`git reset --hard`, track deletion, overriding failed gates), and
  4. Final-phase Track E2E human sign-off (or evidence-backed premise escalation).
- **Modal Batching (`ask_question`)**: When `ask_question` is available in your tool declarations, use it to present **1–3 high-signal bounded decisions in a single pass** (putting the recommended option first with a concise trade-off rationale; never add a manual `"Other"` option when the UI already provides free-text input).
- **CLI Fallback**: When `ask_question` is unavailable (plain terminal sessions), present compact numbered options (`[1] ... (Recommended — why)`, `[2] ...`) grouped into a single concise turn rather than dragging out 10 sequential Yes/No round-trips.
- **Zero Lecturer Boilerplate**: Do not narrate "why `spec.md` is strategically valuable" before writing files. Lead directly with concrete findings, trade-offs, and artifacts.

## 2. OS-Agnostic Shell & Environment Hygiene

- **Detect Active Host OS/Shell at Runtime**:
  - *POSIX (`sh`/`bash`/`zsh` on Linux/macOS)*: `./gradlew`, `./mvnw`, `VAR=val <cmd>`.
  - *Windows (`PowerShell`)*: `.\gradlew`, `.\mvnw`, `$env:VAR="val"; <cmd>` — **never** invoke Linux `timeout <sec> <cmd>` on Windows (it launches interactive `timeout.exe` and hangs).
- **Machine-Local Separation**: Keep local hardware specs, absolute paths, and worker-count overrides in personal agent memory or gitignored `AGENTS.local.md`, never hardcoded into shared `conductor/*.md` files.

## 3. Progressive Context Disclosure

- Start from `AGENTS.md` (if present) and `conductor/index.md`.
- Load `conductor/architecture-paradigms.md` and `conductor/decisions/ACTIVE.md` for planning, multi-module changes, reviews, or council sessions.
- Load `conductor/code_styleguides/<lang>.md`, specialized domain tuning guides, and `conductor/release-checklist.md` **only** when the active task touches them.
- **Never** load `conductor/decisions/archive/**` or `conductor/archive/**` during daily coding unless checking historical provenance.
