# Permaweb Service and Package Map

Use this map to route a task to the correct protocol layer and local source. The linked document groups in [`offline-document-catalog.md`](offline-document-catalog.md) point into the bundled corpus; retrieve specific pages with `python scripts/permaweb_docs.py <number>`.

## Layer routing

| Need | Start here | Responsibilities and boundaries | Snapshot group |
|---|---|---|---|
| Store immutable bytes or publish a static site | Arweave transactions/data items, ANS-104 bundles, tags, manifests; Turbo for upload/payment workflows | Storage is append-only. New content produces new identifiers. Tags are public metadata, not authentication. Turbo is a service layer, not a privacy layer. | [Arweave core](offline-document-catalog.md#arweave-core), [Turbo](offline-document-catalog.md#turbo-upload) |
| Discover or retrieve data | GraphQL/index APIs for metadata; gateway REST/data/chunk routes for bytes; manifests for paths | Discovery and retrieval are separate. Indexes can lag; validate fetched bytes when integrity matters. | [Data access](offline-document-catalog.md#arweave-data-access) |
| Select/fail over among gateways | Wayfinder core, dynamic routing, telemetry, React integration and `useWayfinderRequest` | Routing does not itself guarantee integrity. Inspect verification defaults and fail-open behavior in the installed client. | [Wayfinder](offline-document-catalog.md#wayfinder) |
| Resolve names and undernames | ArNS registry, ANT records, primary names, controllers, metadata, record owners | Name ownership, ANT ownership, controller permissions and record signer are distinct. Treat record changes as production writes. | [ArNS](offline-document-catalog.md#arns) |
| Integrate with ar.io protocol state | `@ar.io/sdk`; gateways, ARIO token, vaults, epochs, balances, transfers, spawn/upgrade and network config | Snapshot describes newer Solana-backed APIs alongside legacy AO-era material. Verify installed SDK/network/program configuration before using. | [ar.io SDK](offline-document-catalog.md#ario-sdk) |
| Operate a gateway | `ar-io-node`, filters, indexing, snapshots, extensions/sidecars, ClickHouse/Parquet, Grafana, TLS, moderation, upgrades, OIP/rewards | Operator work can affect availability, public routing, indexed data, moderation and funds. Follow the explicit approval gates in [`gateway-operations-safety.md`](gateway-operations-safety.md). | [Gateway operator](offline-document-catalog.md#ario-gateway-operator) |
| Use logical drives/folders/files | ArFS entities, drive creation, reads, private-drive encryption and upgrades | ArFS is a metadata/data model on immutable storage, not a mutable filesystem. Preserve entity IDs and migration history. | [ArFS](offline-document-catalog.md#arfs) |
| Run message-driven compute | `aos`, Lua handlers/modules, process inbox, CLI/editor, WeaveDrive and SQLite | Messages can be writes with durable effects and cost. Use the target network's supported read path; validate handlers, sender authorization and runtime version. | [aos/processes](offline-document-catalog.md#aos-processes) |
| Reuse AO examples | Token, staking, voting, chatroom, CRED utilities, arena, bots and game blueprints | Treat every blueprint as untrusted educational sample code. Review authorization, arithmetic, state transitions and economic assumptions before adapting. | [AO blueprints](offline-document-catalog.md#ao-blueprints) |
| Send messages from applications | `@permaweb/aoconnect`: send/spawn/sign, assign, read results, connect to nodes and monitor cron | Pin and inspect the installed client version. Separate signed writes from reads and protect signer material. | [aoconnect](offline-document-catalog.md#aoconnect) |
| Run AO-Core or HTTP-based compute | HyperBEAM nodes/routers, devices, paths, AO-Core and TEE nodes | Node configuration and path/device semantics are release-specific. Published state is public; signatures/TEE claims require verification. | [HyperBEAM](offline-document-catalog.md#hyperbeam) |

## Package and service selection workflow

1. Start with the user's required behavior, not a package name. Choose the smallest layer that satisfies it.
2. Inspect the repository's lockfile, installed exports/types, runtime, network and signer model. Do not infer compatibility from this historical catalog.
3. Use `--find` to locate snapshot coverage, then print the relevant document numbers. Example: `python scripts/permaweb_docs.py --find "undername ownership"`.
4. Read the matching active safety guide before writes, uploads, migrations or gateway operations.
5. If source material conflicts or a detail is time-sensitive, record the uncertainty and verify only that specific point against the current official documentation/package source.

## Important boundaries

- Arweave storage, Turbo payments, gateway retrieval, GraphQL indexing, Wayfinder routing, ArNS resolution, ArFS semantics, AO execution and gateway operation are separate concerns.
- `@ar.io/sdk` and `@permaweb/aoconnect` solve different tasks; neither should be selected solely because both mention AO/ar.io.
- ArNS ownership/record permissions are not the same as an upload signer. A successful upload does not update a name automatically.
- An AO message is not automatically a read. Confirm whether it signs, persists, changes state or incurs cost.
- An HTTP 200 response, HTTPS connection or node signature alone is not proof that returned content is correct or safe.
