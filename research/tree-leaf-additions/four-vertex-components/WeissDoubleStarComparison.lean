import Mathlib.Analysis.Normed.Algebra.Exponential
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic

open scoped Nat

namespace WeissDoubleStarComparison

theorem factorial_product_le (k j : ℕ) : k ! * j ! ≤ (k + j)! := by
  have identity := Nat.choose_mul_factorial_mul_factorial (n := k + j) (k := k) (Nat.le_add_right k j)
  rw [Nat.add_sub_cancel_left] at identity
  rw [← identity, mul_assoc]
  exact Nat.le_mul_of_pos_left _ (Nat.choose_pos (Nat.le_add_right k j))

theorem shifted_poisson_term_le (s : ℝ) (hs : 0 ≤ s) (k j : ℕ) :
    s ^ j * (k ! : ℝ) / ((k + j)! : ℝ) ≤ s ^ j / (j ! : ℝ) := by
  have h : (k ! : ℝ) * (j ! : ℝ) ≤ ((k + j)! : ℝ) := by
    exact_mod_cast factorial_product_le k j
  have hk : (0 : ℝ) < (j ! : ℝ) := by exact_mod_cast Nat.factorial_pos j
  have hkj : (0 : ℝ) < ((k + j)! : ℝ) := by exact_mod_cast Nat.factorial_pos (k + j)
  apply (div_le_div_iff₀ hkj hk).2
  simpa only [mul_assoc] using mul_le_mul_of_nonneg_left h (pow_nonneg hs j)

theorem shifted_poisson_series_le (s : ℝ) (hs : 0 ≤ s) (k : ℕ) :
    (∑' j : ℕ, s ^ j * (k ! : ℝ) / ((k + j)! : ℝ)) ≤ NormedSpace.exp s := by
  have majorant := NormedSpace.expSeries_div_summable s
  have minorant : Summable (fun j : ℕ => s ^ j * (k ! : ℝ) / ((k + j)! : ℝ)) :=
    Summable.of_nonneg_of_le (fun j => by positivity) (shifted_poisson_term_le s hs k) majorant
  rw [NormedSpace.exp_eq_tsum_div]
  exact minorant.tsum_le_tsum (shifted_poisson_term_le s hs k) majorant

#print axioms shifted_poisson_series_le

end WeissDoubleStarComparison
