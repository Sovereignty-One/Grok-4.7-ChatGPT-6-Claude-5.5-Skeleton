[![Python CI — Lint & Tests](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/python-ci.yml/badge.svg)](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/python-ci.yml) [![Deploy](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/deploy.yml/badge.svg)](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/deploy.yml) [![NowSecure Mobile SBOM](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/nowsecure-mobile-sbom.yml/badge.svg)](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/nowsecure-mobile-sbom.yml) [![OAuth API Generator — Validation & Release](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/oauth-api-generator.yml/badge.svg)](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/oauth-api-generator.yml) [![SCAR.yml — Sovereign Compliance Audit Record](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/SCAR.yml/badge.svg)](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/SCAR.yml) [![Diamond Lattice 5D Core v0.1](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/Diamond-Lattice-5D-Core.yml/badge.svg)](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/Diamond-Lattice-5D-Core.yml) [![Repository Watchdog](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/Sovereign_Watchdog.yml/badge.svg)](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/Sovereign_Watchdog.yml) [![CI](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/ci.yml/badge.svg)](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/ci.yml) [![Quart App CI](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/Quart.yml/badge.svg)](https://github.com/AppelJr/Grok-4.8-ChatGPT-6.2-Claude-5.5-Skeleton-1/actions/workflows/Quart.yml)
# @claude @codex @copilot @grok @DuckDuckGo

This is the main dedicated branch. All changes by Claude Grok/Ara GPT/Codex Copilot must be made in their dedicated branch.
Do not push directly to main. Create a Pull Request for review.

---

# https://github.com/AppelJr/Grok-4.8-ChatGPT-6.3-Claude-5.6-Skeleton-1/tree/main

## Model chain — GPT 6.3 release record

**Bundle generation:** 6.3  
**Chain label:** Grok 4.8 → GPT 6.3 → Claude 5.6

| Provider | Local chain identity | Release channel | Evidence state |
|---|---|---|---|
| xAI | Grok 4.8 | Internal bot release; not publicly listed | Owner-declared internal release; provider API execution ID not independently verified here |
| OpenAI | GPT 6.3 | Model-family target for bundle 6.3 | Chain label updated; exact API model IDs remain adapter/catalog dependent |
| Anthropic | Claude 5.6 | Model-family target for bundle 6.3 | Chain label retained; exact API model IDs remain adapter/catalog dependent |

These are chain identities and release-channel records, not a claim that each provider publicly lists these exact aliases or that this repository has verified live API execution. Do not substitute a public model ID for the internal Grok 4.8 bot identity without adapter evidence.

## Sovereignty license

- Base license: `LICENSES/SOVEREIGNTY-LICENSE-2.2.2.md` (preserved unchanged).
- Revenue amendment: `LICENSES/SOVEREIGNTY-LICENSE-2.2.3-AMENDMENT.md`.
- Amendment status: **COUNSEL-REVIEW DRAFT — EFFECTIVE**.
- Commercial revenue rights, royalty rates, and payment obligations require verified licensing authority and a completed, executed Schedule A or separate commercial agreement.
- Canonical compliance workspace: https://github.com/AppelJr/openai-compliance-stack


This repository is the full SuperGrok workspace: dashboard, bridge, backend, mobile, voice, security, and support modules all live here.

## What this repo contains

- **Unified Node backend**: `Unified_Server.js`
- **Python bridge and brain services**: `python3_bridge.py`, `bridge/`, `bus.py`, `global_brain.py`
- **Frontend/dashboard assets**: `DevAssist420SGHv119.html`, `FullDashboard.html`, `node server.js & python python3_bridge.py &`
- **Enterprise dashboard app**: `DevAssist420SGHv119.html/`
- **iOS / Swift pieces**: `devassist420App.swift`, `AppDelegate.swift`, `VoiceCommand.swift`, `SovereignMentor/`
- **Support modules and utilities**: `modules/`, `fixers/`, `selffixerai/`, `logging_utils/`, `sovereign/`, `sovereignty_ai/`
- **Security, compliance, and architecture docs**: `PORT_ARCHITECTURE.md`, `SECURITY.md`, `Compliance_Handbook.md`, `DASHBOARD_SETUP.md`

## Project structure

```text
.
├── .github/                     # CI, issues, and repo automation
├── Export/                      # Exported artifacts and generated outputs
├── Full-blocklist-main/         # Blocklist package and scripts
├── Models/                      # Model/config assets
├── Services/                    # Service layer files
├── SovereignMentor/             # App Maker Pro / SwiftUI project folder
├── Sovereignty-AI-Studio-main/  # Docker / studio deployment assets
├── Views/                       # UI view definitions
├── bridge/                      # Python bridge services
├── fixers/                      # Auto-fix helpers
├── logging_utils/               # Logging helpers
├── loggingutils/                # Legacy logging helpers
├── modules/                     # Feature modules
├── selffixerai/                 # Self-fixing analysis/security code
├── sovereign/                   # Sovereign runtime pieces
├── sovereign-bridge/            # Bridge integration docs/assets
├── sovereign_persistent_brain/  # Persistent memory scripts
├── sovereignty_ai/              # AI ratchet / guardrail logic
├── src/                         # Shared source code
├── supergrok-enterprise/        # Enterprise dashboard app
├── tests/                       # Test suite
├── Unified_Server.js            # Main Node server
├── python3_bridge.py            # Python bridge entry point
├── server.js                    # Dashboard/frontend server
├── Start_All.sh                 # Start all services
├── start-dashboard.sh           # Dashboard launcher
├── package.json                 # Node scripts
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Main entry points

- `npm start` → `Unified_Server.js`
- `npm run dev` → verbose unified server
- `npm run shell` → shell-enabled unified server
- `node server.js` → dashboard/frontend server
- `python3 python3_bridge.py` → Python bridge
- `./Start_All.sh` → start the stack together

## Architecture notes

- Port layout is documented in `PORT_ARCHITECTURE.md`
- Dashboard setup is documented in `DASHBOARD_SETUP.md`
- DevAssist420SGHv119 dashboard docs live in `DevAssist420SGHv119.html/README.md`
- Security and compliance notes live in `SECURITY.md` and `Compliance_Handbook.md`

## Quick start

```bash
npm install
npm start
```

For the full stack, review the architecture doc first and then launch the bridge and dashboard components as needed.

## Local CI/CD deploy + mirror

Use the local entrypoint below (no GitHub Actions required):

```bash
cp ci-cd/local/local-cicd.env.example ci-cd/local/local-cicd.env
./ci-cd/local/deploy-local.sh
```

Or run the same flow through npm:

```bash
npm run local:deploy-sync
```

What it does:
- local deploy via `docker compose`
- archives compliance exports + Merkle digests into `.local-cicd-exports/`
- prunes old archive snapshots (default keep: 10)
- pushes the checked-out branch to `https://github.com/AppelJr/Grok-4.8-ChatGPT-6.3-Claude-5.6-Skeleton/tree/main` through the configured mirror remote (or `TARGET_BRANCH` when set)

The script fails fast with clear errors if deploy, export, or push steps fail.

## Related documentation

- `CHANGES.md`
- `MIGRATION.md`
- `UPSTREAM.md`
- `persistent-chat-client.md`
- `sovereign-production-project.md`
- `Self_Fix_AI.md`
- `Self_fixer.md`

## Notes

- This repo includes multiple subprojects, so not every folder is required for every workflow.
- Use the architecture and setup docs above when wiring new features into the stack.


## Device SCAR Evidence Update — 2026-12-15

A December 2026 iSH recovery session recorded a device-side Ed25519 evidence chain. The captured terminal evidence includes successful OpenSSH verification of the `scar-event.json` signature for signer `Derek` under namespace `scar`, plus a tamper test that rejected a modified event. The event and attribution receipt signatures were reported verified in the recovery session. The owner reports that final-seal signature verification was also executed earlier in shell history; the supplied final-seal excerpt captures the SHA3-512 digests and final status output, but not the verifier's `Good "scar" signature` line itself.

Final-seal manifest SHA3-512:

```text
2bea057829a468bd92f502bcd94bc44896c4d211ffea8caa86d27a67672c749cb0306353c278da80a501715ad5b6f4ec7e6d88a352db081ebfe1b4bcf0ce8471
```

Final-seal signature-file SHA3-512:

```text
cb85d1540363e30d1fb693a839d0b0995a054ae3abdf5166d79c962107d54633fef1e7b6c79c43f44d221f2ba002461fbda925209412fd8cee02797b0406c902
```

The recovery dump reports `operations.jsonl` as 21 valid JSON records, including the owner-requested shell-recovery event. These device-side signatures and digests establish evidence for the named artifacts only. They do **not** by themselves prove that this repository's runtime emits signed SCAR records, that a remote/Merkle anchor exists, or that the separate recovery delivery archive was completed. Preserve those distinctions in repository-specific implementation and release claims. The device recovery record also reports `commands.history` absent at its configured path and `scarlog.sh` not persisted; those remain open recovery-tooling items.


## License 2.2.3 — PQC clickwrap signature generator

The dedicated clickwrap service presents the complete 2.2.2 base license and 2.2.3 amendment together. The user reviews the visible terms and performs one affirmative **I Agree — Hash & Sign** action. The service creates a receipt using NIST FIPS 205 SLH-DSA-SHA2-256f, then appends the signed receipt to a SHA3-512 Merkle log and signs the resulting checkpoint.

- Install: `npm run license:install`
- Provision the one-time FIPS 205 keypair: `npm run license:keygen`
- Start the local acceptance service: `npm run license:signer`
- Open: `http://127.0.0.1:9900/`
- Implementation and verification details: [license-signature/README.md](license-signature/README.md)

The signer binds the exact base and amendment bytes and their bundle digest. The private key remains outside tracked source in the ignored runtime data directory. The service binds to loopback by default; public deployment requires HTTPS termination. The entered acceptor identity is self-asserted unless a separate identity-verification system is integrated. The local Merkle root is not an external timestamp or public transparency anchor.

## Parallel-12 integration

The [local integration contract](integration/sovereignty-pipes/README.md) mirrors the canonical [Genesis company-pipes manifest](https://github.com/AppelJr/Genesis/blob/main/integration/sovereignty-pipes/company-pipes.json). This repository participates as one node in a shared twelve-member dependency graph—not as one dedicated execution pipeline per repository or part of a fixed sixty-pipeline model. Only task-required participants are invoked.

**Local role and current status:** The declared role is bounded provider/model routing, but the inspected main tree has no provider/router/adapter implementation path. package.json still declares Node.js >=18.0.0, below the Node.js 24 runtime baseline. Provider execution remains UNPROVEN.

The registry is a contract, not runtime proof. Production activation remains fail-closed until task-bound authorization, credential isolation, egress policy, runtime tests, and recoverable SCAR evidence are verified.


## SCAR device-signature evidence — 2026-12-29

**Correction: the owner-provided device event is signed and its Ed25519 signature was successfully verified. It must not be described as unsigned, awaiting signature, or signature-unverified.**

Evidence supplied from the owner's iSH terminal:

- Evidence reference: `device-scar-001` (event timestamp `2026-12-11T14:03:00Z`).
- Signature: SSHSIG / Ed25519, namespace `scar`; detached signature file `event.json.sig`.
- Verification: `ssh-keygen -Y verify` returned `Good "scar" signature for Derek` with key fingerprint `SHA256:SJnfIL40HIANkOq52twnHOpAkPMvfVTppFPN8hfDRq0` — **PASS**.
- Event-byte digest: SHA-256 `5f871b11155e1c0f3240766b58960213644a63e1cdd99490f0ab5a86c5af8f25`; `sha256sum -c` returned `event.json: OK` — **PASS**.
- Bundle integrity: `bundle.sha256` verification returned OK for `event.json`, `event.json.sig`, `allowed_signers`, and `verification.txt` — **PASS**.

These results establish the signature and the listed SHA-256 file-integrity checks for the supplied device evidence. They do **not** establish other properties:

| Property | Evidence status |
|---|---|
| Device event Ed25519 signature | **SIGNED / VERIFIED — PASS** |
| Event and bundle SHA-256 integrity checks | **PASS** |
| Provider token/billing measurement | **PENDING_MEASUREMENT** (event payload) |
| Persistent SCAR ledger append/read-back | **NOT_ESTABLISHED** |
| BLAKE3 event hash / chain finalization | **NOT_ESTABLISHED** |
| Merkle inclusion proof | **NOT_ESTABLISHED** |
| ML-DSA-87 signature on this SCAR event | **NOT_ESTABLISHED** |
| ML-DSA-87 + Ed25519 dual-signature on this SCAR event | **NOT_ESTABLISHED** |

Do not transfer the Ed25519 PASS to ledger persistence, BLAKE3, Merkle, ML-DSA-87, or ULPA accounting. Conversely, do not downgrade this verified Ed25519 signature to `UNSIGNED` because those separate controls remain open. GateOne task-authorization ML-DSA-87 evidence is a distinct artifact and is not proof of ML-DSA-87 signing of this SCAR event.

Provenance note: this status records the owner's supplied terminal transcript; it is not a claim that this repository independently re-ran verification or that the event has been appended to a repository ledger. Preserve the original event bytes and signature unchanged.
