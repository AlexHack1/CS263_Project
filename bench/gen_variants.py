"""Generate import variants of course lectures for the min-imports benchmark.

For each lecture L, writes into bench/variants/:
  L_inline_full.lean  CourseLib's imports + CourseLib body inlined + lecture body
                      (control: same code as the original, but without `import Course.CourseLib`)
  L_inline_lint.lean  same as full, with Mathlib's `linter.minImports` enabled to discover
                      the minimal import set
  L_inline_min.lean   minimal imports (from --min-imports FILE) + same body   [only if given]
  L_*_mod.lean        with --module: copies of the full/min variants with a `module` header, so the
                      file participates in the module system (interface-only imports, pruning at
                      non-public import edges) instead of importing the full private closure

CourseLib's body is wrapped in a `section` so its `open ...` does not leak into the lecture
(in the original, opens are not exported through `import`).

Usage:
    python bench/gen_variants.py Course/L05_ComprehensiveRecap.lean [--min-imports imports.txt]
"""
import argparse
import re
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
CS292_DIR = (SCRIPT_DIR / ".." / ".." / ".." / "cs292" / "cs292-lean-main").resolve()
OUT_DIR = SCRIPT_DIR / "variants"
IMPORT_RE = re.compile(r"^import\s+(\S+)")


def split_imports(text: str) -> tuple[list[str], str]:
    """Return (imported module names, text with import lines removed)."""
    imports, body = [], []
    for line in text.splitlines():
        m = IMPORT_RE.match(line)
        if m:
            imports.append(m.group(1))
        else:
            body.append(line)
    return imports, "\n".join(body) + "\n"


def render(imports: list[str], prelude: str, lib_body: str, lecture_body: str) -> str:
    head = "".join(f"import {m}\n" for m in imports)
    return (f"{head}\n{prelude}"
            f"section CourseLibInlined\n{lib_body}end CourseLibInlined\n\n"
            f"{lecture_body}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("lecture", help="Lecture path relative to the cs292 repo")
    p.add_argument("--min-imports", type=Path,
                   help="Text file with one module name per line (the minimal import set)")
    p.add_argument("--module", action="store_true",
                   help="Also write `module`-header copies of the full and min variants")
    args = p.parse_args()

    lib_imports, lib_body = split_imports((CS292_DIR / "Course/CourseLib.lean").read_text(encoding="utf-8"))
    lec_imports, lec_body = split_imports((CS292_DIR / args.lecture).read_text(encoding="utf-8"))
    assert lec_imports == ["Course.CourseLib"], f"unexpected lecture imports: {lec_imports}"

    OUT_DIR.mkdir(exist_ok=True)
    stem = Path(args.lecture).stem.split("_")[0]  # e.g. L05
    variants = {
        "inline_full": render(lib_imports, "", lib_body, lec_body),
        "inline_lint": render(lib_imports, "set_option linter.minImports true\n\n", lib_body, lec_body),
    }
    if args.min_imports:
        mods = [l.strip() for l in args.min_imports.read_text(encoding="utf-8").splitlines() if l.strip()]
        variants["inline_min"] = render(mods, "", lib_body, lec_body)
    if args.module:
        # `module` must be the first command, before the imports.
        for name in [n for n in variants if n != "inline_lint"]:
            variants[f"{name}_mod"] = "module\n\n" + variants[name]
    for name, text in variants.items():
        path = OUT_DIR / f"{stem}_{name}.lean"
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
