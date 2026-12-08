"""Plot L05 cold start vs warm runs (Week 5 session, `lean --profile`).

Reads benchmark_l05_l06.json: run 0 is the cold start (empty OS file cache), runs 1-3 are warm.
Writes results/l05_cold_warm.png and results/l05_cold_warm.md (table view).
The cold run's profile only reports `import` and `elaboration`; the rest of its wall clock is shown
as "not broken down by the profiler".
"""

import json
import statistics
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "benchmark_l05_l06.json"

SEGMENTS = [  # stacking order; validated categorical slots 1-5 in fixed order, then neutrals
    ("import", "import", "#257de0"),
    ("interpretation", "interpretation", "#f47230"),
    ("typeclass inference", "typeclass inference", "#00b894"),
    ("simp", "simp", "#f2a600"),
    ("tactic execution", "tactic execution", "#ee7fac"),
    ("other", "other categories", "#8c8c8c"),
    ("unattributed", "not broken down by the profiler", "#d9d9d9"),
]
LABEL_INK = {"#f2a600": "#0b0b0b", "#d9d9d9": "#191919"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"


def breakdown(runs: list) -> dict:
    cats = {c for r in runs for c in r["metrics"]}
    mean = {c: statistics.mean(r["metrics"].get(c, 0) for r in runs) / 1000 for c in cats}
    wall = statistics.mean(r["wall_ms"] for r in runs) / 1000
    seg = {k: mean.get(k, 0.0) for k, _, _ in SEGMENTS[:5]}
    seg["other"] = sum(v for c, v in mean.items() if c not in seg)
    seg["unattributed"] = max(0.0, wall - sum(seg.values()))
    return {"wall": wall, "segments": seg}


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    runs = data[next(k for k in data if "L05" in k)]["runs"]
    bars = [("Warm (mean of 3)", breakdown([r for r in runs if not r["is_warmup"]])),
            ("Cold start", breakdown([runs[0]]))]

    fig, ax = plt.subplots(figsize=(9, 2.9))
    for y, (name, b) in enumerate(bars):
        left = 0.0
        for key, label, color in SEGMENTS:
            v = b["segments"][key]
            if v <= 0:
                continue
            ax.barh(y, v, left=left, height=0.55, color=color, edgecolor="white", linewidth=2,
                    label=label, zorder=3)
            if v >= 6:  # selective direct labels on the large segments only
                ax.text(left + v / 2, y, f"{v:.0f}", ha="center", va="center", fontsize=9,
                        color=LABEL_INK.get(color, "#ffffff"), zorder=4)
            left += v
        ax.text(left + 3, y, f"{b['wall']:.0f} s", va="center", fontsize=10, color=TEXT)
    ax.set_yticks(range(len(bars)))
    ax.set_yticklabels([n for n, _ in bars], color=TEXT, fontsize=11)
    ax.set_xlabel("Seconds", color=TEXT2)
    ax.set_xlim(0, max(b["wall"] for _, b in bars) * 1.1)
    ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=TEXT2, left=False)
    handles, labels = ax.get_legend_handles_labels()
    seen, h2, l2 = set(), [], []
    order = {label: i for i, (_, label, _) in enumerate(SEGMENTS)}
    for h, l in sorted(zip(handles, labels), key=lambda p: order[p[1]]):
        if l not in seen:
            seen.add(l); h2.append(h); l2.append(l)
    ax.legend(h2, l2, loc="upper center", bbox_to_anchor=(0.5, -0.3), ncol=4, frameon=False,
              fontsize=9, labelcolor=TEXT)
    ax.set_title("L05: cold start vs warm (lean --profile, Week 5)", color=TEXT, fontsize=12, loc="left")
    fig.tight_layout()
    out = ROOT / "results" / "l05_cold_warm.png"
    fig.savefig(out, dpi=160, bbox_inches="tight", facecolor="white")
    print(f"wrote {out}")

    rows = ["| Category | Cold start (s) | Warm, mean of 3 (s) |", "|---|---:|---:|"]
    cold, warm = bars[1][1], bars[0][1]
    for key, label, _ in SEGMENTS:
        rows.append(f"| {label} | {cold['segments'][key]:.1f} | {warm['segments'][key]:.1f} |")
    rows.append(f"| **wall clock** | **{cold['wall']:.1f}** | **{warm['wall']:.1f}** |")
    (ROOT / "results" / "l05_cold_warm.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print("\n".join(rows))


if __name__ == "__main__":
    main()
