# AI use log — TraceImpact / TransformTechX Track B

**Prepared:** 19 December 2026  
**Project:** TraceImpact — synthetic engineering change-impact analysis  
**Purpose:** Record where AI was used, what it was allowed to do, and concrete cases where model output was rejected or needed qualification.

> **Provenance note:** This log is compiled from the repository's implementation notes, live smoke-test report, source-row audit, and recorded evaluation files. The live adapter did not persist the raw text of rejected generations in the reports inspected. Therefore this log reports the recorded rejection counts and the evidence issue that was identified; it does not invent or quote missing model responses. The candidate should check that the tool-use descriptions match their own actual work before final submission.

## 1. Tools used and their role

| Tool / model | What it was used for | Boundary / evidence |
|---|---|---|
| ChatGPT (GPT-6) | Help with architecture discussion, explanation drafting, reviewing synthetic source rows, documentation, and preparation of the five-minute walkthrough. | It did not calculate the authoritative impact set for the benchmark. A separate conversation-generated CR-015 sample is documented in `results/AI_REASON_SOURCE_AUDIT_CR015.md`; it is explicitly not application output or candidate-authored human sign-off. |
| Kilo AI Gateway — `nvidia/nemotron-3.5-super-vl:free` | Optional live, plain-English explanations for records already selected by the deterministic impact engine. | Two deployed synthetic smoke tests are recorded: CR-001 and CR-015. The application checks the zero-price model catalogue and validates each explanation against the exact result-record ID and its allowed source-evidence IDs. |
| Groq provider attempt | A provider integration was attempted during development. | The request was rejected at the provider edge before inference. No model answer, token usage, or cost was produced; it is recorded as an integration failure, not a wrong answer. |
| Deterministic Python engine and independent oracle | Calculate and verify the actual impact scope across BOM records, parent assemblies, tests, and documents. | This is not an AI tool. The offline benchmark uses no hosted-model calls and reports zero tokens and $0.00 model API cost. |

## 2. Concrete cases where AI output was unsafe, rejected, or needed qualification

### Case 1 — CR-001: 17 explanations rejected by evidence validation

- **What happened:** In the deployed live smoke test for CR-001, the model produced explanations for 63 impact records. The validator accepted 46 and rejected 17; those 17 records used deterministic fallback wording.
- **Why it mattered:** An explanation that does not pass the record/evidence checks cannot be relied on as a traceable reason, even if the sentence sounds plausible. It must not be shown as a verified AI explanation.
- **How it was caught:** The application checked that the explanation referred to the correct impact record and cited only evidence IDs permitted for that specific record.
- **Correction:** Rejected explanations were replaced with deterministic explanations. The impact set was not changed by the model.
- **Evidence:** `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`.
- **Record limitation:** The report records the 17 rejections and fallback count, but does not preserve the raw rejected sentences or identify each rejected result ID. No sample wording is fabricated here.

### Case 2 — CR-015: one explanation rejected by evidence validation

- **What happened:** In the supplier-change smoke test CR-015, 6 of 7 model explanations were accepted and 1 was rejected; the rejected item used deterministic fallback.
- **Why it mattered:** The supplier-only request has a narrower policy. A plausible explanation is not acceptable unless it is tied to the exact permitted result and source evidence.
- **How it was caught:** The same row-local record/evidence allow-list validator rejected the one explanation.
- **Correction:** The deterministic fallback was retained. The model could not add or remove assemblies, tests, or documents.
- **Evidence:** `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`.
- **Record limitation:** The raw failed sentence is not included in the inspected report, so this log does not invent it.

### Case 3 — CR-015 / TST-028: class-scope explanation needed a qualification

- **What happened:** A separate five-reason CR-015 sample was checked against the synthetic source rows. Four explanations passed outright. The explanation for `TST-028` was only a **conditional pass**.
- **Why it was potentially misleading:** `TST-028` is an incoming-inspection test for component class `chip`, but the record has no assembly ID. The implementation assumes a class-linked test applies when the changed class is present on at least one affected assembly path. The supplied schema does not prove that this is the client's intended scope.
- **How it was caught:** The explanation was checked against the source record and the brief's supplier-change rule. The missing assembly association was noticed and the conclusion was not presented as unconditionally established.
- **Correction:** Mark the result conditional and ask the client to confirm the class-level scope interpretation. Do not claim the model has proven the association.
- **Evidence:** `results/AI_REASON_SOURCE_AUDIT_CR015.md` and the assumption section in `docs/TECHNICAL_MEMO.md`.
- **Provenance:** The five sample reasons were generated in a ChatGPT conversation, not by the in-app application adapter. The audit is not candidate-authored human approval.

## 3. Controls used in the solution

1. The deterministic Python engine alone decides which records are affected.
2. The LLM only explains records already returned by that engine.
3. Each explanation must use the correct result-record ID and only that row's allowed evidence IDs.
4. Missing or rejected explanations fall back to deterministic wording.
5. The model cannot add or remove impact records.
6. Every real engineering change still requires review and approval by a named engineer.

## 4. AI usage and evaluation honesty

- The 15-request offline benchmark used **0 input tokens, 0 output tokens, and $0.00 hosted-model API cost**, because it made no model calls.
- The separate live Kilo smoke tests used synthetic data only:
  - CR-001: 12,698 input tokens; 3,128 output tokens; gateway-reported cost $0.00.
  - CR-015: 1,344 input tokens; 359 output tokens; gateway-reported cost $0.00.
- These two live tests are not a 15-request model evaluation and do not establish general LLM accuracy.
- Five conversation-generated explanations were source-row audited: 4 pass, 1 conditional. This is not candidate-authored semantic review.
- The Groq integration attempt was rejected before inference and did not produce a model answer.

## 5. Remaining transparency items

- The raw content of the rejected CR-001 and CR-015 generations was not present in the saved smoke-test report. Keep this limitation visible; do not backfill imagined examples.
- The live model usage for CR-002 through CR-014 has not been measured in the current artifacts.
- A human candidate review of five in-app model explanations is still outstanding. The separate GPT-6 source-row audit must not be described as that review.
- Before submission, the candidate should verify this log against the exact tools they personally used and add any missing tools or corrections.
