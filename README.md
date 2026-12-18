# TraceImpact — TransformTechX Track B

TraceImpact is a deterministic engineering change-impact analysis prototype with an optional AI explanation layer. The impact engine computes the affected scope from synthetic engineering data; an optional language model explains computed results but cannot decide which records are in scope.

## Reviewer quick start

1. Read [START_HERE.md](START_HERE.md) for setup and the demonstration flow.
2. Read [GIT_REVIEW_GUIDE.md](GIT_REVIEW_GUIDE.md) for the recommended evaluation path.
3. Read [SUBMISSION.md](SUBMISSION.md) for the measured results and limitations.
4. Review [the design note](docs/DESIGN_NOTE.md) and [technical memo](docs/TECHNICAL_MEMO.md).
5. Reproduce the automated checks with `python scripts/run_tests.py`.

## Run locally

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/run_tests.py
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`. The default mode is offline and deterministic; no API key or hosted model call is required.

## Project structure

- `app/`: FastAPI service, deterministic impact engine, optional explanation adapters, and web UI.
- `data/dataset_bundle.json.gz.b64`: complete synthetic data tables and independent ground truth in a compressed text bundle. The app loads it directly; the test runner expands temporary JSON fixtures.
- `docs/`: design note, technical memo, client clarifications and local model setup.
- `results/`: benchmark metrics, validation summary, preflight record and limited live-model smoke-test evidence.
- `scripts/run_tests.py`: expands and runs the original 55-test suite, then removes temporary fixtures.
- `tests/test_engine.py.gz.b64`: compressed original test source used by the runner.
- `submission/`: walkthrough script and reviewer demo checklist.
- `reference/`: supplied candidate brief (where included).

## Validation snapshot

The recorded preflight reports **55 automated tests passing** and a **15-change-request synthetic evaluation**. The synthetic benchmark contains 278 expected impact items, with 278 true positives, 0 false positives, and 0 false negatives. These are results on the supplied synthetic benchmark, not production accuracy on real engineering systems. See [evaluation details](results/evaluation_report.md) and [validation notes](results/validation_summary.md).

The separate 18 December live explanation smoke report records two hosted synthetic test requests (CR-001 and CR-015). See [live smoke-test results](results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md) for accepted/fallback counts and limitations. The deterministic engine remains authoritative for impact scope.

## Live demos

- Track B deterministic application: https://traceimpact-track-b.vercel.app
- Live AI explanation interface: https://traceimpact-live-ai.vercel.app

Both demos use synthetic challenge data only. Do not submit confidential or real engineering records.

## Configuration and safety

Copy `.env.example` to `.env` only when enabling an optional provider. Never commit `.env`, API tokens or credentials. Keep the default offline mode for a zero-hosted-call demonstration. The included data is synthetic.

## Known submission limitations

- A Loom walkthrough recording has not been created; `submission/LOOM_SCRIPT.md` is a script, not a recording.
- Candidate-authored semantic review, actual human-hours tracking, and client confirmation of the class-linked test/document assumption remain outstanding.
- The benchmark and live model-smoke figures are limited to the documented synthetic test conditions.
- This prototype is not production-ready and must not release real engineering changes.

## License

This repository is provided for evaluation of the TransformTechX Track B pre-internship assignment. Contact the author before reusing the project or datasets outside that evaluation context.
