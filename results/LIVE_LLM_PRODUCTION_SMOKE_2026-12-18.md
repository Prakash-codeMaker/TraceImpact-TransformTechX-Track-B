# Live LLM production smoke test — 18 December 2026

## Interface and architecture

Live interface: https://traceimpact-live-ai.vercel.app

Authoritative deterministic source API: https://traceimpact-track-b.vercel.app

The new FastAPI interface fetches the deterministic impact result from the source API first. It then sends small, parallel explanation batches to Kilo AI Gateway. Model text is accepted only when the result record ID and cited source evidence IDs belong to that exact record. Anything rejected or missing retains the deterministic explanation. The model cannot change the impact set.

The interface is public and contains synthetic challenge data only. Do not submit proprietary, confidential or personal engineering data.

## Free-model verification

Before each model run the adapter checks the live Kilo `/models` catalogue for `nvidia/nemotron-3.5-super-vl:free`, requires `isFree=true`, input and output prices exactly zero, and advertised `response_format` support. It makes no Authorization-header credential request, requests `reasoning_effort=none`, uses bounded batches and does not retry through a paid fallback. Both smoke tests received gateway-reported `cost=0`. Catalogue prices and provider availability can change; they are rechecked at runtime.

## Production results

| Field | CR-001 | CR-015 |
|---|---:|---:|
| Impact items | 63 | 7 |
| Assemblies / tests / documents | 15 / 27 / 21 | 3 / 3 / 1 |
| AI explanations accepted | 46 | 6 |
| Deterministic fallback | 17 | 1 |
| Model items rejected by evidence validator | 17 | 1 |
| Completed / total batches | 16 / 16 | 2 / 2 |
| Input / output tokens | 12,698 / 3,128 | 1,344 / 359 |
| Interface-measured model latency | 13,534.9 ms | 4,269.7 ms |
| Gateway-reported cost | $0.00 | $0.00 |
| HTTP status | 200 | 200 |

CR-001 exercised a part-replacement scenario. CR-015 exercised the supplier-only policy (`assemblies_plus_incoming_inspection_and_supplier_qualification_only`). All model records that failed strict validation used the deterministic explanation. No failed model batch corrupted or changed the deterministic scope.

## Interpretation and limitations

These are two smoke tests against a synthetic dataset, not a broad measurement of model accuracy, production reliability, or real engineering work. The deterministic impact benchmark remains separate: 15 synthetic change requests and 278 expected impact items, with 100% precision and recall under the stated assumptions. The 100% figures do not apply to the LLM. Candidate-authored semantic review, browser-level click-through testing and a Loom recording remain outstanding. The live app's public exposure is acceptable only because the source dataset is synthetic; do not use it with real company data.
