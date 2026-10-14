# Versioning and Source Policy

Permaweb SDKs, network configuration, node releases, payment paths and operator settings change. Use the bundled sources for offline understanding, but distinguish historical examples from verified current behavior.

## Evidence workflow

For conceptual questions and locating a service/package:

1. Read the active toolkit references and [`service-and-package-map.md`](service-and-package-map.md).
2. Search the offline catalog and retrieve relevant pages from the bundled corpus.
3. Use the repository's lockfile, installed package types/exports, tests and deployment config to establish what the project actually uses.
4. Browse current official documentation only when the task explicitly asks for current information, the local snapshot is missing or ambiguous, or a version-sensitive/consequential fact must be verified.

For implementation or operational actions, the installed package/deployment and current official source take precedence over the historical snapshot. When sources conflict, report the conflict and do not silently pick a value.

## Offline corpus

The corpus in [`permaweb-docs-2026-10-13.llms.txt`](permaweb-docs-2026-10-13.llms.txt) was generated on 2026-10-13 and contains 232 indexed entries (128,857 words). `scripts/permaweb_docs.py` reads it locally and makes no network requests.

From the repository root:

- `python scripts/permaweb_docs.py --list` lists all extracted document IDs, titles and source URLs.
- `python scripts/permaweb_docs.py --find <terms>` searches titles and extracted text.
- `python scripts/permaweb_docs.py <number>` prints one document; pass multiple numbers to print more than one.

The index records 18 pages that were 404 at crawl time. Two additional URLs were excluded by the source quality filter. Neither missing nor excluded documents should be reconstructed from their URL/title. Consult [`offline-document-catalog.md`](offline-document-catalog.md) and [`snapshot-risk-register.md`](snapshot-risk-register.md) for coverage and caveats.

## Known conflicts requiring verification

The snapshot includes or records disagreements involving:

- Turbo SDK versions, event/result shapes, credit eligibility and pricing.
- AO-era versus Solana-backed ar.io SDK/ArNS APIs and undername permissions.
- Gateway operator minimum stake (conflicting 10,000 and 20,000 ARIO figures).
- `aos`, aoconnect and HyperBEAM runtime/read-path requirements.
- ArFS private-drive encryption guidance (CTR versus GCM) and migration behavior.
- AO token, staking, voting, arena and bot blueprints with unsafe or incomplete logic.
- HyperBEAM path/device/configuration examples and gateway features that may have been unreleased at snapshot time.

Do not present exact prices, stake minimums, token units, program IDs, network addresses, endpoint behavior, runtime versions or release status as live facts without checking the target package/network and current authoritative source.

## Official starting points

- Arweave developer docs: https://docs.arweave.org/developers/
- ar.io docs: https://docs.ar.io/
- Turbo service: https://turbo.ardrive.io/
- AO Cookbook: https://cookbook_ao.arweave.net/
- HyperBEAM docs: https://hyperbeam.arweave.net/
