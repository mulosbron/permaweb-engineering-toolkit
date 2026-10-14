# Permaweb Toolkit

A local-first toolkit for building and maintaining applications on Arweave, ar.io, ArNS, ArFS, AO, and HyperBEAM. It maps services and packages to their protocol layers, provides two task agents, and includes an offline reader for a bundled Permaweb documentation snapshot.

## Required workflow mode

Choose exactly one mode at the start of each task:

- **A: New project:** design and build a Permaweb application or service from a clean starting point.
- **B: Existing project:** inspect, debug, extend, or migrate an existing Permaweb codebase while preserving deployed state and protocol choices.

The routing rules and shared safety boundaries are in [`SKILL.md`](SKILL.md). Each mode has one specialist agent under `agents/`.

## Repository structure

```text
permaweb-skills/
├── README.md
├── SKILL.md
├── agents/       A/B workflow prompts (Markdown only)
├── references/  Protocol guides and the bundled offline documentation corpus (flat)
├── scripts/     Offline documentation reader and upload preflight (flat)
└── tools/       Planning and approval templates (flat)
```

The active toolkit directories are flat. The old `temp/` archive has been removed; the offline reader uses `references/permaweb-docs-2026-10-13.llms.txt`. Agents use only the active files under `agents/`, `references/`, `scripts/`, and `tools/`.

## Agents

| Mode | Agent | Use for |
|---|---|---|
| A | [`agents/new-permaweb-project.md`](agents/new-permaweb-project.md) | Select suitable Permaweb layers, design a new architecture, and plan a safe implementation. |
| B | [`agents/existing-permaweb-project.md`](agents/existing-permaweb-project.md) | Audit or change a codebase with existing wallets, process IDs, ArNS records, ArFS drives, or gateway operations. |

Each agent front matter lists its relevant references, tools, and scripts.

## Offline documentation

The bundled corpus was generated on **2026-10-13** and contains 232 indexed entries (128,857 words). It covers Arweave core, Turbo, GraphQL/REST and gateway data access, Wayfinder, ArNS, the ar.io SDK and gateway operator, ArFS, aos/processes, AO blueprints, aoconnect, and HyperBEAM. The catalog flags 18 pages that returned 404 during collection; two more URLs were excluded by the source quality filter.

Run from the repository root with Python 3.9+:

```bash
python scripts/permaweb_docs.py --list
python scripts/permaweb_docs.py --find "undername ownership"
python scripts/permaweb_docs.py 14 27 131
```

The reader is offline-only: it searches and prints the local snapshot and does not call external services. Use it and the active references for routine concept/package discovery; do not browse by default. Snapshot content is historical, so verify current package behavior, pricing, network values, release status, or other consequential details when required.

## References

- [`references/layer-map-and-trust-boundaries.md`](references/layer-map-and-trust-boundaries.md): storage, access, naming, compute, and operator boundaries.
- [`references/service-and-package-map.md`](references/service-and-package-map.md): service/package selection and routing across all 12 corpus categories.
- [`references/offline-document-catalog.md`](references/offline-document-catalog.md): document numbers, source URLs, and local reader commands.
- [`references/snapshot-risk-register.md`](references/snapshot-risk-register.md): known source conflicts, unsafe examples, and missing pages.
- [`references/versioning-and-source-policy.md`](references/versioning-and-source-policy.md): local-first evidence policy and rules for current verification.
- [`references/arweave-storage-and-upload-safety.md`](references/arweave-storage-and-upload-safety.md): immutability, uploads, public data, and approval checks.
- [`references/gateway-access-and-verification.md`](references/gateway-access-and-verification.md): GraphQL discovery, retrieval, routing, and integrity.
- [`references/arns-arfs-and-ar-io-protocol.md`](references/arns-arfs-and-ar-io-protocol.md): names, file-system entities, and ar.io protocol boundaries.
- [`references/ao-processes-and-hyperbeam.md`](references/ao-processes-and-hyperbeam.md): AO messages/state, HyperBEAM reads, and migration risks.
- [`references/gateway-operations-safety.md`](references/gateway-operations-safety.md): operational checks and confirmation gates for running a gateway.

## Tools and scripts

- `tools/new-project-brief.md`: requirements and architecture decisions for Mode A.
- `tools/existing-project-inventory.md`: versions, deployed identifiers, reads/writes, and migration risks for Mode B.
- `tools/deployment-approval-checklist.md`: public data, costs, wallet, target network, and rollback checks.
- `scripts/permaweb_docs.py`: search and print the bundled corpus locally; usage is above.
- `scripts/permaweb_upload_preflight.py <path>`: scan filenames before upload for likely credential files and common dependency/cache directories. It does not read file contents, upload, delete, or contact a network. Exit code `2` means a filename-based secret indicator was found.

The preflight scan is a safety aid, not proof that a directory contains no secrets. Review the exact upload selection before signing or paying for an upload.

## Safety baseline

- Treat uploads as public and intended to be durable. Encrypt private data client-side before upload; keep keys outside source trees, browser bundles, logs, and commits.
- Do not upload, buy names, stake, transfer, or otherwise spend without explicit confirmation of the wallet, network, action, and amount.
- Keep reads separate from writes. AO writes are signed messages; do not create paid/permanent messages just to read state.
- Treat archived examples as historical and unaudited; verify package/runtime requirements and current operational details when needed.
- Never treat a successful gateway response or a node signature alone as proof of data integrity or operator honesty.
