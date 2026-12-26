import Std.Tactic.BVDecide.LRAT.Internal.Delete
import Std.Tactic.BVDecide.LRAT.Internal.Empty
import Std.Tactic.BVDecide.LRAT.Internal.Rat
import Std.Tactic.BVDecide.LRAT.Parser
import Std.Sat.CNF.Dimacs

/-!
A streaming LRAT verifier for the local Lean 4.36 API. Trust boundary:
the concrete DIMACS file, the graph-to-CNF translation, parsing and the
compiled execution are external. No oracle is used as a kernel proof.
-/

namespace ThrackleStream
open Std.Sat Std.Tactic.BVDecide.LRAT Std.Tactic.BVDecide.LRAT.Internal

def asClause (lits : Array Int) : CNF.Clause Nat :=
  lits.foldl (fun c i => c.add (i.natAbs - 1) (i > 0)) .empty

inductive Result where
  | live (st : State)
  | accepted
  | failed
  deriving Inhabited

def step (s : State) (a : IntAction) : Result :=
  match a with
  | .del ids => .live (s.deleteMany ids)
  | .addEmpty i hints =>
    if i == s.formula.size + 1 && s.checkEmpty hints then .accepted else .failed
  | .addRup i lits hints =>
    let c := asClause lits
    if i == s.formula.size + 1 && s.checkRup c hints then .live (s.add c) else .failed
  | .addRat i lits p hints rats =>
    let c := asClause lits
    if i == s.formula.size + 1 && s.checkRat c (p.1 - 1, p.2) hints rats then
      .live (s.add c)
    else .failed

def refuted : Result → Prop
  | .live s => s.toCNF.Unsat
  | .accepted => True
  | .failed => False

theorem step_sound (s : State) (a : IntAction) (h : refuted (step s a)) : s.toCNF.Unsat := by
  cases a with
  | del ids =>
    exact CNF.unsat_of_entails_unsat h State.entails_deleteMany
  | addEmpty i hints =>
    simp only [step] at h
    split at h
    · rename_i he
      apply CNF.unsat_of_entails_clause_unsat (c := .empty) (h1 := by simp)
      exact State.entails_clause_empty_of_checkEmpty (Bool.and_eq_true_iff.mp he).2
    · exact False.elim h
  | addRup i lits hints =>
    simp only [step] at h
    split at h
    · rename_i he
      apply CNF.unsat_of_entails_unsat (h1 := h)
      apply State.entails_add_of_entails_clause
      exact State.entails_clause_of_checkRup (Bool.and_eq_true_iff.mp he).2
    · exact False.elim h
  | addRat i lits p hints rats =>
    simp only [step] at h
    split at h
    · rename_i he
      apply CNF.unsat_of_forall_exists (c2 := (s.add (asClause lits)).toCNF)
      · intro a ha
        exact State.unsat_of_unsat_of_checkRat (Bool.and_eq_true_iff.mp he).2 ha
      · exact h
    · exact False.elim h

def advance : Result → IntAction → Result
  | .live s, a => step s a
  | .accepted, _ => .accepted
  | .failed, _ => .failed

theorem fold_sound (r : Result) (acts : List IntAction)
    (h : refuted (acts.foldl advance r)) : refuted r := by
  induction acts generalizing r with
  | nil => exact h
  | cons a _ ih =>
    have hs := ih (advance r a) h
    cases r with
    | live s => exact step_sound s a hs
    | accepted => trivial
    | failed => exact hs

theorem check_sound (cnf : CNF Nat) (acts : List IntAction)
    (ok : acts.foldl advance (.live (.ofCNF cnf)) = .accepted) : cnf.Unsat := by
  have h := fold_sound (.live (.ofCNF cnf)) acts (by rw [ok]; trivial)
  simpa [refuted] using h

end ThrackleStream
