import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

namespace WeissPathBlock

theorem path_cdf_difference_pos {z : ℝ} (hz : 0 < z) (hz₁ : z ≤ 1) :
    0 < (2 / 5 : ℝ) * z ^ 48 - (1 / 2 : ℝ) * z ^ 60 +
      (1 / 2 : ℝ) * z ^ 75 - (1 / 3 : ℝ) * z ^ 80 := by
  have power_le {m n : ℕ} (hmn : m ≤ n) : z ^ n ≤ z ^ m :=
    pow_le_pow_of_le_one hz.le hz₁ hmn
  have hz48 : 0 < z ^ 48 := pow_pos hz _
  have hz60 : 0 < z ^ 60 := pow_pos hz _
  have hz75 : 0 < z ^ 75 := pow_pos hz _
  have h75 : z ^ 80 ≤ z ^ 75 := power_le (by decide)
  by_cases h : z ^ 12 ≤ 4 / 5
  · have hleft : z ^ 60 ≤ (4 / 5 : ℝ) * z ^ 48 := by
      rw [show (60 : ℕ) = 12 + 48 by decide, pow_add]
      exact mul_le_mul_of_nonneg_right h hz48.le
    linarith
  · have hs : (4 / 5 : ℝ) ^ 2 < (z ^ 12) ^ 2 := by
      have h' := lt_of_not_ge h
      nlinarith [mul_pos (sub_pos.mpr h') (show 0 < z ^ 12 + 4 / 5 by positivity)]
    have h24 : (4 / 5 : ℝ) ^ 2 < z ^ 24 := by
      rwa [← pow_mul] at hs
    have h15 : (3 / 5 : ℝ) < z ^ 15 := by
      have hmono : z ^ 24 ≤ z ^ 15 := power_le (by decide)
      linarith
    have h60 : z ^ 60 ≤ z ^ 48 := power_le (by decide)
    have hright : (3 / 5 : ℝ) * z ^ 60 < z ^ 75 := by
      rw [show (75 : ℕ) = 15 + 60 by decide, pow_add]
      exact mul_lt_mul_of_pos_right h15 hz60
    linarith

#print axioms path_cdf_difference_pos

end WeissPathBlock
