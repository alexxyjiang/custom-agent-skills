#!/usr/bin/env python3
"""Validate synthesis traceability, not evidence truth or actual subagent execution.
校验综合追溯，不证明证据真实或子 Agent 实跑。
"""
import argparse
import json
from pathlib import Path
import importlib.util

_spec = importlib.util.spec_from_file_location("reading_worker_policy", Path(__file__).resolve().parents[2] / "crispe-reading-router/scripts/worker_policy.py")
_policy = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_policy)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(obj, fields, label):
    for field in fields:
        require(isinstance(obj.get(field), str) and bool(obj[field].strip()), f"{label}: missing {field}")


def validate(data):
    require(isinstance(data, dict), "audit must be an object")
    sources = data.get("sources")
    require(isinstance(sources, list) and bool(sources), "sources required")
    source_ids = set()
    count = 0
    for source in sources:
        nonempty(source, ["id"], "source")
        require(source["id"] not in source_ids, "duplicate source")
        source_ids.add(source["id"])
        require(source.get("kind") in {"paper", "document", "industry", "auxiliary"}, "invalid source kind")
        count += source["kind"] in {"paper", "document", "industry"}
    complexity = data.get("complexity", {})
    nonempty(complexity, ["reason"], "complexity")
    for key in ("independently_complex", "industry_comparison"):
        require(type(complexity.get(key)) is bool, f"complexity.{key} must be boolean")
    required = count >= 2 or complexity["independently_complex"] or complexity["industry_comparison"]
    mode = data.get("mode")
    require(mode in {"multi-agent", "single-agent", "single-agent-fallback"}, "invalid mode")
    if required:
        require(mode != "single-agent", "complex analysis requires actual multi-agent review or approved fallback")
    if mode == "single-agent-fallback":
        nonempty(data, ["fallback_reason"], "fallback")
        require(data.get("fallback_approved") is True, "fallback needs explicit approval")
    workers = data.get("workers")
    require(isinstance(workers, list), "workers must be an array")
    kinds = {s["kind"] for s in sources}
    mixed = "paper" in kinds and bool(kinds & {"document", "industry"})
    pools = {}
    for worker in workers:
        pool = worker.get("pool")
        if pool is None and not mixed:
            pool = "paper" if "paper" in kinds else "document"
        require(pool in {"paper", "document"}, "mixed audit workers need explicit source pool membership")
        pools[pool] = pools.get(pool, 0) + 1
    if mode == "multi-agent":
        _policy.allocation(kinds, True, len(workers), pools)
    else:
        require(not workers, "single-agent modes cannot claim workers")
    ids, agents, questions, arguments = set(), set(), set(), set()
    for worker in workers:
        nonempty(worker, ["id", "agent_id", "question", "coverage"], "worker")
        for field, seen in (("id", ids), ("agent_id", agents), ("question", questions)):
            value = worker[field].strip()
            require(value not in seen, f"duplicate worker {field}")
            seen.add(value)
        entries = worker.get("arguments")
        require(isinstance(entries, list) and bool(entries), "each worker needs reasoned arguments")
        for argument in entries:
            nonempty(argument, ["id", "claim", "reasoning", "assumptions", "limits", "counterargument", "response", "implication", "reconsideration"], "argument")
            require(argument["id"] not in arguments, "duplicate argument")
            arguments.add(argument["id"])
            evidence = argument.get("evidence")
            require(isinstance(evidence, list) and bool(evidence), "argument needs located evidence")
            for entry in evidence:
                nonempty(entry, ["source_id", "locator"], "evidence")
                require(entry["source_id"] in source_ids, "unknown evidence source")
    lead = data.get("lead", {})
    nonempty(lead, ["agent_id", "opinion", "rationale", "common_ground", "unresolved", "next_checks", "reconsideration"], "lead")
    require(lead["agent_id"].strip() not in agents, "lead cannot count as a worker")
    decisions = lead.get("decisions")
    require(isinstance(decisions, list), "lead decisions must be an array")
    covered = set()
    for decision in decisions:
        nonempty(decision, ["argument_id", "reason"], "decision")
        aid = decision["argument_id"]
        require(aid in arguments and aid not in covered, "unknown/duplicate argument decision")
        require(decision.get("disposition") in {"accept", "qualify", "reject", "unresolved"}, "invalid disposition")
        covered.add(aid)
    require(covered == arguments, "lead must address every worker argument, including dissent")
    return {"mode": mode, "multi_agent_required": required, "workers": len(workers), "arguments": len(arguments), "status": "structure-passed"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(validate(json.loads(args.audit.read_text())), ensure_ascii=False))
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.exit(1, f"Invalid synthesis audit: {error}\n")


if __name__ == "__main__":
    main()
