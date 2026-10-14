# AO Processes and HyperBEAM

## AO state and messages

An AO process is a message-driven computation whose state follows an ordered message history. A signed message is a write: it can change state, be stored durably, and cost funds. Do not send a message just to read data. For application reads, use the read mechanism supported by the deployed network and process.

For Lua/aos code, inspect the installed runtime and existing handlers. Preserve handler order and state initialization across reloads; reloading a file can replace handlers or reset globals. Validate authorization from a trusted sender/process identity, not from caller-controlled tags. Use integer-safe arithmetic for token quantities and keep execution deterministic where required by the protocol.

## HyperBEAM read paths

HyperBEAM exposes AO-Core messages and devices through HTTP paths. Existing documentation distinguishes `/compute` (latest known computed state) from `/now` (recompute against the latest input); exact behavior, URL shape, device versions, and response format must be checked against the target node and process.

A process may publish selected state for HTTP consumers using a patch/cache mechanism such as `~patch@1.0`. Publish only what clients need: published state is public. Confirm the exact key layout and test the GET path after deployment. A read handler must not rely on mutating state as a side effect.

## Security and migration

- Treat `dryrun` and legacy read patterns as version/network-specific; do not use them as the default for a new HyperBEAM integration.
- Verify handlers that mint, transfer, configure, or authorize actions against the expected `msg.From` or protocol process.
- Treat response signatures as node identity evidence, not proof of correctness. Verify returned content and any required TEE attestation against current documentation.
- AO schedulers, compute units, message units, modules, authorities, process IDs, and endpoints are release/network-specific. Confirm them from the project's configuration and current docs.
- For existing projects, keep process IDs and deployed state stable. A runtime or read-path change is a migration; plan compatibility tests and rollback.

Current-source starting points:

- AO Cookbook: https://cookbook_ao.arweave.net/
- HyperBEAM docs: https://hyperbeam.arweave.net/
- Check installed `@permaweb/aoconnect` types and the project's `aos` version before implementing client/runtime code.
