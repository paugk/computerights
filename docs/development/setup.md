# Developer setup

These procedures were run and verified on Ubuntu x86_64, and in GitHub Actions on `ubuntu-24.04`. Anything not verified is marked as such.

## 1. Prerequisites
| Tool | Version | Status |
|---|---|---|
| Git | any recent | required |
| rustup | any recent | required; installs the pinned toolchain |
| Rust toolchain | **1.100.1**, pinned in [`rust-toolchain.toml`](../../rust-toolchain.toml) with target `wasm32v1-none`, `rustfmt`, `clippy` | installed automatically by rustup |
| Stellar CLI | **30.0.1** | required for contract builds |
| Python 3 | 3.11+ (standard library only) | required for planning and repository checks |

Docker, Node.js and a GPU are **not** required for the current baseline.

## 2. Install the pinned Rust toolchain
```bash
rustup toolchain install
rustup show active-toolchain   # expect 1.100.1-<host>
rustc -Vv                      # expect rustc 1.100.1 (20ddd0171 2026-11-25)
```

## 3. Install and verify Stellar CLI 30.0.1 (Linux x86_64, same as CI)
```bash
V=30.0.1
f="stellar-cli-${V}-x86_64-unknown-linux-gnu.tar.gz"
curl -fsSLo "$f" "https://github.com/stellar/stellar-cli/releases/download/v${V}/$f"
echo "48c70074020e09af0a3ebbd2bf62d53c9aec47935e49a112d3cd90fb4e37658f  $f" | sha256sum -c -
mkdir -p "$HOME/.local/bin" && tar -xzf "$f" -C "$HOME/.local/bin" stellar
stellar version   # expect stellar 30.0.1
```
On other platforms, follow the official Stellar CLI installation documentation and pin version 30.0.1. This is not verified for this project.

## 4. Build, format, lint and test (Rust)
```bash
cargo fetch --locked
cargo fmt --all -- --check
cargo clippy --locked --all-targets -- -D warnings
cargo test --locked                                # 4 toolchain-probe tests
```

## 5. Build the toolchain-probe WASM and check its hash
```bash
cargo clean
stellar contract build --locked
sha256sum target/wasm32v1-none/release/toolchain_probe.wasm
# expected with Rust 1.100.1, Stellar CLI 30.0.1 and soroban-sdk 30.0.0:
# ac209a2f5f99a2e9667f55df78d2460e0f4fcb4bf2e8bcb1ea3759b0cc5b887a  (1080 bytes)
```
The CI workflow prints the same hash. If you get a different hash, report it as a finding. The probe is a **non-production compatibility fixture**, not a protocol contract ([README](../../contracts/toolchain-probe/README.md)).

## 6. Planning and repository checks (Python, standard library)
```bash
python3 scripts/check_plan.py
python3 -I scripts/check_lint_policy.py
python3 -I scripts/check_repo_hygiene.py --include-untracked
python3 -I scripts/validate_milestone_evidence.py
python3 -I scripts/check_doc_links.py
python3 -I -m unittest discover -s tests/scripts -v
```
`validate_milestone_evidence.py` uses Git to check that cited commits exist. In a shallow clone, pass `--no-git` or fetch the full history.

## 7. Not yet available
There are no commands yet for the protocol contracts, Testnet deployment, the API, the agent, the inference adapters or the dashboard. They will be documented with the issues that implement them ([roadmap](../../reviews/README.md)).
