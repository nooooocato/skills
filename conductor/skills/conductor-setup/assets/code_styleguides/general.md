# General Engineering & Code Style Principles

Universal engineering invariants applied across all languages, modules, and domains in this repository.

## 1. Make Illegal States Unrepresentable
- Across module and public API boundaries, replace raw primitive bit-flags, untyped string bags (`Map<String, Object>`), and 8+ parameter telescoping overloads with typed value objects, exhaustive enums/ADTs, or explicit request structs.
- Inside performance-critical hot loops, keep data layouts flat, cache-friendly, and zero-allocation (primitive arrays, SoA tables, explicit buffers/arenas) rather than pointer-chasing heap graphs.

## 2. Vertical Slice Closure (Zero Architectural Bonsai)
- Wire every new abstraction end-to-end into the live data/control plane and delete the legacy path, dead shim, or shadow map it replaces within the same track.
- Never leave `0`-caller lifecycle stubs, unused extension hooks, or parallel split-brain state on `main`.

## 3. Invariants Over Line Counts
- Cohesion and boundary clarity beat arbitrary file-length rules. Do not split a cohesive state machine or algorithm into fragmented helper files purely to chase a line-count metric.
- Treat large files (`>= 800` lines) as an observational review signal; enforce dependency direction, method-level complexity, and duplication bounds mechanically.

## 4. Reuse Before Reinventing
- Check existing module utilities and classpath/workspace dependencies before writing custom parsers, compression loops, concurrency primitives, or test harnesses.

## 5. High-Signal Documentation
- Document *why* an invariant, layout, ordering constraint, or threshold exists—never narrate obvious syntax.
- Keep volatile numeric benchmark gates in the active track's `spec.md` and executable evaluator rather than duplicating numbers in code comments.
