# Permaweb Layer Map and Trust Boundaries

Choose a layer from the required behavior; do not treat the Permaweb as one SDK.

| Concern | Typical responsibility | Boundary to keep clear |
|---|---|---|
| Storage | Arweave transactions and data items; Turbo may simplify upload/payment flows | Uploading does not make content private or guarantee a particular gateway serves it. |
| Retrieval and discovery | GraphQL indexes transaction metadata; gateways resolve/fetch bytes; Wayfinder can route across gateways | An index result is not the data itself, and a gateway response is not automatically integrity-verified. |
| Naming | ArNS records map human-readable names/undernames to content identifiers | Name ownership, ANT ownership, controllers, record owners, and deployment signers are distinct permissions. |
| File-system semantics | ArFS represents drives, folders, and files using append-only metadata/data transactions | A logical rename or move is a new metadata transaction, not an in-place mutation of an old transaction. |
| Compute | AO processes execute message-driven state transitions; HyperBEAM provides AO-Core HTTP paths and devices | A read path must not be implemented as a paid state-changing message. Published state is public. |
| Protocol and gateway operations | ar.io protocol services and operator infrastructure have their own networks, releases, and risks | An application integration is not the same task as operating a production gateway or changing stake. |

## Architecture questions

Before selecting packages, determine:

1. Which bytes or state must be durable, and which data must remain private or mutable?
2. Who signs uploads and state changes? Which wallet/network is expected?
3. How will clients discover identifiers and retrieve/verify bytes?
4. Does the product need human-readable names, file-system semantics, or on-chain compute?
5. Which operations can spend funds or alter deployed state, and what explicit approval is required?
6. Which gateway, index, cache, scheduler, compute unit, or operator is trusted? What happens when it is unavailable?

## Trust distinctions

- Public key ownership is different from permission to issue an application-level command.
- A user-controlled tag is not proof of identity or payment; verify signatures, owners, or the expected protocol process.
- HTTPS protects a connection to an endpoint; it does not prove the returned data is the intended immutable content.
- A signed HyperBEAM response identifies a node signature; it is not by itself proof that the node is honest. Verify content or attestation according to the threat model.
- A permanent-storage design does not imply every gateway, index, name resolver, or frontend remains available forever.
