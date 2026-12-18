import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Algebraic lemmas for the operational mediator witness. -/
namespace PC2473

/-- A change under a finite succession of sharp readouts locates an incompatible test. -/
theorem readout_witness {n : ℕ} (data : ℕ → ℝ) (compat : ℕ → Prop)
    (sharp : ∀ i < n, compat i → data (i + 1) = data i)
    (diff : data n ≠ data 0) : ∃ i < n, ¬ compat i := by
  by_contra! h
  have H : ∀ k ≤ n, data k = data 0 := by
    intro k hk
    induction k with
    | zero => rfl
    | succ k ih => exact (sharp k hk (h k hk)).trans (ih (Nat.le_of_succ_le hk))
  exact diff (H n le_rfl)

/-- Spatial factorisation for a fixed pair of output events after conditioning. -/
theorem spatial_factor {ι : Type} (s : Finset ι) (joint a b : ℝ)
    (cond w left right : ι → ℝ)
    (factor : joint = a * b)
    (pull : b = ∑ i ∈ s, cond i * right i)
    (bayes : ∀ i ∈ s, a * cond i = w i * left i) :
    joint = ∑ i ∈ s, w i * left i * right i := by
  rw [factor, pull, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [← mul_assoc, bayes i hi]

/-- A fixed mediator output and conserved total determine at most one probe label. -/
theorem unique_charge {Q M C : Type} (charge : Q → M → C)
    (sep : ∀ m, Function.Injective (fun z => charge z m))
    (z u v : Q) (m n : M) (hu : charge u n = charge z m)
    (hv : charge v n = charge z m) : u = v :=
  sep n (hu.trans hv.symm)

/-- Two supported transitions in a fixed sector have the same orientation. -/
theorem orientation {M C : Type} (charge : Bool → M → C)
    (sep : ∀ m, Function.Injective (fun z => charge z m))
    (z w u v : Bool) (m n : M) (hu : charge u n = charge z m)
    (hv : charge v n = charge w m) : (z = u ↔ w = v) := by
  have h : z = w ↔ u = v := by
    constructor
    · intro hzw
      subst w
      exact unique_charge charge sep z u v m n hu hv
    · intro huv
      subst v
      exact sep m (hu.symm.trans hv)
  cases z <;> cases w <;> cases u <;> cases v <;> simp_all

/-- Subnormalised disk uncertainty implies the geometric-mean bound. -/
theorem disk_branch (a b y : ℝ)
    (disk : y ^ 2 + ((a - b) / 2) ^ 2 ≤ ((a + b) / 2) ^ 2) :
    y ^ 2 ≤ a * b := by
  linarith

/-- Sum-of-squares estimate for the smaller orientation class. -/
theorem small_class (r d h a : ℝ) (hr : 0 ≤ r) (hh : h ^ 2 ≤ 2)
    (ha : d ^ 2 + 4 * a ^ 2 ≤ r ^ 2) : 2 * d * h + 2 * a ≤ 3 * r := by
  have H : (2 * d * h + 2 * a) ^ 2 ≤ (3 * r) ^ 2 := by
    linarith [sq_nonneg (d - 4 * a * h),
      mul_nonneg (show 0 ≤ 2 - h ^ 2 by linarith)
        (show 0 ≤ d ^ 2 + 4 * a ^ 2 by nlinarith [sq_nonneg d, sq_nonneg a])]
  by_contra! bad
  have h₁ : 0 < 2 * d * h + 2 * a - 3 * r := by linarith
  have h₂ : 0 < 2 * d * h + 2 * a + 3 * r := by linarith
  linarith [mul_pos h₁ h₂]

theorem amgm_bound (a b v : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hv : v ^ 2 ≤ a * b) : 2 * v ≤ a + b := by
  by_contra! bad
  have h₁ : 0 < 2 * v - (a + b) := by linarith
  have h₂ : 0 < 2 * v + (a + b) := by linarith
  linarith [sq_nonneg (a - b), mul_pos h₁ h₂]

/-- The two orientation classes bound the full aligned temporal Bell score.
    u is the observed XX term, a and b bound the two contributions. -/
theorem temporal_bound (p q x z a b u : ℝ)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hp' : p ≤ 1) (hq' : q ≤ 1)
    (disk : x ^ 2 + z ^ 2 ≤ 1)
    (ha : a ^ 2 ≤ p * q) (hb : b ^ 2 ≤ (1 - p) * (1 - q))
    (hu : |u| ≤ a + b) : |1 - p - q + (q - p) * (z + x) + u| ≤ 2 := by
  have hx : (z + x) ^ 2 ≤ 2 := by linarith [sq_nonneg (z - x)]
  have hn : (- (z + x)) ^ 2 ≤ 2 := by linarith
  obtain ⟨h₁, h₂⟩ := abs_le.mp hu
  apply abs_le.mpr
  rcases le_total (p + q) 1 with h | h
  · have hr : 0 ≤ p + q := by linarith
    have hd : (q - p) ^ 2 + 4 * a ^ 2 ≤ (p + q) ^ 2 := by linarith
    have hpos := small_class _ _ _ _ hr hx hd
    have hneg := small_class _ _ _ _ hr hn hd
    have hav := amgm_bound (1 - p) (1 - q) b (sub_nonneg.mpr hp') (sub_nonneg.mpr hq') hb
    constructor <;> linarith
  · have hr : 0 ≤ 2 - p - q := by linarith
    have hd : (q - p) ^ 2 + 4 * b ^ 2 ≤ (2 - p - q) ^ 2 := by linarith
    have hpos := small_class _ _ _ _ hr hx hd
    have hneg := small_class _ _ _ _ hr hn hd
    have hav := amgm_bound p q a hp hq ha
    constructor <;> linarith

/-- Degenerate nonadditive law and a rational rotation violating the bound. -/
theorem degenerate_control (z : ℝ) :
    z + (-1) + z * (-1) = -1 ∧
    (4 / 5 : ℝ)^2 + (3 / 5 : ℝ)^2 = 1 ∧
    (2 : ℝ) < 2 * (4 / 5 + 3 / 5) := by
  constructor
  · ring
  constructor
  · ring
  · linarith

#print axioms readout_witness
#print axioms spatial_factor
#print axioms unique_charge
#print axioms orientation
#print axioms disk_branch
#print axioms small_class
#print axioms amgm_bound
#print axioms temporal_bound
#print axioms degenerate_control

end PC2473
