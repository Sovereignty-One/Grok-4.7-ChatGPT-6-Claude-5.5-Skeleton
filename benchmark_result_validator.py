#!/usr/bin/env python3
"""Fail-closed semantic validation for benchmark result records."""
from __future__ import annotations
import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

DIRECTIONS = {"lower_is_better", "higher_is_better"}

class BenchmarkValidationError(ValueError):
    """Raised for incomplete or inconsistent benchmark records."""

def compute_passed(benchmark: dict[str, Any]) -> bool:
    metrics = benchmark.get("metrics")
    thresholds = benchmark.get("acceptance_thresholds")
    directions = benchmark.get("metric_directions")
    if not all(isinstance(v, dict) and v for v in (metrics, thresholds, directions)):
        raise BenchmarkValidationError("metrics, acceptance_thresholds, and metric_directions must be non-empty objects")
    keys = set(metrics)
    if keys != set(thresholds) or keys != set(directions):
        raise BenchmarkValidationError("metric keys must exactly match acceptance_thresholds and metric_directions")
    outcomes = []
    for name in sorted(keys):
        value, threshold, direction = metrics[name], thresholds[name], directions[name]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise BenchmarkValidationError(f"metric {name!r} must be a finite number")
        if isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or not math.isfinite(threshold):
            raise BenchmarkValidationError(f"threshold {name!r} must be a finite number")
        if direction not in DIRECTIONS:
            raise BenchmarkValidationError(f"metric direction for {name!r} must be one of {sorted(DIRECTIONS)}")
        outcomes.append(value <= threshold if direction == "lower_is_better" else value >= threshold)
    return all(outcomes)

def validate_benchmark(benchmark: dict[str, Any]) -> bool:
    if not isinstance(benchmark, dict):
        raise BenchmarkValidationError("benchmark must be an object")
    computed = compute_passed(benchmark)
    supplied = benchmark.get("passed")
    if not isinstance(supplied, bool):
        raise BenchmarkValidationError("passed must be a boolean computed by the evaluator")
    if supplied is not computed:
        raise BenchmarkValidationError(f"passed mismatch: supplied={str(supplied).lower()}, computed={str(computed).lower()}")
    return computed

def main() -> int:
    parser = argparse.ArgumentParser(description="Validate benchmark metrics against acceptance thresholds.")
    parser.add_argument("document", type=Path, help="JSON file containing a benchmark object or root benchmark property")
    args = parser.parse_args()
    try:
        document = json.loads(args.document.read_text(encoding="utf-8"))
        benchmark = document.get("benchmark") if isinstance(document, dict) and "benchmark" in document else document
        result = validate_benchmark(benchmark)
    except (OSError, json.JSONDecodeError, BenchmarkValidationError) as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 2
    print("PASS" if result else "FAIL")
    return 0 if result else 1

if __name__ == "__main__":
    raise SystemExit(main())
