"""Plot re-check latency after an edit, with and without `Elab.reuseBelowProofEdit`.

  python plot_reuse.py [NAME]

Reads results/NAME.json (from edit_latency.py; default NAME = reuse_latency) and writes
results/NAME.png plus a markdown table (results/NAME.md). One panel per file size; x = position of
the edited theorem in the file; bars = mean time until the server has re-checked the file, ± SD.

For the overhead measurement (`--edit statement` on the last theorem), use NAME = reuse_overhead:
this writes only the table, with the difference between the two modes.
"""

import json
import statistics
import sys
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "results"

# validated categorical slots 1-2 (dataviz default palette, light mode)
COLORS = {"off": "#257de0", "on": "#f47230"}
LABELS = {"off": "Without reuse (stock Lean)", "on": "With reuse below proof edits"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"
TITLES = {"comment": "Re-check latency after adding a comment to one proof",
          "proof": "Re-check latency after editing one proof",
          "whitespace": "Re-check latency after inserting a blank line below one theorem"}


def overhead_table(data: list, name: str) -> None:
    rows = ["| File | Edited theorem | Without reuse (s) | With reuse (s) | Difference (ms) |",
            "|---|---|---:|---:|---:|"]
    by = {(r["file"], r["mode"]): r for r in data}
    for f in sorted({r["file"] for r in data}, key=lambda f: int(f.split("_")[1].split(".")[0])):
        off, on = by[(f, "off")], by[(f, "on")]
        for p in on["positions"]:
            a, b = off["positions"][p], on["positions"][p]
            # standard error of the difference of the two means
            se = (statistics.variance(a["samples_s"]) / len(a["samples_s"]) +
                  statistics.variance(b["samples_s"]) / len(b["samples_s"])) ** 0.5
            rows.append(f"| {on['theorems']} theorems | {b['theorem_index'] + 1} (last) | "
                        f"{a['mean_s']:.3f} ± {a['sd_s']:.3f} | {b['mean_s']:.3f} ± {b['sd_s']:.3f} | "
                        f"{(b['mean_s'] - a['mean_s']) * 1000:+.1f} ± {se * 1000:.1f} |")
    table = RESULTS / f"{name}.md"
    table.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"wrote {table}")
    print("\n".join(rows))


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "reuse_latency"
    data = json.loads((RESULTS / f"{name}.json").read_text(encoding="utf-8"))
    edit = data[0].get("edit", "comment")
    if edit == "statement":
        return overhead_table(data, name)
    files = sorted({r["file"] for r in data}, key=lambda f: int(f.split("_")[1].split(".")[0]))
    by = {(r["file"], r["mode"]): r for r in data}
    positions = sorted(next(iter(data))["positions"], key=float)

    fig, axes = plt.subplots(1, len(files), figsize=(4.2 * len(files), 3.8), sharey=True)
    if len(files) == 1:
        axes = [axes]
    width = 0.36
    gap = 0.02  # surface gap between adjacent bars
    for ax, f in zip(axes, files):
        for k, mode in enumerate(("off", "on")):
            r = by[(f, mode)]
            xs = [i + (k - 0.5) * (width + gap) for i in range(len(positions))]
            means = [r["positions"][p]["mean_s"] for p in positions]
            sds = [r["positions"][p]["sd_s"] for p in positions]
            bars = ax.bar(xs, means, width, yerr=sds, color=COLORS[mode], label=LABELS[mode],
                          error_kw={"ecolor": TEXT2, "elinewidth": 1, "capsize": 3}, zorder=3)
            # value above each bar (and above its error bar)
            for bar, m, sd in zip(bars, means, sds):
                ax.text(bar.get_x() + bar.get_width() / 2, m + sd, f"{m:.2f} s",
                        ha="center", va="bottom", fontsize=8.5, color=TEXT,
                        transform=ax.transData, zorder=4,
                        bbox={"boxstyle": "square,pad=0.1", "fc": "none", "ec": "none"})
        n = by[(f, "on")]["theorems"]
        ax.set_title(f"{n} theorems", color=TEXT, fontsize=11)
        ax.set_xticks(range(len(positions)))
        ax.set_xticklabels([f"{round(float(p) * 100)}% down" for p in positions], color=TEXT2)
        ax.set_xlabel("Position of the edited theorem", color=TEXT2)
        ax.grid(axis="y", color=GRID, linewidth=0.8, zorder=0)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color(GRID)
        ax.tick_params(colors=TEXT2)
    axes[0].set_ylabel("Time until file re-checked (s)", color=TEXT2)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=2, frameon=False,
               bbox_to_anchor=(0.5, 1.02), labelcolor=TEXT)
    n = len(data[0]["positions"][positions[0]]["samples_s"])
    fig.suptitle(TITLES[edit], y=1.17, color=TEXT, fontsize=13)
    fig.text(0.5, 1.085, f"Each bar: mean of {n} timed edits ({n // 2} edits + their undos, "
             f"after a warm-up); error bars: ± 1 standard deviation",
             ha="center", color=TEXT2, fontsize=9.5)
    fig.tight_layout()
    out = RESULTS / f"{name}.png"
    fig.savefig(out, dpi=160, bbox_inches="tight", facecolor="white")
    print(f"wrote {out}")

    # table view (also the accessible version of the chart)
    rows = ["| File | Edit position | Without reuse (s) | With reuse (s) | Speedup | Messages identical |",
            "|---|---|---:|---:|---:|:---:|"]
    for f in files:
        off, on = by[(f, "off")], by[(f, "on")]
        for p in positions:
            a, b = off["positions"][p], on["positions"][p]
            rows.append(f"| {on['theorems']} theorems | {round(float(p) * 100)}% | "
                        f"{a['mean_s']:.2f} ± {a['sd_s']:.2f} | {b['mean_s']:.2f} ± {b['sd_s']:.2f} | "
                        f"{a['mean_s'] / b['mean_s']:.1f}× | "
                        f"{'yes' if b.get('diagnostics_match_off') else 'NO'} |")
    table = RESULTS / f"{name}.md"
    table.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"wrote {table}")
    print("\n".join(rows))


if __name__ == "__main__":
    main()
