"""Generate a search-like Lean workload: many goals x candidate tactics, repeated.

Mimics an automated prover's inner loop: for each goal, try each candidate tactic
(`first | tac | sorry`, so failures are cheap to tolerate and don't stop the file).
The whole goal set is repeated R times so a steady state can show up.

Writes:
  bench/search/SearchLike.lean        the workload
  bench/search/SearchHeader.lean      same imports, empty body (baseline to subtract)
"""
import argparse
from pathlib import Path

OUT = Path(__file__).resolve().parent / "search"

IMPORTS = ["Mathlib.Tactic", "Mathlib.Data.Real.Basic"]

TACTICS = ["ring", "linarith", "nlinarith", "norm_num", "positivity", "simp"]

# (binders, goal) pairs; binders include hypotheses where needed.
GOALS = [
    ("(a b : ℝ)", "(a + b)^2 = a^2 + 2*a*b + b^2"),
    ("(a b : ℝ)", "(a - b) * (a + b) = a^2 - b^2"),
    ("(x : ℝ)", "(x + 1)^3 = x^3 + 3*x^2 + 3*x + 1"),
    ("(a b c : ℝ)", "a * b * c = c * b * a"),
    ("(x y z : ℝ)", "x * (y + z) = x*y + x*z"),
    ("(a b : ℤ)", "(a + b)^2 - (a - b)^2 = 4*a*b"),
    ("(x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z)", "x ≤ z"),
    ("(x : ℝ) (h : 2*x + 3 ≤ 7)", "x ≤ 2"),
    ("(x : ℝ) (h : 3*x - 2 < 7)", "x < 3"),
    ("(x y z : ℝ) (h1 : x < y) (h2 : y < z)", "x < z + 1"),
    ("(x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)", "0 ≤ x*y + x^2"),
    ("(x y : ℝ)", "0 ≤ x^2 - 2*x*y + y^2"),
    ("(a : ℝ) (h : 0 ≤ a)", "0 ≤ a^3"),
    ("(x y : ℝ)", "0 ≤ x^2 + y^2"),
    ("(x : ℝ)", "0 < x^2 + 1"),
    ("", "(2:ℝ)^10 = 1024"),
    ("", "(17:ℕ) * 23 = 391"),
    ("", "Nat.Prime 97"),
    ("", "(1:ℚ)/2 + 1/3 = 5/6"),
    ("(n : ℕ) (h : n ≤ 5)", "n < 6"),
]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--repeat", type=int, default=3)
    args = p.parse_args()
    OUT.mkdir(exist_ok=True)
    head = "".join(f"import {m}\n" for m in IMPORTS)
    lines = [head, "set_option maxHeartbeats 400000\n"]
    n = 0
    for r in range(args.repeat):
        lines.append(f"\n-- ===== repetition {r + 1} =====\n")
        for gi, (binders, goal) in enumerate(GOALS):
            for tac in TACTICS:
                lines.append(f"example {binders} : {goal} := by first | {tac} | sorry\n")
                n += 1
    (OUT / "SearchLike.lean").write_text("".join(lines), encoding="utf-8")
    (OUT / "SearchHeader.lean").write_text(head, encoding="utf-8")
    print(f"wrote {n} attempts ({len(GOALS)} goals x {len(TACTICS)} tactics x {args.repeat}) to {OUT}")


if __name__ == "__main__":
    main()
