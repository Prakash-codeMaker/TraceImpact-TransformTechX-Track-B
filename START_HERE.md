# Start here — TraceImpact / TransformTechX Track B

This is the public GitHub source submission for the TransformTechX Track B pre-internship challenge. It uses synthetic data only.

## 1. Install and run

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`. The default mode is deterministic/offline and requires no API key.

## 2. Reproduce the automated checks

```bash
python scripts/run_tests.py
```

The runner expands the original compressed test module and synthetic data fixtures, runs pytest, and removes the temporary files. The recorded project preflight passed 55 tests; see `results/PREFLIGHT_EXECUTION_2026-12-18_FINAL.md`.

## 3. Demonstrate the two important cases

- `CR-001`: the six-board capacitor case for component `CMP-001` / `C-1001`, spanning three product families.
- `CR-015`: a new-supplier/same-spec request. The policy retains affected assemblies but limits tests to incoming inspection and documents to supplier qualification.

The browser UI includes evidence links to the underlying synthetic source rows.

## 4. Read the design and evidence

- `docs/DESIGN_NOTE.md`: why a fixed deterministic workflow is safer than a free-acting agent for exhaustive impact scope.
- `docs/TECHNICAL_MEMO.md`: architecture, assumptions, benchmark, risks and production recommendation.
- `results/evaluation_report.md`: per-request benchmark outcomes.
- `results/LIVE_LLM_PRODUCTION_SMOKE_2026-12-18.md`: two limited hosted explanation smoke tests and the precise fallback counts.

## Important boundaries

The deterministic engine owns impact scope. Model-generated explanations are optional and must be evidence-validated; rejected or missing explanations use deterministic fallback. The dataset is synthetic, class-scope and replacement-equivalence assumptions need client confirmation, and a named engineer must approve any real change. This is a prototype, not a production release system.

A Loom recording has not been made. `submission/LOOM_SCRIPT.md` is only a recording script.
