# Sovereignty License 2.2.3 — FIPS 205 Clickwrap Signer

The service presents the complete version 2.2.2 base instrument and the 2.2.3 amendment on one screen. The user scrolls through the visible license and performs one affirmative action: **I Agree — Hash & Sign**.

## Cryptography

- Signature: SLH_DSA_PURE_SHA2_256F — NIST FIPS 205, stateless hash-based digital signatures.
- Construction: FORS plus WOTS+ signatures authenticated through an XMSS Merkle hypertree. This is a real post-quantum Merkle-based signature, not a hash substituted for a signature.
- Receipt and checkpoint signatures use the same SLH-DSA key.
- Digest and Merkle log: SHA3-512 with domain-separated leaf and node hashing.
- The receipt binds exact base-license bytes, amendment bytes, individual digests, and a length-prefixed bundle digest.
- Signed receipts append to data/license-signature/acceptance-receipts.jsonl; signed Merkle checkpoints append to merkle-checkpoints.jsonl.

SLH-DSA-256f is the FIPS 205 Level 5 fast parameter set. Its signatures are large by design. No SHA-256, HMAC, Ed25519, legacy SPHINCS+ identifier, or digest-only fallback is used.

## Install native runtime

From the repository root:

    bash license-signature/install.sh

The installer builds upstream liboqs 0.16.0 with OQS_ALGS_ENABLED=STD, installs liboqs-python 0.16.0, and refuses to continue if SLH_DSA_PURE_SHA2_256F is not enabled. It requires CMake, a C compiler, Git, and Python 3.

## Provision the signing key once

    npm run license:keygen

Key generation refuses to overwrite existing keys. The private key is stored outside tracked source under data/license-signature/keys/ with mode 0600; the directory is mode 0700. It is never returned by an API or printed. Back it up securely. Loss of the private key prevents future signatures from matching the published public-key identity.

The public key and fingerprint are public. Pin the fingerprint through an independently controlled release or trust channel. A public key included in a receipt is not, by itself, a trust anchor.

## Start

    npm run license:signer

Open http://127.0.0.1:9900/ locally. The server binds to loopback by default. For a public clickwrap deployment, place it behind a correctly configured HTTPS reverse proxy and preserve the loopback-only upstream binding. Do not expose the plain HTTP listener directly to the internet.

## Acceptance evidence

The signed payload records exact license version and artifact digests, event UUID, UTC timestamp, entered name, optional email, explicit CLICKWRAP_ACCEPT action, assent statement, algorithm, FIPS standard, and public-key fingerprint.

The entered name and email are SELF_ASSERTED_UNVERIFIED. This implementation does not claim that a service signature proves a person's civil identity. Integrate authenticated identity/consent if stronger attribution is required. The click action is the assent event; the SLH-DSA signature authenticates the resulting receipt.

## Independent verification

Export the public key from the signer host through a trusted channel. Then run:

    python3 license-signature/server.py verify \
      --receipt ./sovereignty-license-2.2.3-acceptance.json \
      --public-key ./slh-dsa-256f.public

The verifier checks the FIPS 205 receipt signature, Merkle inclusion proof, and FIPS 205-signed checkpoint. Compare the public-key fingerprint with the independently pinned trust anchor.

## Runtime data and privacy

- Process logs exclude names, email addresses, request bodies, receipts, and private keys.
- Receipts and checkpoints are append-only JSONL records. Each append is fsynced before responding.
- The Merkle root is local unless separately published or anchored; it is not represented as a public transparency log or external timestamp.
- Acceptance requests are rate-limited per source address in memory; source addresses are not persisted.
- LICENSE_SIGNER_DATA_DIR and LICENSE_SIGNER_KEY_DIR relocate runtime data and private keys.

A hash is not a signature. A signature is not identity verification. A Merkle inclusion proof is not an external timestamp. Enforceability depends on applicable law, adequate notice, intent, attribution, and deployment facts.


## Cryptographic module and key-custody boundary

FIPS 205 identifies the standardized signature algorithm; this liboqs software build is not represented as a FIPS 140-3 validated cryptographic module. The private key is file-backed and permission-restricted, not HSM- or Secure-Enclave-backed and not encrypted at rest by this service. Use protected host storage and backups; before production use, move key operations behind an approved HSM or equivalent protected signing boundary and independently validate the implementation and deployment.
