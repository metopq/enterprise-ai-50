# Enterprise AI 50

**50 zero-dependency Python tools for businesses tracking Hugging Face models, token spend, RAG quality, MCP security, and compliance.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](pyproject.toml)

## 5 Tool Suites (50 Working Utilities)

1. **Hugging Face & Model Governance (`hf_01` – `hf_10`)**: model card auditor, commercial license checker, GPU VRAM estimator, FP16/FP8/INT4 quantization matrix, safe `safetensors` header parser, parameter estimator, context cost tracker, embedding mismatch checker, deprecated model scanner, composite risk scorer.
2. **Token & FinOps Cost Tracking (`fin_11` – `fin_20`)**: BPE token estimator, multi-provider price comparator, prompt-cache savings calculator, runaway agent loop projector, per-tenant budget gate, batch vs realtime savings, reasoning-token overhead, context bloat detector, JSON vs CSV token efficiency, 30/90-day burn-rate forecaster.
3. **RAG, Data & Document Tracking (`rag_21` – `rag_30`)**: chunk/overlap planner, duplicate chunk remover, PII redactor, citation coverage scorer, stale-doc detector, Markdown table sanity checker, JSON schema checker, invisible Unicode sanitizer, Recall@K evaluator, document drift ratio.
4. **Agent Governance, MCP & Security (`sec_31` – `sec_40`)**: `mcp.json` auditor, tool-poisoning prompt-injection scanner, tool-schema bloat profiler, secret/token leak scanner (OpenAI/GitHub/AWS/HF/Slack), destructive action gate, loop detector, SHA-256 tool hash pinner, RBAC scope checker, SSRF URL allowlist, hash-chained audit log.
5. **Compliance, Evaluation & Ops (`ops_41` – `ops_50`)**: EU AI Act Annex III classifier, SLA "nines" downtime calculator, Wilson 95% confidence interval, p50/p95/p99 latency percentiles, A/B prompt z-test, dataset dedup/split, SARIF 2.1.0 builder, alert threshold evaluator, rate-limit simulator, readiness scorecard.

## Quickstart

```bash
pip install -e .
entai list
entai run hf_03_vram_estimator --args '{"params_billions": 70, "bits": 4}'
entai run fin_13_cache_savings_calc --args '{"cached_prefix_tokens": 12000, "calls_per_day": 5000}'
entai run sec_34_secret_leak_scan --args '{"text": "check this log"}'
```

## Run All 50 Tool Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT License — © 2026 Rashid (`metopq`).
