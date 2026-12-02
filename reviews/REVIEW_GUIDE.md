# Review guide (for evaluators)

This guide explains how to check what this repository claims, using standard tools only.

## 1. Read the status first
- [STATUS.md](STATUS.md) gives the overall state, and [ACCEPTANCE_MATRIX.md](ACCEPTANCE_MATRIX.md) lists every issue with its criterion and status.
- Each week (`W1`…`W4`) has a `README.md` with a summary in English and Spanish, plus deliverables, report, demo, Testnet transactions and feedback.
- Status vocabulary: *Not started* → *In progress* → *Ready for review* → *Technically accepted* (human technical ratification) → *Done* (administrative closure recorded). Chapter Review and SDF status are tracked separately and are never inferred from CI.

## 2. Functional completeness
This repository is the complete open-source MVP, not a demonstration of private code. Every mandatory capability counts as delivered only when it is **implemented here** and **validated by public CI** (see the public implementation and validation columns in [ACCEPTANCE_MATRIX.md](ACCEPTANCE_MATRIX.md)). The final demonstration must be reproducible from a clean checkout of this repository, without access to any other repository or private service. Inference providers and Testnet accounts need credentials that you supply yourself.

## 3. Check commits and CI
- Public claims cite a full commit SHA in this repository and GitHub Actions run IDs. Open each run and confirm three things: its head commit equals the cited commit, its conclusion is `success`, and the expected steps ran. Queued, skipped, cancelled or incomplete runs do not count.
- Claims labelled **internal engineering evidence** come from the separately maintained engineering repository. They cannot be checked here. Treat them as statements, and reproduce the result instead (section 4).
- Machine-readable references are in `reviews/W*/manifest.json`.

## 4. Reproduce locally
Follow [docs/development/setup.md](../docs/development/setup.md), then:
```bash
cargo test --locked
cargo clean && stellar contract build --locked
sha256sum target/wasm32v1-none/release/toolchain_probe.wasm
# expected ac209a2f5f99a2e9667f55df78d2460e0f4fcb4bf2e8bcb1ea3759b0cc5b887a
```
Independent reproduction is welcome. Please report your environment (OS, `rustc -Vv`, `stellar version`) and the hash you got, whether or not it matches.

## 5. Validate the evidence
```bash
python3 -I scripts/validate_milestone_evidence.py
python3 scripts/check_plan.py
```

## 6. Testnet claims
Only confirmed transactions count; simulations do not. Each week's `transactions.md` will list contract IDs and transaction hashes once they exist. Verify them on a Stellar Testnet explorer or through RPC `getTransaction`. So far only the pre-award infrastructure baseline exists: the non-production toolchain probe ([W1/transactions.md](W1/transactions.md)). No protocol contract is deployed.

## 7. Known boundaries
- The toolchain probe is a compatibility fixture, not protocol functionality.
- Invariants INV-01…INV-22 are not yet implemented or tested.
- Capacity declared by a provider, signed evidence and independently verified capacity are different trust levels. The system does not establish that external compute physically exists.

## 8. Feedback
The maintainer records Chapter feedback in `W*/feedback.md`, with the date and source, and only with the reviewer's permission. Automated workflows never record acceptance.
