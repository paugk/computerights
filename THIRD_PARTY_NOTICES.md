# Third-party notices

This repository does **not** include third-party source code or binaries. The components below are fetched by the build or by CI from their original sources and are governed by their own licenses. The Apache-2.0 license of this repository ([LICENSE](LICENSE)) does not relicense them.

## Rust crates (resolved through `Cargo.lock`, fetched by Cargo)
| Component | Version | License (as declared in crate metadata) |
|---|---|---|
| soroban-sdk and related `soroban-*` crates | 30.0.x | Apache-2.0 |
| stellar-xdr, stellar-strkey | 30.0.0, 1.0.0 | Apache-2.0 |
| Other transitive crates (about 220) | per `Cargo.lock` | Permissive: MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, Zlib, Unlicense, Unicode-3.0, or dual/multi-licensed combinations of these |

To list every crate and its declared license: `cargo metadata --locked --format-version 1`. Compiled WASM produced by `stellar contract build` includes code from these crates. Anyone who redistributes such a build must comply with their licenses (for example, Apache-2.0 notice requirements).

## Tools used by CI (downloaded at run time, not redistributed)
| Tool | Version | License |
|---|---|---|
| actions/checkout | v7.0.1 (pinned by commit SHA) | MIT |
| Stellar CLI | 30.0.1 (checksum-verified release tarball) | Apache-2.0 |
| Gitleaks | 8.30.1 (checksum-verified release tarball) | MIT |
| Rust toolchain (rustup) | 1.100.1 | MIT / Apache-2.0 |

## Standards and names
"Stellar" and "Soroban" are names of the Stellar Development Foundation's network and platform. They are used only to describe compatibility, and no endorsement is implied.
