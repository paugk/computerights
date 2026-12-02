# W1 Stellar Testnet evidence

**Pre-award infrastructure baseline (2026-12-02).** The contract below is the non-production [toolchain probe](../../contracts/toolchain-probe/README.md): a **preliminary infrastructure validation contract, not a functional economic contract**. It is not ComputeRegistry, CommitmentManager, PoCD or PCCC, holds no funds and no economic state, and is not a deliverable of any CRA issue. No protocol contract is deployed yet.

Only confirmed transactions are listed. Each was checked with RPC `getTransaction` (status `SUCCESS`) and Horizon (`successful: true`).

## Contract
| Item | Value |
|---|---|
| Network | Stellar Testnet (`Test SDF Network ; September 2015`) |
| Contract ID | [`CDGIBML6X77GVYIHSLZKPL7UVM6N3YQXT6FSX3N7K2DD7JAG5T7OSLB3`](https://stellar.expert/explorer/testnet/contract/CDGIBML6X77GVYIHSLZKPL7UVM6N3YQXT6FSX3N7K2DD7JAG5T7OSLB3) |
| WASM SHA-256 (on-chain code hash) | `ac209a2f5f99a2e9667f55df78d2460e0f4fcb4bf2e8bcb1ea3759b0cc5b887a` (1080 bytes) |
| Built from public commit | `f360b6fc9fdbc9abd6b1fcde158a99d16c5dff7c` |
| Deployer (Testnet-only account) | [`GBBLJQRJQKS5MRPTDXFLYMGFL5KSWM5UDIYLMIFSJT6GUFEQW4II7FQO`](https://stellar.expert/explorer/testnet/account/GBBLJQRJQKS5MRPTDXFLYMGFL5KSWM5UDIYLMIFSJT6GUFEQW4II7FQO) |
| Stellar Lab | [contract view](https://lab.stellar.org/r/testnet/contract/CDGIBML6X77GVYIHSLZKPL7UVM6N3YQXT6FSX3N7K2DD7JAG5T7OSLB3) |

## Transactions
| Step | Transaction hash | Ledger | Closed (UTC) | What it does |
|---|---|---|---|---|
| upload_wasm | [`1d86e07fabb718d4be8fa0723cee09ff14229c442521c7e7f38642e04e323b12`](https://stellar.expert/explorer/testnet/tx/1d86e07fabb718d4be8fa0723cee09ff14229c442521c7e7f38642e04e323b12) | 6038775 | 2026-12-02T13:18:41Z | Upload of the probe WASM (installs code with hash ac209a2f…887a) |
| deploy | [`8158523d9bb8f36fc91edda45e3f7189d370eb1ea9fb2067c23972912120e257`](https://stellar.expert/explorer/testnet/tx/8158523d9bb8f36fc91edda45e3f7189d370eb1ea9fb2067c23972912120e257) | 6038776 | 2026-12-02T13:18:46Z | Creation of the contract instance from the uploaded WASM hash |
| invoke | [`3232aec79fc852cf1de4985154c2eb88caee35e204a3da09efc070d9c4df8f63`](https://stellar.expert/explorer/testnet/tx/3232aec79fc852cf1de4985154c2eb88caee35e204a3da09efc070d9c4df8f63) | 6038778 | 2026-12-02T13:18:56Z | put(who=deployer, value=42, threshold=100, extend_to=100000): require_auth, persistent storage write and TTL extension |

Read-back: `get(who=deployer) returned 42 (RPC simulation, read-only; not a transaction)`.

## Verify
```bash
# 1. Rebuild the WASM from this repository and compare the hash
stellar contract build --locked
sha256sum target/wasm32v1-none/release/toolchain_probe.wasm
# 2. Fetch the deployed code and compare the hash
stellar contract fetch --id CDGIBML6X77GVYIHSLZKPL7UVM6N3YQXT6FSX3N7K2DD7JAG5T7OSLB3 --network testnet -o deployed.wasm
sha256sum deployed.wasm
# 3. Check each transaction (expect "status": "SUCCESS")
curl -s https://soroban-testnet.stellar.org -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"getTransaction","params":{"hash":"3232aec79fc852cf1de4985154c2eb88caee35e204a3da09efc070d9c4df8f63"}}'
# 4. Read the stored value (read-only simulation)
stellar contract invoke --id CDGIBML6X77GVYIHSLZKPL7UVM6N3YQXT6FSX3N7K2DD7JAG5T7OSLB3 --network testnet --source-account <your-testnet-identity> --send=no -- get --who GBBLJQRJQKS5MRPTDXFLYMGFL5KSWM5UDIYLMIFSJT6GUFEQW4II7FQO   # 42
```
To repeat the deployment with your own Testnet account, follow [developer setup](../../docs/development/setup.md) §7.
