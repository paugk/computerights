# W1 deliverables

| Issue | Deliverable | Acceptance criteria | Kind | Status | Testnet |
|---|---|---|---|---|---|
| [CRA-000](../../docs/issues/CRA-000.md) | Pinned Rust/Soroban toolchain, Cargo workspace with a non-production toolchain probe contract, CI workflows, planning and repository-hygiene checks. | Reproducible build and checks; compatibility matrix backed by sources; reviewed baseline; no secrets. | Mandatory | Done | No |
| [CRA-001](../../docs/issues/CRA-001.md) | Specification and a reference model with valid and invalid test vectors. | Valid and invalid vectors; the reference model conserves capacity and rejects illegal transitions. | Mandatory | Not started | No |
| [CRA-002](../../docs/issues/CRA-002.md) | ComputeRegistry contract (WASM) with tests. | An authorized provider publishes; a third party cannot modify; active capacity is immutable; a domain collision is rejected. | Mandatory | Not started | No |
| [CRA-003](../../docs/issues/CRA-003.md) | CommitmentManager contract and reference model. | With 100 units: 70 accepted, a second 70 rejected; cancellation releases only the unexecuted balance; the no-payment test mode is clearly marked. | Mandatory | Not started | No |
| [CRA-004](../../docs/issues/CRA-004.md) | Testnet deployment manifest and RPC client. | A reservation and a rejection verifiable on Testnet; a simulation is never reported as a confirmed transaction. | Mandatory | Not started | Yes |
| [CRA-005](../../docs/issues/CRA-005.md) | W1 review package. | Evidence traceable to a commit SHA; explicit risks and open items; human technical approval before W2. | Mandatory | Not started | No |
