# Project status

Date of record: 2026-12-01.

| Dimension | Status |
|---|---|
| Funding | **PRE_AWARD** — no funding agreement |
| Statement of Work | DRAFT — PRE_AWARD — NOT APPROVED ([SOW](SOW.md)) |
| Chapter Review | NOT_STARTED |
| SDF approval | NOT_CONFIRMED |
| Distribution | Open source, Apache-2.0 ([LICENSING](../LICENSING.md)) |
| Network target | Stellar Testnet (nothing deployed yet) |

## Milestones
| Milestone | Status | Summary |
|---|---|---|
| [W1 — Computational Rights Foundation](W1/README.md) | IN_PROGRESS | CRA-000 done; others not started |
| [W2 — Economic Feasibility and PCCC](W2/README.md) | PLANNED | Not started |
| [W3 — Autonomous Procurement Agent](W3/README.md) | PLANNED | Not started |
| [W4 — Validation and Developer Release](W4/README.md) | PLANNED | Not started |

## Implemented vs planned
- **Implemented:** pinned Rust/Soroban toolchain, Cargo workspace with a non-production toolchain probe contract, CI workflows, planning/evidence/hygiene/link validation scripts with tests.
- **Not implemented:** every protocol component (rights model, PoCD, PCCC, contracts, escrow, agent, adapters, API, dashboard). All 22 invariants in [specs/invariants.md](../specs/invariants.md) are not yet tested.
