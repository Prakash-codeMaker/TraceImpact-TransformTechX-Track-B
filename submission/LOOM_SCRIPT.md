# Five-minute Loom walkthrough — TraceImpact

**Status:** Script prepared; no Loom recording has been created or uploaded.

**Live interface:** https://traceimpact-live-ai.vercel.app

## 0:00–0:35 — Answer first

Say: “TraceImpact separates impact decisions from explanation. A deterministic rule engine decides which assemblies, tests and documents are affected. A live language model only explains those already-verified results and cites evidence. Every result still needs engineer sign-off.”

Show the live interface and point to the decision-boundary note.

## 0:35–1:20 — Show the model status

Show the selected change request and “Run live explanation”. Explain that the interface checks the public Kilo model catalogue for zero input/output price before sending synthetic data. It uses `nvidia/nemotron-3.5-super-vl:free`; the adapter does not send an Authorization key and does not permit paid fallback.

## 1:20–2:40 — Demonstrate CR-001

Select `CR-001` and run the live explanation. Show the scope (15 assemblies, 27 tests and 21 documents), model name, accepted explanation count, deterministic fallback count, tokens, latency and reported cost. Verified smoke-test figures: 46 of 63 explanations passed record/evidence validation; 17 were rejected and retained the deterministic explanation. The gateway reported $0.00.

Open an evidence link and show that every displayed impact item has source evidence. Point out the LIVE AI and RULE FALLBACK labels.

## 2:40–3:35 — Supplier-only change

Select `CR-015` and run it. Show the policy: assemblies remain in scope, tests are restricted to incoming inspection, and documents to supplier qualification. Verified smoke test: 6 of 7 explanations passed validation, 1 safely fell back, reported cost $0.00.

## 3:35–4:30 — Evaluation and design choice

Explain that the offline evaluation covers 15 synthetic change requests and 278 expected impact items, matched against an independently implemented oracle. The 100% precision/recall figures apply only to that synthetic benchmark and its stated assumptions; they are not an LLM accuracy score.

## 4:30–5:00 — Limitations

Say: “The LLM cannot add or remove impact records. Its reasons are checked against each row’s own evidence IDs; anything that fails validation uses deterministic wording. The dataset is synthetic, substitution equivalence and the class-linked test/document assumption need client confirmation, and a named engineer must approve any real change. This is a prototype, not a production release system.”

## Recording checklist

- Record the browser showing `https://traceimpact-live-ai.vercel.app`.
- Keep the video under five minutes.
- Demonstrate both `CR-001` and `CR-015`.
- Keep model status, counts, token usage, latency and cost visible.
- Keep API keys and personal notifications out of view.
- Do not describe the 100% deterministic benchmark as an LLM accuracy score.
