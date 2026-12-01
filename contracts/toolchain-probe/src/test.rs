extern crate std;

use super::*;
use soroban_sdk::testutils::storage::Persistent as _;
use soroban_sdk::testutils::{Address as _, Ledger as _};
use soroban_sdk::token::{StellarAssetClient, TokenClient};

#[test]
fn auth_required_positive() {
    let env = Env::default();
    env.mock_all_auths();
    let id = env.register(ToolchainProbe, ());
    let c = ToolchainProbeClient::new(&env, &id);
    let who = Address::generate(&env);
    c.put(&who, &7, &100, &1_000);
    // `env.auths()` refleja solo la última invocación: comprobar antes de otra llamada.
    let auths = env.auths();
    assert_eq!(auths.len(), 1);
    assert_eq!(auths[0].0, who);
    assert_eq!(c.get(&who), Some(7));
}

#[test]
fn auth_required_negative() {
    let env = Env::default();
    let id = env.register(ToolchainProbe, ());
    let c = ToolchainProbeClient::new(&env, &id);
    let who = Address::generate(&env);
    // Sin mock de auth la invocación debe fallar y no escribir estado.
    assert!(c.try_put(&who, &7, &100, &1_000).is_err());
    assert_eq!(c.get(&who), None);
}

#[test]
fn persistent_ttl_extension() {
    let env = Env::default();
    env.mock_all_auths();
    let id = env.register(ToolchainProbe, ());
    let c = ToolchainProbeClient::new(&env, &id);
    let who = Address::generate(&env);
    let ttl_of = |w: &Address| {
        env.as_contract(&id, || {
            env.storage().persistent().get_ttl(&(KEY, w.clone()))
        })
    };
    // Umbral bajo: el TTL inicial (mínimo de red en testutils) ya supera el umbral -> no extiende.
    c.put(&who, &1, &100, &5_000);
    let initial = ttl_of(&who);
    assert!(initial < 5_000 && initial > 100, "ttl inicial = {initial}");
    // Umbral >= TTL actual: extiende exactamente hasta `extend_to`.
    c.put(&who, &1, &5_000, &5_000);
    let ttl = ttl_of(&who);
    assert_eq!(ttl, 5_000);
    // Avanzar ledgers reduce el TTL restante: TTL y vencimiento económico son cosas distintas.
    env.ledger().with_mut(|l| l.sequence_number += 1_000);
    assert_eq!(ttl_of(&who), 4_000);
}

#[test]
fn stellar_asset_contract_local() {
    let env = Env::default();
    env.mock_all_auths();
    let issuer = Address::generate(&env);
    let sac = env.register_stellar_asset_contract_v2(issuer);
    let admin = StellarAssetClient::new(&env, &sac.address());
    let token = TokenClient::new(&env, &sac.address());
    let a = Address::generate(&env);
    let b = Address::generate(&env);
    admin.mint(&a, &1_000);
    token.transfer(&a, &b, &300);
    assert_eq!(token.balance(&a), 700);
    assert_eq!(token.balance(&b), 300);
    // Transferencia por encima del saldo falla.
    assert!(token.try_transfer(&a, &b, &10_000).is_err());
    assert_eq!(token.balance(&a), 700);
}
