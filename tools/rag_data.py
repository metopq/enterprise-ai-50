"""Tools 21-30: RAG Quality, Data Hygiene & Document Tracking."""
from __future__ import annotations
import hashlib, json, re
from datetime import date
from typing import Any, Mapping, Sequence

def rag_21_chunk_plan(doc_chars: int, chunk_size: int = 1200, overlap: int = 200) -> dict[str, Any]:
    """Calculate optimal chunk count and overlap overhead for RAG indexing."""
    stride = max(1, chunk_size - overlap)
    chunks = max(1, (doc_chars + stride - 1) // stride)
    dup_pct = round(overlap / chunk_size * 100, 1) if chunk_size else 0.0
    return {"tool": "rag_21_chunk_plan", "chunk_count": chunks, "overlap_pct": dup_pct, "indexed_chars_est": chunks * chunk_size}

def rag_22_dedup_chunks(chunks: Sequence[str]) -> dict[str, Any]:
    """Detect exact & whitespace-normalized duplicate chunks inflating vector DB costs."""
    seen: set[str] = set()
    unique, dupes = [], 0
    for c in chunks:
        norm = " ".join(c.lower().split())
        h = hashlib.sha256(norm.encode("utf-8")).hexdigest()[:16]
        if h in seen:
            dupes += 1
        else:
            seen.add(h)
            unique.append(c)
    return {"tool": "rag_22_dedup_chunks", "original": len(chunks), "unique": len(unique), "duplicates_removed": dupes}

def rag_23_pii_redact(text: str) -> dict[str, Any]:
    """Redact emails, phones, SSNs, and card-like numbers before sending docs to external LLMs."""
    patterns = {
        "EMAIL": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        "SSN": r"\b\d{3}-\d{2}-\d{4}\b",
        "CARD": r"\b(?:\d[ -]*?){13,16}\b",
        "PHONE": r"\b(?:\+?\d{1,3}[ -]?)?\(?\d{3}\)?[ -]?\d{3}[ -]?\d{4}\b",
    }
    redacted = text
    counts: dict[str, int] = {}
    for label, pat in patterns.items():
        redacted, n = re.subn(pat, f"[REDACTED_{label}]", redacted)
        if n:
            counts[label] = n
    return {"tool": "rag_23_pii_redact", "redacted_text": redacted, "findings": counts, "total_redacted": sum(counts.values())}

def rag_24_citation_coverage(response_text: str) -> dict[str, Any]:
    """Score what fraction of sentences in an AI answer carry bracketed citations [1]."""
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", response_text.strip()) if s.strip()]
    cited = sum(1 for s in sents if re.search(r"\[\d+\]", s))
    pct = round(cited / len(sents) * 100, 1) if sents else 100.0
    return {"tool": "rag_24_citation_coverage", "sentences": len(sents), "cited": cited, "coverage_pct": pct}

def rag_25_doc_freshness(updated_iso: str, max_age_days: int = 90) -> dict[str, Any]:
    """Flag stale knowledge-base documents before RAG agents serve outdated policy."""
    d = date.fromisoformat(updated_iso[:10])
    age = (date.today() - d).days
    return {"tool": "rag_25_doc_freshness", "age_days": age, "stale": age > max_age_days, "max_age_days": max_age_days}

def rag_26_table_sanity(markdown_table: str) -> dict[str, Any]:
    """Validate Markdown table column counts to catch broken PDF-to-MD extractions."""
    lines = [l.strip() for l in markdown_table.splitlines() if l.strip().startswith("|")]
    counts = [len([c for c in l.strip("|").split("|")]) for l in lines]
    consistent = len(set(counts)) <= 1 if counts else True
    return {"tool": "rag_26_table_sanity", "rows": len(lines), "column_counts": sorted(set(counts)), "consistent": consistent}

def rag_27_json_schema_check(payload: Mapping[str, Any], required_keys: Sequence[str]) -> dict[str, Any]:
    """Verify structured LLM JSON outputs contain all required enterprise fields."""
    missing = [k for k in required_keys if k not in payload or payload[k] is None]
    return {"tool": "rag_27_json_schema_check", "valid": len(missing) == 0, "missing_keys": missing}

def rag_28_unicode_sanitizer(text: str) -> dict[str, Any]:
    """Strip zero-width, bidi-override, and invisible prompt-injection Unicode characters."""
    bad = [0x200B, 0x200C, 0x200D, 0x200E, 0x200F, 0xFEFF, *range(0x202A, 0x202F), *range(0x2066, 0x206A)]
    bad_set = {chr(c) for c in bad}
    cleaned = "".join(ch for ch in text if ch not in bad_set)
    removed = len(text) - len(cleaned)
    return {"tool": "rag_28_unicode_sanitizer", "removed_chars": removed, "clean_text": cleaned, "suspicious": removed > 0}

def rag_29_retrieval_recall(expected_ids: Sequence[str], retrieved_ids: Sequence[str], k: int = 5) -> dict[str, Any]:
    """Compute Recall@K for enterprise RAG evaluation pipelines."""
    exp = set(expected_ids)
    ret = set(list(retrieved_ids)[:k])
    hit = len(exp & ret)
    recall = round(hit / len(exp), 4) if exp else 1.0
    return {"tool": "rag_29_retrieval_recall", "k": k, "hits": hit, "recall_at_k": recall}

def rag_30_doc_diff_ratio(old_text: str, new_text: str) -> dict[str, Any]:
    """Measure line-level drift between two document revisions to decide when to re-embed."""
    old_l = set(l.strip() for l in old_text.splitlines() if l.strip())
    new_l = set(l.strip() for l in new_text.splitlines() if l.strip())
    union = old_l | new_l
    jaccard_diff = round(1.0 - (len(old_l & new_l) / len(union)), 4) if union else 0.0
    return {"tool": "rag_30_doc_diff_ratio", "added_lines": len(new_l - old_l), "removed_lines": len(old_l - new_l), "drift_ratio": jaccard_diff, "reindex_recommended": jaccard_diff >= 0.15}
