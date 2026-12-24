# Private Drives and Encryption

How ArFS private drives protect data, what they still reveal, and what to check before writing one. Based on snapshot documents 115, 138 and 140; read them with `python scripts/permaweb_docs.py 115 138 140`. The ArFS specification and the installed client decide when they disagree with this guide.

## Position

- Use a maintained ArFS client for private drives. Do not write your own key derivation unless interoperability tests against that client pass.
- Encryption happens on the user's machine. Upload services, bundlers and gateways should only ever see ciphertext.
- Ciphertext is permanent. Encrypt as if the file will be attacked for decades, and do not upload data whose later exposure would be unacceptable.

## Key hierarchy

| Key | Derived with HKDF-SHA256 from | Encrypts |
|---|---|---|
| Drive key | Wallet signature over the drive ID, plus the drive password | Drive and folder metadata |
| File key | Drive key, plus the file ID | That file's metadata and content, in every version |

Consequences:

- Opening a drive needs both the wallet and the password. Losing either loses the data; nobody can reset it.
- Sharing a file key exposes only that file, but **all its versions, past and future**, because they use the same key.
- Sharing cannot be revoked. To cut someone off, publish later content under a new file ID. What they could already read stays readable.
- Sharing the drive key exposes the whole drive.

## Ciphers

| Mode | Used for | Property |
|---|---|---|
| AES-256-GCM | Metadata and ordinary files | Encrypts and detects tampering |
| AES-256-CTR | Large files (over 100 MiB in the snapshot) | Encrypts only. Changed ciphertext decrypts to changed plaintext without an error |

- Every encryption needs its own random initialization vector: 12 bytes for GCM, stored in the `Cipher-IV` tag. Metadata and content are encrypted separately, each with its own. Reusing one with the same key breaks GCM.
- For CTR, check integrity separately: verify the data item's signature and owner, and compare a plaintext hash kept in the encrypted metadata where the client supports it.
- Always read the `Cipher` tag instead of assuming a mode. The snapshot's own pages disagree on details ([snapshot risk register](snapshot-risk-register.md)).
- Do not copy the CryptoJS sample from document 115. It passes a passphrase to `CryptoJS.AES.encrypt`, which does not produce GCM, while its tags claim AES-256-GCM. Use Web Crypto or an audited library.

## What stays public

Names, folder structure, MIME types and content are encrypted. These are not:

- The owner's wallet address and everything else it has done.
- Entity types and the drive, folder and file IDs, so the number of files and their versions can be counted.
- Size and time of each upload, which can identify a known file or a working pattern.
- `Content-Type` is `application/octet-stream`. Any extra tag you add is readable by everyone, so never put names or descriptions in tags.

If those leaks matter, use a separate wallet, pad or batch files, or do not use a public network.

## Wallet signing change

ArFS 0.15 added a `drive-signature` entity because Wander is retiring the `signature()` call that older drive keys depend on. The upgrade stores the old signature, encrypted, so that new signing methods can still open the drive.

Treat it as a migration of irreplaceable data: list drives without the `Signature-Type` tag, prove that you can decrypt the drive today, export a copy, upgrade one drive, reopen it from a clean session, then do the rest. Each step writes permanent transactions and needs approval.

## Name conflicts

ArFS identifies files by ID, not name, so two files in one folder can share a name. Existing names in a private drive are only visible after decryption, which leaves the check to the client. Decide per upload whether to add a version, skip, rename or ask, and pass that choice explicitly to the tool.

## Boundaries

- "Quantum resistant" at most describes AES-256. The wallet signatures and the password have their own limits.
- Encryption does not settle legal duties such as erasure. Destroying keys may not count as deletion.
- Never print drive keys, file keys, passwords or wallet signatures. A stored signature is as sensitive as half of the key.

## Done when

- A file uploaded by your code opens in an independent ArFS client, and the reverse.
- Tests prove unique initialization vectors, failure on tampered GCM data and an integrity check for CTR.
- The list of public metadata has been accepted by the data's owner.
- Wallet and password recovery has been rehearsed on another machine.
