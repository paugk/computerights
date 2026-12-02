# ComputeRights Agent

**Autonomous Compute Procurement with Verifiable Economic Commitments on Stellar**

ComputeRights Agent enables autonomous buyers to acquire and consume computational entitlements under verifiable capacity, compatibility and budget constraints, using Stellar and Soroban for economic commitment enforcement and settlement.

> **Status: early development, pre-award.** Only the toolchain baseline exists today, plus a Stellar Testnet deployment of the non-production toolchain probe used for infrastructure validation. The protocol, contracts, agent and dashboard described below are **planned**, not implemented. See [Current implementation status](#8-current-implementation-status).

## 1. Project overview
ComputeRights Agent is an open-source, Stellar-native computational procurement system designed to enable AI agents to discover, evaluate, reserve, acquire, and consume computational resources under verifiable capacity, compatibility, and budget constraints.

The protocol combines Proof of Computational Deliverability (PoCD), concurrent commitment control (PCCC), economic optimization, and autonomous procurement to enforce computational rights and prevent incompatible commitments within registered capacity.

Providers declare computational capacity and publish offers, while autonomous agents evaluate resource availability, acquire computational rights through escrowed payments, execute real inference workloads, and settle against signed execution receipts.

Soroban smart contracts are designed to enforce capacity accounting and economic commitments atomically, ensuring that rejected reservations have no unintended economic effects. Stellar Asset Contracts (SAC) enable standardized token transfers and escrow without requiring a custom token, while Stellar's low transaction costs support granular computational commitments.

The initial MVP is scoped for a four-week Stellar InstaAward development sprint, with progressive implementation, independently reproducible validation, and publicly verifiable transactions on Stellar Testnet.

ComputeRights Agent is licensed under Apache-2.0.

## 2. Problem
Autonomous agents can call inference APIs, but they cannot easily make a binding commitment before spending: that the capacity exists, that it matches the workload (model, context, latency), that it fits the budget, and that it was not sold twice. Today that depends on informal quotas and after-the-fact billing.

## 3. Solution
- A **computational rights model**: resource profiles, capacity buckets with explicit accounting (capacity = consumed + held + free), and rights with a lifecycle (reserved → executing → delivered → settled, or cancelled or expired).
- **PoCD (Proof of Computational Deliverability)**: a bounded feasibility check. It establishes that a demand is covered by registered capacity (*computational coverage*) that is compatible with the requested resource profile and fits the time window and the budget, under the protocol's assumptions, and it produces an allocation witness. It does not verify physical resources or guarantee future execution.
- **Commitment control (PCCC)** that revalidates every reservation on-chain against versioned state, so concurrent buyers cannot overcommit capacity.
- **Escrow and settlement** in a Stellar Asset Contract test asset, with buyer acceptance, partial consumption and refunds.
- An **agent** that plans procurement, but whose LLM component never holds keys or bypasses a deterministic policy executor.

## 4. Core components
| Component | Role | Planned location |
|---|---|---|
| Rights model | Types, units, profiles, buckets, identifiers, states | `crates/` |
| PoCD and procurement engine | Coverage checks, allocation witness, cost-minimizing selection under budget | `crates/` |
| Soroban contracts | ComputeRegistry (providers, capacity, offers), CommitmentManager (reservations, escrow, settlement) | `contracts/` |
| Agent | Planner producing structured intents, and a deterministic policy executor | `agent/` |
| Adapters | Synthetic, local and external inference providers with signed receipts | `adapters/` |
| API and dashboard | Reservation lifecycle API, plus a read-only view of capacity, rights and transactions | `services/`, `web/` |

## 5. Initial MVP scope
- **In scope:** authorized catalog, profiles and windows, individual reservations, PoCD, PCCC, escrow, agent, real inference, signed receipts, settlement, recovery and a reduced dashboard, all on Stellar Testnet.
- **Optional:** bounded batch reservations (up to four allocations), if measured limits allow.
- **Out of scope:** transferable rights, derivatives, decentralized arbitration, TEE, FHE, a full marketplace, mainnet, real funds, and any guarantee of physical GPU capacity.

## 6. Architecture
User or CLI → planner → structured intent → feasibility and optimization engine → policy executor → Stellar RPC → ComputeRegistry and CommitmentManager → SAC escrow. Stellar is the authority for offers, accounted capacity, rights and funds. Off-chain components propose; contracts revalidate. See the [architecture overview](docs/architecture/overview.md).

## 7. Getting started
Requirements: rustup, Stellar CLI 30.0.1 and Python 3.11+. Full instructions: [developer setup](docs/development/setup.md).

```bash
rustup toolchain install                 # pinned by rust-toolchain.toml (Rust 1.100.1, wasm32v1-none)
cargo test --locked                      # toolchain probe tests
stellar contract build --locked          # builds the probe WASM
python3 -I -m unittest discover -s tests/scripts
```

## 8. Current implementation status
| Area | Status |
|---|---|
| Pinned Rust/Soroban toolchain, Cargo workspace, CI, planning and evidence checks | **Implemented** |
| Toolchain probe contract (non-production compatibility fixture) | **Implemented**, not part of the protocol |
| Stellar Testnet infrastructure baseline: probe deployed and invoked ([evidence](reviews/W1/transactions.md)) | **Done**: preliminary infrastructure validation only, not a functional economic contract |
| Formal rights model (CRA-001) | Planned, next |
| Capacity registry, reservations, protocol contract deployment on Testnet (W1) | Planned |
| PoCD, allocation, optimization, escrow, PCCC (W2) | Planned |
| API, agent, real inference, receipts and settlement (W3) | Planned |
| Recovery, dashboard, end-to-end validation, release (W4) | Planned |
| Experimental privacy-preserving feasibility study (CRA-023) | Experimental — non-blocking; not an MVP deliverable |

Nothing in the planned rows is operational. The only contract on Stellar Testnet is the toolchain probe ([`CDGIBM…7OSLB3`](https://stellar.expert/explorer/testnet/contract/CDGIBML6X77GVYIHSLZKPL7UVM6N3YQXT6FSX3N7K2DD7JAG5T7OSLB3)). It validates the build, deployment and invocation path and holds no funds or economic state. No protocol contract (ComputeRegistry, CommitmentManager, PoCD, PCCC) is implemented or deployed.

## 9. Development roadmap
| Milestone | Theme | Issues |
|---|---|---|
| [W1](reviews/W1/README.md) | Computational Rights Foundation | CRA-000 … CRA-005 |
| [W2](reviews/W2/README.md) | Economic Feasibility and PCCC | CRA-006 … CRA-011 |
| [W3](reviews/W3/README.md) | Autonomous Procurement Agent | CRA-012 … CRA-018 |
| [W4](reviews/W4/README.md) | Validation and Developer Release | CRA-019 … CRA-025 |

Each issue has a public description in [docs/issues/](docs/issues/). The proposed [Statement of Work](reviews/SOW.md) is a **draft, pre-award and not approved**.

## 10. Development Review Hub
[reviews/](reviews/README.md) is the evaluator entry point. It holds weekly summaries in English and Spanish, deliverables, the [acceptance matrix](reviews/ACCEPTANCE_MATRIX.md), [project status](reviews/STATUS.md) and the [review guide](reviews/REVIEW_GUIDE.md). Public navigation: [milestones](../../milestones), [issues](../../issues), [CI](../../actions).

## 11. Trust model and limitations
- **What is verifiable:** on-chain accounting, authorization and payment, together with the transactions that record them.
- **What is attributed, not proven:** capacity declared by a provider. A signed receipt proves who signed it, not that the computation was performed correctly.
- **Out of scope:** this project does **not** verify physical compute capacity or global solvency. A provider can still sell capacity outside the system.
- Testnet only. There is no security audit. See [SECURITY.md](SECURITY.md).

## 12. Licensing
Licensed under the [Apache License 2.0](LICENSE) (`Apache-2.0`), an OSI-approved open-source license. The license scope, third-party components and contribution terms are described in [LICENSING.md](LICENSING.md), [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [CONTRIBUTING.md](CONTRIBUTING.md).
