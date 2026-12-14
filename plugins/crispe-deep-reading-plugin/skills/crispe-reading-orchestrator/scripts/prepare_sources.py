#!/usr/bin/env python3
"""Prepare approved NEW local sources once for complete reading; never mark them read.
一次准备获批新本地来源以供完整阅读；不把解析标为已读。
Remote acquisition uses the host's approved fetch/browser tools before this step.
远程获取先由宿主获准的 fetch/browser 工具完成。
"""
import argparse
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import hashlib
from html.parser import HTMLParser
import importlib.util
import json
from pathlib import Path
import re
import time

# Read the one policy without copying its source-type/pool rules.
_spec = importlib.util.spec_from_file_location("source_worker_policy", Path(__file__).resolve().parents[2] / "crispe-reading-router/scripts/worker_policy.py")
_policy = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_policy)
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


class HTMLText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hidden = 0
        self.parts = []
        self.visuals = []
        self.dynamic = False

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.hidden += 1
            self.dynamic |= tag == "script"
        if tag in {"img", "svg", "canvas", "video", "math", "table"}:
            attrs = dict(attrs)
            self.visuals.append({"tag": tag, "id": attrs.get("id", ""), "alt": attrs.get("alt", "")})
        if tag in {"p", "div", "section", "li", "tr", "br", "h1", "h2", "h3", "h4", "pre"}:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style"}:
            self.hidden = max(0, self.hidden - 1)

    def handle_data(self, text):
        if not self.hidden:
            self.parts.append(text)


def load_manifest(path):
    path = Path(path).resolve(strict=True)
    data = json.loads(path.read_text())
    sources = data.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("sources must be a nonempty explicit approved list")
    ids, identities = set(), {}
    selected, aliases = [], []
    for source in sources:
        if not isinstance(source, dict) or not SLUG.fullmatch(str(source.get("id", ""))):
            raise ValueError("safe source id required")
        if source["id"] in ids:
            raise ValueError("duplicate source id")
        ids.add(source["id"])
        if source.get("approved") is not True or not isinstance(source.get("version"), str) or not source["version"].strip():
            raise ValueError("record explicit approved source/version before preparation")
        if source.get("kind") not in {"paper", "document", "industry"}:
            raise ValueError("source kind must be paper, document or industry")
        location = source.get("path")
        if not isinstance(location, str) or not location or "://" in location:
            raise ValueError("local source path required; remote acquisition is a separate approved host step")
        local = (path.parent / location).resolve(strict=True)
        if not local.is_file():
            raise ValueError("source must be an existing file")
        work = source.get("work_id", source["id"])
        if not isinstance(work, str) or not work.strip():
            raise ValueError("work_id must be nonempty text")
        identity = (work, source["version"])
        if identity in identities:
            canonical = identities[identity]
            if canonical["kind"] != source["kind"]:
                raise ValueError("same work/version cannot have conflicting source kinds")
            aliases.append({"id": source["id"], "canonical_id": canonical["id"], "path": str(local),
                            "reason": "same declared work/version; not a separate deep-read target; alternate representations not inspected"})
            continue
        entry = dict(source, local=local)
        identities[identity] = entry
        selected.append(entry)
    return selected, aliases


def extract(source, raw=None):
    raw = source["local"].read_bytes() if raw is None else raw
    suffix = source["local"].suffix.lower()
    extras = {"visuals": [], "limitations": []}
    if suffix == ".pdf":
        try:
            import pymupdf as fitz
        except ImportError as exc:
            raise ValueError("PDF extraction needs an existing PyMuPDF environment; no automatic installation") from exc
        with fitz.open(stream=raw, filetype="pdf") as pdf:
            units = [{"locator": f"PDF page {i + 1}", "text": page.get_text(sort=True)} for i, page in enumerate(pdf)]
        extras["limitations"] = ["Text extraction is not visual reading. Inspect every required page's figures, equations, tables, reading order and included supplements; empty/scanned pages need visual/OCR recovery, not skipped coverage."]
    else:
        text = raw.decode("utf-8-sig", errors="strict")
        if suffix in {".html", ".htm"}:
            parser = HTMLText()
            parser.feed(text)
            text = "".join(parser.parts)
            extras["visuals"] = parser.visuals
            extras["limitations"] = ["Static DOM-text projection only; inspect the original source/browser for script-generated states, hidden content, layout, figures, formulas and tables. Original raw bytes are preserved."]
            extras["dynamic_content"] = parser.dynamic
        units = [{"locator": "source text", "text": text}]
    return raw, units, extras


def chunks(units, max_chars):
    blocks = []
    for unit in units:
        # Preserve every extracted character and original page boundaries; never summarize/truncate.
        text = unit["text"]
        if not text:
            blocks.append({"locator": unit["locator"], "start_char": 0, "end_char": 0, "text": "", "needs_visual_recovery": True})
        for start in range(0, len(text), max_chars):
            end = min(start + max_chars, len(text))
            blocks.append({"locator": unit["locator"], "start_char": start, "end_char": end, "text": text[start:end], "needs_visual_recovery": False})
    return blocks


def prepare_one(source, root, max_chars):
    start = time.perf_counter()
    folder = root / source["id"]
    folder.mkdir()
    try:
        raw = source["local"].read_bytes()
        original = folder / ("original" + source["local"].suffix.lower())
        original.write_bytes(raw)
        raw, units, extras = extract(source, raw)
        blocks = chunks(units, max_chars)
        packed = []
        for i, block in enumerate(blocks, 1):
            name = f"block-{i:04}.txt"
            (folder / name).write_text(block["text"])
            packed.append(dict((key, value) for key, value in block.items() if key != "text") | {
                "id": f"{source['id']}-b{i:04}", "path": name,
                "sha256": hashlib.sha256(block["text"].encode()).hexdigest(), "inspection": "unread"})
        info = {"id": source["id"], "kind": source["kind"], "version": source["version"],
                "status": "prepared-not-read", "source_path": str(source["local"]), "original": original.name,
                "source_sha256": hashlib.sha256(raw).hexdigest(), "units": len(units), "blocks": packed,
                "extracted_characters": sum(len(unit["text"]) for unit in units), **extras,
                "seconds": round(time.perf_counter() - start, 6)}
        (folder / "reading-pack.json").write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n")
        return {"id": source["id"], "status": info["status"], "pack": source["id"] + "/reading-pack.json", "seconds": info["seconds"]}
    except Exception as exc:
        info = {"id": source["id"], "status": "blocked", "error": str(exc), "seconds": round(time.perf_counter() - start, 6)}
        (folder / "preparation-error.json").write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n")
        return info


def prepare(manifest, output, concurrency=None, max_chars=18000, sequential=False):
    sources, aliases = load_manifest(manifest)
    if type(max_chars) is not int or max_chars < 1:
        raise ValueError("max_chars must be a positive integer")
    kinds = [s["kind"] for s in sources]
    # Tool I/O lanes are not analytical agent identities, but use the same source-pool ceiling.
    active = _policy.allocation(kinds, True)
    ceiling = active["limit"]
    if concurrency is None:
        concurrency = min(len(sources), ceiling)
    if type(concurrency) is not int or not 1 <= concurrency <= ceiling:
        raise ValueError("preparation concurrency exceeds pure/mixed source ceiling")
    output = Path(output)
    if output.exists():
        raise ValueError("cold preparation output must be new; never overwrite existing source packs")
    if not output.parent.is_dir():
        raise ValueError("verify/create intended output parent first")
    output.mkdir()
    start = time.perf_counter()
    if sequential or concurrency == 1:
        results = [prepare_one(s, output, max_chars) for s in sources]
    else:
        # Separate source-type executors prevent a mixed batch from using six lanes for one pool.
        pools = {"paper": [s for s in sources if s["kind"] == "paper"],
                 "document": [s for s in sources if s["kind"] != "paper"]}
        futures, executors, completed = [], [], []
        try:
            nonempty = [pool for pool in pools.values() if pool]
            lanes_by_pool = [min(5, len(nonempty[0]), concurrency)]
            if len(nonempty) == 2:
                first = min(5, len(nonempty[0]), max(1, concurrency // 2))
                second = min(5, len(nonempty[1]), concurrency - first)
                first = min(5, len(nonempty[0]), concurrency - second)
                lanes_by_pool = [first, second]
            for pool, lanes in zip(nonempty, lanes_by_pool):
                if not pool:
                    continue
                # Only PDFs require process isolation. Text/HTML I/O does not need costly
                # interpreter startup; keep each source pool's total lanes unchanged.
                pdfs = [s for s in pool if s["local"].suffix.lower() == ".pdf"]
                texts = [s for s in pool if s["local"].suffix.lower() != ".pdf"]
                pdf_lanes = min(lanes, len(pdfs))
                text_lanes = min(lanes - pdf_lanes, len(texts))
                if pdfs and texts and not text_lanes:
                    pdf_lanes = max(1, lanes - 1)
                    text_lanes = 1 if lanes > 1 else 0
                for batch, slots, executor_type in ((pdfs, pdf_lanes, ProcessPoolExecutor), (texts, text_lanes, ThreadPoolExecutor)):
                    if not batch:
                        continue
                    if slots == 0:
                        # One-lane mixed-format source pool: finish earlier futures first.
                        completed.extend(future.result() for future in futures)
                        futures.clear()
                        executor = executor_type(max_workers=1)
                    else:
                        executor = executor_type(max_workers=slots)
                    executors.append(executor)
                    futures += [executor.submit(prepare_one, s, output, max_chars) for s in batch]
            results = completed + [future.result() for future in futures]
        finally:
            for executor in executors:
                executor.shutdown(wait=True)
    report = {"status": "prepared-not-read" if all(r["status"] == "prepared-not-read" for r in results) else "partial",
              "sources": results, "aliases": aliases, "seconds": round(time.perf_counter() - start, 6),
              "mode": "sequential" if sequential or concurrency == 1 else "bounded-parallel", "concurrency_requested": concurrency,
              "cache_used": False, "limits": "Source acquisition already completed; preparation/text projection is not semantic or visual reading, not an actual subagent dispatch, and does not establish full-text coverage."}
    (output / "preparation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--concurrency", type=int)
    parser.add_argument("--max-chars", type=int, default=18000)
    parser.add_argument("--sequential", action="store_true", help="Cold serial baseline, not optimized mode")
    args = parser.parse_args()
    try:
        report = prepare(args.manifest, args.output, args.concurrency, args.max_chars, args.sequential)
        print(json.dumps(report, ensure_ascii=False))
        raise SystemExit(0 if report["status"] == "prepared-not-read" else 1)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f"Preparation failed: {exc}\n")
