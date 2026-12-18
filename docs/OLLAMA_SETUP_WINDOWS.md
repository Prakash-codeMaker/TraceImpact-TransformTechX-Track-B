# Optional local Ollama explanation test (Windows)

This is an optional model-integration test. The deterministic Track B benchmark and application work without Ollama. Default mode makes no model call and uses deterministic explanations.

## 1. Install Ollama

Use the official Windows download: https://ollama.com/download/windows

Ollama's Windows documentation describes a native Windows app and a local API at `http://localhost:11434`: https://github.com/ollama/ollama/blob/main/docs/windows.mdx

## 2. Pull a model

Open PowerShell:

```powershell
ollama pull qwen2.5:1.5b
ollama list
```

The 1.5B model is the lower-resource starting point; `qwen2.5:3b` is an optional larger alternative. Model download size is not the same as peak memory requirement. Actual speed depends on available RAM, CPU/GPU and model settings. Keep deterministic mode if local inference is too slow.

## 3. Prepare the project

Extract the source ZIP, open PowerShell in the `ttx_track_b` folder, and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Set model configuration only in the current PowerShell window:

```powershell
$env:USE_LLM_EXPLAINER = "true"
$env:LLM_PROVIDER = "ollama"
$env:OLLAMA_URL = "http://localhost:11434/api/chat"
$env:OLLAMA_MODEL = "qwen2.5:1.5b"
$env:OLLAMA_TIMEOUT_SECONDS = "240"
$env:OLLAMA_NUM_CTX = "8192"
$env:OLLAMA_KEEP_ALIVE = "5m"
```

## 4. Run the real adapter check before opening the UI

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\run_ollama_test.ps1 -PullModel
python scripts\ollama_smoke_test.py
```

By default the helper tests both `CR-015` and `CR-001`. It prints model name, elapsed time, prompt/output token counts, accepted/fallback/rejected counts, and sample reasons. It exits non-zero if the configured provider is not Ollama, if any explanation falls back, or if the model returns incomplete/ungrounded output. A successful structural check does not prove semantic truth; inspect at least five reasons against source records and record the review.

## 5. Run the web demo

```powershell
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`, select `CR-001` and then `CR-015`, and click **Analyze impact**. The impact IDs always come from deterministic code; the model cannot add or remove affected records.

To return to offline mode:

```powershell
$env:USE_LLM_EXPLAINER = "false"
```

## Optional hosted OpenAI adapter

Only if a hosted API call is desired, install `requirements-openai.txt`, set `USE_LLM_EXPLAINER=true`, `LLM_PROVIDER=openai` and `OPENAI_API_KEY`, then run a limited test. Hosted usage can incur charges; check current price and budget first.

## Reporting honesty

Do not change the evaluation report to claim LLM results until an actual adapter call has completed and at least five explanations have been personally reviewed for factual accuracy and correct citations. Record the model, input/output tokens, elapsed time, cost (if known), and rejected/fallback explanations in `AI_LOG.md`. Local inference avoids hosted model API charges but still uses hardware, electricity and time. Never use real company data in this exercise.
