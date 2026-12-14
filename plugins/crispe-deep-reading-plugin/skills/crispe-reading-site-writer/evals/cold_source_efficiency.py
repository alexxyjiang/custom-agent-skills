#!/usr/bin/env python3
"""Cold new-input preparation benchmark; not semantic/visual reading or network timing.
新输入首次准备基准；不是语义/视觉阅读或网络计时。
"""
import argparse
import hashlib
import json
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile
import time

PREPARE = Path(__file__).resolve().parents[2] / "crispe-reading-orchestrator/scripts/prepare_sources.py"


def signature(root):
    result = {}
    for path in sorted(root.glob("*/reading-pack.json")):
        pack = json.loads(path.read_text())
        result[pack["id"]] = dict(source=pack["source_sha256"], units=pack["units"], characters=pack["extracted_characters"],
                                  blocks=[(b["locator"], b["start_char"], b["end_char"], b["sha256"], b["inspection"], b["needs_visual_recovery"]) for b in pack["blocks"]])
        assert all(b["inspection"] == "unread" for b in pack["blocks"])
    return hashlib.sha256(json.dumps(result, sort_keys=True).encode()).hexdigest()


def benchmark(samples=3, current_baseline=None):
    import pymupdf as fitz  # Existing environment only; invocation must not install silently.
    serial, parallel, parse_serial, parse_parallel = [], [], [], []
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        for sample in range(samples):
            inputs = root / f"new-inputs-{sample}"
            inputs.mkdir()
            sources = []
            for i in range(10):
                if i < 5:
                    path = inputs / f"paper-{i}.pdf"
                    with fitz.open() as pdf:
                        for page in range(35):
                            p = pdf.new_page()
                            p.insert_textbox(fitz.Rect(30, 30, 560, 800), (f"Synthetic new source {sample}-{i}, page {page}. Evidence reasoning baseline.\n" * 25), fontsize=10)
                        pdf.save(path)
                    kind = "paper"
                else:
                    path = inputs / f"document-{i}.html"
                    path.write_text("<html><body>" + "".join(f"<h2>Section {j}</h2><p>完整新来源 Synthetic evidence {sample}-{i}-{j}. Proposal is not measured behavior.</p>" for j in range(3500)) + "</body></html>")
                    kind = "document"
                sources.append(dict(id=f"source-{i}", kind=kind, version=f"sample-{sample}", approved=True, path=str(path)))
            manifest = inputs / "manifest.json"
            manifest.write_text(json.dumps(dict(sources=sources)))
            results = {}
            # Alternate execution order to expose rather than hide OS/filesystem warmup effects.
            for mode in (["sequential", "parallel"] if sample % 2 == 0 else ["parallel", "sequential"]):
                output = root / f"cold-{sample}-{mode}"
                script = current_baseline if mode == "sequential" and current_baseline else PREPARE
                command = [sys.executable, "-B", str(script), str(manifest), "--output", str(output), "--concurrency", "10"]
                if mode == "sequential" and not current_baseline:command.append("--sequential")
                start = time.perf_counter()
                run = subprocess.run(command, capture_output=True, text=True)
                elapsed = time.perf_counter() - start
                assert run.returncode == 0, (run.stdout, run.stderr)
                report = json.loads((output / "preparation.json").read_text())
                assert report["cache_used"] is False and len(report["sources"]) == 10
                results[mode] = signature(output)
                (serial if mode == "sequential" else parallel).append(elapsed)
                (parse_serial if mode == "sequential" else parse_parallel).append(report["seconds"])
            assert results["sequential"] == results["parallel"], "cold paths changed source or coverage bytes"
    t0, t1 = statistics.median(serial), statistics.median(parallel)
    return dict(status="passed", workload="Per sample: five new 35-page synthetic PDFs plus five new 3500-section HTML documents; fresh outputs; no parsed/report cache", samples=samples,
                serial_wall_seconds=round(t0, 6), parallel_wall_seconds=round(t1, 6), speedup=round(t0/t1, 3), time_ratio=round(t1/t0, 6), one_tenth_target_met=t1 <= t0/10,
                serial_trials=serial, parallel_trials=parallel, preparation_internal_serial=parse_serial, preparation_internal_parallel=parse_parallel,
                output_equivalence=True, all_blocks_unread=True, process_startup_included=True,
                baseline_mode="previous optimized bounded-parallel implementation" if current_baseline else "serial cold preparation",
                target_time_ratio=0.2 if current_baseline else 0.1,
                target_met=t1 <= t0/(5 if current_baseline else 10),
                additional_fivefold_target_met=t1 <= t0/5 if current_baseline else None,
                limits="Actual CPU/disk preparation of generated first-time local inputs, not cold OS/disk cache, approved remote acquisition, model comprehension, visual inspection or end-to-end research. Each run parses once, worker processes bounded at five per source pool; startup may outweigh parallelism. Subagents were not run.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--current-baseline", type=Path, help="Frozen previous optimized script for an additional 5x target")
    args = parser.parse_args()
    result = benchmark(current_baseline=args.current_baseline)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False))
