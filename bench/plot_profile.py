"""Plot where the time goes in L05 and L06 (Week 7 `lean --profile` runs, full imports).

Reads benchmark_min_imports.json (warm runs, default profiler threshold, mean of the measured runs)
and writes results/profile_l05_l06.png and results/profile_l05_l06.md (table view).
"""

import json
import statistics
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "benchmark_min_imports.json"
FILES = [("Course/L06_FP_Primer.lean", "L06"), ("Course/L05_ComprehensiveRecap.lean", "L05")]

# segments in stacking order; colors are the validated categorical slots 1-5 in fixed order,
# plus neutrals for the remainder
SEGMENTS = [
    ("import", "import", "#257de0"),
    ("interpretation", "interpretation", "#f47230"),
    ("typeclass inference", "typeclass inference", "#00b894"),
    ("simp", "simp", "#f2a600"),
    ("tactic execution", "tactic execution", "#ee7fac"),
    ("other", "other categories", "#8c8c8c"),
    ("unattributed", "not attributed by the profiler", "#d9d9d9"),
]
LABEL_INK = {"#f2a600": "#0b0b0b", "#d9d9d9": "#191919"}  # dark text on light fills
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"


def load() -> dict:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    out = {}
    for key, name in FILES:
        runs = [r for r in data[key]["runs"] if not r["is_warmup"]]
        cats = {c for r in runs for c in r["metrics"]}
        mean = {c: statistics.mean(r["metrics"].get(c, 0) for r in runs) / 1000 for c in cats}
        wall = statistics.mean(r["wall_ms"] for r in runs) / 1000
        main = {k: mean.get(k, 0.0) for k, _, _ in SEGMENTS[:5]}
        main["other"] = sum(v for c, v in mean.items() if c not in main)
        main["unattributed"] = max(0.0, wall - sum(main.values()))
        out[name] = {"wall": wall, "segments": main, "runs": len(runs)}
    return out


def main() -> None:
    data = load()
    fig, ax = plt.subplots(figsize=(9, 2.8))
    names = [name for _, name in FILES]
    for y, name in enumerate(names):
        left = 0.0
        for key, label, color in SEGMENTS:
            v = data[name]["segments"][key]
            if v <= 0:
                continue
            ax.barh(y, v, left=left, height=0.55, color=color, edgecolor="white", linewidth=2,
                    label=label if y == 0 else None, zorder=3)
            if v >= 1.5:  # selective direct labels on the large segments only
                ax.text(left + v / 2, y, f"{v:.1f}", ha="center", va="center", fontsize=9,
                        color=LABEL_INK.get(color, "#ffffff"), zorder=4)
            left += v
        ax.text(left + 0.3, y, f"{data[name]['wall']:.1f} s wall clock", va="center",
                fontsize=9, color=TEXT)
    ax.set_yticks(range(len(names)))
    ax.set_yticklabels(names, color=TEXT, fontsize=11)
    ax.set_xlabel("Seconds (warm run, mean of 3)", color=TEXT2)
    ax.set_xlim(0, max(d["wall"] for d in data.values()) * 1.18)
    ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=TEXT2, left=False)
    handles, labels = ax.get_legend_handles_labels()
    order = {label: i for i, (_, label, _) in enumerate(SEGMENTS)}
    pairs = sorted(zip(handles, labels), key=lambda p: order[p[1]])
    ax.legend([h for h, _ in pairs], [l for _, l in pairs], loc="upper center",
              bbox_to_anchor=(0.5, -0.32), ncol=4, frameon=False, fontsize=9, labelcolor=TEXT)
    ax.set_title("Where the time goes: L05 vs L06 (lean --profile, full imports)",
                 color=TEXT, fontsize=12, loc="left")
    fig.tight_layout()
    out = ROOT / "results" / "profile_l05_l06.png"
    fig.savefig(out, dpi=160, bbox_inches="tight", facecolor="white")
    print(f"wrote {out}")

    rows = ["| Category | " + " | ".join(f"{n} (s)" for n in names) + " |",
            "|---|" + "---:|" * len(names)]
    for key, label, _ in SEGMENTS:
        rows.append(f"| {label} | " + " | ".join(f"{data[n]['segments'][key]:.2f}" for n in names) + " |")
    rows.append("| **wall clock** | " + " | ".join(f"**{data[n]['wall']:.2f}**" for n in names) + " |")
    table = ROOT / "results" / "profile_l05_l06.md"
    table.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print("\n".join(rows))


if __name__ == "__main__":
    main()
