"""Measure how long the Lean server takes to re-check a file after an edit to one theorem.

Acts like an editor: starts `lean --server`, opens a file, and then repeatedly edits one theorem
(making an edit and then undoing it, so the file returns to its original text). After each edit it
times how long it takes until the server reports that the whole file has been processed again
(`textDocument/waitForDiagnostics`). Kinds of edit (`--edit`):

  comment     append ` -- edit` to the last line of the proof
  proof       insert a new first tactic `skip` into the proof (the theorem itself is re-checked)
  whitespace  insert a blank line right after the theorem
  statement   rename the theorem (append `'`); this changes the statement, so nothing below can be
              reused. Done on the last theorem, it measures the overhead of the reuse checks.

Each file is measured twice with the same Lean build: with `Elab.reuseBelowProofEdit` on (the
default) and off (via `set_option` at the top of the file). Edits are made in the theorems at the
given fractions of the way down the file (`--positions`, default 10%, 50%, 90%; 100% = the last
theorem). The final diagnostics after every edit are compared between the two modes as a
correctness check.

Must run where the Lean server runs (WSL). Usage:
  python3 edit_latency.py --lean ~/cs263/lean4/build/release/stage1/bin/lean --edit proof \
      --out ../../results/reuse_latency_proof.json files/Gen_50.lean files/Gen_100.lean
"""

import argparse
import json
import os
import re
import statistics
import subprocess
import threading
import time
from pathlib import Path

OFF_HEADER = "set_option Elab.reuseBelowProofEdit false\n"


class LeanServer:
    """Minimal LSP client for the Lean language server."""

    def __init__(self, lean: str, root: Path):
        self.proc = subprocess.Popen(
            [lean, "--server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, cwd=root)
        self.next_id = 0
        self.lock = threading.Lock()
        self.responses: dict[int, dict] = {}
        self.response_cv = threading.Condition(self.lock)
        self.diagnostics: dict[int, list] = {}  # document version -> last published diagnostics
        threading.Thread(target=self._read_loop, daemon=True).start()
        self.request("initialize", {"processId": os.getpid(), "rootUri": root.as_uri(),
                                    "capabilities": {}})
        self.notify("initialized", {})

    def _send(self, msg: dict) -> None:
        body = json.dumps(msg).encode("utf-8")
        self.proc.stdin.write(f"Content-Length: {len(body)}\r\n\r\n".encode() + body)
        self.proc.stdin.flush()

    def _read_loop(self) -> None:
        out = self.proc.stdout
        while True:
            length = None
            while True:
                line = out.readline()
                if not line:
                    return
                line = line.strip()
                if not line:
                    break
                if line.lower().startswith(b"content-length:"):
                    length = int(line.split(b":")[1])
            msg = json.loads(out.read(length))
            if "id" in msg and "method" not in msg:          # response to our request
                with self.lock:
                    self.responses[msg["id"]] = msg
                    self.response_cv.notify_all()
            elif "id" in msg:                                 # request from the server
                self._send({"jsonrpc": "2.0", "id": msg["id"], "result": None})
            elif msg.get("method") == "textDocument/publishDiagnostics":
                params = msg["params"]
                with self.lock:
                    self.diagnostics[params.get("version", -1)] = params["diagnostics"]

    def notify(self, method: str, params: dict) -> None:
        self._send({"jsonrpc": "2.0", "method": method, "params": params})

    def request(self, method: str, params: dict, timeout: float = 1800) -> dict:
        with self.lock:
            self.next_id += 1
            rid = self.next_id
        self._send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
        with self.lock:
            if not self.response_cv.wait_for(lambda: rid in self.responses, timeout):
                raise TimeoutError(f"{method} timed out")
            resp = self.responses.pop(rid)
        if "error" in resp:
            raise RuntimeError(f"{method}: {resp['error']}")
        return resp.get("result")

    def close(self) -> None:
        try:
            self.request("shutdown", {}, timeout=30)
            self.notify("exit", {})
        except Exception:
            pass
        self.proc.kill()


def utf16_len(s: str) -> int:
    return len(s.encode("utf-16-le")) // 2


THEOREM = re.compile(r"theorem (omega|simp|decide|ind|ring)_\d+")


def theorems(lines: list[str]) -> list[dict]:
    """For each generated `theorem`: its first line, the line of its first tactic, its last line."""
    result = []
    for s, l in enumerate(lines):
        if not THEOREM.match(l):
            continue
        tac = s
        while not lines[tac].rstrip().endswith("by"):
            tac += 1
        last = tac + 1
        while last + 1 < len(lines) and lines[last + 1].strip():
            last += 1
        result.append({"start": s, "tactic": tac + 1, "last": last})
    return result


def pos(line: int, col: int) -> dict:
    return {"line": line, "character": col}


def edit_pair(kind: str, lines: list[str], thm: dict) -> tuple[dict, dict]:
    """The LSP change making the edit, and the one undoing it."""
    if kind == "comment":
        at, text = pos(thm["last"], utf16_len(lines[thm["last"]])), " -- edit"
        undo_end = pos(thm["last"], at["character"] + utf16_len(text))
    elif kind == "whitespace":
        at, text = pos(thm["last"], utf16_len(lines[thm["last"]])), "\n"
        undo_end = pos(thm["last"] + 1, 0)
    elif kind == "proof":
        line = lines[thm["tactic"]]
        indent = len(line) - len(line.lstrip(" "))
        at, text = pos(thm["tactic"], indent), "skip\n" + " " * indent
        undo_end = pos(thm["tactic"] + 1, indent)
    elif kind == "statement":
        name = THEOREM.match(lines[thm["start"]]).end()
        at, text = pos(thm["start"], name), "'"
        undo_end = pos(thm["start"], name + 1)
    else:
        raise ValueError(kind)
    return ({"range": {"start": at, "end": at}, "text": text},
            {"range": {"start": at, "end": undo_end}, "text": ""})


def normalize_diags(diags: list, line_offset: int) -> list:
    """Diagnostics as comparable tuples, with lines shifted by `line_offset`."""
    return sorted((d.get("severity"), d["message"], d["range"]["start"]["line"] - line_offset,
                   d["range"]["start"]["character"]) for d in diags)


def measure_file(lean: str, path: Path, mode: str, edit: str, positions: list[float],
                 warmup: int, runs: int) -> dict:
    text = path.read_text(encoding="utf-8")
    line_offset = 0
    if mode == "off":
        text = OFF_HEADER + text
        line_offset = 1
    lines = text.split("\n")
    thms = theorems(lines)
    uri = path.with_name(f"{path.stem}_{mode}.lean").resolve().as_uri()

    server = LeanServer(lean, path.parent.resolve())
    version = 1
    t0 = time.perf_counter()
    server.notify("textDocument/didOpen", {"textDocument": {
        "uri": uri, "languageId": "lean4", "version": version, "text": text}})
    server.request("textDocument/waitForDiagnostics", {"uri": uri, "version": version})
    open_s = time.perf_counter() - t0
    print(f"  {path.name} [{mode}] initial check: {open_s:.2f} s", flush=True)

    result = {"file": path.name, "mode": mode, "edit": edit, "theorems": len(thms),
              "initial_check_s": open_s, "positions": {}}
    for frac in positions:
        idx = min(len(thms) - 1, round(frac * (len(thms) - 1)))
        changes = edit_pair(edit, lines, thms[idx])
        samples, diags = [], []
        for rep in range(warmup + runs):
            for change in changes:
                version += 1
                t0 = time.perf_counter()
                server.notify("textDocument/didChange", {
                    "textDocument": {"uri": uri, "version": version},
                    "contentChanges": [change]})
                server.request("textDocument/waitForDiagnostics", {"uri": uri, "version": version})
                elapsed = time.perf_counter() - t0
                if rep >= warmup:
                    samples.append(elapsed)
                with server.lock:
                    diags.append(normalize_diags(server.diagnostics.get(version, []), line_offset))
        mean = statistics.mean(samples)
        sd = statistics.stdev(samples) if len(samples) > 1 else 0.0
        print(f"    {edit} edit at {int(frac * 100)}% (theorem {idx + 1}/{len(thms)}): "
              f"{mean:.3f} ± {sd:.3f} s (median {statistics.median(samples):.3f})", flush=True)
        result["positions"][str(frac)] = {
            "theorem_index": idx, "line": thms[idx]["start"] - line_offset, "samples_s": samples,
            "mean_s": mean, "sd_s": sd, "median_s": statistics.median(samples),
            "diagnostics": diags}
    server.close()
    return result


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--lean", required=True, help="path to the (forked) lean binary")
    ap.add_argument("--edit", choices=["comment", "proof", "whitespace", "statement"],
                    default="comment", help="kind of edit (see above)")
    ap.add_argument("--positions", type=float, nargs="+", default=[0.10, 0.50, 0.90],
                    help="fractions of the way down the file of the edited theorems")
    ap.add_argument("--warmup", type=int, default=1, help="warmup edit pairs per position")
    ap.add_argument("--runs", type=int, default=5, help="measured edit pairs per position")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    results = []
    for path in args.files:
        per_mode = {}
        for mode in ("off", "on"):
            per_mode[mode] = measure_file(os.path.expanduser(args.lean), path, mode, args.edit,
                                          args.positions, args.warmup, args.runs)
            results.append(per_mode[mode])
        # correctness: diagnostics after every edit must be identical with and without reuse
        for frac in args.positions:
            off = per_mode["off"]["positions"][str(frac)]["diagnostics"]
            on = per_mode["on"]["positions"][str(frac)]["diagnostics"]
            same = off == on
            per_mode["on"]["positions"][str(frac)]["diagnostics_match_off"] = same
            print(f"  {path.name} edit at {int(frac * 100)}%: diagnostics "
                  f"{'identical' if same else 'DIFFER'} with and without reuse", flush=True)
    for r in results:  # keep the output small; the comparison result is stored above
        for p in r["positions"].values():
            p["num_diagnostics"] = len(p["diagnostics"][-1]) if p["diagnostics"] else 0
            del p["diagnostics"]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
