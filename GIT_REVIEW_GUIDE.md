# TraceImpact — reviewer guide

This repository contains the complete source project and supporting evidence for the TransformTechX Track B change-impact assignment.

## Suggested review order

1. `START_HERE.md` — fastest local setup and demo flow.
2. `SUBMISSION.md` — executive summary, measured results, links and explicit limitations.
3. `docs/DESIGN_NOTE.md` — why a deterministic workflow owns impact scope.
4. `docs/TECHNICAL_MEMO.md` and `submission/TECHNICAL_MEMO.pdf` — implementation, metrics, assumptions and production risks.
5. `app/impact_engine.py` — authoritative deterministic impact calculation.
6. `app/explanation.py` — optional constrained explanation layer and safe deterministic fallback.
7. `data/` — synthetic products, assemblies, components, BOM lines, change requests, tests, documents and ground truth.
8. `tests/test_engine.py` and `results/` — regression coverage, independent benchmark, evidence checks and smoke-test reports.

## Reproduce locally

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/run_all_checks.py
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`. Use `CR-001` for the six-board capacitor case and `CR-015` for the supplier / same-spec restriction.

## Evidence boundaries

- The 15-request, 278-item, 100% precision/recall result is a benchmark against an independent oracle on synthetic data and the documented rule interpretation only.
- The separate hosted Kilo smoke tests are limited to two synthetic requests; their accepted/fallback counts and gateway-reported cost are documented in `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`.
- A candidate-authored semantic review, Loom recording, actual human-hours figure and confirmation of the class-scoped test/document assumption remain outstanding.
- This is not production-ready and must not be used to release a real engineering change. Human engineer approval and security controls are required.

## Data and configuration

All challenge records in `data/` are synthetic. `.env.example` contains placeholders only. Never commit a real `.env` file, provider key or confidential engineering record. See `docs/` for provider-specific privacy, free-tier and setup notes.
