# Build and validation summary

Validated on 2026-12-18. Synthetic data only.

- Dataset generation and validation: PASS (3 products, 20 assemblies, 150 components, 190 BOM lines, 40 tests, 40 documents, 15 change requests; assembly roots/depth and six-board C-1001 cross-product case checked).
- Data quality: PASS (all generated components used in the BOM; same-class synthetic replacement constraint checked; reference designators unique within each assembly).
- Independent answer-key generation: PASS; application queue traversal and oracle fixed-point closure are separate implementations.
- Benchmark: 15/15 requests; 278 true positives; 0 false positives; 0 false negatives; 100.00% micro precision, 100.00% recall and 100.00% F1 for this synthetic dataset and documented rules.
- Engine-only runtime: 5 warm-ups and 100 samples per request; mean 0.0314 ms, median 0.0244 ms, p95 0.0887 ms and max 0.2617 ms. Excludes HTTP, JSON serialization and LLM calls.
- Deterministic explanation structural check: 278/278; 0 structural errors. This is not an LLM semantic test.
- Evidence integrity: 0 broken references and 0 duplicate output IDs across all API results.
- In-process API smoke test: 15/15 requests; pasted JSON validation, static frontend, source records and engineer-approval flag checked.
- Live HTTP smoke test: Uvicorn launched on an ephemeral localhost port; GET, POST, source-record lookup, 422 validation and 404 behavior checked.
- Automated test suite: 55 passed.
- Saved GPT-6 conversation-generated CR-015 sample: 7/7 passed structural record/evidence allow-list validation and were source-row cross-checked. This is not a project Ollama/OpenAI adapter call or candidate-authored semantic review.
- The offline preflight made no hosted LLM calls. A separate deployed Kilo explanation interface completed two synthetic smoke tests for CR-001 and CR-015; accepted/fallback counts and gateway-reported cost are documented in `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`.

These results apply only to the included synthetic data and assumptions stated in `docs/TECHNICAL_MEMO.md`. The class-scoped test/document interpretation requires client confirmation. Same-class replacements are only a synthetic-data generation choice; the API warns that it does not assess replacement equivalence. The actual Day-5 client change was not present in the supplied materials. The project is not production-ready and must not release real engineering changes.

## Browser/video status

Browser-level visual interaction and Loom recording were not completed during the preflight. The included walkthrough script is a recording aid, not a recording.
