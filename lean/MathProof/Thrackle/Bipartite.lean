import MathProof.Thrackle.Roster

/-! The roster only. The sphere argument, the three applications of doubling
and the eleven certificate records are external to these implications. -/
namespace ThrackleBipartiteXVIII
open ThrackleRoster

def evenCycles (g : Core) : Bool :=
  match g.kind with
  | .rings => decide (g.p % 2 = 0 ∧ g.q % 2 = 0)
  | .theta => decide (g.p % 2 = g.q % 2 ∧ g.q % 2 = g.l % 2)

def table : List (Core × Nat) := [
  (⟨.theta, 1, 5, 13⟩, 0),
  (⟨.theta, 1, 7, 11⟩, 0),
  (⟨.theta, 1, 9, 9⟩, 0),
  (⟨.theta, 3, 3, 13⟩, 0),
  (⟨.theta, 3, 5, 11⟩, 0),
  (⟨.theta, 3, 7, 9⟩, 0),
  (⟨.theta, 5, 5, 9⟩, 0),
  (⟨.theta, 5, 7, 7⟩, 0),
  (⟨.rings, 6, 6, 7⟩, 0),
  (⟨.rings, 6, 8, 5⟩, 0),
  (⟨.rings, 6, 10, 3⟩, 0),
  (⟨.rings, 6, 12, 1⟩, 0),
  (⟨.rings, 8, 8, 3⟩, 0),
  (⟨.rings, 8, 10, 1⟩, 0)]

def external (g : Core) := decide
  (g = ⟨.theta, 3, 3, 13⟩ ∨ g = ⟨.rings, 6, 10, 3⟩ ∨ g = ⟨.rings, 8, 10, 1⟩)

def direct := table.filter fun p => !external p.1

theorem census : roster18.filter (fun z => evenCycles z.1) = table ∧
    table.length=14 ∧ direct.length=11 ∧ table.Nodup := by decide +kernel

def doubleLengths (g : Core) : Nat × Nat :=
  match g.kind with
  | .rings => (g.p+2*g.l,g.q)
  | .theta => (g.p+g.q,g.p+g.l)

theorem reduce (g : Core) (h : external g = true) :
    let L := doubleLengths g
    evenCycles g = true ∧ 6 ≤ L.1 ∧ 6 ≤ L.2 ∧ L.1 % 2 = 0 ∧ L.2 % 2 = 0 ∧
    L.1 + L.2 ≤ 22 ∧ 1 ≤ g.p ∧ 2 ≤ g.q ∧ 1 ≤ g.l := by
  unfold external at h
  rcases of_decide_eq_true h with rfl|rfl|rfl <;> decide

theorem cover (P : Core → Nat → Prop)
    (localCases : ∀ z ∈ direct, P z.1 z.2)
    (doubled : ∀ g, external g = true → P g 0)
    (g : Core) (legal : permits g = true)
    (total : g.p+g.q+g.l = 19) (bi : evenCycles g = true) : P g (orbit g) := by
  have h : (g,orbit g) ∈ table := by
    rw [← census.1]
    refine List.mem_filter.mpr ⟨?_,bi⟩
    rw [← census18.1]
    exact List.mem_map.mpr ⟨g,complete 18 g legal total,rfl⟩
  cases he : external g with
  | false => exact localCases (g,orbit g) (List.mem_filter.mpr ⟨h,by simp [he]⟩)
  | true =>
    have a : orbit g = 0 := by
      unfold external at he
      rcases of_decide_eq_true he with rfl|rfl|rfl <;> decide
    rw [a]
    exact doubled g he

end ThrackleBipartiteXVIII
