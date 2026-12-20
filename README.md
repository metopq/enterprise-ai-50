# enterprise-ai-50

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Dependencies: Zero](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](#installation)
[![Tools: 50](https://img.shields.io/badge/tools-50%20zero--dep-purple.svg)](#complete-50-tool-catalog)
[![GitHub Action](https://img.shields.io/badge/Marketplace-GitHub%20Action-green.svg)](#github-actions-marketplace)

**The Institutional Zero-Dependency Swiss Army Knife for Enterprise AI Governance, FinOps, RAG Engineering, MCP Security, and Regulatory Ops.**

`enterprise-ai-50` ships **50 production-grade Python utilities** across **5 enterprise pillars**—every single one built on the Python standard library with **zero third-party dependencies**, zero telemetry, and sub-millisecond offline execution.

---

## Executive Summary & Why It Exists

Enterprise AI teams repeatedly rewrite the same fragile helper scripts for model-card auditing, VRAM sizing, prompt-cache ROI, PII redaction, MCP tool-poisoning detection, Wilson confidence intervals, and SARIF export. Meanwhile, production risk continues to compound:

- **76% of enterprise output tokens** now come from agentic products—up from **3%** a year prior ([OpenAI, Dec 2026](https://openai.com/index/enterprise-ai-in-2027/)).
- **87% of enterprises** cannot report last month's AI agent costs on demand, and **98%** report shadow AI outside sanctioned tooling ([Klique 2026–2027 State of Enterprise AI Survey](https://klique.ai/the-control-gap-2026-2027/)).
- **49.8% of organizations** experienced an unauthorized agent action in the past 12 months ([AccuKnox / McKinsey / Gartner, Dec 2026](https://accuknox.com/blog/enterprise-ai-strategy-2027)).

`enterprise-ai-50` consolidates the entire operational toolkit into one auditable, air-gap-safe package that plugs straight into CI/CD pipelines, notebooks, internal platforms, and governance reviews.

---

## Platform Architecture

```mermaid
flowchart LR
    CLI["Unified CLI & Registry\n(tools/cli.py)"] --> HF["Pillar 1: HF Governance\n(hf_01 .. hf_10)"]
    CLI --> FIN["Pillar 2: Token FinOps\n(fin_11 .. fin_20)"]
    CLI --> RAG["Pillar 3: RAG & Data Prep\n(rag_21 .. rag_30)"]
    CLI --> SEC["Pillar 4: Agent & MCP Security\n(sec_31 .. sec_40)"]
    CLI --> OPS["Pillar 5: Compliance & Ops\n(ops_41 .. ops_50)"]
    HF --> Out["Structured JSON / SARIF 2.1.0 / CI Gates"]
    FIN --> Out
    RAG --> Out
    SEC --> Out
    OPS --> Out
```

---

## Complete 50-Tool Catalog

### Pillar 1 — Hugging Face & Open-Weights Governance (`tools/hf_governance.py`)

| ID | Function | Institutional Purpose |
| :--- | :--- | :--- |
| `01` | `hf_01_model_card_audit` | Audit a Hugging Face `README.md` model card for enterprise readiness sections. |
| `02` | `hf_02_license_check` | Classify a model license ID for commercial enterprise deployment. |
| `03` | `hf_03_vram_estimator` | Estimate GPU VRAM (GB) required to serve a Hugging Face model. |
| `04` | `hf_04_quant_size_matrix` | Compare storage and memory footprints across `FP16`, `FP8`, `INT8`, `INT4`, and `Q4_K_M`. |
| `05` | `hf_05_safetensors_header_parse` | Safely inspect a `safetensors` binary header without loading weights or pickle. |
| `06` | `hf_06_param_counter` | Estimate transformer parameter count (billions) from `config.json` architecture fields. |
| `07` | `hf_07_context_window_cost` | Track monthly input cost from growing context windows. |
| `08` | `hf_08_embedding_compat_check` | Catch silent RAG vector-index vs. query embedding model mismatches. |
| `09` | `hf_09_deprecated_model_scan` | Flag legacy/deprecated model IDs in repos before production outages. |
| `10` | `hf_10_model_risk_score` | Composite `0–100` enterprise governance risk score for adopting any open-weights model. |

### Pillar 2 — Token & Agent FinOps (`tools/token_finops.py`)

| ID | Function | Institutional Purpose |
| :--- | :--- | :--- |
| `11` | `fin_11_token_estimate` | Fast zero-dependency BPE-style token estimator (~4 chars/token + punctuation/number overhead). |
| `12` | `fin_12_provider_cost_compare` | Compare per-request and 100k-request cost across frontier and open-weight providers. |
| `13` | `fin_13_cache_savings_calc` | Calculate monthly and annual dollar savings from prompt caching. |
| `14` | `fin_14_loop_cost_projector` | Project worst-case blast radius of a runaway autonomous agent loop. |
| `15` | `fin_15_tenant_budget_check` | Enforce per-customer or per-department AI spending ceilings. |
| `16` | `fin_16_batch_vs_realtime` | Quantify savings from moving async enterprise jobs to Batch APIs. |
| `17` | `fin_17_reasoning_overhead` | Track hidden reasoning/thinking token multiplier impacting output bills. |
| `18` | `fin_18_context_bloat_detector` | Flag MCP/tool schema bloat dominating every single API call. |
| `19` | `fin_19_format_token_efficiency` | Compare JSON vs. compact CSV token cost for sending structured enterprise tables to LLMs. |
| `20` | `fin_20_monthly_burn_forecast` | Forecast 30-day and 90-day AI spend run-rate with trend detection. |

### Pillar 3 — RAG & Enterprise Data Hygiene (`tools/rag_data.py`)

| ID | Function | Institutional Purpose |
| :--- | :--- | :--- |
| `21` | `rag_21_chunk_plan` | Calculate optimal chunk count and overlap overhead for RAG indexing. |
| `22` | `rag_22_dedup_chunks` | Detect exact and whitespace-normalized duplicate chunks inflating vector DB costs. |
| `23` | `rag_23_pii_redact` | Redact emails, phones, SSNs, and card-like numbers before sending docs to external LLMs. |
| `24` | `rag_24_citation_coverage` | Score what fraction of sentences in an AI answer carry bracketed citations (`[1]`). |
| `25` | `rag_25_doc_freshness` | Flag stale knowledge-base documents before RAG agents serve outdated policy. |
| `26` | `rag_26_table_sanity` | Validate Markdown table column counts to catch broken PDF-to-MD extractions. |
| `27` | `rag_27_json_schema_check` | Verify structured LLM JSON outputs contain all required enterprise fields. |
| `28` | `rag_28_unicode_sanitizer` | Strip zero-width, bidi-override, and invisible prompt-injection Unicode characters. |
| `29` | `rag_29_retrieval_recall` | Compute `Recall@K` for enterprise RAG evaluation pipelines. |
| `30` | `rag_30_doc_diff_ratio` | Measure line-level drift between two document revisions to decide when to re-embed. |

### Pillar 4 — Agent & MCP Security (`tools/agent_security.py`)

| ID | Function | Institutional Purpose |
| :--- | :--- | :--- |
| `31` | `sec_31_mcp_config_audit` | Audit an `mcp.json` configuration for risky commands, missing pinning, or plain secrets. |
| `32` | `sec_32_tool_poison_scan` | Detect hidden prompt-injection or cross-tool directives inside MCP tool descriptions. |
| `33` | `sec_33_schema_bloat_profiler` | Profile per-tool JSON schema token overhead so teams trim bloated MCP servers. |
| `34` | `sec_34_secret_leak_scan` | Scan prompts, logs, or diffs for leaked OpenAI, GitHub, AWS, Hugging Face, or Slack tokens. |
| `35` | `sec_35_destructive_action_gate` | Require human approval before agents execute destructive actions. |
| `36` | `sec_36_agent_loop_detect` | Detect stuck agents repeating the same tool call in a loop. |
| `37` | `sec_37_tool_hash_pin` | Pin SHA-256 hash of an MCP tool definition to catch silent rug-pull mutations. |
| `38` | `sec_38_rbac_scope_check` | Least-privilege scope check for multi-agent enterprise authorization. |
| `39` | `sec_39_url_allowlist_check` | Block SSRF and unauthorized outbound data egress by enforcing domain allowlists. |
| `40` | `sec_40_audit_hash_chain` | Append-only SHA-256 hash-chained audit record for tamper-evident agent logs. |

### Pillar 5 — Statistical Evaluation, Compliance & Ops (`tools/compliance_ops.py`)

| ID | Function | Institutional Purpose |
| :--- | :--- | :--- |
| `41` | `ops_41_eu_ai_act_tier` | Heuristic EU AI Act Annex III risk-tier classifier. |
| `42` | `ops_42_sla_downtime_calc` | Convert SLA nines (`99.9%`, `99.99%`) into exact allowed downtime per month and year. |
| `43` | `ops_43_wilson_ci` | `95%` Wilson confidence interval for AI hallucination or eval pass rates. |
| `44` | `ops_44_latency_percentiles` | Compute `avg`, `p50`, `p95`, and `p99` latency for AI inference and tool endpoints. |
| `45` | `ops_45_ab_prompt_eval` | Two-proportion $z$-test to check if prompt B statistically beats prompt A. |
| `46` | `ops_46_dataset_split_dedup` | Deduplicate and deterministically split an evaluation dataset into train/val. |
| `47` | `ops_47_sarif_builder` | Wrap any tool's findings into a GitHub Code Scanning `SARIF 2.1.0` object. |
| `48` | `ops_48_alert_threshold_eval` | Evaluate SLA, hallucination-rate, or spend metrics against operational thresholds. |
| `49` | `ops_49_rate_limit_sim` | Estimate throttling ratio and wait seconds under LLM provider RPM limits. |
| `50` | `ops_50_ai_readiness_scorecard` | Compute weighted enterprise AI production readiness scorecard (`0–100`). |

---

## Key Statistical & Cryptographic Formulas

- **95% Wilson Confidence Interval (`ops_43_wilson_ci`):** For $k$ successes in $n$ eval trials ($z = 1.96$, $\hat{p} = k/n$):
  $$\frac{\hat{p} + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat{p}(1-\hat{p}) + \frac{z^2}{4n}}{n}}}{1 + \frac{z^2}{n}}$$
- **Two-Proportion $z$-Test (`ops_45_ab_prompt_eval`):** Compares prompt variant B against baseline A using pooled variance to prevent shipping noise as an "improvement".
- **Tamper-Evident Audit Record (`sec_40_audit_hash_chain`):** Chains every event digest as $H_i = \text{SHA-256}(H_{i-1} \parallel \text{canonical}(E_i))$.
- **Composite Readiness Scorecard (`ops_50_ai_readiness_scorecard`):** Weighted `0–100` enterprise launch readiness rollup across security, evaluation, FinOps, and governance.

---

## Installation

```bash
git clone https://github.com/metopq/enterprise-ai-50.git
cd enterprise-ai-50
pip install -e .
```

Requires **Python 3.10+**. Zero third-party dependencies.

---

## Quickstart (CLI & Python SDK)

```bash
# List all 50 registered tools via the unified CLI
python3 -m tools.cli --help

# Run the full test suite (all 5 pillars + CLI)
python3 -m unittest discover -s tests -v
```

```python
from tools.hf_governance import hf_03_vram_estimator, hf_02_license_check
from tools.token_finops import fin_11_token_estimate, fin_13_cache_savings_calc
from tools.rag_data import rag_23_pii_redact, rag_28_unicode_sanitizer
from tools.agent_security import sec_32_tool_poison_scan, sec_34_secret_leak_scan
from tools.compliance_ops import ops_43_wilson_ci, ops_45_ab_prompt_eval

print(hf_02_license_check("apache-2.0"))
print(hf_03_vram_estimator(params_b=70, dtype="int4"))
print(fin_11_token_estimate("Enterprise AI governance with zero dependencies."))
print(rag_23_pii_redact("Contact jane@corp.example or 555-019-2834"))
print(ops_43_wilson_ci(successes=94, total=100))
```

---

## GitHub Actions Marketplace

```yaml
name: Enterprise AI 50 Self-Test
on: [pull_request, push]

jobs:
  ai-suite:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: metopq/enterprise-ai-50@v1.0.0
```

---

## Regulatory & Compliance Crosswalk

| Pillar | SOC 2 Type II | ISO/IEC 27001:2022 | NIST AI RMF 1.0 | EU AI Act |
| :--- | :--- | :--- | :--- | :--- |
| HF Governance (`01–10`) | `CC8.1`, `CC9.2` | `A.5.21`, `A.8.32` | `MP1`, `GV6` | `Art. 11`, `Art. 53` |
| Token FinOps (`11–20`) | `CC6.1` (availability/cost) | — | `MG2` | — |
| RAG & Data Hygiene (`21–30`) | `CC6.7` (confidentiality) | `A.8.11`, `A.8.12` | `MS2`, `MP2` | `Art. 10` |
| Agent & MCP Security (`31–40`) | `CC6.1`, `CC6.3`, `CC6.6` | `A.8.20`, `A.8.24` | `GV1`, `MG3` | `Art. 9`, `Art. 15` |
| Compliance & Ops (`41–50`) | `CC7.2`, `CC7.3` | `A.8.15`, `A.8.16` | `MS2`, `GV2` | `Art. 6`, `Art. 12` |

---

## Relationship to the Dedicated Governance Suite

Use `enterprise-ai-50` as your **single zero-dependency utility library**, or adopt the dedicated CI-gate repos when you want standalone packages and Actions:

- [`agent-passport`](https://github.com/metopq/agent-passport) — Zero-trust NHI control plane (`v1.0.0`)
- [`a2a-guard`](https://github.com/metopq/a2a-guard) — A2A v1.0 Agent Card security gate (`v0.2.0`)
- [`shadow-ai-scan`](https://github.com/metopq/shadow-ai-scan) — Shadow AI & MCP config scanner (`v0.2.0`)
- [`cost-per-outcome`](https://github.com/metopq/cost-per-outcome) — Outcome-based AI FinOps gate (`v0.2.0`)
- [`eval-gate`](https://github.com/metopq/eval-gate) — LLM eval regression PR merge gate (`v0.2.0`)

## License

MIT © 2026 Rashid ([metopq](https://github.com/metopq)).
