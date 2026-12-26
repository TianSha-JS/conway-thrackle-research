import MathProof.Thrackle.Stream

/-! Standalone compiled replay for canonical DIMACS and text LRAT.
Every input clause is parsed and the whole DIMACS is re-serialized by Std
before checking. Each subsequent line must parse to a single LRAT action. -/

open ThrackleStream Std.Sat Std.Tactic.BVDecide

namespace ThrackleReplay

def dimacs (file : System.FilePath) : IO (CNF Nat) := do
  let src ← IO.FS.readBinFile file
  let mut form : CNF Nat := .empty
  let mut clause : CNF.Clause Nat := .empty
  let mut header := true
  let mut positive := true
  let mut val := 0
  for b in src.data do
    if header then
      if b == 10 then header := false
    else if b == 45 then
      positive := false
    else if 48 ≤ b && b ≤ 57 then
      val := val * 10 + (b.toNat - 48)
    else if b == 32 then
      if val == 0 then throw (IO.userError "empty literal")
      clause := clause.add (val - 1) positive
      val := 0
      positive := true
    else if b == 10 && val == 0 then
      form := form.add clause
      clause := .empty
    else
      throw (IO.userError "unexpected DIMACS byte")
  unless form.dimacs.toUTF8 == src do throw (IO.userError "DIMACS did not round-trip")
  return form

def checkText (s : LRAT.Internal.State) (handle : IO.FS.Handle) : IO Nat := do
  let mut res := Result.live s
  let mut idx := 0
  repeat
    let line ← handle.getLine
    if line.isEmpty then break
    idx := idx + 1
    let .ok actions := LRAT.parseLRATProof line.toUTF8
      | throw (IO.userError s!"bad LRAT input at line {idx}")
    unless actions.size == 1 do throw (IO.userError s!"wrong action count at line {idx}")
    res := advance res actions[0]!
    match res with
    | .failed => throw (IO.userError s!"LRAT verification failed at line {idx}")
    | _ => pure ()
  match res with
  | .accepted => return idx
  | _ => throw (IO.userError "no checked empty clause")

end ThrackleReplay

def main (args : List String) : IO UInt32 := do
  let [formula,proof] := args
    | throw (IO.userError "usage: replay canonical.cnf text.lrat")
  let t ← IO.monoMsNow
  let f ← ThrackleReplay.dimacs formula
  IO.println s!"CNF verified byte for byte, {f.clauses.size} clauses"
  let h ← IO.FS.Handle.mk proof .read
  let count ← ThrackleReplay.checkText (.ofCNF f) h
  let dt := (← IO.monoMsNow) - t
  IO.println s!"LRAT ACCEPTED {formula} {proof}, {count} actions in {dt} ms"
  return 0
