"""Unified registry and CLI for all 50 Enterprise AI utilities."""
from __future__ import annotations
import argparse, inspect, json, sys
from typing import Any, Callable
from tools import hf_governance, token_finops, rag_data, agent_security, compliance_ops

MODULES = [hf_governance, token_finops, rag_data, agent_security, compliance_ops]

def get_registry() -> dict[str, Callable[..., Any]]:
    reg: dict[str, Callable[..., Any]] = {}
    for mod in MODULES:
        for name, obj in inspect.getmembers(mod, inspect.isfunction):
            if name.startswith(("hf_", "fin_", "rag_", "sec_", "ops_")):
                reg[name] = obj
    return dict(sorted(reg.items()))

def main(argv: list[str] | None = None) -> int:
    reg = get_registry()
    parser = argparse.ArgumentParser(prog="entai", description="50 zero-dependency tools for enterprise AI teams.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="List all 50 tools with descriptions.")
    run_p = sub.add_parser("run", help="Run any tool by name with JSON kwargs.")
    run_p.add_argument("name")
    run_p.add_argument("--args", default="{}", help="JSON object of keyword arguments.")
    args = parser.parse_args(argv)
    if args.cmd == "list":
        for k, fn in reg.items():
            doc = (inspect.getdoc(fn) or "").splitlines()[0]
            print(f"{k:<32} {doc}")
        print(f"\nTotal tools: {len(reg)}")
        return 0
    if args.name not in reg:
        print(f"Unknown tool: {args.name}", file=sys.stderr)
        return 1
    kwargs = json.loads(args.args)
    print(json.dumps(reg[args.name](**kwargs), indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
