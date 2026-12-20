"""Tools 01-10: Hugging Face & Open-Weights Model Governance."""
from __future__ import annotations
import json, math, re, struct
from typing import Any

COMMERCIAL_OK = {"mit", "apache-2.0", "bsd-2-clause", "bsd-3-clause", "isc", "unlicense", "cc-by-4.0"}
RESTRICTED = {"gpl-3.0", "agpl-3.0", "cc-by-nc-4.0", "cc-by-nc-sa-4.0", "non-commercial", "research-only"}

def hf_01_model_card_audit(readme_text: str) -> dict[str, Any]:
    """Audit a Hugging Face README.md model card for enterprise readiness sections."""
    lower = readme_text.lower()
    checks = {
        "has_yaml_frontmatter": readme_text.lstrip().startswith("---"),
        "has_license": "license:" in lower or "## license" in lower,
        "has_intended_use": "intended use" in lower or "uses" in lower,
        "has_limitations": "limitation" in lower or "bias" in lower,
        "has_training_data": "training data" in lower or "datasets:" in lower,
        "has_eval_metrics": "benchmark" in lower or "evaluation" in lower or "accuracy" in lower,
    }
    score = round(sum(checks.values()) / len(checks) * 100, 1)
    return {"tool": "hf_01_model_card_audit", "readiness_score": score, "checks": checks}

def hf_02_license_check(license_id: str) -> dict[str, Any]:
    """Classify a model license ID for commercial enterprise deployment."""
    lid = license_id.strip().lower()
    if lid in COMMERCIAL_OK:
        status, risk = "APPROVED", "LOW"
    elif lid in RESTRICTED:
        status, risk = "BLOCKED", "CRITICAL"
    else:
        status, risk = "LEGAL_REVIEW", "MEDIUM"
    return {"tool": "hf_02_license_check", "license": license_id, "status": status, "risk": risk}

def hf_03_vram_estimator(params_billions: float, bits: int = 16, ctx_tokens: int = 8192, kv_overhead_pct: float = 15.0) -> dict[str, Any]:
    """Estimate GPU VRAM (GB) required to serve a Hugging Face model."""
    weights_gb = params_billions * (bits / 8.0)
    kv_gb = (ctx_tokens / 4096.0) * (params_billions * 0.08)
    total_gb = (weights_gb + kv_gb) * (1.0 + kv_overhead_pct / 100.0)
    rec = "1x L4/T4 (24GB)" if total_gb <= 22 else "1x A100/H100 (80GB)" if total_gb <= 76 else f"{math.ceil(total_gb / 76)}x 80GB GPUs"
    return {"tool": "hf_03_vram_estimator", "weights_gb": round(weights_gb, 2), "kv_cache_gb": round(kv_gb, 2), "total_vram_gb": round(total_gb, 2), "recommended_gpu": rec}

def hf_04_quant_size_matrix(params_billions: float) -> dict[str, Any]:
    """Compare storage & memory footprints across FP16, FP8, INT8, INT4, and Q4_K_M."""
    schemes = {"fp16": 2.0, "bf16": 2.0, "fp8": 1.0, "int8": 1.0, "q4_k_m": 0.58, "int4": 0.5}
    return {"tool": "hf_04_quant_size_matrix", "params_b": params_billions, "sizes_gb": {k: round(params_billions * v, 2) for k, v in schemes.items()}}

def hf_05_safetensors_header_parse(raw_bytes: bytes) -> dict[str, Any]:
    """Safely inspect a safetensors binary header without loading weights or pickle."""
    if len(raw_bytes) < 8:
        return {"tool": "hf_05_safetensors_header_parse", "valid": False, "error": "Header shorter than 8 bytes"}
    header_len = struct.unpack("<Q", raw_bytes[:8])[0]
    if header_len > 100_000_000 or 8 + header_len > len(raw_bytes):
        return {"tool": "hf_05_safetensors_header_parse", "valid": False, "error": "Invalid or truncated header length"}
    meta = json.loads(raw_bytes[8 : 8 + header_len].decode("utf-8"))
    tensors = [k for k in meta if k != "__metadata__"]
    return {"tool": "hf_05_safetensors_header_parse", "valid": True, "tensor_count": len(tensors), "dtypes": sorted({meta[k].get("dtype", "?") for k in tensors})}

def hf_06_param_counter(layers: int, hidden_size: int, vocab_size: int = 32000, ffn_mult: float = 4.0) -> dict[str, Any]:
    """Estimate transformer parameter count (billions) from config.json architecture fields."""
    emb = vocab_size * hidden_size
    attn = layers * (4 * hidden_size * hidden_size)
    ffn = layers * int(3 * hidden_size * hidden_size * ffn_mult / 1.5)
    total = emb + attn + ffn
    return {"tool": "hf_06_param_counter", "total_params": total, "params_billions": round(total / 1e9, 3)}

def hf_07_context_window_cost(ctx_tokens: int, price_per_1m_in: float = 2.50, calls_per_day: int = 1000) -> dict[str, Any]:
    """Track monthly input cost from growing context windows."""
    daily = (ctx_tokens / 1_000_000.0) * price_per_1m_in * calls_per_day
    return {"tool": "hf_07_context_window_cost", "daily_usd": round(daily, 2), "monthly_usd": round(daily * 30, 2), "annual_usd": round(daily * 365, 2)}

def hf_08_embedding_compat_check(index_dim: int, query_dim: int, index_model: str, query_model: str) -> dict[str, Any]:
    """Catch silent RAG vector-index vs query embedding model mismatches."""
    ok = index_dim == query_dim and index_model.strip().lower() == query_model.strip().lower()
    return {"tool": "hf_08_embedding_compat_check", "compatible": ok, "reason": "Match" if ok else "Dimension or model mismatch requires full re-index"}

def hf_09_deprecated_model_scan(config_text: str) -> dict[str, Any]:
    """Flag legacy/deprecated model IDs in repos before production outages."""
    legacy = ["gpt-3.5-turbo-0301", "text-davinci-003", "claude-2.0", "claude-instant-1", "gemini-pro-vision", "llama-2-7b-chat-hf"]
    hits = [m for m in legacy if re.search(re.escape(m), config_text, re.IGNORECASE)]
    return {"tool": "hf_09_deprecated_model_scan", "deprecated_found": hits, "count": len(hits), "status": "FAIL" if hits else "PASS"}

def hf_10_model_risk_score(has_safetensors: bool, commercial_license: bool, has_card: bool, known_evals: bool, pinned_commit_sha: bool) -> dict[str, Any]:
    """Composite 0-100 enterprise governance risk score for adopting any open-weights model."""
    weights = [(has_safetensors, 25), (commercial_license, 25), (has_card, 15), (known_evals, 15), (pinned_commit_sha, 20)]
    score = sum(w for ok, w in weights if ok)
    tier = "LOW_RISK" if score >= 85 else "MODERATE_RISK" if score >= 60 else "HIGH_RISK"
    return {"tool": "hf_10_model_risk_score", "governance_score": score, "risk_tier": tier}
