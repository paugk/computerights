# Project status

Date of record: 2026-12-02.

| Dimension | Status |
|---|---|
| Funding | **PRE_AWARD** — no funding agreement |
| Statement of Work | DRAFT — PRE_AWARD — NOT APPROVED ([SOW](SOW.md)) |
| Chapter Review | NOT_STARTED |
| SDF approval | NOT_CONFIRMED |
| Distribution | Open source, Apache-2.0 ([LICENSING](../LICENSING.md)) |
| Network target | Stellar Testnet — pre-award infrastructure baseline only: non-production toolchain probe deployed ([W1 transactions](W1/transactions.md)); no protocol contract deployed |

## Milestones
| Milestone | Status | Summary |
|---|---|---|
| [W1 — Computational Rights Foundation](W1/README.md) | IN_PROGRESS | CRA-000 done; others not started |
| [W2 — Economic Feasibility and PCCC](W2/README.md) | PLANNED | Not started |
| [W3 — Autonomous Procurement Agent](W3/README.md) | PLANNED | Not started |
| [W4 — Validation and Developer Release](W4/README.md) | PLANNED | Not started |

## Implemented vs planned
- **Implemented:** pinned Rust/Soroban toolchain, Cargo workspace with a non-production toolchain probe contract, CI workflows, planning/evidence/hygiene/link validation scripts with tests. The probe is deployed on Stellar Testnet as a preliminary infrastructure validation contract (upload, deploy and one `put` invocation confirmed); it is not a functional economic contract.
- **Not implemented:** every protocol component (rights model, PoCD, PCCC, contracts, escrow, agent, adapters, API, dashboard). All 22 invariants in [specs/invariants.md](../specs/invariants.md) are not yet tested.
