# ArNS, ArFS, and the ar.io Protocol

These systems have related names but different state models. Verify current protocol and SDK versions before using any method, network address, price, or unit.

## ArNS naming

ArNS names and undernames resolve through registry/ANT records to content identifiers. Distinguish name ownership, ANT ownership, controllers, delegated record owners, and the signer performing a record update. A record update can affect production resolution and may transfer or relinquish permissions if ownership fields are omitted or changed. Check the live record, signer authority, TTL, and rollback target before making a change. Query current pricing; do not hard-code fee formulas.

## ArFS file-system model

ArFS supplies a logical drive/folder/file model on immutable storage. Metadata changes are new transactions associated with existing entity identifiers; file-content changes also require new data. Clients rebuild current state from indexed history, so pagination, ownership filtering, ordering, hidden/deleted flags, snapshots, and indexing completeness matter. Private drives require client-side encryption and careful key management; public tags and identifiers may still leak metadata. See [private drives and encryption](private-drives-and-encryption.md).

Treat protocol versions and private-drive upgrades as migrations. Preserve the existing drive identity and signing model, inspect old entities and client support, and test recovery before writing new metadata.

## ar.io protocol and SDK

The current source material describes `@ar.io/sdk` and ARIO/ANT operations on Solana, while older examples still refer to an AO-era backend. Do not mix protocol generations. Inspect installed `@ar.io/sdk` types, configured RPC/program IDs, signer, network, and the live docs before issuing calls.

Reads and writes are different: a read-only client does not authorize state changes. Record updates, purchases, staking, transfers, withdrawals, and gateway membership actions are signed operations with potential cost or durable impact. Confirm exact wallet, network, amount, target record, and current rules before acting.

## Do not assume

- A 43-character identifier is always an Arweave transaction ID; Solana pubkeys, EVM addresses, process IDs, and ANTs have different meanings.
- AO-era ArNS APIs remain valid for Solana-backed ar.io.
- A friendly name proves that its current record points to the expected deploy.
- A private drive hides all metadata or identifiers.
