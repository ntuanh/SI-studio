"""Profile GFLOPS of this machine (the one running this code).

Same benchmark the control plane pushes to each device: backend/agent/gflops_bench.py.
"""

from __future__ import annotations

import argparse
import json

from _backend import agent

NAME = "Profile"
DESCRIPTION = "Measure FP32 GFLOPS of this machine (needs torch)"
ORDER = 20


def run(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="main.py profile_gflops", description=DESCRIPTION)
    ap.add_argument("--batch", type=int, default=16)
    ap.add_argument("--budget", type=float, default=0.8, help="seconds per run")
    ap.add_argument("--repeat", type=int, default=3, help="runs to average")
    ap.add_argument("--json", action="store_true", help="print the raw JSON result")
    args = ap.parse_args(argv)

    bench = agent("gflops_bench")
    print("Benchmarking… (a few seconds)")
    try:
        r = bench.benchmark(max(1, args.batch), max(0.05, args.budget), max(1, args.repeat))
    except ImportError as exc:
        print(f"✗ {exc} — install PyTorch first: pip install torch")
        return 1

    if args.json:
        print(json.dumps(r, indent=2))
        return 0
    print(f"\n  host     {r['host']}  ({r['device']}{', ' + r['gpu'] if 'gpu' in r else ''})")
    print(f"  conv3x3  {r['conv_gflops']:>10.1f} GFLOPS  ± {r['conv_stats']['spread_pct']}%   ← used for split planning")
    print(f"  matmul   {r['gemm_gflops']:>10.1f} GFLOPS  ± {r['gemm_stats']['spread_pct']}%   (cross-check)")
    return 0
