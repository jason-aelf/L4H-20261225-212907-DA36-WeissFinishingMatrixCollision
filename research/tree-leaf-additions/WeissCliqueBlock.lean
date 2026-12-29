import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

namespace WeissCliqueBlock

/-- Probability recurrence for seeing every remaining member of a clique
before an independent rate-one reset. The argument counts unseen members. -/
noncomputable def cliqueCover : ℕ → ℝ
  | 0 => 1
  | n + 1 => cliqueCover n * ((n + 1 : ℝ) / (n + 2 : ℝ))

theorem cliqueCover_eq (n : ℕ) : cliqueCover n = 1 / (n + 1 : ℝ) := by
  induction n with
  | zero => simp [cliqueCover]
  | succ n ih =>
    simp only [cliqueCover, ih, Nat.cast_succ]
    have h₁ : (n : ℝ) + 1 ≠ 0 := by positivity
    have h₂ : (n : ℝ) + 2 ≠ 0 := by positivity
    field_simp
    ring

/-- The numerical obstruction after comparing an initial component visit
with a future process started at a uniformly sampled leaf. -/
theorem cover_threshold {k a ρ : ℝ} (hk : 1 < k) (ha : 0 < a)
    (hρ : (k - a) / (a * (k - 1)) < ρ) :
    (1 - ρ) * (a / k) < (a - 1) / (k - 1) := by
  have hk' : 0 < k := by linarith
  have hden : 0 < a * (k - 1) := mul_pos ha (by linarith)
  have hρ' := (div_lt_iff₀ hden).mp hρ
  apply (lt_div_iff₀ (show 0 < k - 1 by linarith)).mpr
  have haux : k * ((1 - ρ) * (a / k) * (k - 1)) =
      (1 - ρ) * (a * (k - 1)) := by field_simp
  apply (mul_lt_mul_iff_right₀ hk').mp
  rw [haux]
  linarith

/-- A nontrivial clique component's one-block probability meets the threshold. -/
theorem clique_threshold {k a : ℝ} (hk : 1 < k) (ha : 1 < a) :
    (k - a) / (a * (k - 1)) < 1 / a := by
  have ha' : 0 < a := by linarith
  apply (div_lt_iff₀ (mul_pos ha' (show 0 < k - 1 by linarith))).mpr
  have exact_value : (1 / a) * (a * (k - 1)) = k - 1 := by
    field_simp
  rw [exact_value]
  linarith

#print axioms cliqueCover_eq
#print axioms cover_threshold
#print axioms clique_threshold

end WeissCliqueBlock
