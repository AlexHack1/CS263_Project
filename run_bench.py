import argparse
import subprocess
import time
import re
import json
import statistics
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
CS292_DIR = (SCRIPT_DIR / r"..\..\cs292\cs292-lean-main").resolve()
LAKE_BIN = Path.home() / ".elan" / "bin" / "lake.exe"

# Paths are relative to CS292_DIR unless absolute.
DEFAULT_FILES = [
    "Course/L05_ComprehensiveRecap.lean",
    "Course/L06_FP_Primer.lean",
]

WARMUP_RUNS = 1
MEASURED_RUNS = 3


def parse_profile_output(output: str) -> dict[str, float]:
    """Parse 'cumulative profiling times:' block into {category: time_ms}."""
    metrics = {}
    in_block = False
    for line in output.splitlines():
        if line.strip().startswith("cumulative profiling times:"):
            in_block = True
            continue
        if in_block:
            # Lines look like: "\timport 3.13s" or "\telaboration 160ms"
            m = re.match(r"^\s+(.+?)\s+([0-9.]+)(ms|s)\s*$", line)
            if m:
                cat, val, unit = m.group(1), float(m.group(2)), m.group(3)
                ms = val * 1000.0 if unit == "s" else val
                metrics[cat] = ms
            elif line.strip() == "":
                continue
            else:
                in_block = False
    return metrics


def run_once(rel_file: str, threshold_ms: int | None) -> tuple[float, dict[str, float], str, int]:
    cmd = [str(LAKE_BIN), "env", "lean", "--profile"]
    if threshold_ms is not None:
        # Report every individual event slower than this (default in Lean is 100ms).
        cmd.append(f"-Dprofiler.threshold={threshold_ms}")
    cmd.append(rel_file)
    t0 = time.perf_counter()
    proc = subprocess.run(
        cmd,
        cwd=str(CS292_DIR),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    wall_ms = (time.perf_counter() - t0) * 1000.0
    metrics = parse_profile_output(proc.stdout)
    return wall_ms, metrics, proc.stdout, proc.returncode


def save_log(log_dir: Path, rel_file: str, label: str, raw: str) -> Path:
    """Save the full `lean --profile` stdout (per-event lines + cumulative block)."""
    log_dir.mkdir(parents=True, exist_ok=True)
    path = log_dir / f"{Path(rel_file).stem}_{label}.txt"
    path.write_text(raw, encoding="utf-8")
    return path


def parse_args():
    p = argparse.ArgumentParser(description="Benchmark `lake env lean --profile` on Lean files.")
    p.add_argument("files", nargs="*", default=DEFAULT_FILES,
                   help="Lean files (relative to the cs292 repo, or absolute).")
    p.add_argument("--warmup", type=int, default=WARMUP_RUNS)
    p.add_argument("--runs", type=int, default=MEASURED_RUNS)
    p.add_argument("--threshold", type=int, default=None,
                   help="profiler.threshold in ms (per-event reporting cutoff).")
    p.add_argument("--out", type=Path, default=Path("benchmark_results.json"),
                   help="Output JSON (default avoids overwriting benchmark_l05_l06.json).")
    p.add_argument("--log-dir", type=Path, default=Path("logs"))
    return p.parse_args()


def main():
    args = parse_args()
    all_results = {}
    for rel_file in args.files:
        print(f"\n=======================================================")
        print(f"Benchmarking: {rel_file}")
        print(f"=======================================================")

        runs = []
        for w in range(args.warmup):
            print(f"  [Warmup {w+1}/{args.warmup}] running...", flush=True)
            w_wall_ms, w_metrics, raw, rc = run_once(rel_file, args.threshold)
            log = save_log(args.log_dir, rel_file, f"warmup{w+1}", raw)
            print(f"  [Warmup {w+1}/{args.warmup}] end-to-end: {w_wall_ms:.1f} ms (import: {w_metrics.get('import', 0):.1f} ms, elaboration: {w_metrics.get('elaboration', 0):.1f} ms) exit={rc} log={log}")
            runs.append({"is_warmup": True, "wall_ms": w_wall_ms, "metrics": w_metrics,
                         "exit_code": rc, "log": str(log)})

        for i in range(args.runs):
            print(f"  [Run {i+1}/{args.runs}] running...", flush=True)
            wall_ms, metrics, raw, rc = run_once(rel_file, args.threshold)
            log = save_log(args.log_dir, rel_file, f"run{i+1}", raw)
            print(f"  [Run {i+1}/{args.runs}] end-to-end: {wall_ms:.1f} ms (import: {metrics.get('import', 0):.1f} ms, elaboration: {metrics.get('elaboration', 0):.1f} ms) exit={rc} log={log}")
            runs.append({"is_warmup": False, "wall_ms": wall_ms, "metrics": metrics,
                         "exit_code": rc, "log": str(log)})

        measured_runs = [r for r in runs if not r["is_warmup"]]
        if not measured_runs:
            all_results[rel_file] = {"runs": runs, "summary": None}
            continue
        # Compute summary stats over measured_runs only
        all_cats = sorted({k for r in measured_runs for k in r["metrics"].keys()})
        summary = {
            "wall_ms_mean": statistics.mean(r["wall_ms"] for r in measured_runs),
            "wall_ms_stdev": statistics.stdev(r["wall_ms"] for r in measured_runs) if len(measured_runs) > 1 else 0.0,
            "categories": {},
        }
        print(f"\n--- Summary for {rel_file} (n={args.runs} measured runs) ---")
        print(f"  {'End-to-End Wall Clock':<30}: {summary['wall_ms_mean']:8.2f} ms ± {summary['wall_ms_stdev']:6.2f} ms")
        for cat in all_cats:
            vals = [r["metrics"].get(cat, 0.0) for r in measured_runs]
            mean_v = statistics.mean(vals)
            std_v = statistics.stdev(vals) if len(vals) > 1 else 0.0
            summary["categories"][cat] = {"mean_ms": mean_v, "stdev_ms": std_v, "runs_ms": vals}
            print(f"  {cat:<30}: {mean_v:8.2f} ms ± {std_v:6.2f} ms")

        all_results[rel_file] = {"runs": runs, "summary": summary}

    out_path = args.out
    out_path.write_text(json.dumps(all_results, indent=2), encoding="utf-8")
    print(f"\nSaved raw and summary data to {out_path.resolve()}")


if __name__ == "__main__":
    main()
