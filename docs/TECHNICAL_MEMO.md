# Technical memo: TraceImpact change-impact analysis

**To:** TransformTechX engineering review team  
**From:** Prakash Chand Jain  
**Track:** B - Design and test an agent (change impact)  
**Date:** 18 December 2026  
**Status:** Synthetic prototype; actual Day-5 client change message not present in the reviewed materials

## Executive answer

I recommend a deterministic rules workflow with an optional LLM explanation layer, not a free-acting agent for deciding impact scope. On the current synthetic benchmark, the engine matched a separately implemented answer key for all 15 change requests: **100.00% micro precision and 100.00% micro recall across 278 expected impact items**, with 0 false positives and 0 false negatives. The local impact function averaged **0.0314 ms** per request in this run (median 0.0244 ms, p95 0.0887 ms, max 0.2617 ms). These figures apply only to this generated dataset and the written rule interpretation; they are not production accuracy or end-to-end latency guarantees.

The required difficult case is covered: capacitor `C-1001` (`CMP-001`) appears on six boards across three products. The engine finds all six direct uses, their parent modules and all three product roots.

## What was built

The synthetic dataset contains 3 products, 20 assemblies, 150 components, 190 BOM placements, 40 tests, 40 controlled documents and 15 change requests. All 150 generated components are used in the BOM. The six-board capacitor case spans all three product families. The generated replacement requests use same-class synthetic substitutes to keep the sample catalogue coherent; the runtime does not impose this as a client rule because the brief does not require it. The engine verifies the replacement catalogue reference but explicitly warns that engineering equivalence is not assessed. Reverse indexes by affected assembly and component class restrict test/document candidate lookup to relevant rows.

The engine finds direct BOM uses, traverses each parent chain to the product root, and applies the supplied test and document rules. Reverse indexes by assembly and component class restrict test/document candidate inspection to records that can apply to the current impact set. For new-supplier/same-spec requests it retains the affected assembly list but limits tests to incoming inspection and documents to supplier qualification. Every returned item carries source IDs, including the component and relevant BOM/hierarchy records where applicable.

The answer key is not computed by the application algorithm. The app uses queue-based upward traversal; the oracle independently computes transitive parent closure by repeatedly scanning parent relationships until no new assembly is found. The evaluator checks IDs, duplicates, evidence references and explanation structure for all 15 requests. The test/document indexes are exercised with an extra record matching both assembly and class rules to ensure both explanations and evidence paths are retained.

## Results

| Measure | Result | Interpretation |
|---|---:|---|
| Requests evaluated | 15 / 15 | All generated change requests |
| Expected impact items | 278 | Assembly, test and document records combined |
| True positives / false positives / false negatives | 278 / 0 / 0 | Exact match against the independent oracle |
| Micro precision / recall / F1 | 100.00% / 100.00% / 100.00% | Synthetic benchmark only |
| Engine-only mean / median / p95 / max | 0.0314 / 0.0244 / 0.0887 / 0.2617 ms | 5 warm-ups and 100 samples per request; excludes HTTP, serialization and model inference |
| Deterministic explanation checks | 278 / 278 | Structural result/evidence ID and source-record check; not an LLM semantic test |
| Broken evidence references / duplicate output IDs | 0 / 0 | Across all 15 API responses |
| Offline benchmark model calls / tokens / API cost | 0 / 0 / $0.00 | Deterministic benchmark only; hardware and other local costs excluded |

A separate GPT-6 conversation-generated CR-015 sample contains seven explanations. It passed structural record/evidence allow-list checks and was cross-checked against synthetic source rows; it was not produced by the application adapter and is not candidate-authored semantic review. Separately, the deployed live explanation interface completed two Kilo AI Gateway smoke tests using synthetic data (see `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`). For CR-001, 46 of 63 model explanations were accepted and 17 used deterministic fallback; for CR-015, 6 of 7 were accepted and 1 used fallback. The gateway reported $0.00 for both requests. The model's explanations were constrained to already-computed impact records and their source evidence; a rejected explanation never changed the impact set. These two smoke tests demonstrate a limited live path, not general LLM accuracy or candidate-authored semantic approval. The local preflight made no live inference call because DNS from that environment could not resolve the gateway (see `results/KILO_LIVE_ATTEMPT_BLOCKED_2026-12-18.md`). Other hosted-provider adapters are covered by mocked protocol/safety tests only. The earlier Groq attempt was rejected at the provider edge before inference and was not retried. Five assistant-generated CR-015 explanations were separately source-row audited (four pass, one conditional on the class-scope assumption); see `results/AI_REASON_SOURCE_AUDIT_CR015.md`.

## Architecture decision

A fixed workflow is the safer fit because the impact rules are explicit and missing items are the highest-risk error. Deterministic code owns scope calculation; a model may rephrase verified evidence but cannot add or remove impact IDs. Exact record-ID and evidence-ID allow-lists reject explanations that cite unknown records or unrelated evidence. Missing or rejected explanations fall back to deterministic text and are counted in run telemetry. A named engineer remains the release approver.

## Principal risks and assumptions

1. **Class-level scope is underspecified.** The schema has a component-class field for tests and documents but no assembly ID on those class-level records. This implementation treats a matching class-level record as applicable whenever at least one assembly is affected. The client should confirm this interpretation.
2. **Replacement equivalence is not assessed.** Generated substitute parts are same-class for dataset realism, but the API does not reject a different-class replacement because the brief does not specify that rule. Existence is checked; engineering must separately verify specifications, ratings, footprint, package and qualification data.
3. **Real PLM complexity is absent.** Revision effectivity, date/lot/serial range, alternate BOMs, approved substitutes, change status and lifecycle policy are not described in the brief.
4. **LLM and approval controls are not production-validated.** A limited deployed Kilo live interface smoke test is recorded for two synthetic requests, but it is not a broad model-quality evaluation and no candidate-authored semantic review is claimed. The local preflight could not reach Kilo because of a DNS failure. Other hosted-provider adapters have mocked protocol/safety tests only. Authentication, role checks, durable append-only audit, retention and access controls are not implemented.
5. **The UI is a prototype.** API and static assets are tested; a browser-level interactive run must still be completed on the candidate's machine.

## What would change the answer most?

The most consequential assumption is the scope of class-linked tests and documents. If the client's actual records attach class requirements to specific assemblies rather than globally, the test/document set must be narrowed using that association. That could change results and the data model. I would confirm it before integration.

## Production recommendation

Do not deploy this prototype to release real engineering changes. Before a pilot, confirm class scope and substitute-equivalence rules, add revision/effectivity support, validate BOM versions as acyclic graphs, integrate read-only PLM data, persist immutable run snapshots and provenance, implement RBAC, and require authenticated engineer approval. Run a client-owned golden set with independently reviewed expected answers and audit every model explanation.

## Alignment with the scoring rubric

| Weight | Review dimension | Evidence in this submission |
|---:|---|---|
| 25% | Working demo | FastAPI service, one-page UI, source-record lookup, automated tests and run instructions |
| 20% | Critical thinking | Fixed-workflow choice, independent oracle, explicit assumptions and honest client-change status |
| 20% | Technical depth | Synthetic generator, graph traversal, change-type filtering, evidence provenance and benchmark |
| 15% | Business judgement | Low-cost offline baseline, production risks and human approval boundary |
| 10% | Communication | Executive memo, design note and five-minute Loom walkthrough script |
| 10% | AI use and honesty | AI log, output validation, documented corrections and explicit limitations |

## Current project status

No separate Day-5 client change message was present in the supplied email thread or challenge attachment reviewed for this build. I have not fabricated a change. `docs/MID_PROJECT_CHANGE.md` records the status and the regression process to apply when the actual instruction arrives. The initial submission email with PDFs was sent to Amit on 18 December; Amit replied that the PDFs did not open and requested a Git repository for evaluation. No Loom recording is claimed. The refreshed local preflight passed 55 tests and real Uvicorn HTTP checks; see `results/PREFLIGHT_EXECUTION_2026-12-18_FINAL.md`. The separate deployed live explanation smoke test is documented in `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`.
