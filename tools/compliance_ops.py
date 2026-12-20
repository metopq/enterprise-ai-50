"""Tools 41-50: Compliance, Evaluation Statistics & SRE Ops."""
from __future__ import annotations
import json, math
from typing import Any, Mapping, Sequence

def ops_41_eu_ai_act_tier(domain: str, automated_decision: bool = False) -> dict[str, Any]:
    """Heuristic EU AI Act Annex III risk-tier classifier."""
    high_risk = {"hiring", "recruitment", "credit", "scoring", "healthcare", "medical", "education", "legal", "biometric", "critical_infra"}
    d = domain.strip().lower()
    if d in high_risk or (automated_decision and d in {"finance", "hr", "insurance"}):
        return {"tool": "ops_41_eu_ai_act_tier", "domain": domain, "tier": "HIGH_RISK", "articles": ["Art. 9", "Art. 13", "Art. 14", "Art. 22"]}
    return {"tool": "ops_41_eu_ai_act_tier", "domain": domain, "tier": "LIMITED_OR_MINIMAL", "articles": ["Art. 13"]}

def ops_42_sla_downtime_calc(uptime_pct: float) -> dict[str, Any]:
    """Convert SLA 'nines' (99.9%, 99.99%) into exact allowed downtime per month & year."""
    down_frac = max(0.0, (100.0 - uptime_pct) / 100.0)
    year_min = down_frac * 365.0 * 24.0 * 60.0
    return {"tool": "ops_42_sla_downtime_calc", "uptime_pct": uptime_pct, "downtime_per_year_min": round(year_min, 2), "downtime_per_month_min": round(year_min / 12.0, 2)}

def ops_43_wilson_ci(successes: int, total: int, z: float = 1.96) -> dict[str, Any]:
    """95% Wilson confidence interval for AI hallucination or eval pass rates."""
    if total <= 0:
        return {"tool": "ops_43_wilson_ci", "rate": 0.0, "low": 0.0, "high": 0.0}
    p = successes / total
    denom = 1.0 + (z * z) / total
    center = (p + (z * z) / (2 * total)) / denom
    half = (z * math.sqrt((p * (1 - p) + (z * z) / (4 * total)) / total)) / denom
    return {"tool": "ops_43_wilson_ci", "rate": round(p, 4), "ci_low": round(max(0.0, center - half), 4), "ci_high": round(min(1.0, center + half), 4)}

def ops_44_latency_percentiles(samples_ms: Sequence[float]) -> dict[str, Any]:
    """Compute avg, p50, p95, and p99 latency for AI inference & tool endpoints."""
    if not samples_ms:
        return {"tool": "ops_44_latency_percentiles", "count": 0}
    s = sorted(samples_ms)
    def pct(p: float) -> float:
        idx = min(len(s) - 1, int(round(p * (len(s) - 1))))
        return round(s[idx], 2)
    return {"tool": "ops_44_latency_percentiles", "count": len(s), "avg_ms": round(sum(s) / len(s), 2), "p50_ms": pct(0.5), "p95_ms": pct(0.95), "p99_ms": pct(0.99)}

def ops_45_ab_prompt_eval(wins_a: int, total_a: int, wins_b: int, total_b: int) -> dict[str, Any]:
    """Two-proportion z-test to check if prompt B statistically beats prompt A."""
    p1 = wins_a / total_a if total_a else 0.0
    p2 = wins_b / total_b if total_b else 0.0
    pooled = (wins_a + wins_b) / (total_a + total_b) if (total_a + total_b) else 0.0
    se = math.sqrt(pooled * (1 - pooled) * (1 / total_a + 1 / total_b)) if 0 < pooled < 1 else 0.0
    z = (p2 - p1) / se if se > 0 else 0.0
    return {"tool": "ops_45_ab_prompt_eval", "rate_a": round(p1, 4), "rate_b": round(p2, 4), "z_score": round(z, 3), "significant_95": abs(z) >= 1.96}

def ops_46_dataset_split_dedup(items: Sequence[str], val_ratio: float = 0.2) -> dict[str, Any]:
    """Deduplicate & deterministically split an evaluation dataset into train/val."""
    uniq = list(dict.fromkeys(items))
    cut = max(1, int(len(uniq) * (1.0 - val_ratio))) if uniq else 0
    return {"tool": "ops_46_dataset_split_dedup", "unique_total": len(uniq), "train_count": len(uniq[:cut]), "val_count": len(uniq[cut:])}

def ops_47_sarif_builder(tool_name: str, findings: Sequence[Mapping[str, str]]) -> dict[str, Any]:
    """Wrap any tool's findings into a GitHub Code Scanning SARIF 2.1.0 object."""
    results = [{"ruleId": f"{tool_name}/{f.get('rule', 'issue')}", "level": f.get("level", "warning"), "message": {"text": f.get("message", "")}} for f in findings]
    return {"version": "2.1.0", "runs": [{"tool": {"driver": {"name": tool_name}}, "results": results}]}

def ops_48_alert_threshold_eval(metric_name: str, value: float, warn: float, critical: float) -> dict[str, Any]:
    """Evaluate SLA, hallucination-rate, or spend metrics against operational thresholds."""
    sev = "CRITICAL" if value >= critical else "WARNING" if value >= warn else "OK"
    return {"tool": "ops_48_alert_threshold_eval", "metric": metric_name, "value": value, "severity": sev}

def ops_49_rate_limit_sim(requests: int, rpm_limit: int, burst: int = 10) -> dict[str, Any]:
    """Estimate throttling ratio & wait seconds under LLM provider RPM limits."""
    allowed_now = min(requests, burst)
    queued = max(0, requests - allowed_now)
    wait_sec = round((queued / rpm_limit) * 60.0, 2) if rpm_limit > 0 else 0.0
    return {"tool": "ops_49_rate_limit_sim", "immediate": allowed_now, "queued": queued, "est_wait_seconds": wait_sec}

def ops_50_ai_readiness_scorecard(pillars: Mapping[str, float]) -> dict[str, Any]:
    """Compute weighted enterprise AI production readiness scorecard (0-100)."""
    vals = [max(0.0, min(100.0, float(v))) for v in pillars.values()]
    avg = round(sum(vals) / len(vals), 1) if vals else 0.0
    grade = "A" if avg >= 90 else "B" if avg >= 80 else "C" if avg >= 65 else "D"
    return {"tool": "ops_50_ai_readiness_scorecard", "overall_score": avg, "grade": grade, "pillars": dict(pillars)}
