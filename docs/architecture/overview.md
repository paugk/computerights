# Architecture overview

This is the **proposed** architecture of the MVP. Apart from the toolchain probe, no component described here is implemented yet. Each section names the issue that will implement and specify it.

## 1. System layers
| # | Layer | Responsibility | Planned location | Status |
|---|---|---|---|---|
| 1 | Computational rights model | Resource profiles, capacity buckets, rights, identifiers, units, rounding and time rules | `crates/`, `specs/` | Not started (CRA-001) |
| 2 | Feasibility and procurement engine | Bounded coverage checks (PoCD), allocation, cost-minimizing selection under a budget | `crates/` | Not started (CRA-006…008) |
| 3 | Stellar/Soroban commitment layer | ComputeRegistry, CommitmentManager, capacity admission control (PCCC), escrow, settlement | `contracts/` | Not started (CRA-002…004, 009–010, 017) |
| 4 | Agent execution layer | A planner turns a goal into a structured intent; a deterministic policy executor holds keys and enforces limits | `agent/`, `services/` | Not started (CRA-012…015, 019) |
| 5 | Provider and evidence layer | Synthetic, local and external inference adapters; signed usage receipts | `adapters/` | Not started (CRA-016…017) |

**PoCD — Proof of Computational Deliverability.** A bounded, deterministic feasibility check: it establishes that a demand is covered by registered capacity (*computational coverage*), taking into account resource compatibility, time windows, budget limits and the protocol's assumptions, and it produces an allocation witness. Feasibility is relative to the capacity providers declare. PoCD does not verify physical resources and does not guarantee future execution.

## 2. Stellar integration
- **Soroban contracts.** ComputeRegistry records authorized providers, their resource profiles, declared capacity and offers. CommitmentManager records reservations (rights), admits or rejects them against capacity, holds escrow and settles.
- **Stellar Asset Contract (SAC).** Payments use a Testnet SAC asset. A reservation transfers the payment into escrow in the **same transaction** that admits it, so a rejected reservation has no economic effect.
- **Authorization.** Providers authorize changes to their own registry entries, and buyers authorize their reservations (`require_auth`).
- **Storage.** Economic state lives in persistent storage, with explicit TTL extension. Economic expiry is separate from storage TTL.
- **RPC.** Off-chain components simulate, submit and then confirm each transaction. A simulation is never treated as a confirmed result. If the outcome of a submission is unknown, the system reconciles before trying any new payment.
- **Network.** Testnet only. No mainnet and no real funds.

## 3. Basic computational rights
- A **resource profile** describes what is sold: the unit (output tokens for the demo), model family and revision, input/output modality, context limit, latency class and metering method.
- A **capacity bucket** is the capacity a provider declares for one profile over one time window `[start, end)` within a declared domain. Windows in the same domain must not overlap.
- A **right** is a buyer's reservation of a quantity from a bucket at a price snapshot, valid until an expiry. It moves through a lifecycle: `RESERVED → EXECUTING → DELIVERED → SETTLED`, or `CANCELLED` / `EXPIRED` before execution. How disputes and timeouts after delivery are resolved will be specified in CRA-001 and CRA-017.
- All quantities are unsigned integers and amounts are integers in the asset's smallest unit. Conversions are checked, and no floating point is used.

## 4. Basic capacity admission
Each bucket keeps `K = C + H + F`:
- K: declared capacity, fixed once the bucket is active
- C: consumed
- H: held by pending rights
- F: free

| Operation | Rule |
|---|---|
| Reserve `q` | Admitted only if `q ≤ F`; H increases by `q` |
| Consume `d` | Moves `d` from H to C; never more than the right's remaining quantity |
| Cancel before execution | Releases the unconsumed H back to F |
| Within the window | Consumed capacity never returns to F |

The contract revalidates every reservation against the bucket's current **version**. A request built on a stale view is rejected. A repeated request identifier with the same payload returns the existing result and has no new effect. As a result, two buyers who both see 100 free units and each request 70 cannot both be admitted. The invariants are listed in [specs/invariants.md](../../specs/invariants.md).

## 5. Procurement and settlement flow
1. **Discover.** The agent reads active offers from the registry.
2. **Check feasibility.** Off-chain, the engine checks profile, window, quantity and budget compatibility, and selects the cheapest feasible offer(s) within explicit search limits.
3. **Reserve.** The policy executor, not the LLM, signs a reservation with the expected versions and a maximum payment. The contract revalidates the request and escrows the payment atomically.
4. **Execute.** The provider adapter runs real inference against the right and records the consumed units.
5. **Receipt.** The provider signs a usage receipt bound to the right, the execution, a sequence number and the network and contract.
6. **Settle.** The buyer accepts. The contract pays the provider for the accepted consumption and refunds the remainder to the buyer (escrowed = paid + refunded). Each right settles only once.
7. **Recover.** After a confirmed rejection the agent replans. After an uncertain result it reconciles first.

## 6. Trust boundaries
- Stellar is authoritative for offers, accounted capacity, rights and funds. Off-chain components propose; contracts decide.
- The LLM never holds keys and cannot change policy. Every mutation goes through the deterministic policy executor, which enforces allowlists and budget limits.
- Capacity declared by a provider, signed evidence and independently verified capacity remain distinguishable. A signature proves **who** attests something, not that it is physically true.
- The off-chain index and dashboard are read-only projections. They never authorize payments.

## 7. Initial MVP limitations
- It does not verify physical compute capacity or global provider solvency. A provider can still sell capacity outside the system.
- A signed receipt does not prove that a computation was performed correctly. Buyer acceptance is the settlement gate.
- There is no decentralized arbitration and no guaranteed payment to providers against a dishonest buyer.
- Batch reservations are optional (up to four allocations) and depend on measured limits.
- It runs on Testnet only, with no audit.
- Privacy-preserving verification is an experimental, non-blocking feasibility study (CRA-023), not an MVP feature.

## Related documents
- [Normative invariants](../../specs/invariants.md)
- [Developer setup](../development/setup.md)
- [Roadmap and Review Hub](../../reviews/README.md)
