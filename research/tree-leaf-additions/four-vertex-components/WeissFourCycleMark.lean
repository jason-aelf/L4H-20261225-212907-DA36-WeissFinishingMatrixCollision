import Mathlib.Data.Int.Basic
import Mathlib.Tactic

namespace WeissFourCycleMark

/-- Numerators of the coefficients after clearing the common denominator 7056
of the four-cycle marked completion polynomial. -/
def marked : List (ℕ × ℤ) := [(0, 540), (18, -1323), (25, 980), (32, -196)]

def chooseRow (n : Nat) : List Nat := go 0 1 (n + 1)
where
  go (k value : Nat) : Nat → List Nat
    | 0 => []
    | remaining + 1 =>
      value :: go (k + 1) (value * (n - k) / (k + 1)) remaining

/-- Integer coefficients after the change of variable q = z / (1 + z)
and multiplication by (1 + z)^32. -/
def transformed : List Int :=
  marked.foldl (fun row (j, c) =>
    (List.replicate j 0 ++ (chooseRow (32 - j)).map (c * Int.ofNat ·))
      |>.zipWith (· + ·) row) (List.replicate 33 0)

set_option maxHeartbeats 0 in
theorem coefficients_positive : transformed.length = 33 ∧ transformed.all (fun c => decide (0 < c)) = true := by
  decide +kernel

#print axioms coefficients_positive

end WeissFourCycleMark
