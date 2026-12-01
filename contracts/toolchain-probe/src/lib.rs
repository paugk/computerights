//! CRA-000 toolchain probe.
//!
//! Propósito exclusivo: comprobar que el toolchain fijado compila un contrato Soroban
//! a `wasm32v1-none`, que los testutils del SDK funcionan, y que las primitivas que la
//! arquitectura necesita (auth, storage persistent + TTL, SAC) existen en esta versión.
//! No implementa ComputeRegistry ni CommitmentManager y no debe desplegarse como tal.
#![no_std]

use soroban_sdk::{Address, Env, Symbol, contract, contractimpl, symbol_short};

const KEY: Symbol = symbol_short!("probe");

#[contract]
pub struct ToolchainProbe;

#[contractimpl]
impl ToolchainProbe {
    /// Escribe un u64 en storage persistent tras exigir auth de `who` y extiende su TTL.
    pub fn put(env: Env, who: Address, value: u64, threshold: u32, extend_to: u32) {
        who.require_auth();
        env.storage().persistent().set(&(KEY, who.clone()), &value);
        env.storage()
            .persistent()
            .extend_ttl(&(KEY, who), threshold, extend_to);
    }

    pub fn get(env: Env, who: Address) -> Option<u64> {
        env.storage().persistent().get(&(KEY, who))
    }
}

#[cfg(test)]
mod test;
