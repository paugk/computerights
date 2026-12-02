# Pre-award baseline

**Status:** PRE_AWARD. No funding agreement exists. This is **not** the funded-start baseline.

## What existed before any agreement
All of this was developed in the separately maintained engineering repository and then curated into this distribution. It is **internal engineering evidence** ([W1/CRA-000.md](W1/CRA-000.md)):
- planning: 26 issues, 4 milestones, 22 invariants
- a pinned Rust/Soroban toolchain (Rust 1.100.1, soroban-sdk 30.0.0, Stellar CLI 30.0.1, Protocol 30, `wasm32v1-none`) and a Cargo workspace
- a non-production toolchain probe whose WASM SHA-256 is `ac209a2f5f99a2e9667f55df78d2460e0f4fcb4bf2e8bcb1ea3759b0cc5b887a`
- CI workflows, together with validation scripts and their tests
- this Review Hub and the candidate licensing policy

No protocol functionality is part of this baseline.

## Public reference
- **First public commit (pre-award reference):** `e2ab0e978eb32a588688e73a90336894962864bf`, the independent root of this repository. Public CI passed on it ([W1 summary](W1/README.md), [CRA-000](W1/CRA-000.md)).
- **Later pre-award commits** revise documentation and record the Testnet baseline below. All of them are pre-award work.

## Stellar Testnet infrastructure baseline (pre-award, 2026-12-02)
The toolchain probe was built from public commit `f360b6fc9fdbc9abd6b1fcde158a99d16c5dff7c` with the pinned toolchain. Its WASM SHA-256 is `ac209a2f5f99a2e9667f55df78d2460e0f4fcb4bf2e8bcb1ea3759b0cc5b887a`. It was then deployed to Stellar Testnet and invoked:

| Item | Value |
|---|---|
| Contract ID | [`CDGIBML6X77GVYIHSLZKPL7UVM6N3YQXT6FSX3N7K2DD7JAG5T7OSLB3`](https://stellar.expert/explorer/testnet/contract/CDGIBML6X77GVYIHSLZKPL7UVM6N3YQXT6FSX3N7K2DD7JAG5T7OSLB3) |
| Upload transaction | [`1d86e07fabb718d4be8fa0723cee09ff14229c442521c7e7f38642e04e323b12`](https://stellar.expert/explorer/testnet/tx/1d86e07fabb718d4be8fa0723cee09ff14229c442521c7e7f38642e04e323b12) |
| Deployment transaction | [`8158523d9bb8f36fc91edda45e3f7189d370eb1ea9fb2067c23972912120e257`](https://stellar.expert/explorer/testnet/tx/8158523d9bb8f36fc91edda45e3f7189d370eb1ea9fb2067c23972912120e257) |
| Invocation transaction (`put`) | [`3232aec79fc852cf1de4985154c2eb88caee35e204a3da09efc070d9c4df8f63`](https://stellar.expert/explorer/testnet/tx/3232aec79fc852cf1de4985154c2eb88caee35e204a3da09efc070d9c4df8f63) |

This is a **preliminary infrastructure validation contract, not a functional economic contract**. It shows that the toolchain, build, deployment and invocation path works on Testnet. It does not implement ComputeRegistry, CommitmentManager, PoCD or PCCC, and it is not a deliverable of any funded sprint issue. Full details and verification commands: [W1/transactions.md](W1/transactions.md).

## Rule for the funded start
If an InstaAward agreement is executed:
1. Create a **separate baseline commit** at the funded start that marks all prior work as pre-award. Set `planning/state.json` `funded_baseline_commit` to that commit and update `award_status`.
2. Work up to that baseline stays `PRE_AWARD` in the weekly manifests. Funded deliverables may cite only later commits. `scripts/validate_milestone_evidence.py` enforces this using Git ancestry.
3. Do not claim that funding covers work done before the agreement unless the agreement says so.
