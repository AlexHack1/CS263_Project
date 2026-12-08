"""Plot re-check latency after a proof edit, with and without `Elab.reuseBelowProofEdit`.

Reads results/reuse_latency.json (from edit_latency.py) and writes results/reuse_latency.png plus a
markdown table (results/reuse_latency.md). One panel per file size; x = position of the edited
theorem in the file; bars = mean time until the server has re-checked the file, ± SD.
"""

import json
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "results"

# validated categorical slots 1-2 (dataviz default palette, light mode)
COLORS = {"off": "#257de0", "on": "#f47230"}
LABELS = {"off": "Without reuse (stock Lean)", "on": "With reuse below proof edits"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"


def main() -> None:
    data = json.loads((RESULTS / "reuse_latency.json").read_text(encoding="utf-8"))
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
            ax.bar(xs, means, width, yerr=sds, color=COLORS[mode], label=LABELS[mode],
                   error_kw={"ecolor": TEXT2, "elinewidth": 1, "capsize": 3}, zorder=3)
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
    fig.suptitle("Re-check latency after editing one proof", y=1.10, color=TEXT, fontsize=13)
    fig.tight_layout()
    out = RESULTS / "reuse_latency.png"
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
    table = RESULTS / "reuse_latency.md"
    table.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"wrote {table}")
    print("\n".join(rows))


if __name__ == "__main__":
    main()
