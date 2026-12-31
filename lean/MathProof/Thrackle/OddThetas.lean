import MathProof.Thrackle.Twenty

/-! The discrete split after W22. Neither geometry nor a replay is a Lean premise
disguised as a theorem. The exclusion hypotheses appear explicitly below. -/
namespace ThrackleOddThetas
open ThrackleRoster ThrackleTwenty

def direct : List (Core × Nat) := [(⟨.theta,3,7,11⟩,0), (⟨.theta,3,9,9⟩,0)]
def remaining := other.filter fun z => decide (z ∉ direct)

theorem partition20 :
    (∀ z ∈ direct, z ∈ other) ∧
    (targets ++ direct ++ remaining).Nodup ∧
    (∀ z ∈ roster20, z ∈ targets ++ direct ++ remaining) ∧
    targets.length = 6 ∧ direct.length = 2 ∧ remaining.length = 11 ∧
    (remaining.filter (fun z => z.1.kind == .theta)).length = 5 ∧
    (remaining.filter (fun z => z.1.kind == .rings)).length = 6 := by
  decide +kernel

-- Adjacent pairs of endpoints encode the final half-open intervals.
def endsT06 : List Nat :=
  [0,40,60,81,122,142,163,183,203,223,244,285,305,326,366,407,448,468,489]
def endsT07 : List Nat := [0,31,62,78,94,125,140,156,172,188,219,251]

def chain (xs : List Nat) : List (Nat × Nat) := xs.zip xs.tail

theorem intervals20 :
    endsT06.head? = some 0 ∧ endsT06.getLast? = some 489 ∧
    endsT07.head? = some 0 ∧ endsT07.getLast? = some 251 ∧
    (chain endsT06).length = 18 ∧ (chain endsT07).length = 11 ∧
    (∀ p ∈ chain endsT06 ++ chain endsT07, p.1 < p.2) ∧
    489 * 2 = 978 ∧ 13 * 2 + 238 * 4 = 978 ∧ 13 + 238 = 251 := by
  decide +kernel

/-- Apply afterW22 first. The two direct exclusions remain explicit hypotheses. -/
theorem afterDirect (P : Core → Prop) (g : Core)
    (outside : (g, orbit g) ∈ other)
    (excluded : ∀ z ∈ direct, ¬ P z.1)
    (drawing : P g) : (g, orbit g) ∈ remaining := by
  refine List.mem_filter.mpr ⟨outside, decide_eq_true ?_⟩
  intro h
  exact excluded (g, orbit g) h drawing

end ThrackleOddThetas
