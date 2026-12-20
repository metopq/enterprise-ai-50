"""Tools 11-20: Token Accounting & AI FinOps Cost Tracking."""
from __future__ import annotations
import json, math
from typing import Any, Mapping, Sequence

def fin_11_token_estimate(text: str) -> dict[str, Any]:
    """Fast zero-dependency BPE-style token estimator (~4 chars/token + punctuation/number overhead)."""
    chars = len(text)
    words = len(text.split())
    est = max(1 if chars else 0, math.ceil((chars / 4.0) * 0.7 + (words * 1.3) * 0.3))
    return {"tool": "fin_11_token_estimate", "chars": chars, "words": words, "estimated_tokens": est}

def fin_12_provider_cost_compare(input_tokens: int, output_tokens: int, pricing: Mapping[str, tuple[float, float]] | None = None) -> dict[str, Any]:
    """Compare per-request and 100k-request cost across frontier & open-weight providers."""
    rates = pricing or {
        "frontier_large": (5.0, 15.0),
        "balanced_mid": (1.5, 6.0),
        "fast_lite": (0.25, 1.0),
        "self_hosted_gpu": (0.15, 0.30),
    }
    table = {}
    for name, (pin, pout) in rates.items():
        cost = (input_tokens / 1e6) * pin + (output_tokens / 1e6) * pout
        table[name] = {"per_call_usd": round(cost, 6), "per_100k_usd": round(cost * 100_000, 2)}
    cheapest = min(table, key=lambda k: table[k]["per_call_usd"])
    return {"tool": "fin_12_provider_cost_compare", "cheapest": cheapest, "comparison": table}

def fin_13_cache_savings_calc(cached_prefix_tokens: int, calls_per_day: int, base_in_per_1m: float = 3.0, cache_discount: float = 0.90) -> dict[str, Any]:
    """Calculate monthly & annual dollar savings from prompt caching."""
    full_mo = (cached_prefix_tokens / 1e6) * base_in_per_1m * calls_per_day * 30
    saved_mo = full_mo * cache_discount
    return {"tool": "fin_13_cache_savings_calc", "without_cache_monthly_usd": round(full_mo, 2), "with_cache_monthly_usd": round(full_mo - saved_mo, 2), "monthly_savings_usd": round(saved_mo, 2)}

def fin_14_loop_cost_projector(cost_per_step_usd: float, max_steps: int, concurrent_agents: int = 10) -> dict[str, Any]:
    """Project worst-case blast radius of a runaway autonomous agent loop."""
    per_agent = cost_per_step_usd * max_steps
    fleet = per_agent * concurrent_agents
    return {"tool": "fin_14_loop_cost_projector", "per_agent_max_usd": round(per_agent, 2), "fleet_max_usd": round(fleet, 2), "circuit_breaker_recommended": fleet >= 50.0}

def fin_15_tenant_budget_check(spent_usd: float, limit_usd: float, warn_pct: float = 0.80) -> dict[str, Any]:
    """Enforce per-customer/department AI spending ceilings."""
    pct = (spent_usd / limit_usd) if limit_usd > 0 else 1.0
    action = "BLOCK" if spent_usd >= limit_usd else "WARN" if pct >= warn_pct else "ALLOW"
    return {"tool": "fin_15_tenant_budget_check", "utilization_pct": round(pct * 100, 1), "remaining_usd": round(max(0.0, limit_usd - spent_usd), 2), "action": action}

def fin_16_batch_vs_realtime(monthly_tokens_in_m: float, monthly_tokens_out_m: float, in_rate: float = 3.0, out_rate: float = 15.0, batch_discount: float = 0.50) -> dict[str, Any]:
    """Quantify savings from moving async enterprise jobs to Batch APIs."""
    rt = monthly_tokens_in_m * in_rate + monthly_tokens_out_m * out_rate
    bt = rt * (1.0 - batch_discount)
    return {"tool": "fin_16_batch_vs_realtime", "realtime_usd": round(rt, 2), "batch_usd": round(bt, 2), "savings_usd": round(rt - bt, 2)}

def fin_17_reasoning_overhead(visible_tokens: int, thinking_tokens: int) -> dict[str, Any]:
    """Track hidden reasoning/thinking token multiplier impacting output bills."""
    total = visible_tokens + thinking_tokens
    mult = (total / visible_tokens) if visible_tokens else 0.0
    return {"tool": "fin_17_reasoning_overhead", "total_billed_tokens": total, "overhead_multiplier": round(mult, 2), "thinking_share_pct": round((thinking_tokens / total * 100) if total else 0.0, 1)}

def fin_18_context_bloat_detector(system_tokens: int, tool_schema_tokens: int, user_tokens: int) -> dict[str, Any]:
    """Flag MCP/tool schema bloat dominating every single API call."""
    total = system_tokens + tool_schema_tokens + user_tokens
    overhead_pct = ((system_tokens + tool_schema_tokens) / total * 100) if total else 0.0
    return {"tool": "fin_18_context_bloat_detector", "total_tokens": total, "overhead_pct": round(overhead_pct, 1), "bloated": overhead_pct > 70.0}

def fin_19_format_token_efficiency(records: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Compare JSON vs compact CSV token cost for sending structured enterprise tables to LLMs."""
    as_json = json.dumps(list(records))
    headers = list(records[0].keys()) if records else []
    csv_lines = [",".join(headers)] + [",".join(str(r.get(h, "")) for h in headers) for r in records]
    as_csv = "\n".join(csv_lines)
    j_tok = fin_11_token_estimate(as_json)["estimated_tokens"]
    c_tok = fin_11_token_estimate(as_csv)["estimated_tokens"]
    savings = round((1.0 - c_tok / j_tok) * 100, 1) if j_tok else 0.0
    return {"tool": "fin_19_format_token_efficiency", "json_tokens": j_tok, "csv_tokens": c_tok, "csv_savings_pct": savings}

def fin_20_monthly_burn_forecast(daily_spend_history: Sequence[float]) -> dict[str, Any]:
    """Forecast 30-day & 90-day AI spend run-rate with trend detection."""
    if not daily_spend_history:
        return {"tool": "fin_20_monthly_burn_forecast", "projected_30d_usd": 0.0, "trend": "flat"}
    avg = sum(daily_spend_history) / len(daily_spend_history)
    half = max(1, len(daily_spend_history) // 2)
    early = sum(daily_spend_history[:half]) / half
    late = sum(daily_spend_history[-half:]) / half
    trend = "rising" if late > early * 1.1 else "falling" if late < early * 0.9 else "flat"
    return {"tool": "fin_20_monthly_burn_forecast", "avg_daily_usd": round(avg, 2), "projected_30d_usd": round(avg * 30, 2), "projected_90d_usd": round(avg * 90, 2), "trend": trend}
