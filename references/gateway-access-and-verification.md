# Gateway Access, Discovery, and Verification

## Separate query from retrieval

GraphQL is commonly used to discover transaction metadata by tags, owner, recipient, or bundle relationships. Query results depend on the index queried and may lag; GraphQL does not return a substitute for fetching and validating the underlying bytes. Use the relevant gateway/API to retrieve transaction data or manifest paths, then verify integrity when required.

## Retrieval choices

- Use a gateway URL for ordinary reads and manifest resolution.
- Use a raw-data route only when intentionally bypassing manifest/path resolution; verify current endpoint syntax.
- Use Wayfinder or another supported multi-gateway resolver when gateway failover or client-side verification is a requirement. Check installed package exports and whether verification is enabled by default.
- For untrusted HTML/content, apply normal browser-origin and sandbox protections. Transaction-specific subdomains and redirects can affect storage, cookies, and client behavior; verify current gateway behavior.

## Integrity and trust

1. Do not trust public tags alone as provenance. Verify owner/signature or an authenticated protocol record.
2. If content integrity matters, verify the expected hash/transaction identity or use a supported verification strategy.
3. A single gateway can censor, delay, or mis-serve content. Consider independent gateways or verified resolution according to the threat model.
4. Verification may be disabled by default in some resolver clients. Inspect the actual client configuration and fail-open/fail-closed behavior.
5. Treat indexing delays and provider-specific GraphQL coverage as normal failure modes; paginate and handle missing/unconfirmed metadata explicitly.

## Address and query handling

Owner-address normalization and GraphQL filter semantics are implementation- and protocol-sensitive. Do not copy an address transformation from an old example without checking the current index/API documentation and installed library. Keep cursor pagination and distinguish unconfirmed transactions from block-confirmed records.

Useful current-source starting points:

- Arweave developer docs: https://docs.arweave.org/developers/
- ar.io docs: https://docs.ar.io/
- Wayfinder package documentation through the current ar.io docs and installed package types.
