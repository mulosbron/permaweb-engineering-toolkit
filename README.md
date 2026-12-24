# Permaweb Engineering Toolkit

Helps you build on the permaweb: Arweave storage, ar.io gateways, ArNS names, ArFS drives, AO processes and HyperBEAM.

It explains which layer and package fits the job, and protects you from expensive mistakes, because uploads are public and permanent. A documentation snapshot is included, so most questions are answered offline.

## Try asking

- "Plan a photo archive that stores images permanently on Arweave."
- "Which package should I use to upload from a browser app?"
- "This app reads its AO process state slowly. Find out why."
- "Move our ArNS name to a new deployment without breaking old links."
- "Check this folder before I upload it."

## Install

```bash
git clone https://github.com/mulosbron/permaweb-engineering-toolkit ~/.claude/skills/permaweb-engineering-toolkit
```

This is the Claude Code skills folder. For another agent that reads `SKILL.md`, clone into its skills folder instead. Then describe your task in plain language: [SKILL.md](SKILL.md) picks the mode and the agents.

## Modes

| Mode | Use it when | You get |
|---|---|---|
| **A: New project** | You are starting an application or service | A layer choice, architecture and safe implementation plan |
| **B: Existing project** | You have wallets, processes, names or drives already in use | An audit or change that preserves deployed state |

## Agents

| Agent | Use it for |
|---|---|
| [new-permaweb-project](agents/new-permaweb-project.md) | Mode A: layer choice, architecture and implementation plan |
| [existing-permaweb-project](agents/existing-permaweb-project.md) | Mode B: debugging, extending or migrating a live project |

## What's inside

| Folder | Contents |
|---|---|
| `agents/` | One prompt per mode |
| `references/` | Protocol guides and the offline documentation snapshot |
| `scripts/` | Documentation reader and upload check |
| `tools/` | Project brief, project inventory and deployment approval checklist |

## References

- [layer-map-and-trust-boundaries](references/layer-map-and-trust-boundaries.md): storage, access, naming, compute, and operator boundaries.
- [service-and-package-map](references/service-and-package-map.md): service/package selection and routing across all 12 corpus categories.
- [offline-document-catalog](references/offline-document-catalog.md): document numbers, source URLs, and local reader commands.
- [snapshot-risk-register](references/snapshot-risk-register.md): known source conflicts, unsafe examples, and missing pages.
- [versioning-and-source-policy](references/versioning-and-source-policy.md): local-first evidence policy and rules for current verification.
- [arweave-storage-and-upload-safety](references/arweave-storage-and-upload-safety.md): immutability, uploads, public data, and approval checks.
- [gateway-access-and-verification](references/gateway-access-and-verification.md): GraphQL discovery, retrieval, routing, and integrity.
- [arns-arfs-and-ar-io-protocol](references/arns-arfs-and-ar-io-protocol.md): names, file-system entities, and ar.io protocol boundaries.
- [private-drives-and-encryption](references/private-drives-and-encryption.md): ArFS keys, ciphers, public metadata and drive upgrades.
- [ao-processes-and-hyperbeam](references/ao-processes-and-hyperbeam.md): AO messages/state, HyperBEAM reads, and migration risks.
- [gateway-operations-safety](references/gateway-operations-safety.md): operational checks and confirmation gates for running a gateway.

## Scripts

```bash
# search and read the documentation snapshot, fully offline
python scripts/permaweb_docs.py --list
python scripts/permaweb_docs.py --find "undername ownership"
python scripts/permaweb_docs.py 14 27 131

# look for credential files and dependency folders before an upload
python scripts/permaweb_upload_preflight.py ./dist
```

The upload check reads file names only, never contents, and exits with code 2 when a name looks like a secret.

## Requirements

- Python 3.9 or newer.
- A wallet only when you deploy. The scripts never touch one.

## Limits

- The snapshot dates from 2026-10-13. Verify prices, package versions and network values before you rely on them. 18 indexed pages returned 404 when it was made.
- The agents do not upload, buy names, stake or transfer until you confirm the wallet, network, action and amount.
- Uploads are public. Encrypt private data first and keep the keys out of the project.
- A clean upload check does not prove that a folder holds no secrets.
- A gateway response or a single node signature does not prove data integrity.

## Related toolkits

- [software-architecture-toolkit](https://github.com/mulosbron/software-architecture-toolkit): architecture decisions, module boundaries and delivery
- [database-engineering-toolkit](https://github.com/mulosbron/database-engineering-toolkit): schemas, queries and migrations
- [quality-engineering-toolkit](https://github.com/mulosbron/quality-engineering-toolkit): test strategy, code review and quality audits
