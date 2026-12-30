import MathProof.Thrackle.Dumbbells

/-! Finite parameters only. The three geometric exclusions are explicit premises. -/
namespace ThrackleThetas
open ThrackleRoster ThrackleNineteen ThrackleDumbbells

def thetaShort : List Core := [⟨.theta,4,6,8⟩, ⟨.theta,6,6,6⟩]

def shorten (a b c : Nat) : List Core :=
  List.replicate (a - 2) (⟨.theta, a-2, b, c⟩ : Core) ++
  List.replicate (b - 2) (⟨.theta, b-2, a, c⟩ : Core) ++
  List.replicate (c - 2) (⟨.theta, a, b, c-2⟩ : Core)

theorem windows19 :
    (∀ g ∈ thetaShort, (g, 1) ∈ roster17) ∧
    (shorten 6 6 8).length = 14 ∧
    (∀ g ∈ shorten 6 6 8, g ∈ thetaShort) ∧
    thetaShort.map (fun g => (shorten 6 6 8).count g) = [8,6] := by
  decide +kernel

theorem partition19 :
    targets.length = 8 ∧ four.length = 4 ∧ remaining.length = 4 ∧
    (targets ++ four ++ remaining).Nodup ∧
    (∀ z ∈ roster19, z ∈ targets ++ four ++ remaining) := by
  decide +kernel

theorem exclude19 (P : Core → Prop)
    (externalCases : ∀ z ∈ targets, ¬ P z.1)
    (dumbbells : ∀ z ∈ four, ¬ P z.1)
    (thetas : ∀ z ∈ remaining, ¬ P z.1)
    (g : Core) (legal : permits g = true) (total : g.p + g.q + g.l = 20)
    (bi : ThrackleBipartiteXVIII.evenCycles g = true) : ¬ P g := by
  intro drawing
  have h := afterFour P externalCases dumbbells g legal total bi drawing
  exact thetas (g, orbit g) h drawing

end ThrackleThetas
