# ar.io Gateway Operations Safety

Operating an ar.io gateway is a separate task from integrating an application with a public gateway. It can affect indexed data, public content, funds, availability, moderation state, and operator reputation.

## Safe diagnostic order

1. Identify the repository, compose/config version, running release, network, domains, and intended operating role.
2. Inspect variable names and redacted configuration first. Do not expose private key, wallet, admin token, or RPC credentials.
3. Read-only diagnostics may include health/info endpoints, container status, recent logs, disk capacity, DNS/TLS status, and observer reports. Redact identifiers or endpoints when sensitive.
4. Compare configured network/program IDs, gateway release, filters, indexer status, and expected deployment against current official documentation.
5. Propose a narrowly scoped remediation, required approvals, expected downtime/cost, verification, and rollback before changing anything.

## Explicit approval gates

Do not perform any of the following without explicit confirmation of exact scope and impact:

- Edit `.env`, key files, RPC credentials, gateway filters, or production config.
- Restart, recreate, upgrade, or stop production services.
- Run destructive container or database commands, including volume removal, database cleanup, reindexing, or snapshot replacement.
- Block or unblock data/names, change moderation state, or alter public routing.
- Join/leave the network, stake/unstake, transfer funds, crank paid operations, or alter operator/observer addresses.
- Expose admin endpoints, change TLS/DNS, or modify production routing.

## Operational cautions

- Check the deployed release before using feature-specific variables or APIs; docs can describe unreleased behavior.
- Filter grammar and indexing behavior are versioned. Invalid filters may disable indexing or produce partial results.
- Public RPC endpoints may rate-limit or omit data. Confirm provider and network before concluding the registry is empty or unavailable.
- Back up and verify database/config paths before upgrades. Never assume `docker compose down -v` is safe for a deployment.
- A successful health endpoint does not prove the index is complete, content is being served correctly, or the gateway is eligible for rewards.
