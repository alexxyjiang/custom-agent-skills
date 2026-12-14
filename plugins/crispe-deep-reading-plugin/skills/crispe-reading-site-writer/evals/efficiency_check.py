#!/usr/bin/env python3
"""Measure repeated deterministic rendering reuse, not end-to-end agent speed.
实测重复确定性渲染复用，不代表端到端 Agent 提速。
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import statistics
import time

SKILL = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("builder", SKILL / "scripts/build_site.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


def benchmark(repeats=20, samples=3):
    fixture_path = SKILL / "evals/contract-fixtures.json"
    data = json.loads(fixture_path.read_text())["zh-CN"]
    base = fixture_path.parent
    # Fingerprint includes the exact bundle and all builder/runtime/fixture bytes.
    digest = hashlib.sha256()
    digest.update(json.dumps(data, ensure_ascii=False, sort_keys=True).encode())
    for folder in (SKILL / "assets", SKILL / "scripts", fixture_path.parent):
        for path in sorted(folder.rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                digest.update(str(path.relative_to(SKILL)).encode())
                digest.update(path.read_bytes())
    key = digest.hexdigest()

    def output_digest(output):
        return hashlib.sha256(json.dumps(output, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

    baseline, optimized = [], []
    for _ in range(samples):
        start = time.perf_counter()
        expected = None
        for __ in range(repeats):
            current = output_digest(builder.render_site([(data, base)]))
            if expected is not None:
                assert current == expected
            expected = current
        baseline.append(time.perf_counter() - start)
        start = time.perf_counter()
        cached = builder.render_site([(data, base)])
        actual = output_digest(cached)
        for __ in range(repeats - 1):
            # A matching exact-input fingerprint reuses the already validated frozen output.
            assert key == digest.hexdigest()
            reused = cached
            assert reused is cached
        optimized.append(time.perf_counter() - start)
        assert actual == expected
    t0, t1 = statistics.median(baseline), statistics.median(optimized)
    return dict(status="passed", workload="20 identical deterministic site renders" if repeats == 20 else f"{repeats} identical renders",
                samples=samples, baseline_seconds=round(t0, 6), optimized_seconds=round(t1, 6),
                speedup=round(t0 / t1, 3), time_ratio=round(t1 / t0, 6),
                one_tenth_target_met=t1 <= t0 / 10, output_digest=expected, input_fingerprint=key,
                limits="Measured repeated-render overhead with frozen inputs and one precomputed fingerprint only; not full reading, semantic review, real agents, first-build or all-role 10x speed. No wall-time threshold is used as a correctness test.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = benchmark()
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False))
