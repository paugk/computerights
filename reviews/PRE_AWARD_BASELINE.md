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
The first public commit of this repository will be the public pre-award reference. It is recorded here after publication.

## Rule for the funded start
If an InstaAward agreement is executed:
1. Create a **separate baseline commit** at the funded start that marks all prior work as pre-award. Set `planning/state.json` `funded_baseline_commit` to that commit and update `award_status`.
2. Work up to that baseline stays `PRE_AWARD` in the weekly manifests. Funded deliverables may cite only later commits. `scripts/validate_milestone_evidence.py` enforces this using Git ancestry.
3. Do not claim that funding covers work done before the agreement unless the agreement says so.
