#!/usr/bin/env python3
"""CRISPE structure and bilingual risk screening; semantic equivalence requires review.
CRISPE 结构与双语风险筛查；语义一致仍须审阅。
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

FRAMEWORK = ("Context", "Role", "Instruction", "Specification", "Performance", "Example")
CJK = re.compile(r"[\u3400-\u9fff]")
ENGLISH = re.compile(r"[A-Za-z]{3,}")


def without_code(text):
    text = re.sub(r"```[^\n]*\n.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`]*`", "", text)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    return text


def risk_pairs(body):
    """Paragraph pairing is heuristic; never equate a clean screen with semantic proof."""
    blocks = re.split(r"\n\s*\n", re.sub(r"```[^\n]*\n.*?```", "", body, flags=re.S))
    risks = []
    for number, block in enumerate(blocks, 1):
        if not block.strip() or block.lstrip().startswith(("#", "|", "$$")):
            continue
        lines = block.splitlines()
        en = " ".join(line for line in lines if ENGLISH.search(without_code(line)) and not CJK.search(without_code(line)))
        zh = " ".join(line for line in lines if CJK.search(without_code(line)))
        if en and not zh:
            risks.append({"block": number, "kind": "unpaired-english", "excerpt": en[:180]})
        if zh and not en and not ENGLISH.search(without_code(zh)):
            risks.append({"block": number, "kind": "unpaired-chinese", "excerpt": zh[:180]})
        if not en or not zh:
            continue
        # Ignore inline identifiers/URLs; numbers/modalities are warning signals, not semantics.
        clean_en, clean_zh = without_code(en), without_code(zh)
        nums_en = set(re.findall(r"\d+(?:\.\d+)?", clean_en))
        nums_zh = set(re.findall(r"\d+(?:\.\d+)?", clean_zh))
        if nums_en != nums_zh:
            risks.append({"block": number, "kind": "numeric-difference", "english": sorted(nums_en), "chinese": sorted(nums_zh), "excerpt": (en + " / " + zh)[:250]})
        negative_en = bool(re.search(r"\b(no|not|never|cannot|without|prohibit\w*)\b", clean_en, re.I))
        negative_zh = bool(re.search(r"不|无|未|禁|别|勿|非|避免|而不是|而非", clean_zh))
        if negative_en != negative_zh:
            risks.append({"block": number, "kind": "polarity-review", "excerpt": (en + " / " + zh)[:250]})
    return risks


def inspect(path):
    path = Path(path)
    text = path.read_text()
    errors = []
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not match:
        return {"skill": path.parent.name, "errors": ["missing/malformed YAML envelope"], "risks": [], "sections": {}}
    front, body = match.groups()
    name = re.search(r"^name: (\S+)\s*$", front, re.M)
    version = re.search(r"^version: (\d+\.\d+\.\d+)\s*$", front, re.M)
    metadata_version = re.search(r'^metadata:\n\s+version: "(\d+\.\d+\.\d+)"', front, re.M)
    if not name or name[1] != path.parent.name:
        errors.append("skill name must match directory")
    if not version or not metadata_version or version[1] != metadata_version[1]:
        errors.append("version/metadata.version mismatch")
    headings = list(re.finditer(r"^## \[([^]]+)\][^\n]*$", body, re.M))
    actual = [h[1] for h in headings if h[1] in FRAMEWORK]
    if actual != list(FRAMEWORK):
        errors.append("CRISPE sections must each occur exactly once in Context→Role→Instruction→Specification→Performance→Example order")
    for h in headings:
        if h[1] not in FRAMEWORK and h[1] != "Behavioral Rules":
            errors.append("unknown bracketed role section: " + h[1])
    sections = {}
    for index, h in enumerate(headings):
        if h[1] not in FRAMEWORK:
            continue
        end = headings[index + 1].start() if index + 1 < len(headings) else len(body)
        content = body[h.end():end].strip()
        prose = without_code(content)
        if not prose.strip() or not CJK.search(prose) or not ENGLISH.search(prose):
            errors.append(h[1] + ": substantive English and Chinese prose required")
        if re.fullmatch(r"(?:TODO|TBD|待补|\s|[./<>-])*", prose, re.I):
            errors.append(h[1] + ": placeholder content")
        sections[h[1]] = hashlib.sha256(content.encode()).hexdigest()
    return {"skill": path.parent.name, "sha256": hashlib.sha256(text.encode()).hexdigest(),
            "version": version[1] if version else None, "errors": errors,
            "risks": risk_pairs(body), "sections": sections,
            "limits": "Heuristic pairing/numeric/polarity screening only; not translation equivalence or source truth. Full YAML parsing is a separate check."}


def review_status(result, ledger):
    entry = ledger.get("skills", {}).get(result["skill"], {})
    if result["errors"]:
        return "structure-failed"
    if entry.get("sha256") != result.get("sha256") or not entry.get("reviewer") or not entry.get("notes"):
        return "semantic-review-pending"
    accepted = entry.get("sections", {})
    if any(accepted.get(key, {}).get("sha256") != value or accepted[key].get("verdict") != "aligned" or not accepted[key].get("reason") for key, value in result["sections"].items()):
        return "semantic-review-pending"
    # Warnings cannot silently disappear under a whole-file approval.
    signatures = {hashlib.sha256(json.dumps(risk, sort_keys=True, ensure_ascii=False).encode()).hexdigest() for risk in result["risks"]}
    dispositions = entry.get("risk_review", {})
    if any(key not in dispositions or not dispositions[key] for key in signatures):
        return "semantic-review-pending"
    return "agent-reviewed-aligned"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skills", type=Path)
    parser.add_argument("--review", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--require-reviewed", action="store_true")
    args = parser.parse_args()
    ledger = json.loads(args.review.read_text()) if args.review else {}
    results = [inspect(p) for p in sorted(args.skills.glob("*/SKILL.md"))]
    for result in results:
        result["review_status"] = review_status(result, ledger)
    passed = bool(results) and all(not r["errors"] and (not args.require_reviewed or r["review_status"] == "agent-reviewed-aligned") for r in results)
    output = {"status": "passed" if passed else "failed", "semantic_certification": False, "results": results}
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": output["status"], "skills": len(results), "structure_errors": sum(len(r["errors"]) for r in results),
                      "heuristic_risks": sum(len(r["risks"]) for r in results), "reviewed": sum(r["review_status"] == "agent-reviewed-aligned" for r in results),
                      "semantic_certification": False}))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
