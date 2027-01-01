import MathProof.Thrackle.Nineteen

/-! The target, its shortening and the finite dispatch rule. The geometric
implications and the per-file refutations remain explicit hypotheses. -/
namespace ThrackleTheta21
open ThrackleRoster ThrackleBipartiteXVIII ThrackleNineteen

def target : Core := ⟨.theta, 2, 10, 10⟩
def support : Core := ⟨.theta, 2, 8, 10⟩

theorem parameters :
    permits target = true ∧ target.p + target.q + target.l = 22 ∧
    orbit target = 1 ∧ evenCycles target = true ∧
    doubleLengths target = (12,12) ∧ route target = false ∧
    (support, orbit support) ∈ targets ∧ doubleLengths support = (10,12) ∧
    2 * (10 - 2) = 16 ∧ 66 + 66 + 57 + 57 = 246 := by
  decide +kernel

def sizes : List Nat := [4,4,4,4,4,4,4,4,4,2,4,4,4,2]
def pairs : List (Bool × Bool) := [(false,false),(false,true),(true,false),(true,true)]
def code (x y : Bool) : Nat := if x && y then 3 else if x || y then 1 else 0

-- The second component is 0, 1 or 3 for the extra bits 00, 01 or 11.
def leaf (i : Nat) (x y : Bool) := (i, if i = 9 then code x y else 0)
def schedule : List (Nat × Nat) := (List.range 14).flatMap fun i =>
  if i = 9 then [(9,0),(9,1),(9,3)] else [(i,0)]

theorem coverage :
    sizes.length = 14 ∧ sizes.sum = 52 ∧ schedule.Nodup ∧ schedule.length = 16 ∧
    (∀ b ∈ pairs, code b.1 b.2 = code b.2 b.1) ∧
    (∀ i ∈ List.range 14, ∀ b ∈ pairs, leaf i b.1 b.2 ∈ schedule) := by
  decide +kernel

theorem combine (P : Core → Prop) (sat : Nat × Nat → Prop)
    (small : ¬ P support)
    (necessary : ¬ P support → P target → ∃ i ∈ List.range 14,
      ∃ b ∈ pairs, sat (leaf i b.1 b.2))
    (checked : ∀ f ∈ schedule, ¬ sat f) : ¬ P target := by
  intro drawing
  obtain ⟨i,hi,b,hb,ok⟩ := necessary small drawing
  exact checked _ (coverage.2.2.2.2.2 i hi b hb) ok

end ThrackleTheta21
