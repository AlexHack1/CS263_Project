/-
Times the phases of Lean's `importModules` separately, mirroring what `lean FILE` does for a
non-module file (level := .private, leakEnv := true, loadExts := true; see
`Lean/Elab/Import.lean` and `Lean/Environment.lean`, `finalizeImport`, in v4.33.1).

  A  importModulesCore            resolve the import DAG and map every .olean/.ir file
  B  finalizeImport (no exts)     B1 declaration table (HashMap of every constant)
                                  + B2 setImportedEntries + B3 markPersistent (if leak)
  C  finalizeImport (with exts)   B + B4 finalizePersistentExtensions: every extension's
                                  addImportedFn (simp/instance indexes, ...) and the
                                  `initialize` declarations of imported modules

Only one finalizeImport per process (each mode is a fresh process), so no state carries over.

KNOWN ISSUE: mode `ext` currently fails with "`enableInitializersExecution` must be run before
calling `importModules (loadExts := true)`", even though the flag reads `true` from this program
(the native `runInitAttrs` apparently sees a different copy of the flag). B4 is therefore derived as
`import` (from `lean --profile` on the same import set) − (A + B).

Build natively (running under `lean --run` distorts the timings and also fails in `ext` mode); from
this directory, with B = the toolchain dir:
  $B/bin/lean -R . -c build/ImportPhases.c ImportPhases.lean
  $B/bin/leanc -c build/ImportPhases.c -o build/ImportPhases.o -O3 -DNDEBUG
  $B/bin/clang --sysroot $B -fuse-ld=lld build/ImportPhases.o -o build/ImportPhases.exe \
    -L $B/lib -L $B/lib/lean -lInit_shared -lleanshared -lleanshared_1 -lleanshared_2 \
    -Wl,--stack,104857600
(Static linking via plain `leanc` also works for A/B, but cannot export enough symbols on Windows.)
Run with $B/bin on PATH so the Lean DLLs are found.

Usage (from the cs292 repo, so LEAN_PATH points at its packages):
  lake env lean --run ImportPhases.lean MODE MODULE...
  MODE ∈ noext-noleak | noext | ext
Prints one JSON line.
-/
import Lean
open Lean

def msSince (t0 : Nat) : IO Float := do
  return (Float.ofNat ((← IO.monoNanosNow) - t0)) / 1.0e6

unsafe def run (mode : String) (mods : List String) : IO Unit := do
  initSearchPath (← findSysroot)
  -- `lean` enables initializer execution at startup; required for loadExts to run `initialize`.
  if mode == "ext" then
    enableInitializersExecution
    IO.eprintln s!"initializers enabled: {← isInitializerExecutionEnabled}"
  let leak := mode != "noext-noleak"
  let loadExts := mode == "ext"
  -- Same imports as a non-`prelude` file header: implicit `Init` (+ meta Init), then the user's.
  let imports : Array Import :=
    #[{ module := `Init }, { module := `Init, isMeta := true }] ++
    (mods.toArray.map fun m => { module := m.toName })
  let opts : Options := {}
  let tA ← IO.monoNanosNow
  let (_, s) ← withImporting <| (importModulesCore (globalLevel := .private) imports).run
  let msA ← msSince tA
  let tB ← IO.monoNanosNow
  let env ← withImporting <|
    finalizeImport s imports opts (leakEnv := leak) (loadExts := loadExts) (level := .private)
  let msB ← msSince tB
  let nConsts := env.constants.map₁.size
  let nMods := env.header.moduleNames.size
  IO.println s!"\{\"mode\": \"{mode}\", \"modules\": {nMods}, \"constants\": {nConsts}, \"core_ms\": {msA}, \"finalize_ms\": {msB}}"

unsafe def main (args : List String) : IO Unit := do
  match args with
  | mode :: mods@(_ :: _) => run mode mods
  | _ => throw <| IO.userError "usage: ImportPhases MODE MODULE..."
