# CS263 Project: Edit Latency in Lean 4

UCSB CS263 course project. We profile where Lean 4 spends its time when checking a file, and we
change Lean's language server so that **editing a proof no longer re-checks everything below it.**

The modified Lean is a fork: **https://github.com/AlexHack1/lean4**, branch
[`incremental`](https://github.com/AlexHack1/lean4/tree/incremental) (based on Lean `v4.36.0`).
All changes compared to stock Lean:
[`v4.36.0...incremental`](https://github.com/AlexHack1/lean4/compare/v4.36.0...incremental).

## Contents

- [Summary](#summary)
- [Results](#results)
- [How the reuse works](#how-the-reuse-works)
- [Setup: building the fork](#setup-building-the-fork)
- [Using the fork in VS Code](#using-the-fork-in-vs-code)
- [Running the benchmarks](#running-the-benchmarks)
- [Running the tests](#running-the-tests)
- [Limitations](#limitations)
- [Repository layout](#repository-layout)
- [Weekly reports](#weekly-reports)

## Summary

**Weeks 5–7: profiling.** We measured lecture files from a Lean course (importing Mathlib) with
`lean --profile`. Loading imports costs about 10 s on every start, and proof-heavy files spend most
of the rest in tactics such as `simp` and type class search. Startup is paid once per file;
re-checking after every edit is paid over and over, so that is where we turned.

**Weeks 8–9: incremental re-checking.** When you edit a command in a Lean file, Lean re-checks that
command *and every command below it*. That is often unnecessary: a later theorem can use the
*statement* of an earlier theorem, but never its *proof* (proof irrelevance). So after an edit
inside a proof, or a whitespace-only edit between commands, nothing below can change. Our fork
detects these edits and keeps the old results for everything below, moved to their new positions.

## Results

Time from an edit until the server has re-checked the whole file, on generated, Mathlib-free files
with 50 and 100 theorems (`bench/reuse/files/`). Same Lean build, with the reuse turned on and off.
Each bar is the mean of 10 timed edits.

| Edit | File | Edit position | Stock Lean | With reuse | Speedup |
|---|---|---|---:|---:|---:|
| Proof (new first tactic) | 50 theorems | 10% down | 2.51 s | 0.27 s | 9.4× |
| | | 50% down | 1.50 s | 0.28 s | 5.4× |
| | | 90% down | 0.50 s | 0.29 s | 1.7× |
| | 100 theorems | 10% down | 4.94 s | 0.30 s | 16.2× |
| | | 50% down | 2.91 s | 0.36 s | 8.1× |
| | | 90% down | 0.68 s | 0.37 s | 1.8× |
| Whitespace (blank line) | 50 theorems | 10% / 50% / 90% | 2.55 / 1.53 / 0.49 s | 0.26 / 0.29 / 0.29 s | 9.8× / 5.3× / 1.7× |
| | 100 theorems | 10% / 50% / 90% | 4.89 / 2.88 / 0.68 s | 0.31 / 0.36 / 0.36 s | 16.0× / 8.0× / 1.9× |

- With reuse, the time stays around 0.3 s wherever the edit is. Without it, it grows with the
  number of commands below the edit.
- The error messages after every edit were **identical** with and without reuse.
- **Overhead:** when reuse is not possible (a statement edit), the extra checks cost nothing
  measurable: −2.9 ± 1.8 ms and +1.6 ± 1.2 ms on 40 edits per mode
  ([`results/reuse_overhead.md`](results/reuse_overhead.md)).
- Lean's full test suite passes with the fork (4570/4570).

![Re-check latency after editing one proof](results/reuse_latency_proof.png)

![Re-check latency after inserting a blank line](results/reuse_latency_whitespace.png)

## How the reuse works

All the logic is in the fork's `src/Lean/Language/Lean.lean`, in the loop that parses the file one
command at a time. After an edit, Lean reparses the edited command. We then reuse every command
below it when:

1. **The edit cannot matter to later commands.** Either it only changes whitespace between
   commands, or it is inside a theorem's proof and the theorem's statement is unchanged.
2. **The commands below line up.** The next command reparses to the same syntax at its old position
   plus the size of the edit. Parsing is deterministic, so everything after it parses the same too.
   This also holds while a proof is half-typed and doesn't parse yet.
3. **It is safe.** The commands below have finished checking, and none of them looks at proofs
   (`#print`, `#print axioms`, `#reduce`).

Reused results are moved by the size of the edit: messages, goal views and hovers are shifted
lazily, when they are next shown. The other changed files hold the position shifting
(`Language/Basic.lean`, `Elab/InfoTree/Basic.lean`) and the edit's position
(`Language/Lean/Types.lean`).

Options (all can be set with `set_option` at the top of a file):

| Option | Default | Meaning |
|---|---|---|
| `Elab.reuseBelowProofEdit` | `true` | Turn the reuse on or off. |
| `Elab.reuseBelowProofEdit.log` | `""` | If set to a file path, every reuse decision is appended to that file (for debugging). |
| `trace.Elab.reuse` | `false` | Print the same decisions to the server's stderr. VS Code shows these as error popups, so prefer the log file. |

## Setup: building the fork

Tested on Ubuntu 24.04 under WSL 2 (Windows 11). The first build compiles all of Lean and can take
an hour; later builds after small changes take a few minutes.

1. Install build dependencies:

   ```bash
   sudo apt update
   sudo apt install -y git build-essential cmake ccache clang libgmp-dev libuv1-dev pkg-config python3
   ```

2. Install [elan](https://github.com/leanprover/elan) (Lean's version manager):

   ```bash
   curl https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -sSf | sh
   source ~/.elan/env
   ```

3. Clone the fork and build it:

   ```bash
   git clone https://github.com/AlexHack1/lean4.git
   cd lean4
   git checkout incremental
   cmake --preset release
   make -C build/release -j8      # use fewer jobs if you have less than ~8 GB of RAM
   ```

   The compiler ends up in `build/release/stage1/bin/lean`. After changing Lean's source, rerun only
   the `make` line.

4. Register the build with elan under the name `lean4-fork`:

   ```bash
   elan toolchain link lean4-fork build/release/stage1
   ```

   This is a link, so it always points at your latest build.

## Using the fork in VS Code

Install the **Lean 4** extension in VS Code (with the WSL extension if you are on Windows). Then put
a file named `lean-toolchain` containing one line, `lean4-fork`, into a folder and open that folder.
Every `.lean` file in it is now checked by your build. You don't need a Lake project for files that
only import Lean's own libraries (`Init`, `Std`, `Lean`).

To try it:

```bash
mkdir ~/reuse-demo && cp bench/reuse/files/Gen_50.lean ~/reuse-demo/
echo lean4-fork > ~/reuse-demo/lean-toolchain
code ~/reuse-demo
```

Wait for the file to finish checking, then edit a proof near the top. With the reuse, the yellow
"checking" bar in the gutter only appears next to the edited theorem. Add
`set_option Elab.reuseBelowProofEdit false` as the first line to compare with stock behaviour.

**Mathlib:** Mathlib's compiled files are tied to the exact Lean build that made them, so using
Mathlib with the fork means building the Mathlib modules you import yourself (the downloadable cache
only works with official Lean releases).

## Running the benchmarks

The benchmark acts like an editor: it starts `lean --server`, opens a file, makes an edit and undoes
it, and times how long the server takes to re-check the file. It runs each file twice with the same
build, once with the reuse and once without, and compares the messages. Run it where the server
runs (WSL), with Python 3:

```bash
cd bench/reuse
LEAN=~/lean4/build/release/stage1/bin/lean

# proof edits and whitespace edits at 10%, 50% and 90% down the file
python3 edit_latency.py --lean $LEAN --edit proof      --out ../../results/reuse_latency_proof.json      files/Gen_50.lean files/Gen_100.lean
python3 edit_latency.py --lean $LEAN --edit whitespace --out ../../results/reuse_latency_whitespace.json files/Gen_50.lean files/Gen_100.lean

# overhead: rename the last theorem (nothing can be reused), 20 edit pairs per mode
python3 edit_latency.py --lean $LEAN --edit statement --positions 1.0 --warmup 2 --runs 20 \
    --out ../../results/reuse_overhead.json files/Gen_50.lean files/Gen_100.lean

# charts and tables (needs matplotlib)
python3 plot_reuse.py reuse_latency_proof
python3 plot_reuse.py reuse_latency_whitespace
python3 plot_reuse.py reuse_overhead
```

The whole run takes about 10 minutes. `gen_reuse.py` regenerates the test files (`Gen_50/100/200`).
Edit kinds: `proof` (insert a first tactic `skip`), `whitespace` (insert a blank line after the
theorem), `statement` (rename the theorem), `comment` (append a comment to the proof).

The earlier profiling scripts (`run_bench.py`, `analyze_interp.py`, `bench/gen_variants.py`,
`bench/plot_*.py`) measured course lecture files from a separate course repository (`cs292-lean`,
Lean `v4.33.1` with Mathlib) and expect it next to this repository; see the week 5 and week 7
reports.

## Running the tests

The fork adds a language server test, `tests/server_interactive/reuseBelowProofEdit.lean`. It makes
edits through the server and checks which commands are re-checked: proof edits, whitespace edits,
half-typed tactics, edits that must *not* be reused (statement changes, `#print axioms` below), and
more. From the `lean4` folder:

```bash
# just this test
tests/with_stage1_test_env.sh tests/server_interactive/run_test.sh reuseBelowProofEdit

# all language server tests
ctest --test-dir build/release/stage1 -j8 -R 'server_interactive|^server/'

# Lean's full test suite (about 25 minutes)
ctest --test-dir build/release/stage1 -j8
```

## Limitations

These cases fall back to re-checking everything below the edit:

- **Edits that change what later commands can see:** statements, definitions, `@[simp]`
  attributes, new commands. This is correct behaviour; handling it well needs tracking which
  commands depend on which, which we sketched in the week 8 report but did not build.
- **Typing `in` inside a proof:** Lean parses `theorem ... in` as a wrapper around the theorem, so
  the commands don't line up.
- **An unclosed `/-` comment or `"` string,** which swallows the rest of the file until it is
  closed. (VS Code closes these automatically as you type.)
- **Editing while the file is still being checked:** the reuse needs the commands below to have
  finished, so the first edits after opening a file, or right after a fallback, re-check as usual.

Also:

- Go-to-definition on a reused theorem may point a few lines off: the stored declaration ranges
  aren't shifted.
- A theorem's proof is invisible to later commands except through `#print`, `#print axioms` and
  `#reduce`; if any of these appear below the edit, we don't reuse.

## Repository layout

| Path | What it is |
|---|---|
| `week5_report.md`, `week7_report.md`, `week8_report.md` | Weekly progress reports |
| `bench/reuse/` | Reuse benchmark: driver (`edit_latency.py`), plots (`plot_reuse.py`), file generator (`gen_reuse.py`), generated files (`files/`) |
| `results/reuse_*` | Reuse benchmark results: charts, tables, raw JSON and logs |
| `results/` (other files) | Profiling results from weeks 5–7: cold vs. warm start, profile breakdown, interpreter time |
| `run_bench.py`, `analyze_interp.py` | `lean --profile` driver and parser for the profiling experiments |
| `bench/gen_variants.py`, `bench/variants/` | Import variants of lecture files (minimal imports, module system) |
| `bench/gen_search.py`, `bench/search/` | Search-like workload (many goals × candidate tactics) |
| `bench/ImportPhases.lean`, `bench/HeaderOnly.lean` | Timing the phases of importing |
| `benchmark_*.json` | Raw profiling data from weeks 5–7 |
| `examples/` | Small examples used in the reports |

## Weekly reports

- [Week 5](week5_report.md): profiling Lean 4 runtime and import latency.
- [Week 7](week7_report.md): warm-start latency; what importing costs and whether importing less
  helps.
- [Week 8](week8_report.md): change of direction to incremental re-checking; the dependency rules
  and the first implementation.
