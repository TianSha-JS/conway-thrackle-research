import MathProof.Thrackle.Nineteen

/-!
An arithmetic layer for the 22-vertex bound. The deletion is applied to the
original subdivision. H18 is the bound for arbitrary drawings, disconnected
ones included. No existence or nonexistence of a drawing is an axiom here.
-/
namespace ThrackleBound
open ThrackleRoster ThrackleNineteen

/-- Deleting L edges and L-1 vertices leaves excess one. Apply general H18
    to the remaining size to get the lower bound on the surviving edges. -/
theorem deletion22 (n m L : Int) (excess : m = n+2)
    (h18 : n-(L-1) ≤ 18 → m-L ≤ n-(L-1)) :
    m-L = n-(L-1)+1 ∧ 20 ≤ m-L := by omega

theorem tight22 (m L k : Int) (cap : 20 ≤ m-L)
    (positive : 1 ≤ L) (small : m ≤ 24) (few : k ≤ 6) (total : m ≤ k*L) :
    m=24 ∧ L=4 ∧ k=6 := by
  have h : k*L ≤ 6*L := Int.mul_le_mul_of_nonneg_right few (by omega)
  have hL : L = 4 := by omega
  subst L
  omega

/-- Single out any one of the six lengths. -/
theorem uniform22 (w : Int) (short : w ≤ 4) (others : 24-w ≤ 5*4) :
    w = 4 := by omega

/-- For AB, AC, AD, BC, BD, CD in this order, opposite pairs are equal.
    Connectedness precludes a triple edge, so the three numbers are either
    all one or a permutation of 0,1,2. Loops were ruled out geometrically. -/
def Doubled (a b c : Nat) : Prop :=
  (a=0 ∧ b=1 ∧ c=2) ∨ (a=0 ∧ b=2 ∧ c=1) ∨
  (a=1 ∧ b=0 ∧ c=2) ∨ (a=1 ∧ b=2 ∧ c=0) ∨
  (a=2 ∧ b=0 ∧ c=1) ∨ (a=2 ∧ b=1 ∧ c=0)

theorem cubic22 (a b c d e f : Nat)
    (da : a+b+c=3) (db : a+d+e=3) (dc : b+d+f=3) (dd : c+e+f=3)
    (conn : a<3 ∧ b<3 ∧ c<3) :
    d=c ∧ e=b ∧ f=a ∧ ((a=1 ∧ b=1 ∧ c=1) ∨ Doubled a b c) := by
  refine ⟨by omega, by omega, by omega, ?_⟩
  have ha : a=0 ∨ a=1 ∨ a=2 := by omega
  have hb : b=0 ∨ b=1 ∨ b=2 := by omega
  rcases ha with rfl | rfl | rfl <;> rcases hb with rfl | rfl | rfl <;>
    simp [Doubled] <;> omega

theorem targets22 :
    (⟨.theta,4,8,8⟩,1) ∈ roster19 ∧ (⟨.rings,8,8,4⟩,0) ∈ roster19 := by
  decide +kernel

/-- Conditional last step. The two subgraph identifications are hypotheses
    about drawings. The explicit isomorphisms are checked by Python. -/
theorem exclude22 {P : Core → Prop}
    (fan : ¬P ⟨.theta,4,8,8⟩) (bridge : ¬P ⟨.rings,8,8,4⟩)
    (n m L k : Int) (excess : m=n+2) (order : n ≤ 22)
    (h18 : n-(L-1) ≤ 18 → m-L ≤ n-(L-1))
    (positive : 1 ≤ L) (few : k ≤ 6) (total : m ≤ k*L)
    (shapes : m=24 → L=4 → k=6 →
      ∃ a b c d e f : Nat, a+b+c=3 ∧ a+d+e=3 ∧ b+d+f=3 ∧ c+e+f=3 ∧
        (a<3 ∧ b<3 ∧ c<3) ∧
        ((a=1 ∧ b=1 ∧ c=1) → P ⟨.theta,4,8,8⟩) ∧
        (Doubled a b c → P ⟨.rings,8,8,4⟩)) : False := by
  have h := (deletion22 n m L excess h18).2
  obtain ⟨hm,hL,hk⟩ := tight22 m L k h positive (by omega) few total
  obtain ⟨a,b,c,d,e,f,da,db,dc,dd,conn,simple,doubled⟩ := shapes hm hL hk
  have split := (cubic22 a b c d e f da db dc dd conn).2.2.2
  exact split.elim (fun t => fan (simple t)) (fun t => bridge (doubled t))

end ThrackleBound
