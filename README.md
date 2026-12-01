# ComputeRights Agent

**Autonomous Compute Procurement with Verifiable Economic Commitments on Stellar**

ComputeRights Agent enables autonomous buyers to acquire and consume computational entitlements under verifiable capacity, compatibility and budget constraints, using Stellar and Soroban for economic commitment enforcement and settlement.

> **Status: early development, pre-award.** Only the toolchain baseline exists today. The protocol, contracts, agent and dashboard described below are **planned**, not implemented. See [Current implementation status](#9-current-implementation-status).

## 1. Project overview
ComputeRights Agent is a bounded MVP built for a four-week Stellar InstaAward sprint. Providers declare compute capacity and publish offers. Buyers, including autonomous agents, reserve rights to that capacity with escrowed payment. They consume the rights through real inference calls and settle against signed receipts on Stellar Testnet.

ComputeRights Agent is an open-source, Stellar-native infrastructure project (Apache-2.0). This repository is a curated distribution of an independently maintained engineering project. It has its own history, and the complete MVP is published here as it is implemented.

## 2. Problem
Autonomous agents can call inference APIs, but they cannot easily make a binding commitment before spending: that the capacity exists, that it matches the workload (model, context, latency), that it fits the budget, and that it was not sold twice. Today that depends on informal quotas and after-the-fact billing.

## 3. Solution
- A **computational rights model**: resource profiles, capacity buckets with explicit accounting (capacity = consumed + held + free), and rights with a lifecycle (reserved → executing → delivered → settled, or cancelled or expired).
- A **bounded feasibility check (PoCD)** that verifies a demand is covered by compatible, available capacity and produces an allocation witness.
- **Commitment control (PCCC)** that revalidates every reservation on-chain against versioned state, so concurrent buyers cannot overcommit capacity.
- **Escrow and settlement** in a Stellar Asset Contract test asset, with buyer acceptance, partial consumption and refunds.
- An **agent** that plans procurement, but whose LLM component never holds keys or bypasses a deterministic policy executor.

## 4. Why Stellar
- Soroban smart contracts enforce capacity accounting and payment in the same transaction: a rejected reservation has no economic effect.
- Stellar Asset Contracts (SAC) provide standard token transfers for escrow without a custom token.
- Low, predictable fees make per-reservation commitments practical.
- Testnet gives evaluators public, verifiable transactions.

## 5. Core components
| Component | Role | Planned location |
|---|---|---|
| Rights model | Types, units, profiles, buckets, identifiers, states | `crates/` |
| PoCD and procurement engine | Coverage checks, allocation witness, cost-minimizing selection under budget | `crates/` |
| Soroban contracts | ComputeRegistry (providers, capacity, offers), CommitmentManager (reservations, escrow, settlement) | `contracts/` |
| Agent | Planner producing structured intents, and a deterministic policy executor | `agent/` |
| Adapters | Synthetic, local and external inference providers with signed receipts | `adapters/` |
| API and dashboard | Reservation lifecycle API, plus a read-only view of capacity, rights and transactions | `services/`, `web/` |

## 6. Initial MVP scope
- **In scope:** authorized catalog, profiles and windows, individual reservations, PoCD, PCCC, escrow, agent, real inference, signed receipts, settlement, recovery and a reduced dashboard, all on Stellar Testnet.
- **Optional:** bounded batch reservations (up to four allocations), if measured limits allow.
- **Out of scope:** transferable rights, derivatives, decentralized arbitration, TEE, FHE, a full marketplace, mainnet, real funds, and any guarantee of physical GPU capacity.

## 7. Architecture
User or CLI → planner → structured intent → feasibility and optimization engine → policy executor → Stellar RPC → ComputeRegistry and CommitmentManager → SAC escrow. Stellar is the authority for offers, accounted capacity, rights and funds. Off-chain components propose; contracts revalidate. See the [architecture overview](docs/architecture/overview.md).

## 8. Getting started
Requirements: rustup, Stellar CLI 30.0.1 and Python 3.11+. Full instructions: [developer setup](docs/development/setup.md).

```bash
rustup toolchain install                 # pinned by rust-toolchain.toml (Rust 1.100.1, wasm32v1-none)
cargo test --locked                      # toolchain probe tests
stellar contract build --locked          # builds the probe WASM
python3 -I -m unittest discover -s tests/scripts
```

## 9. Current implementation status
| Area | Status |
|---|---|
| Pinned Rust/Soroban toolchain, Cargo workspace, CI, planning and evidence checks | **Implemented** |
| Toolchain probe contract (non-production compatibility fixture) | **Implemented**, not part of the protocol |
| Formal rights model (CRA-001) | Planned, next |
| Capacity registry, reservations, Testnet deployment (W1) | Planned |
| PoCD, allocation, optimization, escrow, PCCC (W2) | Planned |
| API, agent, real inference, receipts and settlement (W3) | Planned |
| Recovery, dashboard, end-to-end validation, release (W4) | Planned |
| Experimental privacy-preserving feasibility study (CRA-023) | Experimental — non-blocking; not an MVP deliverable |

Nothing in the planned rows is operational. No contract is deployed to Testnet yet.

## 10. Development roadmap
| Milestone | Theme | Issues |
|---|---|---|
| [W1](reviews/W1/README.md) | Computational Rights Foundation | CRA-000 … CRA-005 |
| [W2](reviews/W2/README.md) | Economic Feasibility and PCCC | CRA-006 … CRA-011 |
| [W3](reviews/W3/README.md) | Autonomous Procurement Agent | CRA-012 … CRA-018 |
| [W4](reviews/W4/README.md) | Validation and Developer Release | CRA-019 … CRA-025 |

Each issue has a public description in [docs/issues/](docs/issues/). The proposed [Statement of Work](reviews/SOW.md) is a **draft, pre-award and not approved**.

## 11. Development Review Hub
[reviews/](reviews/README.md) is the evaluator entry point. It holds weekly summaries in English and Spanish, deliverables, the [acceptance matrix](reviews/ACCEPTANCE_MATRIX.md), [project status](reviews/STATUS.md) and the [review guide](reviews/REVIEW_GUIDE.md). Public navigation: [milestones](../../milestones), [issues](../../issues), [CI](../../actions).

## 12. Trust model and limitations
- **What is verifiable:** on-chain accounting, authorization and payment, together with the transactions that record them.
- **What is attributed, not proven:** capacity declared by a provider. A signed receipt proves who signed it, not that the computation was performed correctly.
- **Out of scope:** this project does **not** verify physical compute capacity or global solvency. A provider can still sell capacity outside the system.
- Testnet only. There is no security audit. See [SECURITY.md](SECURITY.md).

## 13. Licensing
Licensed under the [Apache License 2.0](LICENSE) (`Apache-2.0`), an OSI-approved open-source license. The license scope, third-party components and contribution terms are described in [LICENSING.md](LICENSING.md), [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [CONTRIBUTING.md](CONTRIBUTING.md).
