import MathProof.Thrackle.Bipartite

/-!
Order 19: a classification of parameters and rotation bits. The argument that a
thrackle yields these parameters is in proofs/nineteen.md. The external result
on even wedges and its geometric reductions are NOT assumed by the census.
-/
namespace ThrackleNineteen
open ThrackleRoster ThrackleBipartiteXVIII

def roster19 : List (Core × Nat) := [
  (⟨.theta, 2, 4, 14⟩, 1),
  (⟨.theta, 2, 6, 12⟩, 1),
  (⟨.theta, 2, 8, 10⟩, 1),
  (⟨.theta, 4, 4, 12⟩, 1),
  (⟨.theta, 4, 6, 10⟩, 1),
  (⟨.theta, 4, 8, 8⟩, 1),
  (⟨.rings, 6, 6, 8⟩, 0),
  (⟨.theta, 6, 6, 8⟩, 1),
  (⟨.rings, 6, 8, 6⟩, 0),
  (⟨.rings, 6, 10, 4⟩, 0),
  (⟨.rings, 6, 12, 2⟩, 0),
  (⟨.rings, 6, 14, 0⟩, 0),
  (⟨.rings, 8, 8, 4⟩, 0),
  (⟨.rings, 8, 10, 2⟩, 0),
  (⟨.rings, 8, 12, 0⟩, 0),
  (⟨.rings, 10, 10, 0⟩, 0)]

def bip := (tagged 19).filter fun z => evenCycles z.1

theorem inventory19 :
    (tagged 19).length = 64 ∧ bip = roster19 ∧ roster19.Nodup ∧
    roster19.length = 16 ∧
    (roster19.filter (fun z => z.1.kind == .rings && z.1.l == 0)).length = 3 ∧
    (roster19.filter (fun z => z.1.kind == .rings && z.1.l != 0)).length = 6 ∧
    (roster19.filter (fun z => z.1.kind == .theta)).length = 7 := by
  decide +kernel

theorem member19 (g : Core) :
    (g, orbit g) ∈ roster19 ↔
      permits g = true ∧ g.p + g.q + g.l = 20 ∧ evenCycles g = true := by
  rw [← inventory19.2.1]
  constructor
  · intro h
    obtain ⟨m, e⟩ := List.mem_filter.mp h
    obtain ⟨k, hk, he⟩ := List.mem_map.mp m
    have eq : k = g := congrArg Prod.fst he
    subst k
    obtain ⟨a,b⟩ := (exactCensus 19 g).mp hk
    exact ⟨a,b,e⟩
  · rintro ⟨a,b,e⟩
    exact List.mem_filter.mpr ⟨List.mem_map.mpr ⟨g,complete 19 g a b,rfl⟩,e⟩

def route (g : Core) : Bool :=
  let (x,y) := doubleLengths g
  decide (6 ≤ x ∧ 6 ≤ y ∧ x % 2 = 0 ∧ y % 2 = 0 ∧ x + y ≤ 22 ∧
      ((g.kind = .theta ∧ 1 ≤ g.p ∧ 2 ≤ g.q ∧ 2 ≤ g.l) ∨
       (g.kind = .rings ∧ 3 ≤ g.p ∧ 3 ≤ g.q)))

def targets := roster19.filter fun z => route z.1
def other := roster19.filter fun z => !route z.1

theorem split19 :
    targets.length = 8 ∧ other.length = 8 ∧
    targets.map (fun z => doubleLengths z.1) =
      [(6,16), (8,14), (10,12), (10,12), (6,14), (12,10), (8,12), (10,10)] ∧
    ((⟨.theta, 2, 6, 12⟩, 1) ∈ targets) ∧
    ((⟨.rings, 8, 10, 2⟩, 0) ∈ targets) := by
  decide +kernel

/-- Conditional implication only. No per-graph exclusion is postulated. -/
theorem afterW22 (P : Core → Prop) (reduction : ∀ z ∈ targets, ¬ P z.1)
    (g : Core) (legal : permits g = true) (total : g.p + g.q + g.l = 20)
    (bi : evenCycles g = true) (drawing : P g) : (g, orbit g) ∈ other := by
  have h := (member19 g).mpr ⟨legal,total,bi⟩
  cases he : route g with
  | true => exact False.elim (reduction (g,orbit g) (List.mem_filter.mpr ⟨h,he⟩) drawing)
  | false => exact List.mem_filter.mpr ⟨h,by simp [he]⟩

end ThrackleNineteen
