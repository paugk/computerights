# Proposed Statement of Work

> **DRAFT — PRE_AWARD — NOT APPROVED**
>
> A proposed scope derived from the project plan. It is not an agreement. No funding amount, disbursement terms, approved dates or Chapter Lead commitments are stated or implied. If an InstaAward agreement is executed, that agreement takes precedence and any difference is recorded as an explicit scope change.

## Milestones
| Milestone | Theme | Proposed timing (relative) | Gate |
|---|---|---|---|
| W1 | Computational Rights Foundation | Days 1–7 | CRA-005 |
| W2 | Economic Feasibility and PCCC | Days 8–14 | CRA-011 |
| W3 | Autonomous Procurement Agent | Days 15–21 | CRA-018 |
| W4 | Validation and Developer Release | Days 22–28 (29–30 margin only if agreed) | CRA-025 |

No start date is approved.

## Deliverables
| Milestone | Issue | Deliverable | Scope | Kind |
|---|---|---|---|---|
| W1 | [CRA-000](../docs/issues/CRA-000.md) | Repository bootstrap | Inventory the environment; verify sources and versions; pin the toolchain and lockfiles; create a minimal real workspace, CI and a record of pending decisions. | Mandatory |
| W1 | [CRA-001](../docs/issues/CRA-001.md) | Formal rights model | Define types, units, resource profiles, capacity buckets, identifiers and states; rounding and time rules. | Mandatory |
| W1 | [CRA-002](../docs/issues/CRA-002.md) | Capacity and offer registry | Implement ComputeRegistry; provider authorization; profiles and signed statements; prevent duplicate identifiers and overlapping windows within a declared domain. | Mandatory |
| W1 | [CRA-003](../docs/issues/CRA-003.md) | Basic reservations | Implement CommitmentManager and its reference model; reserve and cancel before execution; version and request_id; no custody yet. | Mandatory |
| W1 | [CRA-004](../docs/issues/CRA-004.md) | Stellar Testnet deployment | Deploy preliminary contracts; RPC client; record a manifest with network, contract IDs, WASM hashes and transactions. | Mandatory |
| W1 | [CRA-005](../docs/issues/CRA-005.md) | W1 gate | Run the W1 acceptance matrix; prepare the demo and the Chapter Lead review; freeze the baseline. | Mandatory |
| W2 | [CRA-006](../docs/issues/CRA-006.md) | Deterministic PoCD | Implement compatibility, time, quantity and an allocation witness; typed errors. | Mandatory |
| W2 | [CRA-007](../docs/issues/CRA-007.md) | Allocation | Bounded exact enumeration and maximum flow for divisible homogeneous demand; explicit limits. | Mandatory |
| W2 | [CRA-008](../docs/issues/CRA-008.md) | Economic optimization | Minimum feasible price, integer costs, budget and stable tie-breaking; optional penalties. | Mandatory |
| W2 | [CRA-009](../docs/issues/CRA-009.md) | Atomic escrow | Test SAC asset; reservation with atomic transfer; budget per buyer/perimeter; refund; migrate the W1 environment through a new deployment if needed. | Mandatory |
| W2 | [CRA-010](../docs/issues/CRA-010.md) | PCCC and concurrency | On-chain revalidation, versions, idempotency, optional bounded batch, two real buyers. | Mandatory |
| W2 | [CRA-011](../docs/issues/CRA-011.md) | W2 gate | Adversarial and model-based tests; budget and atomicity; chapter review. | Mandatory |
| W3 | [CRA-012](../docs/issues/CRA-012.md) | Backend API | Axum service with a SQLite projection; endpoints, validation, indexing and reconciliation. | Mandatory |
| W3 | [CRA-013](../docs/issues/CRA-013.md) | Agent tools | Pydantic schemas, deterministic executor, permissions, isolated signer and budget. | Mandatory |
| W3 | [CRA-014](../docs/issues/CRA-014.md) | Autonomous planner | Interpret the goal as a structured intent; swappable LLM and a deterministic reference planner. | Mandatory |
| W3 | [CRA-015](../docs/issues/CRA-015.md) | Economic execution | Integrate discovery, PoCD, optimization, reservation and tracking. | Mandatory |
| W3 | [CRA-016](../docs/issues/CRA-016.md) | Real inference | Local CPU gateway or API; separate synthetic adapter; idempotent execution and metering. | Mandatory |
| W3 | [CRA-017](../docs/issues/CRA-017.md) | Receipts and settlement | Ed25519 signatures, domain separation, sequencing, buyer acceptance, partial consumption, refund and timeout. | Mandatory |
| W3 | [CRA-018](../docs/issues/CRA-018.md) | W3 gate | Real end-to-end cycle; chapter review. | Mandatory |
| W4 | [CRA-019](../docs/issues/CRA-019.md) | Recovery | Replan after a confirmed rejection; limits on attempts, time and budget; reconciliation. | Mandatory |
| W4 | [CRA-020](../docs/issues/CRA-020.md) | Dashboard | React/Vite: market, capacity, rights, escrow, transactions. | Mandatory |
| W4 | [CRA-021](../docs/issues/CRA-021.md) | PoCD visualization | Explain rejection, selection, evidence and recovery; concurrency panel. | Mandatory |
| W4 | [CRA-022](../docs/issues/CRA-022.md) | End-to-end validation | Run D1–D6; adversarial tests, TTL/restore, benchmarks, comparison with a baseline. | Mandatory |
| W4 | [CRA-023](../docs/issues/CRA-023.md) | Experimental Privacy-Preserving Feasibility | EXPERIMENTAL — NON_BLOCKING. Undertaken only if mandatory work is on track and the item is approved; otherwise deferred with a documented rationale. Not a mandatory MVP deliverable, and no production-ready verification is promised. | Experimental — non-blocking (outside the critical path) |
| W4 | [CRA-024](../docs/issues/CRA-024.md) | Documentation and release candidate | Reproducible guide, security, limitations, release candidate, secret audit and IP boundary. | Mandatory |
| W4 | [CRA-025](../docs/issues/CRA-025.md) | Release and final review | Demo, video, final package, authorized tag, Chapter Lead feedback. | Mandatory |

## Out of scope
Transferable rights, derivatives, decentralized arbitration, TEE, FHE, a full marketplace, mainnet deployment, real funds and external GPU guarantees.

## Evidence expectations
Each deliverable is accepted against [ACCEPTANCE_MATRIX.md](ACCEPTANCE_MATRIX.md) with evidence traceable to a public commit and public CI runs. Testnet deliverables require confirmed transaction hashes.
