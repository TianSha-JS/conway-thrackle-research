import MathProof.Thrackle.Nineteen

/-! Numerical scope of the four bridge certificates. The short lists are
derived from the v0.3 census. No geometric or SAT conclusion is an axiom. -/
namespace ThrackleDumbbells
open ThrackleRoster ThrackleNineteen

def dumb (g : Core) : Bool := decide (g.kind = .rings ∧ 0 < g.l)
def four := other.filter fun z => dumb z.1
def remaining := other.filter fun z => !dumb z.1

def shortList : List Core :=
  [⟨.rings,6,6,6⟩, ⟨.rings,6,8,4⟩, ⟨.rings,6,10,2⟩, ⟨.rings,8,8,2⟩]

def pair (a b k : Nat) : Core := ⟨.rings, min a b, max a b, k⟩

/-- One entry per three-edge subpath in the left cycle, link, right cycle. -/
def windows (g : Core) : List Core :=
  List.replicate (g.p - 2) (pair (g.p-2) g.q g.l) ++
  List.replicate (g.l - 2) (pair g.p g.q (g.l-2)) ++
  List.replicate (g.q - 2) (pair g.p (g.q-2) g.l)

def square (g : Core) : Bool := decide (g.p = 4 ∨ g.q = 4)
def outcomes := four.flatMap fun z => windows z.1

theorem splitD :
    four.map Prod.fst =
      [⟨.rings,6,6,8⟩, ⟨.rings,6,8,6⟩, ⟨.rings,6,10,4⟩, ⟨.rings,8,8,4⟩] ∧
    (targets.filter fun z => dumb z.1).length = 2 ∧
    remaining.map Prod.fst =
      [⟨.theta,4,4,12⟩, ⟨.theta,4,6,10⟩, ⟨.theta,4,8,8⟩, ⟨.theta,6,6,8⟩] := by
  decide +kernel

theorem support :
    shortList.Nodup ∧ (∀ g ∈ shortList, (g, 0) ∈ roster17) ∧
    four.map (fun z => (windows z.1).length) = [14,14,14,14] ∧
    outcomes.length = 56 ∧ (outcomes.filter square).length = 16 ∧
    shortList.map (fun g => outcomes.count g) = [12,24,2,2] ∧
    (∀ g ∈ outcomes, square g = true ∨ g ∈ shortList) := by
  decide +kernel

theorem afterFour (P : Core → Prop)
    (w22 : ∀ z ∈ targets, ¬ P z.1) (checked : ∀ z ∈ four, ¬ P z.1)
    (g : Core) (legal : permits g = true) (total : g.p + g.q + g.l = 20)
    (bi : ThrackleBipartiteXVIII.evenCycles g = true) (drawing : P g) :
    (g, orbit g) ∈ remaining := by
  have h := afterW22 P w22 g legal total bi drawing
  cases e : dumb g with
  | true => exact False.elim (checked (g,orbit g) (List.mem_filter.mpr ⟨h,e⟩) drawing)
  | false => exact List.mem_filter.mpr ⟨h,by simp [e]⟩

end ThrackleDumbbells
