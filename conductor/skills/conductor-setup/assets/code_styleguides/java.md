# Modern Java Style & Systems Guidelines

## Language & Type Design
- Use modern Java idioms (records, sealed interfaces, pattern-matching exhaustive `switch` without catch-all `default` on closed enums) to enforce compile-time exhaustiveness.
- Make value contracts immutable (`record` or final classes with validated factory methods); avoid scattered mutable `static` singletons in favor of explicit root lifecycle containers.

## Memory, Hot Paths & Concurrency
- Separate cold configuration/reload edges (where structured parsing, `Stream`, and immutable snapshots are welcome) from hot per-request/per-frame/per-tick paths.
- In hot paths, avoid boxing (`Integer`/`Long`), iterator/lambda allocation churn, and `HashMap` pointer chasing; prefer primitive arrays, SoA layouts, `ByteBuffer` / `MemorySegment` (FFM), and reusable thread-local or pooled scratchpads.
- Prefer single-thread ownership with explicit MPSC / Seqlock / immutable-snapshot handoffs over coarse shared `synchronized` monitors across worker pools.

## Module Boundaries & Testing
- Keep pure API/contract modules free of heavy runtime, framework, native-binding, or logging implementation dependencies.
- Verify pure logic and binary/serialization layouts with fast JUnit 5 `L0`/`L1` tests and shared `testFixtures`, reserving live runtime harnesses (`L2`/`L3`) for FFI, GPU, or framework integration seams.
