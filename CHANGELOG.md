# Changelog

All notable changes to this public distribution are listed here. This distribution is curated from an independently maintained engineering project. Entries describe what is distributed here, not the internal development history.

## [Unreleased] — initial public distribution (pending authorization)
### Added
- Pinned Rust/Soroban toolchain (Rust 1.100.1, `wasm32v1-none`, soroban-sdk 30.0.0, Stellar CLI 30.0.1) and a Cargo workspace.
- Toolchain probe contract: a non-production compatibility fixture, not part of the protocol.
- CI workflows: Rust/Soroban build and tests; planning consistency with secret scanning; milestone evidence validation.
- Planning, repository-hygiene, lint-policy, documentation-link and milestone-evidence validation scripts, with tests.
- Development Review Hub (W1–W4), public roadmap, 26 issue descriptions, normative invariants list.
- Apache License 2.0 for first-party files.

### Not included
- Protocol implementation: rights model, PoCD, PCCC, contracts, escrow, agent, adapters, API and dashboard. All are planned.
