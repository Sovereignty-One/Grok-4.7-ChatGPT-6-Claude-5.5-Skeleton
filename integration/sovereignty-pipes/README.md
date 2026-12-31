# Sovereignty Company Pipes — Parallel-12 Integration Contract

This document is the human-readable projection of the canonical [Genesis company-pipes manifest](https://github.com/AppelJr/Genesis/blob/main/integration/sovereignty-pipes/company-pipes.json). The local [company-pipes.json](company-pipes.json) file is a registry mirror, not an independent authority source.

## Topology

Parallel-12 is a shared, fault-tolerant dependency graph of twelve repository/service participants. The twelve repositories are graph nodes—not twelve separate execution lanes, sixty fixed pipeline slots, or one pipeline per repository. A task invokes only the agents, services, and providers required by its approved scope. Unneeded participants remain inactive; failures are isolated and must not silently widen scope or authority.

## Provider adapters

The canonical contract defines four provider lanes: OpenAI, Anthropic, xAI, and Local. Each enabled provider has its own adapter, credential scope, memory namespace, and evidence stream. The remote drivers are present in GateOne but are not yet bound to the DevAssist420 inference path. The local adapter is present but requires runtime configuration. A listed driver is not proof of a callable runtime.

## Authority and execution boundaries

- Human Owner remains the root decision authority.
- Genesis supplies immutable task envelopes and route proposals; its route is advisory and does not grant authority.
- GateOne is the sole final task-bound authorization decision and signed receipt issuer.
- Sovereignty-AI-Gate consumes GateOne receipts and enforces local policy/capability scope; it cannot mint or widen authority.
- DevAssist420 coordinates, translates, and dispatches approved work; it has no authority to authorize.
- Sovereignty-Risk-Engine-Runtime-Assurance supplies typed risk-assessment evidence only.
- Sovereignty AI Studio is a read-only integration dashboard and registry projection.
- GitSovereign provides governed repository operations and integrity evidence.
- NeuralScene-iOS is the native client/visual interaction surface; core CI is not a native iOS build.
- every-cloud-for-everyone supplies client-side encryption and cloud-sealing components.
- ISO-UNC-AI supplies PENGUIN-49 session-integrity and compliance evidence.
- mldsa-native supplies the native ML-DSA primitive and remains read-only with respect to upstream source.

## Local repository role and current evidence

The declared role is bounded provider/model routing, but the inspected main tree has no provider/router/adapter implementation path. package.json still declares Node.js >=18.0.0, below the Node.js 24 runtime baseline. Provider execution remains UNPROVEN.

The canonical contract status remains **INTEGRATION_CONTRACT_ONLY_UNTIL_RUNTIME_BINDING_AND_TEST_RECEIPTS**. SCAR records append-only operational evidence; its hash chain is not itself a signature. ULPA records provider invocation/accounting separately from SCAR and is not an authority gate. LOCAL is the default mode; HYBRID and ONLINE require explicit owner-approved policy and per-provider egress allowlists. A registry entry, source file, or green CI workflow does not establish live production connectivity.
