import Mathlib.Tactic
import Mathlib.Data.Real.Basic
set_option maxHeartbeats 400000

-- ===== repetition 1 =====
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | ring | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | linarith | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | nlinarith | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | norm_num | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | positivity | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | simp | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | ring | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | linarith | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | nlinarith | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | norm_num | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | positivity | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | simp | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | ring | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | linarith | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | nlinarith | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | norm_num | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | positivity | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | simp | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | ring | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | linarith | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | nlinarith | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | norm_num | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | positivity | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | simp | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | ring | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | linarith | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | nlinarith | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | norm_num | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | positivity | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | simp | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | ring | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | linarith | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | nlinarith | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | norm_num | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | positivity | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | simp | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | ring | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | linarith | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | nlinarith | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | norm_num | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | positivity | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | simp | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | ring | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | linarith | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | nlinarith | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | norm_num | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | positivity | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | simp | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | ring | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | linarith | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | nlinarith | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | norm_num | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | positivity | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | simp | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | ring | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | linarith | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | nlinarith | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | norm_num | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | positivity | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | simp | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | ring | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | linarith | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | nlinarith | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | norm_num | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | positivity | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | simp | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | ring | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | linarith | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | nlinarith | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | norm_num | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | positivity | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | simp | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | ring | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | linarith | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | nlinarith | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | norm_num | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | positivity | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | simp | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | ring | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | linarith | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | nlinarith | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | norm_num | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | positivity | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | simp | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | ring | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | linarith | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | nlinarith | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | norm_num | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | positivity | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | simp | sorry
example  : (2:ℝ)^10 = 1024 := by first | ring | sorry
example  : (2:ℝ)^10 = 1024 := by first | linarith | sorry
example  : (2:ℝ)^10 = 1024 := by first | nlinarith | sorry
example  : (2:ℝ)^10 = 1024 := by first | norm_num | sorry
example  : (2:ℝ)^10 = 1024 := by first | positivity | sorry
example  : (2:ℝ)^10 = 1024 := by first | simp | sorry
example  : (17:ℕ) * 23 = 391 := by first | ring | sorry
example  : (17:ℕ) * 23 = 391 := by first | linarith | sorry
example  : (17:ℕ) * 23 = 391 := by first | nlinarith | sorry
example  : (17:ℕ) * 23 = 391 := by first | norm_num | sorry
example  : (17:ℕ) * 23 = 391 := by first | positivity | sorry
example  : (17:ℕ) * 23 = 391 := by first | simp | sorry
example  : Nat.Prime 97 := by first | ring | sorry
example  : Nat.Prime 97 := by first | linarith | sorry
example  : Nat.Prime 97 := by first | nlinarith | sorry
example  : Nat.Prime 97 := by first | norm_num | sorry
example  : Nat.Prime 97 := by first | positivity | sorry
example  : Nat.Prime 97 := by first | simp | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | ring | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | linarith | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | nlinarith | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | norm_num | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | positivity | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | simp | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | ring | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | linarith | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | nlinarith | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | norm_num | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | positivity | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | simp | sorry

-- ===== repetition 2 =====
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | ring | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | linarith | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | nlinarith | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | norm_num | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | positivity | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | simp | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | ring | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | linarith | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | nlinarith | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | norm_num | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | positivity | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | simp | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | ring | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | linarith | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | nlinarith | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | norm_num | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | positivity | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | simp | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | ring | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | linarith | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | nlinarith | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | norm_num | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | positivity | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | simp | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | ring | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | linarith | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | nlinarith | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | norm_num | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | positivity | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | simp | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | ring | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | linarith | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | nlinarith | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | norm_num | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | positivity | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | simp | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | ring | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | linarith | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | nlinarith | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | norm_num | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | positivity | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | simp | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | ring | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | linarith | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | nlinarith | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | norm_num | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | positivity | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | simp | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | ring | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | linarith | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | nlinarith | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | norm_num | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | positivity | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | simp | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | ring | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | linarith | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | nlinarith | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | norm_num | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | positivity | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | simp | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | ring | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | linarith | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | nlinarith | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | norm_num | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | positivity | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | simp | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | ring | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | linarith | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | nlinarith | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | norm_num | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | positivity | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | simp | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | ring | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | linarith | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | nlinarith | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | norm_num | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | positivity | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | simp | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | ring | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | linarith | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | nlinarith | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | norm_num | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | positivity | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | simp | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | ring | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | linarith | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | nlinarith | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | norm_num | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | positivity | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | simp | sorry
example  : (2:ℝ)^10 = 1024 := by first | ring | sorry
example  : (2:ℝ)^10 = 1024 := by first | linarith | sorry
example  : (2:ℝ)^10 = 1024 := by first | nlinarith | sorry
example  : (2:ℝ)^10 = 1024 := by first | norm_num | sorry
example  : (2:ℝ)^10 = 1024 := by first | positivity | sorry
example  : (2:ℝ)^10 = 1024 := by first | simp | sorry
example  : (17:ℕ) * 23 = 391 := by first | ring | sorry
example  : (17:ℕ) * 23 = 391 := by first | linarith | sorry
example  : (17:ℕ) * 23 = 391 := by first | nlinarith | sorry
example  : (17:ℕ) * 23 = 391 := by first | norm_num | sorry
example  : (17:ℕ) * 23 = 391 := by first | positivity | sorry
example  : (17:ℕ) * 23 = 391 := by first | simp | sorry
example  : Nat.Prime 97 := by first | ring | sorry
example  : Nat.Prime 97 := by first | linarith | sorry
example  : Nat.Prime 97 := by first | nlinarith | sorry
example  : Nat.Prime 97 := by first | norm_num | sorry
example  : Nat.Prime 97 := by first | positivity | sorry
example  : Nat.Prime 97 := by first | simp | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | ring | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | linarith | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | nlinarith | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | norm_num | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | positivity | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | simp | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | ring | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | linarith | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | nlinarith | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | norm_num | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | positivity | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | simp | sorry

-- ===== repetition 3 =====
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | ring | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | linarith | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | nlinarith | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | norm_num | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | positivity | sorry
example (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by first | simp | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | ring | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | linarith | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | nlinarith | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | norm_num | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | positivity | sorry
example (a b : ℝ) : (a - b) * (a + b) = a^2 - b^2 := by first | simp | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | ring | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | linarith | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | nlinarith | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | norm_num | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | positivity | sorry
example (x : ℝ) : (x + 1)^3 = x^3 + 3*x^2 + 3*x + 1 := by first | simp | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | ring | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | linarith | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | nlinarith | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | norm_num | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | positivity | sorry
example (a b c : ℝ) : a * b * c = c * b * a := by first | simp | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | ring | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | linarith | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | nlinarith | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | norm_num | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | positivity | sorry
example (x y z : ℝ) : x * (y + z) = x*y + x*z := by first | simp | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | ring | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | linarith | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | nlinarith | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | norm_num | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | positivity | sorry
example (a b : ℤ) : (a + b)^2 - (a - b)^2 = 4*a*b := by first | simp | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | ring | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | linarith | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | nlinarith | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | norm_num | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | positivity | sorry
example (x y z : ℝ) (h1 : x ≤ y) (h2 : y ≤ z) : x ≤ z := by first | simp | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | ring | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | linarith | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | nlinarith | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | norm_num | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | positivity | sorry
example (x : ℝ) (h : 2*x + 3 ≤ 7) : x ≤ 2 := by first | simp | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | ring | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | linarith | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | nlinarith | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | norm_num | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | positivity | sorry
example (x : ℝ) (h : 3*x - 2 < 7) : x < 3 := by first | simp | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | ring | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | linarith | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | nlinarith | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | norm_num | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | positivity | sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by first | simp | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | ring | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | linarith | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | nlinarith | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | norm_num | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | positivity | sorry
example (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x*y + x^2 := by first | simp | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | ring | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | linarith | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | nlinarith | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | norm_num | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | positivity | sorry
example (x y : ℝ) : 0 ≤ x^2 - 2*x*y + y^2 := by first | simp | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | ring | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | linarith | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | nlinarith | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | norm_num | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | positivity | sorry
example (a : ℝ) (h : 0 ≤ a) : 0 ≤ a^3 := by first | simp | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | ring | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | linarith | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | nlinarith | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | norm_num | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | positivity | sorry
example (x y : ℝ) : 0 ≤ x^2 + y^2 := by first | simp | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | ring | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | linarith | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | nlinarith | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | norm_num | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | positivity | sorry
example (x : ℝ) : 0 < x^2 + 1 := by first | simp | sorry
example  : (2:ℝ)^10 = 1024 := by first | ring | sorry
example  : (2:ℝ)^10 = 1024 := by first | linarith | sorry
example  : (2:ℝ)^10 = 1024 := by first | nlinarith | sorry
example  : (2:ℝ)^10 = 1024 := by first | norm_num | sorry
example  : (2:ℝ)^10 = 1024 := by first | positivity | sorry
example  : (2:ℝ)^10 = 1024 := by first | simp | sorry
example  : (17:ℕ) * 23 = 391 := by first | ring | sorry
example  : (17:ℕ) * 23 = 391 := by first | linarith | sorry
example  : (17:ℕ) * 23 = 391 := by first | nlinarith | sorry
example  : (17:ℕ) * 23 = 391 := by first | norm_num | sorry
example  : (17:ℕ) * 23 = 391 := by first | positivity | sorry
example  : (17:ℕ) * 23 = 391 := by first | simp | sorry
example  : Nat.Prime 97 := by first | ring | sorry
example  : Nat.Prime 97 := by first | linarith | sorry
example  : Nat.Prime 97 := by first | nlinarith | sorry
example  : Nat.Prime 97 := by first | norm_num | sorry
example  : Nat.Prime 97 := by first | positivity | sorry
example  : Nat.Prime 97 := by first | simp | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | ring | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | linarith | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | nlinarith | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | norm_num | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | positivity | sorry
example  : (1:ℚ)/2 + 1/3 = 5/6 := by first | simp | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | ring | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | linarith | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | nlinarith | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | norm_num | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | positivity | sorry
example (n : ℕ) (h : n ≤ 5) : n < 6 := by first | simp | sorry
