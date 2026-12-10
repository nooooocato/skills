# <PROJECT_NAME> Architecture Paradigms Constitution (Tier-1 Invariants)

> **Status**: Authoritative Architecture Standard (Aligned with live forward-looking contracts in [decisions/ACTIVE.md](./decisions/ACTIVE.md))
> **Scope**: <MODULES_AND_LAYERS_SCOPE>

## 1. Core Engineering Laws

1. **Explicit Module & Dependency Boundaries**
   - Domain/core contracts stay decoupled from outer transport, UI, framework, or platform adapters unless explicitly designated as an adapter module.
   - Cross-boundary data crosses via well-typed immutable value objects, flat buffers, or explicit port contracts (*Make Illegal States Unrepresentable*—avoid raw primitive/string-bag parameter traps across module seams).

2. **Single Authoritative Data & Control Plane (Zero Split-Brain State)**
   - Maintain one authoritative source of truth per state domain. Parallel "production procedural path + test-only declarative abstraction" dual tracks or unsynchronized shadow caches are prohibited.

3. **Vertical Slice Closure (Zero Architectural Bonsai)**
   - Every newly introduced abstraction MUST be wired end-to-end into live execution and retire the legacy path/shim it replaces within the same track. Ceremonial `0`-caller lifecycle mounts, placeholder stubs left on `main`, and telescoping backward-compatibility shims are forbidden.

4. **Mechanical CI Fitness Functions vs. Observational Review Radar**
   - **Hard Blocking Gates (`L1` / `L2` CI)**: Enforce import/dependency isolation, schema/ABI/serialization parity, method-level complexity ceilings, resource/leak invariants, and duplication bounds mechanically in automated checks.
   - **Observational Radar (`L4` / `conductor-review`)**: Surface large files (`>= 800` lines; `600–799` watchlist) and structural hotspots as non-blocking review signals rather than hard LOC limits that provoke artificial class fragmentation.

5. **Honest Measurement & Validation/Performance Isolation**
   - Distinguish system-owned latency/allocations/errors from external host, GC, network, or OS jitter. Never certify performance metrics under heavy validation/debug instrumentation, and never silently waive runtime correctness checks.

## 2. Module / Layer Paradigm Matrix

| Module / Layer | Primary Responsibility & Paradigm | Allowed Dependencies & Seam Contracts | Forbidden Anti-Patterns |
| :--- | :--- | :--- | :--- |
| `<module-or-layer-1>` | `<role & paradigm>` | `<allowed deps>` | `<forbidden imports / anti-patterns>` |
| `<module-or-layer-2>` | `<role & paradigm>` | `<allowed deps>` | `<forbidden imports / anti-patterns>` |

## 3. Domain-Specific Runtime, Resource & Contract Guardrails

- <DOMAIN_INVARIANT_1>
- <DOMAIN_INVARIANT_2>
