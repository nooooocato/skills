# Rust Style & Systems Guidelines

## Ownership, Types & Error Handling
- Encode invariants in the type system (`newtype` wrappers, non-exhaustive/exhaustive `enum` state machines, `NonZero*` types) so invalid states fail at compile time.
- Use `thiserror` (or typed domain enums) in library crates and `anyhow` / contextualized errors only at binary/CLI boundaries. Never `.unwrap()` on untrusted input or recoverable I/O; document every `.expect("...")` with the invariant that guarantees safety.

## Unsafe, Concurrency & Data Layout
- Minimize `unsafe` surface area, encapsulate it behind safe module abstractions, and accompany every `unsafe` block with a `// SAFETY:` proof citing the exact upheld preconditions (run `cargo miri test` where applicable).
- Favor contiguous `Vec<T>`, SoA slices, arena/slotmap indices (`u32` handles), and bounded channels over `Arc<Mutex<...>>` graphs in hot data planes.

## Crate Hygiene & Verification
- Keep core crates fast to compile (`cargo check` / scoped `cargo test -p <crate>`) by isolating heavy proc-macro, FFI, async-runtime, or CLI dependencies at leaf adapter crates.
- Enforce `cargo clippy --all-targets -- -D warnings` and `cargo fmt --check` in `L2` pre-commit gates.
