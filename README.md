# TraceImpact — TransformTechX Track B

TraceImpact is a deterministic engineering change-impact analysis prototype with an optional AI explanation layer. The impact engine computes the affected scope from the supplied synthetic engineering data; the language model is used to explain computed results, not to decide the scope.

## Reviewer quick start

1. Read [START_HERE.md](START_HERE.md) for the review path.
2. Read [GIT_REVIEW_GUIDE.md](GIT_REVIEW_GUIDE.md) for the repository layout and evaluation notes.
3. Read [SUBMISSION.md](SUBMISSION.md) for the submission summary.
4. Run the local checks below.

## Run locally

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/run_all_checks.py
pytest -q
uvicorn app.main:app --reload
```

Open the local URL printed by Uvicorn. On Windows, `run_windows.ps1` is also provided.

## Project structure

- `app/`: API, deterministic impact engine, explanation adapter, and web UI.
- `data/`: synthetic engineering data, change requests, ground truth, and test fixtures.
- `docs/`: architecture, technical memo, provider setup, and project notes.
- `results/`: evaluation outputs, validation evidence, and model smoke-test reports.
- `scripts/`: dataset generation, validation, evaluation, smoke tests, and packaging.
- `tests/`: automated tests.
- `submission/`: reviewer-facing PDFs, walkthrough script, and demo checklist.
- `reference/`: supplied candidate brief used for the assignment.

## Validation snapshot

The recorded preflight reports **55 automated tests passing** and a **15-change-request synthetic evaluation**. The synthetic benchmark contains 278 expected impact items, with 278 true positives, 0 false positives, and 0 false negatives. These are results on the supplied synthetic benchmark, not a claim of production accuracy on real engineering systems.

The 18 December 2026 live explanation smoke report records two hosted test requests (CR-001 and CR-015). See `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md` for the exact accepted/fallback counts and limitations. The deterministic engine remains authoritative for impact scope.

## Live demos

- Track B application: https://traceimpact-track-b.vercel.app
- Live AI explanation demo: https://traceimpact-live-ai.vercel.app

## Configuration and safety

Copy `.env.example` to `.env` and fill only the provider credentials you choose to use. Never commit `.env`, API tokens, or credentials. The included data is synthetic. See the provider setup guides in `docs/`.

## Known submission limitations

- A Loom walkthrough recording has not been included; `submission/LOOM_SCRIPT.md` is the recording script.
- Human review is not claimed for the model-generated explanation samples; see the manual-review notes in `results/`.
- Reported runtime and model-smoke numbers are limited to the documented test conditions.

## License

This repository is provided for evaluation of the TransformTechX Track B pre-internship assignment. Contact the author before reusing the project or datasets outside that evaluation context.
