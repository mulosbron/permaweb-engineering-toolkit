# Arweave Storage and Upload Safety

## Storage model

Arweave transactions and bundled data items are durable records, not mutable files. A new deployment or content revision normally produces a new identifier. Tags help classify or discover data but are public metadata and are not authentication by themselves. Static-site manifests can provide path resolution; confirm their schema, content type, and relative-path behavior against current documentation and the client/gateway that will serve them.

Turbo is an upload and payment service layered over Arweave. Its SDKs, CLI, REST routes, funding methods, chunking, folder-index reuse, and pricing can change. Inspect the installed package version and current Turbo documentation instead of copying snapshot-specific code.

## Required preflight

1. Decide whether every file is meant to become public and durable.
2. Build an explicit allowlist of the files and tags to upload. Review hidden files, generated assets, source maps, local databases, logs, and build output.
3. Search for `.env` files, JWKs, wallets, private keys, credentials, personal data, and unencrypted private content. Use client-side encryption before upload when confidentiality is required.
4. Check signer, target network, destination/manifest/name, payment method, current quote, spend limit, and retry behavior.
5. For incremental folder uploads, validate the cache/index reuse rules in the current SDK; do not assume changing tags preserve upload reuse.
6. Upload a harmless test artifact on a test network or sandbox where appropriate, then verify the resulting transaction through more than one relevant retrieval path.

## Approval and cost boundary

An upload can be irreversible and may incur a charge. Before a mainnet upload, present the exact wallet, network, file set, destination, payment mechanism, and current estimated cost. Wait for explicit user approval. Never top up or initiate an on-demand payment merely because an SDK example does so.

## Local filename preflight

`python scripts/permaweb_upload_preflight.py <path>` flags common secret filenames and reports common dependency/cache folders it did not scan. It does not read file contents or upload anything. A clean result is not proof that the selected files are safe; review the actual payload manually.

## Important limitations

- Transaction discovery can lag behind upload confirmation.
- Index reuse and data deduplication depend on current service behavior and metadata/tag inputs.
- Browser uploaders must not contain server-side private keys. Use a wallet signer or an authorized backend signer with a narrow scope.
- Verify content hashes/signatures when integrity matters; do not treat a successful HTTP status as integrity proof.
