# Sovereignty AI 6.2 — Compliance Evidence Record

## Repository boundary

This repository is the compliance record only. It does not own or host the model runtime, provider adapters, model registry implementation, memory engine, or Waste Management implementation.

- **Implementation system of record:** `AppelJr/Sovereignty-AI-Studio_v1.0.1`
- **Implementation branch inspected:** `Collaboration`
- **Implementation revision inspected:** `0dafb06dcd57c721902d628764e3e26e48e32824`
- **Compliance record:** `Sovereignty-0ne/Grok-4.8-ChatGPT-6.1-Claude-5.5-Skeleton`
- **Compliance branch:** `main`

The implementation revision above is the source state inspected for this review. It is not evidence that the requested 6.2 changes have been implemented or released.

## Compliance status

| Control | Current result | Evidence required for PASS |
|---|---|---|
| Correct repository ownership | PASS | Runtime changes remain in the implementation repository; this repository contains compliance evidence only |
| Provider model identity | NOT_VERIFIED | Provider-returned API model IDs and official documentation captured for the release |
| Model lifecycle | NOT_RUN | Current provider release, deprecation, retirement, and replacement evidence |
| Input/output token limits | NOT_VERIFIED | Separate documented context-window, maximum-input, and maximum-output values |
| Model weights / parameter counts | NOT_PUBLISHED unless a provider says otherwise | Official model card or provider documentation; never infer a parameter count |
| Cyber/security access controls | NOT_VERIFIED | Provider eligibility, project access, organization verification, and GateOne policy evidence |
| Token accounting and shrink | NOT_RUN | Provider usage counters and locally measured retained/discarded counts |
| Dehydration / rehydration | NOT_RUN | Encrypted local checkpoint, integrity verification, epoch/sequence checks, and replay tests |
| Mid-session hydration | NOT_RUN | Incremental same-session merge tests with no silent overwrite or cross-session mixing |
| Durable SCAR evidence | NOT_RUN | Append-only durable receipt, chain verification, and content-free numeric metadata |
| Runtime regression tests | NOT_RUN | CI run attached to the implementation revision |
| Release promotion | BLOCKED | All required implementation, access, evidence, and regression gates pass; owner accepts promotion |

**Overall verdict: NOT_VERIFIED.** This document defines the compliance controls and evidence needed. It does not certify a release, provider access, model execution, or passing tests.

## Provider evidence requirements

The implementation must query and cite each provider's own sources. A normalized catalog must preserve the source and freshness of every field.

| Provider / service | Required authoritative source | What it can establish |
|---|---|---|
| OpenAI | Authenticated `GET /v1/models`, official model pages, pricing, and deprecation documentation | Account-visible model IDs, creation time, announced shutdown dates, documented context/input/output limits, pricing, capabilities |
| Anthropic | Authenticated `GET /v1/models`, official model pages, pricing, and deprecation documentation | Account-visible IDs, lifecycle, release/deprecation/retirement dates, maximum input/output, capabilities, pricing |
| xAI | Authenticated `GET /v1/models` and `GET /v1/language-models`, official model documentation | Account-visible IDs, creation time, context length where supplied, aliases, fingerprint, modalities, pricing; do not invent retirement dates or maximum output limits when unpublished |
| GitHub Copilot | Official supported-model, plan-availability, and retirement documentation | Copilot-hosted model availability by plan/client and Copilot retirement schedule; it is a distribution channel, not a substitute for upstream provider specifications |
| DuckAI / DuckDuckGo | Official product and integration documentation | Search-service capability only; do not invent an underlying model ID or model-weight specification |
| Local Sovereignty runtime | Local registry, measured device capability, and local health evidence | Device-local model IDs and measured capacity only |

For every model record, keep these fields distinct:

- Sovereignty role or shortcut alias;
- provider and exact provider API model ID;
- distribution channel, if different from the upstream model provider;
- context window, maximum input tokens, and maximum output tokens;
- input, cached-input, cache-write, and output prices with units and effective date;
- release, deprecation, retirement, and replacement data;
- account availability and any separate restricted-access approval;
- model parameter count / weight publication status;
- official documentation URLs, retrieval timestamp, and source hash.

A provider catalog listing is evidence of account-level availability only. It does not independently prove trusted-program eligibility, contractual authorization, data-retention approval, or permission to perform a security operation.

If the provider does not publish parameter counts or weight artifacts, record `NOT_PUBLISHED`. Do not estimate model weights from names, context size, pricing, benchmarks, or model behavior. If the provider does not publish a lifecycle date or output limit, preserve the field as unknown; do not manufacture a value.

## Cyber, security, and compliance profiles

The implementation must distinguish actual provider models from internal Sovereignty profiles.

- Dedicated cyber models must use exact provider IDs and the provider's access requirements.
- Daybreak Red is an access/program boundary, not itself a provider model ID.
- Anthropic verification-program models require verified organization access; a catalog entry alone is insufficient.
- Internal labels such as `Grok-Black-Canary`, `Grok-Defense-IL6`, `Grok-DoD-IL5`, `Grok-FedRAMP`, and `GPT-6-Codex-Cyber` must not be represented as provider API models unless an official provider source confirms the exact ID and capability.
- Regional, FedRAMP, IL5, IL6, GDPR, HIPAA, or other compliance labels are not certifications by themselves. Each claim requires separate provider, deployment, contractual, and policy evidence.
- Cryptographic primitives such as Argon2, BLAKE3, ChaCha20, ML-DSA/Dilithium, and Falcon are security components, not AI models.

A model choice never grants authority. GateOne authorization, task scope, identity, policy, and execution capability remain independent controls.

## Waste Management and loss prevention

The implementation must record numeric accounting only. Prompts, completions, private memory, provider credentials, and raw user content must not enter SCAR metadata.

Required usage and state-accounting fields include:

- provider-reported input and output tokens;
- cached input and reasoning tokens when the provider reports them;
- generated, retained, and discarded tokens;
- hydrated and rehydrated token counts;
- model ID, session ID, sequence, epoch, and checkpoint digest;
- documented pricing version and cost calculation provenance.

Shrink density is defined as:

`D = discarded_tokens / generated_tokens`

If `generated_tokens` is zero or either counter is unavailable, the result is `UNREPORTED`, not zero. Discarded-token counts must come from measured compaction or explicit accounting; they must not be guessed.

Loss-prevention review must detect excessive shrink, missing counters, checkpoint mismatch, sequence gaps, epoch rollback, and cross-session restoration. A flagged checkpoint remains quarantined until an independently authorized review permits recovery.

## Memory lifecycle controls

The implementation must provide:

1. **Dehydration:** create a deterministic checkpoint of the permitted state, with session identity, schema, sequence, epoch, and integrity digest.
2. **Local persistence:** keep private checkpoint content encrypted on device. Keys must be supplied by the approved device/key-management boundary, not stored beside the ciphertext.
3. **Rehydration:** verify authentication/integrity, session binding, epoch, sequence, and loss-prevention eligibility before restoring state.
4. **Mid-session hydration:** merge only authorized, newer state for the same session. It must not overwrite newer runtime state or import another session's private content.
5. **SCAR:** persist a durable, tamper-evident receipt before an operation is reported as complete. Receipts contain 5W1H attribution, authorization reference, network/files-changed flags, result, counters, and hashes—not private content.

A hash alone is not a provider signature, a GateOne authorization proof, or a post-quantum attestation. Each proof type must be named accurately.

## Required release evidence

A 6.2 compliance decision requires all of the following, attached to the exact implementation commit:

- provider catalog and official documentation snapshot with retrieval timestamps;
- normalized model manifest and manifest digest;
- explicit unresolved/unknown fields and restricted-access decisions;
- model-role coverage and fallback tests;
- token-accounting and shrink/loss-prevention tests;
- dehydration, rehydration, mid-session hydration, replay, and tamper tests;
- durable SCAR receipt and chain-verification output;
- CI workflow run URL and test results;
- explicit owner acceptance of the release candidate.

No item may be marked PASS from source inspection, a proposed test, or a written assertion alone.

## Current activity record

- Implementation repository inspected: `AppelJr/Sovereignty-AI-Studio_v1.0.1`
- Inspected revision: `0dafb06dcd57c721902d628764e3e26e48e32824`
- Implementation changes in this review: **NOT_STARTED**
- Provider API catalog refresh: **NOT_RUN**
- Runtime tests: **NOT_RUN**
- Release/tag/promotion: **NOT_RUN**
- Compliance verdict: **NOT_VERIFIED**
