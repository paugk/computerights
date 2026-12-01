# W2 deliverables

| Issue | Deliverable | Acceptance criteria | Kind | Status | Testnet |
|---|---|---|---|---|---|
| [CRA-006](../../docs/issues/CRA-006.md) | Deterministic coverage checker with typed errors. | Sufficient aggregate capacity with an incompatible profile is rejected; a tampered witness is rejected. | Mandatory | Not started | No |
| [CRA-007](../../docs/issues/CRA-007.md) | Allocation engine with documented limits. | Matches an exhaustive oracle; deterministic results; an indivisible inference is never split. | Mandatory | Not started | No |
| [CRA-008](../../docs/issues/CRA-008.md) | Cost-minimizing procurement selection. | Matches the oracle on bounded instances; overflow rejected; timeout distinguished from infeasibility. | Mandatory | Not started | No |
| [CRA-009](../../docs/issues/CRA-009.md) | Escrow-enabled reservation flow on Testnet. | A failed transfer reverts capacity; balances and liabilities reconcile; the W1 no-payment mode is disabled in the W2 deployment. | Mandatory | Not started | Yes |
| [CRA-010](../../docs/issues/CRA-010.md) | Concurrency-safe reservation with idempotent requests. | Only one of two incompatible reservations is confirmed; a repeated request_id does not duplicate; batch rolls back if implemented. | Mandatory | Not started | Yes |
| [CRA-011](../../docs/issues/CRA-011.md) | W2 review package. | No known invariant violations; real conflict evidence; human approval of the next phase. | Mandatory | Not started | No |
