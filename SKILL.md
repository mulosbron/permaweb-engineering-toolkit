---
name: permaweb-toolkit
description: Route Permaweb development tasks into a required A/B workflow for new Arweave, ar.io, ArNS, ArFS, AO, HyperBEAM, or gateway projects versus changes to existing projects.
version: 1.0.0
language: en
metadata:
  category: permaweb-engineering
  triggers:
    - Arweave application development
    - Turbo upload or deployment
    - ar.io gateway or Wayfinder integration
    - ArNS names or ArFS drives
    - AO process or aoconnect
    - HyperBEAM integration
    - Permaweb project migration or audit
---

# Permaweb Toolkit

Use this toolkit for evidence-led Permaweb implementation and maintenance. Identify the protocol layer first; do not conflate Arweave storage, gateway access, ar.io naming/protocol operations, ArFS file-system state, AO compute, and gateway operations.

## Required A/B mode selection

Select exactly one mode before planning or editing:

- **A: Build a new project:** choose when the user is starting a Permaweb application, data workflow, AO process, or gateway integration without an existing implementation to preserve. Use [`agents/new-permaweb-project.md`](agents/new-permaweb-project.md).
- **B: Work on an existing project:** choose when code, deployed process IDs, ArNS records, ArFS drives, wallets, gateway configuration, or production data already exist. Use [`agents/existing-permaweb-project.md`](agents/existing-permaweb-project.md).

Do not run both modes by default. Infer the mode from the request when clear; ask only if choosing incorrectly could change architecture, state, cost, or migration risk. State the selected mode briefly.

## Shared workflow

1. Identify the product task and protocol layer: storage/upload, retrieval/query, naming, file-system abstraction, AO compute, client integration, or gateway operation.
2. Inspect the files and evidence relevant to that layer. In Mode B, preserve the existing package versions, network, identifiers, signing model, and deployed state unless a migration is explicitly requested.
3. Start with the active local references and offline documentation catalog. Use `python scripts/permaweb_docs.py --find <terms>` and retrieve relevant pages by number before answering or designing. Treat the 2026-10-13 snapshot as historical; check installed package types and current official documentation only for explicitly current, missing, conflicting, version-sensitive, or consequential details.
4. Separate observations, assumptions, and unknowns. Give concrete implementation steps and checks for correctness, privacy, and recovery.
5. Do not sign, upload, purchase, stake, transfer, modify production records, edit operator secrets, restart services, moderate content, or perform other consequential operations without explicit confirmation.

## Shared safety rules

- Assume uploaded bytes and published AO/HyperBEAM state are public. Encrypt client-side when confidentiality is required, and do not upload secrets or personal data unintentionally.
- Never expose private keys, JWKs, seed phrases, or secret environment values in code, browser bundles, reports, logs, or commits. Do not print secret values while auditing an existing project.
- Treat uploads and signed messages as durable actions with possible cost. Show target network, wallet, scope, and expected cost before requesting approval.
- Keep AO reads separate from writes. Use signed messages for intentional state changes; use the project's supported read path for reads.
- Check source ownership, authorization, integer-unit handling, and signature/integrity assumptions. Do not trust user-controlled tags as proof of identity or payment.
- Treat blueprints and examples as unreviewed starting points, not audited production code.
- Do not infer that data is private because it is stored on a decentralized network or served over HTTPS.

## Local tools

Run from the repository root with Python 3.9+:

```bash
python scripts/permaweb_docs.py --list
python scripts/permaweb_docs.py --find <search_terms>
python scripts/permaweb_docs.py <document_number> [more_numbers ...]
python scripts/permaweb_upload_preflight.py <upload_directory_or_file>
python scripts/permaweb_upload_preflight.py <upload_directory_or_file> --json
```

`permaweb_docs.py` reads the bundled corpus at `references/permaweb-docs-2026-10-13.llms.txt` and is offline-only. Use it as the default research path for Permaweb concepts and package discovery; consult current sources only when needed under the source policy. The upload preflight tool inspects filenames only. Review its output and the final upload selection manually; it never uploads or deletes files.

## References

- Architecture: [`references/layer-map-and-trust-boundaries.md`](references/layer-map-and-trust-boundaries.md)
- Storage and uploads: [`references/arweave-storage-and-upload-safety.md`](references/arweave-storage-and-upload-safety.md)
- Data access: [`references/gateway-access-and-verification.md`](references/gateway-access-and-verification.md)
- Naming and protocol: [`references/arns-arfs-and-ar-io-protocol.md`](references/arns-arfs-and-ar-io-protocol.md)
- Private drives and encryption: [`references/private-drives-and-encryption.md`](references/private-drives-and-encryption.md)
- AO and HyperBEAM: [`references/ao-processes-and-hyperbeam.md`](references/ao-processes-and-hyperbeam.md)
- Gateway operations: [`references/gateway-operations-safety.md`](references/gateway-operations-safety.md)
- Service/package routing: [`references/service-and-package-map.md`](references/service-and-package-map.md)
- Offline documentation index and usage: [`references/offline-document-catalog.md`](references/offline-document-catalog.md)
- Snapshot conflicts and unsafe examples: [`references/snapshot-risk-register.md`](references/snapshot-risk-register.md)
- Versions and source policy: [`references/versioning-and-source-policy.md`](references/versioning-and-source-policy.md)
