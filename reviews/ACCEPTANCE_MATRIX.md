# Acceptance matrix

Generated from `planning/issues.json`. Status values: Not started · In progress · Ready for review · Technically accepted · Done. A passing validator is never Chapter or SDF acceptance.

Public implementation and public validation track the **functional completeness** of this open-source distribution: a capability counts as delivered only when it is implemented here and validated by public CI. Results from the separately maintained engineering repository are labelled internal engineering evidence.

| Week | Issue | Acceptance criterion | Status | Public implementation | Public validation | Testnet | Evidence |
|---|---|---|---|---|---|---|---|
| W1 | [CRA-000](../docs/issues/CRA-000.md) | Reproducible build and checks; compatibility matrix backed by sources; reviewed baseline; no secrets. | Done | Publication pending | Pending | No | [internal engineering summary](W1/CRA-000.md) |
| W1 | [CRA-001](../docs/issues/CRA-001.md) | Valid and invalid vectors; the reference model conserves capacity and rejects illegal transitions. | Not started | Planned | Planned | No | — |
| W1 | [CRA-002](../docs/issues/CRA-002.md) | An authorized provider publishes; a third party cannot modify; active capacity is immutable; a domain collision is rejected. | Not started | Planned | Planned | No | — |
| W1 | [CRA-003](../docs/issues/CRA-003.md) | With 100 units: 70 accepted, a second 70 rejected; cancellation releases only the unexecuted balance; the no-payment test mode is clearly marked. | Not started | Planned | Planned | No | — |
| W1 | [CRA-004](../docs/issues/CRA-004.md) | A reservation and a rejection verifiable on Testnet; a simulation is never reported as a confirmed transaction. | Not started | Planned | Planned | Yes | — |
| W1 | [CRA-005](../docs/issues/CRA-005.md) | Evidence traceable to a commit SHA; explicit risks and open items; human technical approval before W2. | Not started | Planned | Planned | No | — |
| W2 | [CRA-006](../docs/issues/CRA-006.md) | Sufficient aggregate capacity with an incompatible profile is rejected; a tampered witness is rejected. | Not started | Planned | Planned | No | — |
| W2 | [CRA-007](../docs/issues/CRA-007.md) | Matches an exhaustive oracle; deterministic results; an indivisible inference is never split. | Not started | Planned | Planned | No | — |
| W2 | [CRA-008](../docs/issues/CRA-008.md) | Matches the oracle on bounded instances; overflow rejected; timeout distinguished from infeasibility. | Not started | Planned | Planned | No | — |
| W2 | [CRA-009](../docs/issues/CRA-009.md) | A failed transfer reverts capacity; balances and liabilities reconcile; the W1 no-payment mode is disabled in the W2 deployment. | Not started | Planned | Planned | Yes | — |
| W2 | [CRA-010](../docs/issues/CRA-010.md) | Only one of two incompatible reservations is confirmed; a repeated request_id does not duplicate; batch rolls back if implemented. | Not started | Planned | Planned | Yes | — |
| W2 | [CRA-011](../docs/issues/CRA-011.md) | No known invariant violations; real conflict evidence; human approval of the next phase. | Not started | Planned | Planned | No | — |
| W3 | [CRA-012](../docs/issues/CRA-012.md) | A reservation cycle via the API without an LLM; RPC state is authoritative; authentication on monetary routes. | Not started | Planned | Planned | No | — |
| W3 | [CRA-013](../docs/issues/CRA-013.md) | An out-of-policy tool call is rejected; keys stay out of the LLM's reach. | Not started | Planned | Planned | No | — |
| W3 | [CRA-014](../docs/issues/CRA-014.md) | Validated intent; malformed output never triggers payments; defined fallback. | Not started | Planned | Planned | No | — |
| W3 | [CRA-015](../docs/issues/CRA-015.md) | The cheapest valid offer is acquired; an uncertain state blocks new obligations until reconciled. | Not started | Planned | Planned | Yes | — |
| W3 | [CRA-016](../docs/issues/CRA-016.md) | A real response linked to a right; gateway quota is never presented as a cloud reservation. | Not started | Planned | Planned | No | — |
| W3 | [CRA-017](../docs/issues/CRA-017.md) | Forged signatures and replays rejected; single payment; escrow conserved; consumed capacity is not released. | Not started | Planned | Planned | Yes | — |
| W3 | [CRA-018](../docs/issues/CRA-018.md) | Reservation, real execution and settlement are verifiable; failed cases documented. | Not started | Planned | Planned | Yes | — |
| W4 | [CRA-019](../docs/issues/CRA-019.md) | A second agent chooses an alternative provider; uncertain payments are not repeated. | Not started | Planned | Planned | Yes | — |
| W4 | [CRA-020](../docs/issues/CRA-020.md) | State reflects the ledger; synthetic/declared/real labels; read-only without secrets. | Not started | Planned | Planned | No | — |
| W4 | [CRA-021](../docs/issues/CRA-021.md) | An evaluator identifies the cause and verifies the transaction. | Not started | Planned | Planned | No | — |
| W4 | [CRA-022](../docs/issues/CRA-022.md) | Complete invariant matrix; zero observed violations; costs and failures reported. | Not started | Planned | Planned | Yes | — |
| W4 | [CRA-023](../docs/issues/CRA-023.md) | Feasibility assessment delivered (or a documented deferral); assumptions, limitations and any measurements stated; no claim of on-chain or production verification unless actually demonstrated. | Not started | Not applicable (experimental) | Planned | No | — |
| W4 | [CRA-024](../docs/issues/CRA-024.md) | Independent reproduction; complete manifest; publication approval pending or explicit. | Not started | Planned | Planned | No | — |
| W4 | [CRA-025](../docs/issues/CRA-025.md) | D1–D6 demonstrated or gaps explicit; agreed scope traced; no SDF approval claimed without evidence. | Not started | Planned | Planned | No | — |
