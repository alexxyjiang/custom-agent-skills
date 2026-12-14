#!/usr/bin/env python3
"""Plan reading skill calls from explicit deduplicated metadata; no source/agent execution.
根据显式去重元数据规划调用，不执行来源阅读或 Agent 派发。
"""
import argparse
import json
from pathlib import Path
import importlib.util

_spec = importlib.util.spec_from_file_location("reading_worker_policy", Path(__file__).with_name("worker_policy.py"))
_policy = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_policy)

PAPER = "crispe-paper-analyst"
DOCUMENT = "crispe-document-analyst"
ORCHESTRATOR = "crispe-reading-orchestrator"
REVIEWER = "crispe-perspective-reviewer"
LINKER = "crispe-evidence-linker"
WRITER = "crispe-reading-site-writer"
EXPORTER = "crispe-reading-pdf-exporter"


def plan(data):
    def require(test, message):
        if not test:
            raise ValueError(message)

    require(isinstance(data, dict), "route request must be an object")
    sources = data.get("sources")
    require(isinstance(sources, list) and bool(sources), "explicit sources required; topic-only discovery uses orchestrator C0")
    works = {}
    for source in sources:
        require(isinstance(source, dict), "source must be an object")
        require(source.get("kind") in {"paper", "document", "industry", "auxiliary"}, "invalid source kind")
        key = source.get("work_id")
        require(isinstance(key, str) and bool(key.strip()), "source work_id required for deduplication")
        if source["kind"] == "auxiliary":
            continue
        require(key not in works or works[key] == source["kind"], "same work_id has conflicting types")
        works[key] = source["kind"]
    require(bool(works), "at least one substantive source required")
    for field in ("independently_complex", "industry_comparison", "site", "deck_pdf"):
        require(type(data.get(field, False)) is bool, field + " must be boolean")
    complex_task = len(works) >= 2 or data.get("independently_complex", False) or data.get("industry_comparison", False)
    analysts = [PAPER] if set(works.values()) == {"paper"} else [DOCUMENT] if "paper" not in works.values() else [PAPER, DOCUMENT]
    quota = _policy.allocation(works.values(), complex_task, data.get("workers"), data.get("pools"))
    worker_count = quota["workers"]
    # One main lead continues through all phases; skills are roles, not extra worker identities.
    calls = [ORCHESTRATOR, *analysts] if complex_task else analysts[:]
    if complex_task:
        calls.append(REVIEWER)
    if len(works) >= 2:
        calls.append(LINKER)
    if data.get("site", False) or data.get("deck_pdf", False):
        calls.extend([WRITER, "html-slides"])
    if data.get("deck_pdf", False):
        calls.append(EXPORTER)
    return {
        "entry": "crispe-reading-router",
        "lead": ORCHESTRATOR if complex_task else "current-direct-call-lead",
        "source_count": len(works),
        "analysts": analysts,
        "complex": complex_task,
        "workers": worker_count,
        "pools": quota["pools"],
        "worker_limit": quota["limit"],
        "worker_reuse": complex_task,
        "lead_synthesis": True,
        "c2": "evidence-check; empty relation set allowed" if len(works) >= 2 else "explicit-no-op",
        "calls": calls,
        "content_kind": "papers" if set(works.values()) == {"paper"} else "study",
        "output": "verified-deck-pdf" if data.get("deck_pdf", False) else "reading-site" if data.get("site", False) else "report",
        "notes": "Conditional call graph, not a linear execution trace; reviewer and linker wait for relevant evidence; export waits for verified HTML. Classification/consent/actual dispatch remain the lead's responsibility.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(plan(json.loads(args.request.read_text())), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f"Invalid route: {exc}\n")


if __name__ == "__main__":
    main()
