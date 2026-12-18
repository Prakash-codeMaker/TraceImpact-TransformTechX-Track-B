# Evaluation report

Generated: 2026-12-18 | Synthetic data only

## Overall results

- Change requests: **15/15**
- Micro precision / recall / F1: **100.00% / 100.00% / 100.00%**
- True positives / false positives / false negatives: **278 / 0 / 0**
- Duplicate output IDs: **0**
- Broken evidence references: **0**
- Deterministic explanation strings structurally checked: **278** (errors: 0)
- Engine-only runtime mean / median / p95 / max: **0.0314 / 0.0244 / 0.0887 / 0.2617 ms**
- Hosted LLM calls: **0**; hosted token count and API cost: **0 / $0.00** for this offline benchmark.

## Results by change type

| Change type | Requests | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| new supplier, same spec | 4 | 41 | 0 | 0 | 100.0% | 100.0% | 100.0% |
| remove part | 5 | 67 | 0 | 0 | 100.0% | 100.0% | 100.0% |
| replace part | 6 | 170 | 0 | 0 | 100.0% | 100.0% | 100.0% |

## Per-request results

| Request | Change type | Expected | Returned | TP | FP | FN | Precision | Recall | Mean ms | p95 ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CR-001 | replace part | 63 | 63 | 63 | 0 | 0 | 100.0% | 100.0% | 0.0973 | 0.1216 |
| CR-002 | replace part | 35 | 35 | 35 | 0 | 0 | 100.0% | 100.0% | 0.0521 | 0.0726 |
| CR-003 | replace part | 19 | 19 | 19 | 0 | 0 | 100.0% | 100.0% | 0.0290 | 0.0509 |
| CR-004 | replace part | 19 | 19 | 19 | 0 | 0 | 100.0% | 100.0% | 0.0283 | 0.0317 |
| CR-005 | replace part | 21 | 21 | 21 | 0 | 0 | 100.0% | 100.0% | 0.0303 | 0.0341 |
| CR-006 | replace part | 13 | 13 | 13 | 0 | 0 | 100.0% | 100.0% | 0.0225 | 0.0261 |
| CR-007 | remove part | 11 | 11 | 11 | 0 | 0 | 100.0% | 100.0% | 0.0194 | 0.0214 |
| CR-008 | remove part | 16 | 16 | 16 | 0 | 0 | 100.0% | 100.0% | 0.0241 | 0.0276 |
| CR-009 | remove part | 15 | 15 | 15 | 0 | 0 | 100.0% | 100.0% | 0.0248 | 0.0288 |
| CR-010 | remove part | 14 | 14 | 14 | 0 | 0 | 100.0% | 100.0% | 0.0240 | 0.0259 |
| CR-011 | remove part | 11 | 11 | 11 | 0 | 0 | 100.0% | 100.0% | 0.0215 | 0.0260 |
| CR-012 | new supplier, same spec | 11 | 11 | 11 | 0 | 0 | 100.0% | 100.0% | 0.0267 | 0.0297 |
| CR-013 | new supplier, same spec | 15 | 15 | 15 | 0 | 0 | 100.0% | 100.0% | 0.0331 | 0.0374 |
| CR-014 | new supplier, same spec | 8 | 8 | 8 | 0 | 0 | 100.0% | 100.0% | 0.0198 | 0.0226 |
| CR-015 | new supplier, same spec | 7 | 7 | 7 | 0 | 0 | 100.0% | 100.0% | 0.0181 | 0.0190 |

## Interpretation

The application engine is compared with a separately implemented fixed-point oracle. A perfect match means both implementations agree on all returned assembly, test and document IDs for this synthetic dataset and the documented class-scope interpretation. It does not prove production correctness or validate rules not represented in the brief.

The explanation structural check covers deterministic offline templates only. It verifies result IDs, permitted evidence IDs and source-record existence; it does not evaluate any LLM or prove semantic truth.

The cost figure is zero because no hosted model was called. It is not a total cost-of-ownership estimate.

## Limits

- The schema does not provide an assembly foreign key for class-linked tests/documents; matching class-level records are treated as applicable when the changed component is used in at least one affected assembly.
- The Day-5 client change message was not present in the supplied email/brief; no hypothetical change is passed off as actual.
- Revision/effectivity, alternate BOMs, PLM permissions and production approval workflows are out of scope.
