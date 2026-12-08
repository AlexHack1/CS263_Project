"""Summarize per-event `interpretation of X took Nms` lines from a lean --profile log.

Usage:
    python analyze_interp.py LOG [--csv out.csv] [--plots out_dir] [--top N]

Run lean with a low `profiler.threshold` (e.g. `run_bench.py --threshold 1`) so
that most interpretation events are reported individually.
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

LINE = re.compile(r"^interpretation of (.+?) took ([0-9.]+)(ms|s)\s*$")
CUMULATIVE = re.compile(r"^\s+interpretation\s+([0-9.]+)(ms|s)\s*$")


def to_ms(val: str, unit: str) -> float:
    return float(val) * (1000.0 if unit == "s" else 1.0)


def package_of(name: str) -> str:
    """Top-level package (Mathlib, Aesop, Batteries, ...). `_private.X.Y` -> X."""
    parts = name.split(".")
    if parts[0] == "_private" and len(parts) > 1:
        parts = parts[1:]
    return parts[0]


def prefix_of(name: str) -> str:
    """Finer grouping: first two components for Mathlib/Lean, else first."""
    parts = name.split(".")
    return ".".join(parts[:2]) if parts[0] in ("Mathlib", "Lean") else parts[0]


def kind_of(name: str) -> str:
    """Heuristic classification of what kind of constant is being evaluated."""
    last = name.split(".")[-1]
    if "initFn" in name or "_regBuiltin" in name:
        return "init function"
    if last.endswith("Ext") or last in ("ext", "extProc") or "Extension" in name:
        return "environment extension"
    if (re.match(r"^(term|command|tactic|attr|Attr|binderPred|stx|prec|prio|conv)", last)
            or ".Parser." in name or "Parser" in last
            or any(ord(ch) > 127 for ch in last) or "_" in last):
        return "parser / syntax"
    return "other (macro/elab/attr/...)"


def parse(path: Path):
    events, cumulative = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = LINE.match(line.strip())
        if m:
            events.append((m.group(1), to_ms(m.group(2), m.group(3))))
        c = CUMULATIVE.match(line)
        if c:
            cumulative = to_ms(c.group(1), c.group(2))
    return events, cumulative


def write_csv(events, out: Path):
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["rank", "constant", "ms", "package", "prefix", "kind"])
        for i, (name, ms) in enumerate(sorted(events, key=lambda e: -e[1]), 1):
            w.writerow([i, name, f"{ms:.3f}", package_of(name), prefix_of(name), kind_of(name)])
    print(f"wrote {out}")


def make_plots(events, cumulative, out_dir: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out_dir.mkdir(parents=True, exist_ok=True)
    ms_sorted = sorted((ms for _, ms in events), reverse=True)
    total = sum(ms_sorted)

    # 1. Concentration curve: are there hot spots or a long tail?
    xs = [100 * i / len(ms_sorted) for i in range(1, len(ms_sorted) + 1)]
    acc, ys = 0.0, []
    for ms in ms_sorted:
        acc += ms
        ys.append(100 * acc / total)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(xs, ys, label="observed")
    ax.plot([0, 100], [0, 100], "--", color="gray", label="perfectly uniform")
    ax.set_xlabel("% of interpreted constants (sorted by time, descending)")
    ax.set_ylabel("% of reported interpretation time")
    ax.set_title(f"Interpretation time concentration (n={len(ms_sorted)})")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_dir / "interp_concentration.png", dpi=150)
    plt.close(fig)

    # 2. Histogram of per-constant times (log x)
    import math
    lo, hi = max(min(ms_sorted), 0.5), max(ms_sorted)
    bins = [lo * (hi / lo) ** (k / 30) for k in range(31)]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(ms_sorted, bins=bins)
    ax.set_xscale("log")
    ax.set_xlabel("time per interpreted constant (ms, log scale)")
    ax.set_ylabel("# constants")
    ax.set_title("Distribution of per-constant interpretation time")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_dir / "interp_histogram.png", dpi=150)
    plt.close(fig)

    # 3. Time by package and by kind (horizontal bars)
    for label, key_fn, fname in [("package", package_of, "interp_by_package.png"),
                                 ("kind (heuristic)", kind_of, "interp_by_kind.png")]:
        agg = defaultdict(lambda: [0, 0.0])
        for name, ms in events:
            k = key_fn(name)
            agg[k][0] += 1
            agg[k][1] += ms
        items = sorted(agg.items(), key=lambda kv: -kv[1][1])[:12][::-1]
        fig, ax = plt.subplots(figsize=(7, 0.4 * len(items) + 1.5))
        ax.barh([f"{k} (n={n})" for k, (n, _) in items], [ms / 1000 for _, (_, ms) in items])
        ax.set_xlabel("interpretation time (s)")
        ax.set_title(f"Interpretation time by {label}")
        ax.grid(axis="x", alpha=0.3)
        fig.tight_layout()
        fig.savefig(out_dir / fname, dpi=150)
        plt.close(fig)

    print(f"wrote plots to {out_dir}")


def summarize(events, cumulative, top: int):
    total = sum(ms for _, ms in events)
    print(f"events reported: {len(events)}  sum: {total:.0f} ms  cumulative: {cumulative} ms")
    if cumulative:
        print(f"coverage of cumulative by reported events: {100 * total / cumulative:.1f}%")

    for title, key_fn in [("prefix", prefix_of), ("kind (heuristic)", kind_of)]:
        agg = defaultdict(lambda: [0, 0.0])
        for name, ms in events:
            agg[key_fn(name)][0] += 1
            agg[key_fn(name)][1] += ms
        print(f"\nTop by {title}:")
        for k, (n, ms) in sorted(agg.items(), key=lambda kv: -kv[1][1])[:top]:
            print(f"  {ms:8.0f} ms  {n:5d} events  {k}")

    print(f"\nTop {top} individual events:")
    for name, ms in sorted(events, key=lambda e: -e[1])[:top]:
        print(f"  {ms:8.1f} ms  {name}")

    # Concentration: how many events make up 50/80/90% of reported time
    s = sorted((ms for _, ms in events), reverse=True)
    acc, marks = 0.0, [0.5, 0.8, 0.9]
    for i, ms in enumerate(s, 1):
        acc += ms
        while marks and acc >= marks[0] * total:
            print(f"  {int(marks.pop(0) * 100)}% of reported time in top {i} events ({100 * i / len(s):.1f}%)")


def main():
    # Lean constant names contain Unicode (e.g. `term∃ᵉ_,_`); Windows consoles default to cp1252.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser()
    p.add_argument("log", type=Path)
    p.add_argument("--csv", type=Path)
    p.add_argument("--plots", type=Path)
    p.add_argument("--top", type=int, default=25)
    args = p.parse_args()

    events, cumulative = parse(args.log)
    summarize(events, cumulative, args.top)
    if args.csv:
        write_csv(events, args.csv)
    if args.plots:
        make_plots(events, cumulative, args.plots)


if __name__ == "__main__":
    main()
