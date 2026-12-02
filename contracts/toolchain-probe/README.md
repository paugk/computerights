# toolchain-probe — compatibility fixture (NOT production)

Permanent, non-production fixture. It is not part of the economic protocol.

## Purpose
On every build and CI run, it checks that the pinned toolchain still compiles and tests a Soroban contract. The toolchain is Rust from `rust-toolchain.toml`, the workspace `soroban-sdk`, the pinned Stellar CLI's `stellar contract build`, and the `wasm32v1-none` target. It also checks that the primitives the protocol will use exist with the expected semantics: `require_auth`, persistent storage with `extend_ttl`, and the Stellar Asset Contract (in local test utilities only).

## Separation from the protocol
- It does not implement ComputeRegistry, CommitmentManager or any of the invariants in `specs/invariants.md`.
- Its tests are not evidence of economic correctness.
- It must never appear in protocol deployment manifests or be deployed as a product contract. Its only Testnet deployment is the pre-award infrastructure validation baseline recorded in [reviews/W1/transactions.md](../../reviews/W1/transactions.md).
- It holds no funds and no economic state.
