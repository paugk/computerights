# Development Review Hub

This hub is the evaluator entry point. It holds weekly deliverables, validation results, evidence and reviewer feedback. Each status reflects recorded evidence only. Internal technical gates, Chapter Lead review and SDF decisions are tracked separately, and no automated check records external acceptance.

Funding status: **PRE_AWARD**. Chapter Review: **NOT_STARTED**. SDF: **NOT_CONFIRMED**.

## Start here
| Document | Purpose |
|---|---|
| [STATUS.md](STATUS.md) | Current project and milestone status |
| [REVIEW_GUIDE.md](REVIEW_GUIDE.md) | How to verify commits, CI, hashes and evidence |
| [SOW.md](SOW.md) | Proposed Statement of Work (**DRAFT — PRE_AWARD — NOT APPROVED**) |
| [ACCEPTANCE_MATRIX.md](ACCEPTANCE_MATRIX.md) | Every issue with its acceptance criterion, status and evidence |
| [PRE_AWARD_BASELINE.md](PRE_AWARD_BASELINE.md) | What existed before any funding agreement |

## Milestones
| Week | Theme | Overview | Deliverables | Report | Feedback | Transactions | Demo | Manifest |
|---|---|---|---|---|---|---|---|---|
| W1 | Computational Rights Foundation | [README](W1/README.md) | [deliverables](W1/deliverables.md) | [report](W1/report.md) | [feedback](W1/feedback.md) | [transactions](W1/transactions.md) | [demo](W1/demo.md) | [manifest](W1/manifest.json) |
| W2 | Economic Feasibility and PCCC | [README](W2/README.md) | [deliverables](W2/deliverables.md) | [report](W2/report.md) | [feedback](W2/feedback.md) | [transactions](W2/transactions.md) | [demo](W2/demo.md) | [manifest](W2/manifest.json) |
| W3 | Autonomous Procurement Agent | [README](W3/README.md) | [deliverables](W3/deliverables.md) | [report](W3/report.md) | [feedback](W3/feedback.md) | [transactions](W3/transactions.md) | [demo](W3/demo.md) | [manifest](W3/manifest.json) |
| W4 | Validation and Developer Release | [README](W4/README.md) | [deliverables](W4/deliverables.md) | [report](W4/report.md) | [feedback](W4/feedback.md) | [transactions](W4/transactions.md) | [demo](W4/demo.md) | [manifest](W4/manifest.json) |

## Evidence provenance
- **Public evidence** comes from commits and CI runs in this repository.
- **Internal engineering evidence** comes from the separately maintained engineering repository. It is labelled as such and summarized ([W1/CRA-000.md](W1/CRA-000.md)), and is never presented as public CI.
- Simulated, synthetic or local-only results are never reported as Testnet results.
- CI validates the manifests with `scripts/validate_milestone_evidence.py`. A passing validation is not Chapter Review acceptance or SDF approval.
