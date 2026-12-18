# SUBMISSION.md

**Name:** Prakash Chand Jain  
**Track:** B - Design and test an agent (change impact)  
**Why this track:** The challenge is primarily about trustworthy AI design: complete impact calculation, evidence traceability and measured correctness.

**Hours spent (honest):** Not tracked in the project files; candidate must enter actual focused human hours before final hand-in. No estimate is fabricated.  
**Money spent:** $0 in hosted API charges for the included offline benchmark; local machine/hosting overhead excluded.

## My answer in 3 lines

TraceImpact uses deterministic multi-level BOM traversal and explicit change rules to identify affected assemblies, tests and documents, with source IDs for each result.  
On 15 synthetic change requests, it matched an independently implemented oracle with 100% micro precision and 100% micro recall across 278 expected impact items.  
The optional LLM can explain verified results but cannot select the impact set; a named engineer must approve any real change.

## Key numbers

- Change requests: 15 / 15
- True positives / false positives / false negatives: 278 / 0 / 0
- Micro precision / recall / F1: 100% / 100% / 100%
- Engine-only mean / median / p95 / max: 0.0314 / 0.0244 / 0.0887 / 0.2617 ms (100 samples per request after 5 warm-ups; local function only)
- Deterministic explanation structural checks: 278 / 278
- Evidence-reference integrity: 0 broken references and 0 duplicate output IDs across the complete API run
- Automated test suite: 55 passed (fresh run on 18 December 2026).
- The offline benchmark itself uses no model calls or tokens. A separate production smoke test of the live explanation interface used Kilo AI Gateway on synthetic CR-001 and CR-015 data: CR-001 accepted 46/63 model explanations and safely fell back for 17; CR-015 accepted 6/7 and fell back for 1. The gateway reported $0.00 on both runs. Details are in `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`. Five GPT-6 conversation-generated CR-015 reasons were source-row audited separately in `results/AI_REASON_SOURCE_AUDIT_CR015.md`; those are not application-generated results.

## Links

- Loom: not recorded. Use `submission/LOOM_SCRIPT.md` to record the live interface (maximum five minutes).
- Memo PDF: `submission/TECHNICAL_MEMO.pdf`
- Design note PDF: `submission/DESIGN_NOTE.pdf`
- Live deterministic impact API/demo: https://traceimpact-track-b.vercel.app (synthetic dataset; authoritative scope decisions remain deterministic).
- Live LLM explanation interface: https://traceimpact-live-ai.vercel.app (public, synthetic-only; Kilo `nvidia/nemotron-3.5-super-vl:free`; model explanations are evidence-validated; unaccepted results fall back to deterministic wording).
- Local run for the full source project: `uvicorn app.main:app --host 127.0.0.1 --port 8000` and open `http://127.0.0.1:8000`
- Full preflight: `python scripts/run_all_checks.py`

## How to run (max 5 steps)

1. Create and activate a virtual environment: `python -m venv .venv` then activate it.
2. Install core dependencies: `python -m pip install -r requirements.txt`.
3. Run the full preflight: `python scripts/run_all_checks.py`.
4. Start the app: `uvicorn app.main:app --host 127.0.0.1 --port 8000`.
5. Open `http://127.0.0.1:8000`; use `CR-001` for the six-board capacitor case and `CR-015` for supplier/same-spec restrictions.

## The one assumption that would change my answer most if it were wrong

Whether class-linked tests and documents apply globally to the changed component class or only to specific affected assemblies. The supplied schema does not give class-linked rows an assembly association, so this is explicitly documented and requires client confirmation.

## What I cut, and what I would do next with 2 more weeks

I did not build the optional free-acting agent or MCP server because the core deterministic design and measured baseline take priority. Next I would obtain a client-approved golden dataset, confirm substitute equivalence and class-scope semantics, implement revision/effectivity support, run a real LLM adapter and semantic review, add authenticated engineer approval and append-only audit storage, then compare a constrained tool-using agent against the fixed workflow as a stretch experiment.

## Mid-project change: what I changed and why (3 lines)

No separate Day-5 client change message was found in the supplied materials or reviewed email thread as of 18 December 2026. I did not invent a requirement. The rules are isolated and the independent answer key can be regenerated; when the actual change arrives, I will record it, add a failing/passing regression test, and rerun all 15 requests.

## Important limitations

This is a synthetic prototype, not a production engineering-change release system. The 100% benchmark result is conditional on the generated data and documented rule interpretation. Live Kilo inference is now verified through the separate production interface; it accepted 46/63 CR-001 explanations and 6/7 CR-015 explanations after strict record/evidence checks, with deterministic fallback for the rest and $0.00 gateway-reported cost. Candidate-authored semantic review, browser-level click-through testing and Loom recording are not claimed. Kilo’s official API base URL and public model catalogue were rechecked on 18 December 2026; the adapter now uses `https://ai-gateway.kilo.ai/api/v1`, and `scripts/run_kilo_test.ps1` performs a one-request synthetic CR-015 run after confirming the live free model and obtaining a synthetic-only acknowledgement. The Groq Free-plan smoke attempt was made once from an isolated preview; Groq's Cloudflare edge rejected it with HTTP 403 / Error 1010 (`browser_signature_banned`) before returning a model response and explicitly prohibited retrying that user-agent. The existing secret was restored to production-only scope and temporary preview flags were disabled. The adapter's 55 tests are protocol/safety tests using mocked responses, not live provider evidence. Guarded OpenRouter (`z-ai/glm-5.3:free`), Cohere trial, Cloudflare Workers AI, Gemini AI Studio Free, NVIDIA NIM prototype, Kilo anonymous `:free`, Vaaya Free, Synap Free and KRAFTON Raon temporary Free Use adapters are implemented. None has been run live; no new API keys are configured, and the separate live interface checks the catalogue before each batched inference request. The live public catalogue was independently inspected for this audit and the candidate model default was updated to `nvidia/nemotron-3.5-super-vl:free`; the live smoke run is recorded in `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`. The helper requires `SYNTHETIC-ONLY`, because the catalogue flags provider prompt-improvement use. Use `python scripts/free_provider_smoke_test.py vaaya CR-015`, `synap CR-015` or `raon CR-015` only after checking current free eligibility; Raon additionally requires the account's training/improvement opt-out, and all tests send synthetic CR-015 only. For the other adapters, see `docs/FREE_INFERENCE_PROVIDER_OPTIONS.md` and the individual setup guides. See `results/PREFLIGHT_EXECUTION_2026-12-18_FINAL.md`, `results/AI_REASON_SOURCE_AUDIT_CR015.md`, `docs/TECHNICAL_MEMO.md`, `docs/FREE_INFERENCE_PROVIDER_OPTIONS.md`, `docs/KILO_FREE_SETUP.md`, `docs/VAAYA_FREE_SETUP.md`, `docs/SYNAP_FREE_SETUP.md`, `docs/RAON_FREE_SETUP.md`, `results/validation_summary.md` and `results/GROQ_PREVIEW_SMOKE_ATTEMPT_2026-12-17.md`.
