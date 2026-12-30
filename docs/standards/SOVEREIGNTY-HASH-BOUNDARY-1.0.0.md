# Sovereignty Cryptographic Hash Boundary

**Policy ID:** `SOV-CRYPTO-HASH-BOUNDARY/1.0.0`  
**Owner decision:** ACCEPTED — 2026-12-28  
**Status:** Normative implementation contract; runtime conformance is established only by tests and evidence tied to exact commits.

## 1. One unambiguous rule

**BLAKE3 is the hash algorithm for Sovereignty application integrity chains. SHA-256 is reserved for exact-byte integrity checks of YAML/YML workflow files.**

These are separate uses. They must never be substituted for one another or described as equivalent.

## 2. BLAKE3 application-chain scope

Use the versioned BLAKE3 profile for all new application-ledger records and chained integrity evidence, including:

- GateOne and DevAssist420 SCAR event chains.
- Genesis task, route, and evidence chains.
- GitSovereign repository-operation evidence chains.
- ULPA application, invocation, and financial-accounting ledgers.
- Other Sovereignty application-level append-only or Merkle-backed integrity ledgers.

Where the established contract specifies **BLAKE3-512**, use the 512-bit (64-byte, 128-hex-character) BLAKE3 output and its exact versioned profile identifier. Do not silently change output length, canonicalization, domain separation, or profile identifiers.

The chain construction remains:

`H_n = BLAKE3(canonical(E_n) || H_(n-1))`

Genesis initialization, canonical serialization, domain separation, byte encoding, and profile identifiers must be explicit and deterministic. A chain verifier must recompute the digest from the exact canonical event bytes and the verified predecessor.

## 3. SHA-256 is restricted to YAML/YML workflow files

SHA-256 may be used for exact-byte file-integrity checks of `.yaml` and `.yml` files, including GitHub Actions workflow definitions, where required by that file-checking process.

For this purpose:
- Hash the exact file bytes; do not parse and reserialize YAML before hashing.
- Label the result as a YAML/YML file digest, never as a ledger hash or SCAR chain hash.
- Do not use SHA-256 for SCAR, Genesis, GitSovereign, ULPA, memory, financial, event, or other application-ledger chaining.
- Do not use SHA-256 as a fallback when BLAKE3 is unavailable or verification fails.

GitHub run IDs, commit references, and other platform metadata are identifiers/provenance fields, not substitutes for the Sovereignty application-chain digest.

## 4. Legacy records and migration

Preserve existing records byte-for-byte. Verify each legacy record only under its explicitly declared historical hash profile and canonicalization rules. Known historical SHA3-512 records remain legacy read/verify-only where their owning contract requires that compatibility.

Do not rewrite, relabel, re-hash, or silently migrate historical records. If a required legacy verifier is unavailable, return `BLOCKED`, `UNVERIFIABLE`, or `INSUFFICIENT_EVIDENCE`; never substitute SHA-256 or pretend verification succeeded. Any migration requires a separately authorized, provenance-preserving migration plan and independent verification.

## 5. Hashes are not signatures

BLAKE3 establishes content/chain integrity relative to the supplied predecessor. It does not establish owner identity, authorization, provider origin, trusted time, or signer authenticity.

Verify signatures independently against separately provisioned trusted public keys and the declared signature algorithm. Never infer a signature or PQC assurance from a valid BLAKE3 digest.

## 6. Fail-closed verification requirements

A verifier must reject or fail closed on:
- Missing, unknown, or mismatched hash-profile identifiers.
- Non-deterministic or unsupported canonicalization.
- Sequence gaps, duplicate sequence numbers, missing predecessors, forks, or predecessor mismatches.
- Digest mismatch, tampering, malformed encodings, or unsupported legacy profiles.
- Any attempted SHA-256 substitution in an application ledger.

No automatic repair, silent fallback, or mutation of retained evidence is permitted.

## 7. Required conformance evidence

Tests must be tied to the exact commit SHA and include:
1. BLAKE3 known-answer/golden vectors and profile/output-length checks.
2. Canonical-byte determinism and predecessor-binding checks.
3. Sequence, duplicate, gap, fork, and tamper rejection.
4. Explicit rejection of SHA-256 application-ledger records.
5. Legacy-profile verification without rewriting original bytes.
6. Independent signature-verification tests.
7. Exact-byte SHA-256 checks for YAML/YML workflow files, clearly separated from application-chain tests.

A policy document or passing unit test alone does not prove production runtime integration. Report implementation, execution, signature verification, and deployment as separate evidence claims.

## 8. Scope and precedence

This policy governs application-level hash selection across the Sovereignty federation and its ULPA supporting repository. Repository-specific contracts may add stricter requirements, but may not weaken or contradict this boundary. Any proposed exception requires a new explicit owner decision and a separately versioned policy; no implicit exception exists.
