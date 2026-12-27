import Std

/-! Parameter census. The topological reduction and per-instance refutations
are external. No computational evidence is introduced as an axiom. -/
namespace ThrackleRoster

inductive Shape where
 | rings -- l=0 for a common vertex, l>0 for a path
 | theta
 deriving DecidableEq, Repr

structure Core where
 kind : Shape
 p : Nat
 q : Nat
 l : Nat
 deriving DecidableEq, Repr

def permits (g : Core) : Bool :=
  match g.kind with
  | .rings =>
    decide (3 ≤ g.p ∧ g.p ≤ g.q ∧ g.p ≠ 4 ∧ g.q ≠ 4 ∧
      (g.l = 0 ∨ g.p % 2 = 0 ∨ g.q % 2 = 0))
  | .theta =>
    decide (1 ≤ g.p ∧ g.p ≤ g.q ∧ g.q ≤ g.l ∧ 2 ≤ g.q ∧
      g.p + g.q ≠ 4 ∧ g.q + g.l ≠ 4 ∧ g.p + g.l ≠ 4)

def orbit (g : Core) : Nat :=
  match g.kind with
  | .rings => if g.l = 0 then (g.p*g.q)%2 else 0
  | .theta => 1 - (g.p*g.q+g.q*g.l+g.l*g.p)%2

def choices (n p q : Nat) : List Core :=
  if p+q ≤ n+1 then
   [Core.mk .rings p q (n+1-p-q), Core.mk .theta p q (n+1-p-q)].filter permits
  else []

def allCores (n : Nat) : List Core :=
  (List.range (n+2)).flatMap fun p => (List.range (n+2)).flatMap (choices n p)

theorem complete (n : Nat) (g : Core) (h : permits g = true)
    (total : g.p+g.q+g.l = n+1) : g ∈ allCores n := by
  apply List.mem_flatMap.mpr
  refine ⟨g.p, List.mem_range.mpr (by omega), List.mem_flatMap.mpr ?_⟩
  refine ⟨g.q,List.mem_range.mpr (by omega),?_⟩
  rw [choices,ite_eq_left (by omega),show n+1-g.p-g.q=g.l by omega]
  refine List.mem_filter.mpr ⟨?_,h⟩
  cases g with
  | mk kind p q l => cases kind <;> simp

theorem exactCensus (n : Nat) (g : Core) :
    g ∈ allCores n ↔ permits g = true ∧ g.p+g.q+g.l = n+1 := by
  refine ⟨?_,fun z => complete n g z.1 z.2⟩
  intro h
  obtain ⟨p,_,u⟩ := List.mem_flatMap.mp h
  obtain ⟨q,_,v⟩ := List.mem_flatMap.mp u
  unfold choices at v
  split at v
  · obtain ⟨z,y⟩ := List.mem_filter.mp v
    refine ⟨y,?_⟩
    simp only [List.mem_cons,List.not_mem_nil,or_false] at z
    rcases z with rfl|rfl <;> simp only <;> omega
  · contradiction

def tagged (n : Nat) := (allCores n).map fun g => (g, orbit g)

def roster17 : List (Core × Nat) := [
  (⟨.theta, 1, 2, 15⟩, 0),
  (⟨.theta, 1, 4, 13⟩, 0),
  (⟨.theta, 1, 5, 12⟩, 0),
  (⟨.theta, 1, 6, 11⟩, 0),
  (⟨.theta, 1, 7, 10⟩, 0),
  (⟨.theta, 1, 8, 9⟩, 0),
  (⟨.theta, 2, 3, 13⟩, 0),
  (⟨.theta, 2, 4, 12⟩, 1),
  (⟨.theta, 2, 5, 11⟩, 0),
  (⟨.theta, 2, 6, 10⟩, 1),
  (⟨.theta, 2, 7, 9⟩, 0),
  (⟨.theta, 2, 8, 8⟩, 1),
  (⟨.theta, 3, 3, 12⟩, 0),
  (⟨.theta, 3, 4, 11⟩, 0),
  (⟨.theta, 3, 5, 10⟩, 0),
  (⟨.rings, 3, 6, 9⟩, 0),
  (⟨.theta, 3, 6, 9⟩, 0),
  (⟨.theta, 3, 7, 8⟩, 0),
  (⟨.rings, 3, 8, 7⟩, 0),
  (⟨.rings, 3, 10, 5⟩, 0),
  (⟨.rings, 3, 12, 3⟩, 0),
  (⟨.rings, 3, 14, 1⟩, 0),
  (⟨.rings, 3, 15, 0⟩, 1),
  (⟨.theta, 4, 4, 10⟩, 1),
  (⟨.theta, 4, 5, 9⟩, 0),
  (⟨.theta, 4, 6, 8⟩, 1),
  (⟨.theta, 4, 7, 7⟩, 0),
  (⟨.theta, 5, 5, 8⟩, 0),
  (⟨.rings, 5, 6, 7⟩, 0),
  (⟨.theta, 5, 6, 7⟩, 0),
  (⟨.rings, 5, 8, 5⟩, 0),
  (⟨.rings, 5, 10, 3⟩, 0),
  (⟨.rings, 5, 12, 1⟩, 0),
  (⟨.rings, 5, 13, 0⟩, 1),
  (⟨.rings, 6, 6, 6⟩, 0),
  (⟨.theta, 6, 6, 6⟩, 1),
  (⟨.rings, 6, 7, 5⟩, 0),
  (⟨.rings, 6, 8, 4⟩, 0),
  (⟨.rings, 6, 9, 3⟩, 0),
  (⟨.rings, 6, 10, 2⟩, 0),
  (⟨.rings, 6, 11, 1⟩, 0),
  (⟨.rings, 6, 12, 0⟩, 0),
  (⟨.rings, 7, 8, 3⟩, 0),
  (⟨.rings, 7, 10, 1⟩, 0),
  (⟨.rings, 7, 11, 0⟩, 1),
  (⟨.rings, 8, 8, 2⟩, 0),
  (⟨.rings, 8, 9, 1⟩, 0),
  (⟨.rings, 8, 10, 0⟩, 0),
  (⟨.rings, 9, 9, 0⟩, 1)]

set_option maxRecDepth 8000 in
set_option maxHeartbeats 6000000 in
theorem census17 : tagged 17 = roster17 ∧ (roster17).length = 49 := by decide +kernel

theorem cover17 (P : Core → Nat → Prop) (check : ∀ z ∈ roster17, P z.1 z.2)
    (g : Core) (h : permits g = true) (size : g.p+g.q+g.l = 18) : P g (orbit g) := by
  apply check (g, orbit g)
  rw [← census17.1]
  exact List.mem_map.mpr ⟨g,complete 17 g h size,rfl⟩

def roster18 : List (Core × Nat) := [
  (⟨.theta, 1, 2, 16⟩, 1),
  (⟨.theta, 1, 4, 14⟩, 1),
  (⟨.theta, 1, 5, 13⟩, 0),
  (⟨.theta, 1, 6, 12⟩, 1),
  (⟨.theta, 1, 7, 11⟩, 0),
  (⟨.theta, 1, 8, 10⟩, 1),
  (⟨.theta, 1, 9, 9⟩, 0),
  (⟨.theta, 2, 3, 14⟩, 1),
  (⟨.theta, 2, 4, 13⟩, 1),
  (⟨.theta, 2, 5, 12⟩, 1),
  (⟨.theta, 2, 6, 11⟩, 1),
  (⟨.theta, 2, 7, 10⟩, 1),
  (⟨.theta, 2, 8, 9⟩, 1),
  (⟨.theta, 3, 3, 13⟩, 0),
  (⟨.theta, 3, 4, 12⟩, 1),
  (⟨.theta, 3, 5, 11⟩, 0),
  (⟨.rings, 3, 6, 10⟩, 0),
  (⟨.theta, 3, 6, 10⟩, 1),
  (⟨.theta, 3, 7, 9⟩, 0),
  (⟨.rings, 3, 8, 8⟩, 0),
  (⟨.theta, 3, 8, 8⟩, 1),
  (⟨.rings, 3, 10, 6⟩, 0),
  (⟨.rings, 3, 12, 4⟩, 0),
  (⟨.rings, 3, 14, 2⟩, 0),
  (⟨.rings, 3, 16, 0⟩, 0),
  (⟨.theta, 4, 4, 11⟩, 1),
  (⟨.theta, 4, 5, 10⟩, 1),
  (⟨.theta, 4, 6, 9⟩, 1),
  (⟨.theta, 4, 7, 8⟩, 1),
  (⟨.theta, 5, 5, 9⟩, 0),
  (⟨.rings, 5, 6, 8⟩, 0),
  (⟨.theta, 5, 6, 8⟩, 1),
  (⟨.theta, 5, 7, 7⟩, 0),
  (⟨.rings, 5, 8, 6⟩, 0),
  (⟨.rings, 5, 10, 4⟩, 0),
  (⟨.rings, 5, 12, 2⟩, 0),
  (⟨.rings, 5, 14, 0⟩, 0),
  (⟨.rings, 6, 6, 7⟩, 0),
  (⟨.theta, 6, 6, 7⟩, 1),
  (⟨.rings, 6, 7, 6⟩, 0),
  (⟨.rings, 6, 8, 5⟩, 0),
  (⟨.rings, 6, 9, 4⟩, 0),
  (⟨.rings, 6, 10, 3⟩, 0),
  (⟨.rings, 6, 11, 2⟩, 0),
  (⟨.rings, 6, 12, 1⟩, 0),
  (⟨.rings, 6, 13, 0⟩, 0),
  (⟨.rings, 7, 8, 4⟩, 0),
  (⟨.rings, 7, 10, 2⟩, 0),
  (⟨.rings, 7, 12, 0⟩, 0),
  (⟨.rings, 8, 8, 3⟩, 0),
  (⟨.rings, 8, 9, 2⟩, 0),
  (⟨.rings, 8, 10, 1⟩, 0),
  (⟨.rings, 8, 11, 0⟩, 0),
  (⟨.rings, 9, 10, 0⟩, 0)]

set_option maxRecDepth 8000 in
set_option maxHeartbeats 6000000 in
theorem census18 : tagged 18 = roster18 ∧ (roster18).length = 54 := by decide +kernel

theorem cover18 (P : Core → Nat → Prop) (check : ∀ z ∈ roster18, P z.1 z.2)
    (g : Core) (h : permits g = true) (size : g.p+g.q+g.l = 19) : P g (orbit g) := by
  apply check (g, orbit g)
  rw [← census18.1]
  exact List.mem_map.mpr ⟨g,complete 18 g h size,rfl⟩

end ThrackleRoster
