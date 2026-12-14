#!/usr/bin/env python3
"""Optional handoff artifact audit; file/check records do not prove semantic completion.
可选交接审计；文件和检查记录不证明语义完成。
"""
import argparse
import json
from pathlib import Path

ROLES = {"router", "orchestrator", "paper-analyst", "document-analyst", "evidence-linker", "perspective-reviewer", "site-writer", "pdf-exporter"}


def validate(data, root):
    root = Path(root).resolve()
    seen = set()
    for item in data["handoffs"]:
        role = item.get("role")
        if role not in ROLES or not item.get("id") or item["id"] in seen:
            raise ValueError("invalid role or duplicate/missing handoff id")
        seen.add(item["id"])
        if not item.get("producer") or not item.get("scope"):
            raise ValueError("producer and inspected scope required")
        state = item.get("state")
        if state not in {"complete", "partial", "blocked", "not-requested", "no-op"}:
            raise ValueError("invalid completion state")
        if state in {"partial", "blocked", "not-requested", "no-op"} and not item.get("reason"):
            raise ValueError("non-complete handoff needs reason")
        files = item.get("outputs", [])
        if state == "complete" and (not files or not item.get("checks") or not item.get("accepted_by")):
            raise ValueError("complete handoff needs outputs, real check records and acceptance owner")
        for value in files:
            path = root / value
            if Path(value).is_absolute() or not path.resolve().is_relative_to(root) or not path.is_file():
                raise ValueError("missing or escaping handoff output")
        for check in item.get("checks", []):
            if not check.get("name") or check.get("status") not in {"passed", "failed", "reused", "not-run"}:
                raise ValueError("invalid check record")
            if state == "complete" and check["status"] not in {"passed", "reused"}:
                raise ValueError("complete cannot conceal failed/not-run required check")
            if check["status"] == "reused" and not check.get("fingerprint"):
                raise ValueError("reused check needs exact fingerprint")
    return {"status": "structure-passed", "handoffs": len(seen)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(validate(json.loads(args.audit.read_text()), args.root)))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f"Invalid handoff: {exc}\n")
