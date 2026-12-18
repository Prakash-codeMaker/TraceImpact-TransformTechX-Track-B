# Refreshed Track B preflight — 18 December 2026

**Result: PASS for deterministic application, tests, API and package.** This does not establish live hosted-LLM inference, browser-recorded Loom completion, or production readiness.

## Dataset and evaluation

- 3 products; 20 assemblies; 150 components; 190 BOM lines; 40 tests; 40 documents; 15 change requests.
- Mix: 6 replace-part, 5 remove-part, 4 new-supplier/same-spec.
- Required capacitor case: `CMP-001` / `C-1001` occurs on six boards across three products.
- Independent answer key uses fixed-point parent closure, separate from the application's queue-based traversal.
- 278 TP, 0 FP, 0 FN; micro precision / recall / F1 = 100% / 100% / 100% on this synthetic dataset and its documented assumptions.
- 134 unique evidence IDs checked; 0 broken references; 0 duplicate output IDs.

## Latest local runtime benchmark

ImpactEngine-only, five warm-ups and 100 samples per request:

- Mean: **0.0314 ms**
- Median: **0.0257 ms**
- P95: **0.0878 ms**
- Maximum: **0.2485 ms**

Excludes HTTP, JSON serialization and model inference.

## Tests and local HTTP validation

- Pytest: **55 passed**.
- In-process API/source-link smoke test: PASS (278 explanation rows, 134 unique evidence IDs, 0 broken links).
- Uvicorn ephemeral-port GET/POST test: PASS (health, frontend assets, predefined impact, source records, pasted request, invalid request 422, unknown request 404).
- Python compileall: PASS.
- Memo/design PDFs regenerated and PDF-signature checked: PASS.
- Submission ZIP built: **91 entries**, 212,573 bytes; package/checksum verification: PASS.

## Live LLM status in the local preflight

Kilo anonymous `:free` route is configured to use `https://ai-gateway.kilo.ai/api/v1` and the selected model catalogue entry is checked before inference. A live attempt from this runtime failed on the catalogue GET because DNS resolution for `ai-gateway.kilo.ai` failed. **Zero inference POSTs were sent; zero model responses/tokens were produced; no inference fee was incurred; no key or production setting was used.** The deterministic offline template was used as fallback. Details: `results/KILO_LIVE_ATTEMPT_BLOCKED_2026-12-18.md`.

## Five-reason source audit

Five GPT-6 conversation-generated CR-015 explanations were source-row checked and their exact evidence IDs were verified against the row-local allow-lists. Four passed outright and one is conditional on the documented class-scope assumption. These are **not** app-adapter-generated reasons; see `results/AI_REASON_SOURCE_AUDIT_CR015.md`.

## Still outstanding

1. A browser-level demonstration and a real Loom recording (five minutes maximum).
2. Candidate's actual focused human-hours figure in `SUBMISSION.md`.
3. Actual Day-5 client-change instruction, if one was sent; none was found in the reviewed email thread or supplied brief, so no new requirement has been invented.
4. Human-authored semantic review of model explanations.

No Vercel production settings were changed and no API secrets were added to the package.

## Separate deployed-interface smoke test

This validation summary records the local preflight only; its zero live calls and DNS failure remain accurate for that environment. A separate deployed live explanation interface later completed synthetic Kilo Gateway smoke tests for CR-001 and CR-015. Results, accepted/fallback counts, token usage and gateway-reported cost are recorded in `LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`. This separate test does not change the benchmark metrics or establish broad model accuracy.
