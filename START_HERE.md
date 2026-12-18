# Start here — TraceImpact / TransformTechX Track B

This is the synthetic Track B prototype for Amit's pre-internship challenge. Start with the technical memo and then run the app locally.

## Fastest Windows run (deterministic mode)

1. Extract the ZIP and open PowerShell in `ttx_track_b`.
2. Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` if PowerShell blocks the script.
3. Run `./run_windows.ps1`; it creates the virtual environment only if needed, installs dependencies and runs the complete preflight before starting the server.
4. Open `http://127.0.0.1:8000` when the server starts.
5. Select `CR-001` to show the six-board C-1001 case. Select `CR-015` to show the supplier/same-spec restrictions. The preflight already checks all 15 requests and all evidence links.

The default is the offline deterministic explanation mode. It has zero hosted API calls and does not require Ollama or an API key.

## Optional real local model

The runtime default is the lighter `qwen2.5:1.5b`; see `docs/OLLAMA_SETUP_WINDOWS.md`, then run `python scripts/ollama_smoke_test.py`. By default it tests both small CR-015 and largest CR-001 and fails on any fallback. The separate `results/GPT6_MANUAL_EXPLANATION_REVIEW.md` documents a conversation-generated sample, not the app adapter. To test the real local adapter, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` if needed, then `./scripts/run_ollama_test.ps1 -PullModel`. It starts Ollama if necessary, downloads `qwen2.5:1.5b` only when you pass `-PullModel`, and tests CR-015 plus CR-001. Do not claim the app LLM adapter was tested until this script exits successfully and you manually review at least five reasons using `results/LLM_MANUAL_REVIEW_TEMPLATE.md`.

## Optional hosted free model (one synthetic request)

Kilo currently documents anonymous access for `:free` models. The official gateway base URL is `https://ai-gateway.kilo.ai/api/v1`. To check the live catalogue and, after explicitly confirming synthetic-only use, run exactly one application-adapter request for CR-015, open PowerShell and run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` followed by `./scripts/run_kilo_test.ps1`. No API key is required. The current default candidate is `nvidia/nemotron-3.5-super-vl:free`; the live catalogue flags it as potentially using prompts for provider improvement. The helper requires you to type `SYNTHETIC-ONLY` and sends only synthetic CR-015 data. Never send confidential or real engineering data. See `docs/KILO_FREE_SETUP.md` for details.

## Before sharing with Amit

- Read `submission/TECHNICAL_MEMO.pdf` and `submission/DESIGN_NOTE.pdf`.
- Fill in the actual human hours in `SUBMISSION.md`.
- If Amit sends the Day-5 client requirement change, update the implementation and `docs/MID_PROJECT_CHANGE.md`; do not invent a change.
- Record the demo using `submission/LOOM_SCRIPT.md` and put the real Loom URL into `SUBMISSION.md`.
- Do not describe the prototype as production-ready. It uses synthetic data and requires engineer approval for any real engineering change.

## Alternative model-generated explanation sample

Run `python scripts/validate_gpt6_manual_sample.py` to revalidate the saved GPT-6 conversation-generated CR-015 sample. Run `python scripts/run_all_checks.py` for all deterministic preflight checks. This does not call a model; it reproduces the structural evidence check and reports that the sample was not produced by the in-app adapter.

A second GPT-6 conversation-generated sample covers five selected records from the larger CR-001 case. Revalidate it with `python scripts/validate_gpt6_cr001_sample.py`. It is a no-cost model-written alternative sample, not a live Ollama/OpenAI application-adapter run; do not report application adapter token or latency metrics from it.

## Explanation quality notes

`results/CR015_FACTUAL_CROSSCHECK.md` records an assistant-performed source-row cross-check for the seven CR-015 example explanations. It is not a candidate-authored human review; personally inspect at least five explanations before sending the assignment.
