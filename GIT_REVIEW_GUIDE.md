# TraceImpact — reviewer guide

This public repository contains the runnable core source and review evidence for the TransformTechX Track B change-impact assignment.

## Suggested review order

1. `START_HERE.md` — local setup and demo flow.
2. `SUBMISSION.md` — executive summary, measured results and limitations.
3. `docs/DESIGN_NOTE.md` — why the deterministic workflow owns impact scope.
4. `docs/TECHNICAL_MEMO.md` — implementation, benchmark, assumptions and production risks.
5. `app/impact_engine.py` — authoritative deterministic impact calculation.
6. `app/explanation.py` — optional constrained explanation layer and deterministic fallback.
7. `data/dataset_bundle.json.gz.b64` — synthetic records and independent ground truth. The application decodes this bundle at startup.
8. `results/` — benchmark report, validation evidence and live smoke-test limitations.

## Reproduce locally

```bash
python -m venv .venv
python -m pip install -r requirements.txt
python scripts/run_tests.py
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`. Use `CR-001` for the six-board capacitor case and `CR-015` for the supplier / same-spec restriction.

## Evidence boundaries

- The 15-request, 278-item, 100% precision/recall result is a benchmark against an independent oracle on synthetic data and the documented rule interpretation only.
- The separate hosted Kilo smoke tests are limited to two synthetic requests; exact accepted/fallback counts and gateway-reported cost are in `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`.
- Candidate-authored semantic review, a Loom recording, actual human-hours tracking and confirmation of the class-scoped test/document assumption remain outstanding.
- This is not production-ready and must not be used to release a real engineering change. Human engineer approval and security controls are required.

## Data and configuration

All challenge records in the dataset bundle are synthetic. `.env.example` contains placeholders only. Never commit a real `.env` file, provider key or confidential engineering record.
