module

prelude
public import Init.Omega
public import Init.Tactics
public import Init.ByCases
public import Init.Data.List.Basic
public import Init.Data.List.Lemmas

@[expose] public section

/- Arithmetic for proofs/global.md. Each row stands for one face of length
   at least fourteen. The geometric restrictions are explicit hypotheses.
   A counts sides facing a twelve-face, p marks the presence of both a
   short and a twelve-face, q counts octagon runs of length three facing
   a sixteen-face. -/
namespace ThrackleSuppressed

structure Row where
  d : Int
  a : Int
  b : Int
  c : Int
  h : Int
  o : Int
  t : Int
  g : Int
  A : Int
  p : Int
  q : Int

def S (x : Row) := x.a+x.b+x.c
def W (x : Row) := 10*(x.d-12)-10*x.h-5*x.o-2*x.t
def N (x : Row) := 120+20*x.h+15*x.o+12*x.t
def R (x : Row) := 420*x.b-630*x.q

structure Good (x : Row) : Prop where
  len : x.d = x.h+x.o+x.t+x.g
  hex : 0 ≤ x.a ∧ x.a ≤ x.h ∧ x.h ≤ 6*x.a
  oct : 0 ≤ x.b ∧ x.b ≤ x.o ∧ x.o ≤ 8*x.b
  dec : 0 ≤ x.c ∧ x.c ≤ x.t ∧ x.t ≤ 10*x.c
  gap : 6*x.a+4*x.b+2*x.c+x.A ≤ x.g
  far : 9*x.a+5*x.b+x.c ≤ x.g
  nonneg : 0 ≤ x.A ∧ 0 ≤ x.p ∧ 0 ≤ x.q
  both : x.A = 0 ∨ S x = 0 ∨ 1 ≤ x.p
  size : x.d=14 ∨ x.d=16 ∨ x.d=18 ∨ 20 ≤ x.d
  four : x.d=14 → x.h=0 ∧ x.o=0 ∧ x.t ≤ 2*x.c
  six : x.d=16 → x.h=0 ∧ x.o ≤ 3*x.b ∧ x.t ≤ 5*x.c ∧ x.o ≤ 2*x.b+x.q
  eight : x.d=18 → x.h ≤ 3*x.a ∧ x.o ≤ 5*x.b ∧ x.t ≤ 7*x.c
  twenty : x.d=20 → x.h ≤ 5*x.a

def Charge (x : Row) : Prop :=
  49*N x + 540*x.A - 1080*(S x+x.p) + R x ≤ 771*W x

variable (x : Row) (h : Good x)
include h
theorem four (d : x.d=14) : Charge x := by
  have := h.len
  have := h.hex
  have := h.oct
  have := h.dec
  have := h.gap
  have := h.nonneg
  have := h.four d
  have := h.both
  unfold Charge N W R S at *
  by_cases c : x.c ≤ 3 <;> omega

theorem six (d : x.d=16) : Charge x := by
  have := h.len
  have := h.hex
  have := h.oct
  have := h.dec
  have := h.gap
  have := h.nonneg
  have := h.six d
  have := h.both
  have := h.far
  unfold Charge N W R S at *
  by_cases b : x.b ≤ 1 <;> by_cases c : x.c ≤ 1 <;> omega

theorem eight (d : x.d=18) : Charge x := by
  have := h.len
  have := h.hex
  have := h.oct
  have := h.dec
  have := h.gap
  have := h.nonneg
  have := h.eight d
  have := h.far
  unfold Charge N W R S
  by_cases a : x.a = 0 <;> by_cases b : x.b = 0 <;> by_cases c : x.c = 0 <;> omega

theorem big (d : 20 ≤ x.d) (j : x.h ≤ 5*x.a ∨ 21 ≤ x.d) : Charge x := by
  have := h.len
  have := h.hex
  have := h.oct
  have := h.dec
  have := h.gap
  have := h.nonneg
  have := h.far
  unfold Charge N W R S
  by_cases a : x.a = 0 <;> by_cases b : x.b = 0 <;> by_cases c : x.c = 0 <;>
    first | omega | (by_cases ha : x.a ≤ 1 <;> by_cases hc : x.c ≤ 1 <;> omega)

theorem row : Charge x := by
  rcases h.size with u | u | u | u
  · exact four x h u
  · exact six x h u
  · exact eight x h u
  · exact big x h u (by have := h.twenty; omega)
end ThrackleSuppressed


namespace ThrackleSuppressed

def total (g : Row → Int) : List Row → Int
  | [] => 0
  | x :: L => g x + total g L

def Y (x : Row) := S x + x.p

theorem charged (L : List Row) (ok : ∀ x ∈ L, Good x) :
    49 * total N L + 540 * total Row.A L - 1080 * total Y L +
    total R L ≤ 771 * total W L := by
  induction L with
  | nil => simp [total]
  | cons x L ih =>
    have a := row x (ok x List.mem_cons_self)
    have b := ih (fun y hy => ok y (.tail x hy))
    unfold Charge at a
    simp only [total]
    have z : Y x = S x + x.p := rfl
    omega

theorem octagon (b q : Int) (q0 : 0 ≤ q)
    (lim : 3*q ≤ 8) (gap : 3*q < 8 → q < b) :
    0 ≤ 420*b - 630*q := by omega

/- One twelve-face. r counts distinct twelve-face neighbours.
   deficit pays max(3-r,0), and mix is one when both types occur. -/
theorem twelve (r A deficit mix : Int)
    (adj : 0 ≤ r ∧ 0 ≤ A ∧ r + A ≤ 12)
    (small : 0 ≤ deficit ∧ 3-r ≤ deficit)
    (boundary : 0 ≤ mix ∧ (0 < A → 0 < r → 1 ≤ mix)) :
    4*A ≤ 26*deficit + 36*mix := by
  by_cases t : r ≥ 3 <;> omega

/- A long face. k sides in the suppressed boundary. l of them face
   twelve-faces. h counts short-to-short gaps containing any of those.
   z counts corners on this face between two of the l sides. -/
theorem sides (s k l h z p : Int)
    (runs : 2*s + l + h ≤ k)
    (corners : z + h ≤ l)
    (mask : p ≤ h) : 3*(s+p) + 2*z ≤ k + l + s := by omega

theorem switches (d c : Int) (big : 4 ≤ d) (cap : c ≤ d)
    (four : d = 4 → c ≤ 2) (five : d = 5 → c ≤ 4) :
    c ≤ 2 * (d-3) := by omega

/- Geometric inputs. D counts excess degree above three in the
   suppressed graph, V sums degrees of its long faces, K counts short
   runs. B counts twelve-to-long suppressed sides, Z counts corners on
   long faces with both neighbouring sides against twelve-faces. -/
structure Census (L : List Row) (m n f u chi x : Int) where
  D : Int
  V : Int
  K : Int
  B : Int
  Z : Int
  P : Int
  M : Int
  E : Int
  euler : f = m-n+chi
  ok : ∀ y ∈ L, Good y
  weight : total W L = 10*(2*m-12*f)
  mass : total N L = 120*(f-u)
  oct : 0 ≤ total R L
  edges : 12*u = total Row.A L + 2*E + 2*x
  trim : E + P ≤ 3*u
  local12 : 4*total Row.A L ≤ 26*P + 36*M
  degree : V + K + B + 2*E + 2*D = 6*(f-chi)
  lengths : 3*total Y L + 2*Z ≤ V+B+K
  changes : 2*M ≤ 2*Z + 2*D

variable {L : List Row} {m n f u chi x : Int}

theorem combine (z : Census L m n f u chi x) :
    186*f + 108*chi ≤ 294*(f-u) + 27*total Row.A L - 54*total Y L + 62*x := by
  have := z.edges
  have := z.trim
  have := z.local12
  have := z.degree
  have := z.lengths
  have := z.changes
  omega

theorem bound (z : Census L m n f u chi x) :
    4041*m + 4920*chi ≤ 4812*n + 62*x := by
  have := combine z
  have := charged L z.ok
  have := z.weight
  have := z.mass
  have := z.oct
  have := z.euler
  omega

theorem noDouble (z : Census L m n f u chi 0) :
    1347*m ≤ 1604*(n-chi) - 36*chi := by
  have := bound z
  omega
/- The linear constraints alone are consistent. Four formal 14-rows
   suffice. No claim of a thrackle drawing. -/
def sample : Row := ⟨14,0,0,0,0,0,0,14,0,0,0⟩
theorem sampleGood : Good sample := by
  constructor <;> simp [sample, S]

def witness : Census [sample,sample,sample,sample] 28 26 4 0 2 0 where
  D := 0
  V := 12
  K := 0
  B := 0
  Z := 0
  P := 0
  M := 0
  E := 0
  euler := by decide
  ok := by
    intro y t
    have e : y = sample := by simpa using t
    exact e.symm ▸ sampleGood
  weight := by decide
  mass := by decide
  oct := by decide
  edges := by decide
  trim := by decide
  local12 := by decide
  degree := by decide
  lengths := by decide
  changes := by decide

end ThrackleSuppressed
