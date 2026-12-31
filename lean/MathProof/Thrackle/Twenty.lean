import MathProof.Thrackle.Nineteen

/-!
Exact parameters and rotation tags at order 20. The kernel computes the
finite list and tests the numerical hypotheses of the doubling route.
Only the final implication needs a hypothesis about drawings.
-/
namespace ThrackleTwenty
open ThrackleRoster ThrackleBipartiteXVIII

-- Lexicographic kernel order. Presentation IDs in CASES20 use family order.
def roster20 : List (Core × Nat) := [
  (⟨.theta, 1, 5, 15⟩, 0),
  (⟨.theta, 1, 7, 13⟩, 0),
  (⟨.theta, 1, 9, 11⟩, 0),
  (⟨.theta, 3, 3, 15⟩, 0),
  (⟨.theta, 3, 5, 13⟩, 0),
  (⟨.theta, 3, 7, 11⟩, 0),
  (⟨.theta, 3, 9, 9⟩, 0),
  (⟨.theta, 5, 5, 11⟩, 0),
  (⟨.theta, 5, 7, 9⟩, 0),
  (⟨.rings, 6, 6, 9⟩, 0),
  (⟨.rings, 6, 8, 7⟩, 0),
  (⟨.rings, 6, 10, 5⟩, 0),
  (⟨.rings, 6, 12, 3⟩, 0),
  (⟨.rings, 6, 14, 1⟩, 0),
  (⟨.theta, 7, 7, 7⟩, 0),
  (⟨.rings, 8, 8, 5⟩, 0),
  (⟨.rings, 8, 10, 3⟩, 0),
  (⟨.rings, 8, 12, 1⟩, 0),
  (⟨.rings, 10, 10, 1⟩, 0)]

def bip := (tagged 20).filter fun z => evenCycles z.1

theorem inventory20 :
    bip = roster20 ∧ (tagged 20).length = 71 ∧ roster20.Nodup ∧ roster20.length = 19 ∧
    (roster20.filter (fun z => z.1.kind == .theta)).length = 10 ∧
    (roster20.filter (fun z => z.1.kind == .rings && z.1.l != 0)).length = 9 ∧
    (roster20.filter (fun z => z.1.kind == .rings && z.1.l == 0)).length = 0 ∧
    (roster20.all (fun z => z.2 == 0)) = true := by
  decide +kernel

theorem member20 (g : Core) :
    (g, orbit g) ∈ roster20 ↔
      permits g = true ∧ g.p + g.q + g.l = 21 ∧ evenCycles g = true := by
  rw [← inventory20.1]
  constructor
  · intro h
    obtain ⟨m, e⟩ := List.mem_filter.mp h
    obtain ⟨k, hk, he⟩ := List.mem_map.mp m
    have eq : k = g := congrArg Prod.fst he
    subst k
    obtain ⟨a,b⟩ := (exactCensus 20 g).mp hk
    exact ⟨a,b,e⟩
  · rintro ⟨a,b,e⟩
    exact List.mem_filter.mpr ⟨List.mem_map.mpr ⟨g,complete 20 g a b,rfl⟩,e⟩

def targets := roster20.filter fun z => ThrackleNineteen.route z.1
def other := roster20.filter fun z => !ThrackleNineteen.route z.1

theorem split20 :
    targets.length = 6 ∧ other.length = 13 ∧
    (other.filter (fun z => z.1.kind == .theta)).length = 7 ∧
    (other.filter (fun z => z.1.kind == .rings)).length = 6 ∧
    targets.map (fun z => doubleLengths z.1) =
      [(6,16), (8,14), (10,12), (8,14), (10,12), (12,10)] := by
  decide +kernel

/-- The geometric implication and the external theorem are explicit inputs. -/
theorem afterW22 (P : Core → Prop) (W : Nat → Nat → Prop)
    (doubling : ∀ g, (g, orbit g) ∈ targets → P g →
        W (doubleLengths g).1 (doubleLengths g).2)
    (forbidden : ∀ x y, 6 ≤ x → 6 ≤ y → x % 2 = 0 → y % 2 = 0 → x + y ≤ 22 → ¬ W x y)
    (g : Core) (legal : permits g = true) (total : g.p + g.q + g.l = 21)
    (bi : evenCycles g = true) (drawing : P g) : (g, orbit g) ∈ other := by
  have h := (member20 g).mpr ⟨legal,total,bi⟩
  cases he : ThrackleNineteen.route g with
  | false => exact List.mem_filter.mpr ⟨h,by simp [he]⟩
  | true =>
    have hw := doubling g (List.mem_filter.mpr ⟨h,he⟩) drawing
    unfold ThrackleNineteen.route at he
    obtain ⟨a,b,c,d,e,_⟩ := of_decide_eq_true he
    exact False.elim (forbidden _ _ a b c d e hw)

end ThrackleTwenty
