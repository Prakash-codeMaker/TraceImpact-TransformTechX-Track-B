# Tokens and cost per request — TraceImpact

**Prepared:** 19 December 2026  
**Dataset:** Synthetic Track B challenge data only.

## Important distinction

There are two different measurements in this project:

1. **Offline benchmark:** All 15 change requests are processed by the deterministic impact engine without calling an LLM. The model usage is therefore 0 input tokens, 0 output tokens, and $0.00 per request. This is a valid offline benchmark cost, but it does **not** satisfy a request for live LLM token usage.
2. **Live explanation smoke tests:** The deployed Kilo AI Gateway interface was run and measured only for CR-001 and CR-015 in the saved report. These two runs have measured token counts and gateway-reported cost. CR-002 through CR-014 have not been live-measured in the current artifacts.

No estimates have been substituted for missing live measurements.

## Per-request measurements

| Request | Type | Impact items | Offline input tokens | Offline output tokens | Offline API cost | Live input tokens | Live output tokens | Live API cost | Live status |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| CR-001 | Replace | 63 | 0 | 0 | $0.00 | 12,698 | 3,128 | $0.00 | Measured |
| CR-002 | Replace | 35 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-003 | Replace | 19 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-004 | Replace | 19 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-005 | Replace | 21 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-006 | Replace | 13 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-007 | Remove | 11 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-008 | Remove | 16 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-009 | Remove | 15 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-010 | Remove | 14 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-011 | Remove | 11 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-012 | New supplier, same spec | 11 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-013 | New supplier, same spec | 15 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-014 | New supplier, same spec | 8 | 0 | 0 | $0.00 | Not measured | Not measured | Not measured | Pending |
| CR-015 | New supplier, same spec | 7 | 0 | 0 | $0.00 | 1,344 | 359 | $0.00 | Measured |

## Live latency and validator results where measured

| Request | Accepted model explanations | Deterministic fallbacks | Batches completed | Model latency | Gateway-reported cost |
|---|---:|---:|---:|---:|---:|
| CR-001 | 46 / 63 | 17 | 16 / 16 | 13,534.9 ms | $0.00 |
| CR-015 | 6 / 7 | 1 | 2 / 2 | 4,269.7 ms | $0.00 |

The Kilo model catalogue was checked for the free model route before each run. The $0.00 figures are the gateway-reported cost for these smoke tests, not a claim that all infrastructure or hosting is free.

## Offline execution time by request

These are deterministic `ImpactEngine.analyze` timings only. They exclude HTTP, JSON serialization, and model inference.

| Request | Mean runtime (ms) | P95 runtime (ms) |
|---|---:|---:|
| CR-001 | 0.0973 | 0.1216 |
| CR-002 | 0.0521 | 0.0726 |
| CR-003 | 0.0290 | 0.0509 |
| CR-004 | 0.0283 | 0.0317 |
| CR-005 | 0.0303 | 0.0341 |
| CR-006 | 0.0225 | 0.0261 |
| CR-007 | 0.0194 | 0.0214 |
| CR-008 | 0.0241 | 0.0276 |
| CR-009 | 0.0248 | 0.0288 |
| CR-010 | 0.0240 | 0.0259 |
| CR-011 | 0.0215 | 0.0260 |
| CR-012 | 0.0267 | 0.0297 |
| CR-013 | 0.0331 | 0.0374 |
| CR-014 | 0.0198 | 0.0226 |
| CR-015 | 0.0181 | 0.0190 |

## Benchmark interpretation

The offline evaluator covered 15/15 requests and 278 impact items: 278 true positives, 0 false positives, and 0 false negatives. Precision, recall, and F1 are 100% on this synthetic dataset and the documented class-scope assumption. This is the deterministic engine's result, not an LLM accuracy score.

## Outstanding measurement

Live LLM tokens, latency, accepted/fallback counts, and gateway-reported cost must still be collected for CR-002 through CR-014. Do not represent the offline zeros as live LLM usage. The currently connected browser-automation wallet reports a negative available balance, so additional browser-driven live runs are blocked until the wallet is replenished. No additional live inference calls have been made as part of this report.

## Source files

- `results/metrics.json` — 15-request offline benchmark and timings.
- `results/evaluation_report.md` — benchmark interpretation and limitations.
- `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md` — two deployed live-model smoke tests.
