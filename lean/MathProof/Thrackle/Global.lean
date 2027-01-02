import MathProof.Thrackle.Suppressed

/-! Integer deductions for the two bounds. The existence of the face census
and the decomposition of a drawing are inputs from the written proof. -/
namespace ThrackleGlobal
open ThrackleSuppressed

-- Only the first long-face inequality is needed for the C12-free case.
theorem shortRow (x : Row) (h : Good x) : N x ≤ 24 * W x := by
  have := h.len
  have := h.hex
  have := h.oct
  have := h.dec
  have := h.gap
  have := h.far
  have := h.nonneg
  unfold N W
  rcases h.size with d | d | d | d
  · have := h.four d
    by_cases c : x.c ≤ 3 <;> omega
  · have := h.six d
    by_cases b : x.b ≤ 1 <;> by_cases c : x.c ≤ 1 <;> omega
  · have := h.eight d
    by_cases a : x.a = 0 <;> by_cases b : x.b = 0 <;> by_cases c : x.c = 0 <;> omega
  · have := h.twenty
    by_cases a : x.a = 0 <;> by_cases b : x.b = 0 <;> by_cases c : x.c = 0 <;> omega

theorem shortTotal (L : List Row) (ok : ∀ x ∈ L, Good x) :
    total N L ≤ 24 * total W L := by
  induction L with
  | nil => simp [total]
  | cons x L ih =>
    have := shortRow x (ok x List.mem_cons_self)
    have := ih (fun y hy => ok y (.tail x hy))
    simp only [total]
    omega

theorem noTwelve {L : List Row} {m n f c x : Int} (z : Census L m n f 0 c x) :
    21*m ≤ 25*(n-c) := by
  have := shortTotal L z.ok
  have := z.euler
  have := z.mass
  have := z.weight
  omega

/-- Counts assembled from nonpositive-excess components and certified
cores. Each core's correction must be at least that of the full graph. -/
inductive Assembly (core : Int → Int → Int → Prop) (chi : Int) : Int → Int → Prop where
  | sparse {m n : Int} (vertices : 0 ≤ n) (h : m ≤ n) : Assembly core chi m n
  | dense {m n c : Int} (vertices : 0 ≤ n) (h : core m n c) (corr : chi ≤ c) : Assembly core chi m n
  | leaf {m n : Int} (h : Assembly core chi m n) : Assembly core chi (m+1) (n+1)
  | join {m n r s : Int} (left : Assembly core chi m n) (right : Assembly core chi r s) :
      Assembly core chi (m+r) (n+s)

theorem orderNonneg {core : Int → Int → Int → Prop} {c m n : Int}
    (a : Assembly core c m n) : 0 ≤ n := by
  induction a <;> omega

def Core (m n c : Int) : Prop :=
  ∃ (L : List Row) (f u : Int), Nonempty (Census L m n f u c 0)

def NoTwelveCore (m n c : Int) : Prop :=
  ∃ (L : List Row) (f x : Int), Nonempty (Census L m n f 0 c x)

theorem globalBound {m n chi : Int} (pos : 0 ≤ chi) (h : Assembly Core chi m n) :
    1347*m ≤ max (1347*n) (1604*n-1640*chi) := by
  induction h with
  | sparse vertices h => omega
  | dense vertices h corr =>
    obtain ⟨_, _, _, ⟨z⟩⟩ := h
    have := noDouble z
    omega
  | leaf _ ih => omega
  | join a b left right =>
    have := orderNonneg a
    have := orderNonneg b
    omega

theorem withoutTwelve {m n chi : Int} (pos : 0 ≤ chi) (h : Assembly NoTwelveCore chi m n) :
    21*m ≤ max (21*n) (25*(n-chi)) := by
  induction h with
  | sparse vertices h => omega
  | dense vertices h corr =>
    obtain ⟨_, _, _, ⟨z⟩⟩ := h
    have := noTwelve z
    omega
  | leaf _ ih => omega
  | join a b left right =>
    have := orderNonneg a
    have := orderNonneg b
    omega

end ThrackleGlobal
