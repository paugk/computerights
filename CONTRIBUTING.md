# Contributing

Issues and pull requests are welcome. Development follows the four-week roadmap in [reviews/](reviews/README.md), so maintainers prioritise changes that serve the planned CRA issues. Report security problems privately ([SECURITY.md](SECURITY.md)).

## License of contributions
This project is licensed under [Apache-2.0](LICENSE). Unless you explicitly state otherwise, any contribution you intentionally submit is licensed under Apache-2.0 without additional terms or conditions (Apache-2.0 §5). Submit only work you have the right to license.

## For maintainers
- One issue per change (`CRA-xxx`), on a branch named `feat/CRA-xxx`, with a pull request to `main` that links the issue, tests and evidence.
- Respect issue dependencies and the weekly gates in [reviews/](reviews/README.md).
- All three CI workflows must pass: Rust / Soroban workspace, Planning consistency, Milestone evidence.

## Checks to run before opening a pull request
```bash
cargo fmt --all -- --check
cargo clippy --locked --all-targets -- -D warnings
cargo test --locked
stellar contract build --locked
python3 scripts/check_plan.py
python3 -I scripts/check_lint_policy.py
python3 -I scripts/check_repo_hygiene.py --include-untracked
python3 -I scripts/validate_milestone_evidence.py
python3 -I scripts/check_doc_links.py
python3 -I -m unittest discover -s tests/scripts
```

## Code rules
- Use the pinned toolchain and `Cargo.lock`. No unpinned dependencies and no floating action tags.
- Soroban contracts are `no_std`. No handwritten `unsafe`. Do not add `allow`, `expect` or `warn` on `unsafe_code`, `clippy::float_arithmetic` or `clippy::arithmetic_side_effects` without a documented and approved exemption (`scripts/check_lint_policy.py` enforces this).
- Economic arithmetic must use checked operations and conversions with typed overflow and underflow errors. No floating point. No `wrapping_*` or `saturating_*` in economic paths.

## Evidence rules
- Record exact commands, versions, exit codes and failures, and keep failed logs.
- Never present simulations, mocks or synthetic data as Testnet or real results.
- A passing validator is never Chapter Review acceptance or SDF approval.

## Repository hygiene
Never commit secrets, keys, `.env` files, Stellar CLI identities (`.stellar/`), build output, or local tool configuration. `scripts/check_repo_hygiene.py` enforces this in CI.

## Documentation language
English is the primary language. Each weekly review has a short summary in English and Spanish. Some normative wording is kept in Spanish next to its English translation; where they differ, the Spanish wording governs.
