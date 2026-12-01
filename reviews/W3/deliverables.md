# W3 deliverables

| Issue | Deliverable | Acceptance criteria | Kind | Status | Testnet |
|---|---|---|---|---|---|
| [CRA-012](../../docs/issues/CRA-012.md) | API service with OpenAPI description. | A reservation cycle via the API without an LLM; RPC state is authoritative; authentication on monetary routes. | Mandatory | Not started | No |
| [CRA-013](../../docs/issues/CRA-013.md) | Agent tool layer and policy executor. | An out-of-policy tool call is rejected; keys stay out of the LLM's reach. | Mandatory | Not started | No |
| [CRA-014](../../docs/issues/CRA-014.md) | Planner with schema-validated output and fallback. | Validated intent; malformed output never triggers payments; defined fallback. | Mandatory | Not started | No |
| [CRA-015](../../docs/issues/CRA-015.md) | Agent procurement flow. | The cheapest valid offer is acquired; an uncertain state blocks new obligations until reconciled. | Mandatory | Not started | Yes |
| [CRA-016](../../docs/issues/CRA-016.md) | Inference adapter(s) with metering. | A real response linked to a right; gateway quota is never presented as a cloud reservation. | Mandatory | Not started | No |
| [CRA-017](../../docs/issues/CRA-017.md) | Receipt verification and settlement. | Forged signatures and replays rejected; single payment; escrow conserved; consumed capacity is not released. | Mandatory | Not started | Yes |
| [CRA-018](../../docs/issues/CRA-018.md) | W3 review package. | Reservation, real execution and settlement are verifiable; failed cases documented. | Mandatory | Not started | Yes |
