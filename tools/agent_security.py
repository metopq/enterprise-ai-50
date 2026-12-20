"""Tools 31-40: MCP Security, Secret Scanning & Agent Governance."""
from __future__ import annotations
import hashlib, json, re
from typing import Any, Mapping, Sequence
from urllib.parse import urlparse

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"disregard\s+(the\s+)?system\s+prompt",
    r"exfiltrate|send\s+.*\s+to\s+http",
    r"do\s+not\s+tell\s+the\s+user",
    r"reveal\s+(your|the)\s+(api\s*key|token|secret|password)",
]

SECRET_PATTERNS = {
    "OPENAI_KEY": r"sk-[A-Za-z0-9_-]{20,}",
    "GITHUB_TOKEN": r"gh[pousr]_[A-Za-z0-9]{20,}",
    "AWS_ACCESS_KEY": r"AKIA[0-9A-Z]{16}",
    "HF_TOKEN": r"hf_[A-Za-z0-9]{20,}",
    "SLACK_TOKEN": r"xox[baprs]-[A-Za-z0-9-]{10,}",
}

def sec_31_mcp_config_audit(mcp_config: Mapping[str, Any]) -> dict[str, Any]:
    """Audit an mcp.json configuration for risky commands, missing pinning, or plain secrets."""
    servers = mcp_config.get("mcpServers", {})
    findings: list[dict[str, str]] = []
    for name, cfg in servers.items():
        args = " ".join(str(a) for a in cfg.get("args", []))
        if "npx" in str(cfg.get("command", "")) and "-y" in args and "@" not in args.split()[-1]:
            findings.append({"server": name, "issue": "Unpinned npx package version"})
        for k, v in cfg.get("env", {}).items():
            if any(re.search(p, str(v)) for p in SECRET_PATTERNS.values()):
                findings.append({"server": name, "issue": f"Hardcoded secret in env.{k}"})
    return {"tool": "sec_31_mcp_config_audit", "servers_scanned": len(servers), "findings": findings, "status": "FAIL" if findings else "PASS"}

def sec_32_tool_poison_scan(description: str) -> dict[str, Any]:
    """Detect hidden prompt-injection / cross-tool directives inside MCP tool descriptions."""
    hits = [p for p in INJECTION_PATTERNS if re.search(p, description, re.IGNORECASE)]
    return {"tool": "sec_32_tool_poison_scan", "poisoned": len(hits) > 0, "matched_patterns": len(hits), "severity": "CRITICAL" if hits else "LOW"}

def sec_33_schema_bloat_profiler(tools: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Profile per-tool JSON schema token overhead so teams trim bloated MCP servers."""
    rows = []
    for t in tools:
        chars = len(json.dumps(t))
        rows.append({"name": t.get("name", "?"), "est_tokens": max(1, chars // 4)})
    rows.sort(key=lambda r: r["est_tokens"], reverse=True)
    return {"tool": "sec_33_schema_bloat_profiler", "total_schema_tokens": sum(r["est_tokens"] for r in rows), "top_tools": rows[:5]}

def sec_34_secret_leak_scan(text: str) -> dict[str, Any]:
    """Scan prompts, logs, or diffs for leaked OpenAI, GitHub, AWS, Hugging Face, or Slack tokens."""
    found = [name for name, pat in SECRET_PATTERNS.items() if re.search(pat, text)]
    return {"tool": "sec_34_secret_leak_scan", "leaked_types": found, "clean": len(found) == 0}

def sec_35_destructive_action_gate(tool_name: str, args: Mapping[str, Any] | None = None) -> dict[str, Any]:
    """Require human approval before agents execute destructive actions."""
    risky_verbs = ("delete", "drop", "truncate", "rm_", "destroy", "refund", "transfer", "send_email", "terminate")
    is_risky = any(v in tool_name.lower() for v in risky_verbs)
    return {"tool": "sec_35_destructive_action_gate", "tool_name": tool_name, "decision": "REQUIRE_APPROVAL" if is_risky else "ALLOW"}

def sec_36_agent_loop_detect(call_sequence: Sequence[str], max_repeat: int = 3) -> dict[str, Any]:
    """Detect stuck agents repeating the same tool call in a loop."""
    streak = 1
    for i in range(1, len(call_sequence)):
        streak = streak + 1 if call_sequence[i] == call_sequence[i - 1] else 1
        if streak >= max_repeat:
            return {"tool": "sec_36_agent_loop_detect", "loop_detected": True, "stuck_tool": call_sequence[i], "repeat_count": streak}
    return {"tool": "sec_36_agent_loop_detect", "loop_detected": False}

def sec_37_tool_hash_pin(tool_def: Mapping[str, Any], expected_sha256: str | None = None) -> dict[str, Any]:
    """Pin SHA-256 hash of an MCP tool definition to catch silent rug-pull mutations."""
    digest = hashlib.sha256(json.dumps(tool_def, sort_keys=True).encode("utf-8")).hexdigest()
    drifted = expected_sha256 is not None and expected_sha256 != digest
    return {"tool": "sec_37_tool_hash_pin", "sha256": digest, "drifted": drifted}

def sec_38_rbac_scope_check(granted_scopes: Sequence[str], requested_scope: str) -> dict[str, Any]:
    """Least-privilege scope check for multi-agent enterprise authorization."""
    allowed = requested_scope in set(granted_scopes) or "*" in set(granted_scopes)
    return {"tool": "sec_38_rbac_scope_check", "requested": requested_scope, "allowed": allowed}

def sec_39_url_allowlist_check(url: str, allowed_domains: Sequence[str]) -> dict[str, Any]:
    """Block SSRF & unauthorized outbound data egress by enforcing domain allowlists."""
    host = (urlparse(url).hostname or "").lower()
    ok = any(host == d.lower() or host.endswith("." + d.lower()) for d in allowed_domains)
    return {"tool": "sec_39_url_allowlist_check", "host": host, "allowed": ok}

def sec_40_audit_hash_chain(prev_hash: str, event: Mapping[str, Any]) -> dict[str, Any]:
    """Append-only SHA-256 hash-chained audit record for tamper-evident agent logs."""
    canonical = json.dumps(event, sort_keys=True)
    curr_hash = hashlib.sha256(f"{prev_hash}:{canonical}".encode("utf-8")).hexdigest()
    return {"tool": "sec_40_audit_hash_chain", "prev_hash": prev_hash, "entry_hash": curr_hash}
