/-
  G2_Dual_NoGo_Theorem.lean
  Zero-Mathlib, zero-sorry Lean 4.36.0 formalization of Goal G2:
  The Holographic Vacuum-Energy & Horizon-Observability Dual No-Go Theorem.

  Honest Scope Statement:
    - Sections 1 and 2 formalize the exact FINITE DISCRETE (`Fin n -> Int`) Neyman-Pearson
      sharp-cutoff optimality theorem and FINITE DISCRETE POLE Kallen-Lehmann unitarity
      obstruction (plus constructive ghost counterexamples proving positivity/unitarity are
      load-bearing). Continuous integrals, measurable `L^infinity` extensions, continuous
      branch-cut spectral measures (e.g. DGP `p = 1/2`), and physical kernel monotonicity
      `d_s ln(K_{V,F}(r,s)/s) < 0` / Schwinger QED kernels are verified analytically and
      numerically in Shards G2-A and G2-B.
    - Section 3 certifies the exact integer-bracket quantitative obstructions (Case 1 QED
      vacuum-energy floors & algebraic composition checks, Case 2A unitary exponent
      maximization at `p = 1`, LVK GWTC-3 & INPOP21a contradictions, degravitation length
      collapse, ALL-RATIONAL `q = a/b > 1` Vainshtein collapse, Case 2B MICROSCOPE WEP bound
      on connected `q != 0` matter radiative self-energies, and a minimal algebraic
      consistency check of global `k = 0` decoupling).
    - Section 4 (`g2_dual_nogo_master`) is the unified Section-3 quantitative synthesis
      chaining single physical parameters (`E_Lambda_neV`, `E_ae_eV5`, `M_Pl_eV21`, `hbar_c`)
      across Case 1, Case 2A (unitary `p <= 1`, LVK, INPOP21a, `L_deg < 73.17 m`, rational
      Vainshtein `q = a/b > 1`), and Case 2B.
-/

namespace G2_Dual_NoGo

-- ============================================================================
-- Section 0: Self-Contained Finite Summation, Exact Rationals, and Powers
-- ============================================================================

/-- Finite sum `∑_{i=0}^{n-1} f(i)` over `Int`. -/
def finSum {n : Nat} (f : Fin n → Int) : Int :=
  match n with
  | 0 => 0
  | m + 1 => finSum (fun i : Fin m => f i.castSucc) + f (Fin.last m)

theorem finSum_zero (n : Nat) : finSum (fun _ : Fin n => (0 : Int)) = 0 := by
  induction n with
  | zero => rfl
  | succ m ih => simp [finSum, ih]

theorem finSum_congr {n : Nat} {f g : Fin n → Int} (h : ∀ i, f i = g i) :
    finSum f = finSum g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp [finSum, ih (fun i => h i.castSucc), h (Fin.last m)]

theorem finSum_add {n : Nat} (f g : Fin n → Int) :
    finSum (fun i => f i + g i) = finSum f + finSum g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [finSum]
    rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]
    omega

theorem finSum_sub {n : Nat} (f g : Fin n → Int) :
    finSum (fun i => f i - g i) = finSum f - finSum g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [finSum]
    rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]
    omega

theorem finSum_mul_left {n : Nat} (c : Int) (f : Fin n → Int) :
    finSum (fun i => c * f i) = c * finSum f := by
  induction n with
  | zero => simp [finSum]
  | succ m ih =>
    simp only [finSum]
    rw [ih (fun i => f i.castSucc)]
    rw [Int.mul_add]

theorem finSum_nonneg {n : Nat} (f : Fin n → Int) (h : ∀ i, 0 ≤ f i) :
    0 ≤ finSum f := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ m ih =>
    simp only [finSum]
    have h1 := ih (fun i => f i.castSucc) (fun i => h i.castSucc)
    have h2 := h (Fin.last m)
    omega

theorem finSum_single {n : Nat} (a : Fin n) (v : Int) :
    finSum (fun i : Fin n => if i = a then v else 0) = v := by
  induction n with
  | zero => exact Fin.elim0 a
  | succ m ih =>
    simp only [finSum]
    by_cases ha : a.val < m
    · let a' : Fin m := ⟨a.val, ha⟩
      have hcast : a'.castSucc = a := Fin.ext rfl
      have hlast : Fin.last m ≠ a := by
        intro h
        have hv := congrArg Fin.val h
        simp [Fin.last] at hv
        omega
      have hcongr :
          finSum (fun i : Fin m => if i.castSucc = a then v else 0) =
          finSum (fun i : Fin m => if i = a' then v else 0) := by
        apply finSum_congr
        intro i
        by_cases hi : i = a'
        · subst hi; simp [hcast]
        · have hne : i.castSucc ≠ a := by
            intro h
            apply hi
            apply Fin.ext
            have hv := congrArg Fin.val h
            simpa [Fin.castSucc, a'] using hv
          simp [hi, hne]
      rw [hcongr, ih a']
      simp [hlast]
    · have heq : a = Fin.last m := Fin.ext (by simp [Fin.last]; omega)
      subst heq
      have hzero :
          finSum (fun i : Fin m => if i.castSucc = Fin.last m then v else 0) = 0 := by
        have hc :
            finSum (fun i : Fin m => if i.castSucc = Fin.last m then v else 0) =
            finSum (fun _ : Fin m => (0 : Int)) := by
          apply finSum_congr
          intro i
          have hne : i.castSucc ≠ Fin.last m := by
            intro h
            have hv := congrArg Fin.val h
            simp [Fin.castSucc, Fin.last] at hv
            omega
          simp [hne]
        rw [hc, finSum_zero]
      rw [hzero]
      simp

/-- Exact positive-denominator rational numbers (zero-Mathlib). -/
structure Frac where
  num : Int
  den : Int
  den_pos : 0 < den

namespace Frac

def zero : Frac := ⟨0, 1, by omega⟩

def add (a b : Frac) : Frac :=
  ⟨a.num * b.den + b.num * a.den, a.den * b.den, Int.mul_pos a.den_pos b.den_pos⟩

def le (a b : Frac) : Prop :=
  a.num * b.den ≤ b.num * a.den

theorem le_refl (a : Frac) : le a a := Int.le_refl _

theorem le_trans {a b c : Frac} (hab : le a b) (hbc : le b c) : le a c := by
  unfold le at hab hbc ⊢
  have h1 : a.num * b.den * c.den ≤ b.num * a.den * c.den :=
    Int.mul_le_mul_of_nonneg_right hab (Int.le_of_lt c.den_pos)
  have h2 : b.num * c.den * a.den ≤ c.num * b.den * a.den :=
    Int.mul_le_mul_of_nonneg_right hbc (Int.le_of_lt a.den_pos)
  have hmid : b.num * a.den * c.den = b.num * c.den * a.den := by
    rw [Int.mul_assoc, Int.mul_comm a.den c.den, ← Int.mul_assoc]
  have h3 : a.num * b.den * c.den ≤ c.num * b.den * a.den :=
    Int.le_trans h1 (hmid ▸ h2)
  have hL : a.num * b.den * c.den = b.den * (a.num * c.den) := by
    rw [Int.mul_assoc, Int.mul_comm a.num (b.den * c.den),
        Int.mul_assoc, Int.mul_comm c.den a.num]
  have hR : c.num * b.den * a.den = b.den * (c.num * a.den) := by
    rw [Int.mul_assoc, Int.mul_comm c.num (b.den * a.den),
        Int.mul_assoc, Int.mul_comm a.den c.num]
  rw [hL, hR] at h3
  exact Int.le_of_mul_le_mul_left h3 b.den_pos

theorem le_add {a1 b1 a2 b2 : Frac} (h1 : le a1 b1) (h2 : le a2 b2) :
    le (add a1 a2) (add b1 b2) := by
  unfold le at h1 h2 ⊢
  unfold add
  have hd2 : 0 ≤ a2.den * b2.den := Int.le_of_lt (Int.mul_pos a2.den_pos b2.den_pos)
  have hd1 : 0 ≤ a1.den * b1.den := Int.le_of_lt (Int.mul_pos a1.den_pos b1.den_pos)
  have m1 : a1.num * b1.den * (a2.den * b2.den) ≤ b1.num * a1.den * (a2.den * b2.den) :=
    Int.mul_le_mul_of_nonneg_right h1 hd2
  have m2 : a2.num * b2.den * (a1.den * b1.den) ≤ b2.num * a2.den * (a1.den * b1.den) :=
    Int.mul_le_mul_of_nonneg_right h2 hd1
  have eL1 : a1.num * a2.den * (b1.den * b2.den) = a1.num * b1.den * (a2.den * b2.den) := by
    simp only [Int.mul_assoc]
    rw [Int.mul_left_comm a2.den b1.den b2.den]
  have eL2 : a2.num * a1.den * (b1.den * b2.den) = a2.num * b2.den * (a1.den * b1.den) := by
    simp only [Int.mul_assoc]
    rw [Int.mul_comm b1.den b2.den, Int.mul_left_comm a1.den b2.den b1.den]
  have eR1 : b1.num * b2.den * (a1.den * a2.den) = b1.num * a1.den * (a2.den * b2.den) := by
    simp only [Int.mul_assoc]
    rw [Int.mul_left_comm b2.den a1.den a2.den, Int.mul_comm b2.den a2.den]
  have eR2 : b2.num * b1.den * (a1.den * a2.den) = b2.num * a2.den * (a1.den * b1.den) := by
    simp only [Int.mul_assoc]
    rw [Int.mul_comm a1.den a2.den, Int.mul_left_comm b1.den a2.den a1.den,
        Int.mul_comm b1.den a1.den]
  rw [Int.add_mul, Int.add_mul, eL1, eL2, eR1, eR2]
  exact Int.add_le_add m1 m2

end Frac

/-- Finite rational sum over `Fin n`. -/
def fracSum {n : Nat} (f : Fin n → Frac) : Frac :=
  match n with
  | 0 => Frac.zero
  | m + 1 => Frac.add (fracSum (fun i : Fin m => f i.castSucc)) (f (Fin.last m))

theorem fracSum_le {n : Nat} (f g : Fin n → Frac) (h : ∀ i, Frac.le (f i) (g i)) :
    Frac.le (fracSum f) (fracSum g) := by
  induction n with
  | zero => exact Frac.le_refl _
  | succ m ih =>
    simp only [fracSum]
    exact Frac.le_add (ih _ _ (fun i => h i.castSucc)) (h (Fin.last m))

theorem fracSum_same_den_eq {n : Nat} (f : Fin n → Int) (D : Int) (hD : 0 < D) :
    (fracSum (fun i => (⟨f i, D, hD⟩ : Frac))).num * D =
    finSum f * (fracSum (fun i => (⟨f i, D, hD⟩ : Frac))).den := by
  induction n with
  | zero =>
    simp [fracSum, Frac.zero, finSum]
  | succ m ih =>
    simp only [fracSum, Frac.add, finSum]
    have hprev := ih (fun i => f i.castSucc)
    rw [hprev, ← Int.add_mul, Int.mul_assoc]

theorem fracSum_same_den_le {n : Nat} (f : Fin n → Int) (D : Int) (hD : 0 < D) :
    Frac.le ⟨finSum f, D, hD⟩ (fracSum (fun i => ⟨f i, D, hD⟩)) := by
  unfold Frac.le
  rw [fracSum_same_den_eq f D hD]
  exact Int.le_refl _

-- Power monotonicity lemmas on `Nat`

theorem nat_pow_le_pow_left {a b : Nat} (h : a ≤ b) (k : Nat) : a ^ k ≤ b ^ k := by
  induction k with
  | zero => exact Nat.le_refl 1
  | succ m ih => exact Nat.mul_le_mul ih h

theorem nat_pow_le_pow_right {a : Nat} (ha : 1 ≤ a) {m n : Nat} (h : m ≤ n) :
    a ^ m ≤ a ^ n := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih =>
    calc a ^ m ≤ a ^ _ := ih
      _ = a ^ _ * 1 := (Nat.mul_one _).symm
      _ ≤ a ^ _ * a := Nat.mul_le_mul_left _ ha

theorem nat_pow_lt_pow_right {a : Nat} (ha : 1 < a) {m n : Nat} (h : m < n) :
    a ^ m < a ^ n := by
  have hpos : 0 < a ^ m := Nat.pow_pos (by omega)
  have h1 : a ^ m < a ^ (m + 1) := by
    calc a ^ m = a ^ m * 1 := (Nat.mul_one _).symm
      _ < a ^ m * a := Nat.mul_lt_mul_of_pos_left ha hpos
  have h2 : a ^ (m + 1) ≤ a ^ n := nat_pow_le_pow_right (by omega) h
  exact Nat.lt_of_lt_of_le h1 h2

theorem nat_pow_lt_pow_left {a b : Nat} (h : a < b) {k : Nat} (hk : 0 < k) :
    a ^ k < b ^ k := by
  cases k with
  | zero => omega
  | succ m =>
    induction m with
    | zero => simpa using h
    | succ r ihr =>
      have hpos : 0 < b := by omega
      have hstep1 : a ^ (r + 1) * a ≤ a ^ (r + 1) * b :=
        Nat.mul_le_mul_left _ (Nat.le_of_lt h)
      have hstep2 : a ^ (r + 1) * b < b ^ (r + 1) * b :=
        Nat.mul_lt_mul_of_pos_right (ihr (Nat.succ_pos r)) hpos
      exact Nat.lt_of_le_of_lt hstep1 hstep2

theorem nat_le_of_pow_le_pow {a b k : Nat} (hk : 0 < k) (h : a ^ k ≤ b ^ k) : a ≤ b := by
  by_cases hab : a ≤ b
  · exact hab
  · exfalso
    have hba : b < a := Nat.lt_of_not_ge hab
    have hlt : b ^ k < a ^ k := nat_pow_lt_pow_left hba hk
    omega

theorem nat_lt_of_pow_lt_pow {a b k : Nat} (h : a ^ k < b ^ k) : a < b := by
  by_cases hab : a < b
  · exact hab
  · exfalso
    have hba : b ≤ a := Nat.le_of_not_lt hab
    have hle : b ^ k ≤ a ^ k := nat_pow_le_pow_left hba k
    omega


-- ============================================================================
-- Section 1: Finite Discrete Monotone-Ratio Neyman-Pearson Sharp-Cutoff Theorem
--            (Discrete Structural Core of Pillar C2 QED a_e & Eot-Wash ISL)
-- ============================================================================

/--
  Finite Discrete Monotone-Ratio Neyman-Pearson Sharp-Cutoff Optimality Theorem.
  Scope: Formalizes the exact finite discrete (`Fin n -> Int`) single-kernel theorem
  (continuous measurable `L^infinity` integrals and physical kernel monotonicity
  `d_s ln(K_{V,F}(r,s)/s) < 0` / QED Schwinger kernels are verified in Shards G2-A/B).

  For ANY discrete spectral binning `Fin n`, positive vacuum-energy costs `c i > 0`,
  non-negative observable kernels `k i >= 0` with monotone non-increasing benefit-to-cost
  ratio `k j * c i <= k i * c j` for `i <= j`, box cap `D`, ANY box-feasible weight
  `0 <= w i <= D`, and ANY sharp-cutoff profile `wStar` with pivot `m` satisfying
  `0 <= wStar m <= D` and `rho(w) <= rho(wStar)`:
    1. `wStar` is everywhere box-feasible (`0 <= wStar i <= D`), and
    2. `wStar` achieves the global minimum observable deficit
       `sum k_i (D - wStar_i) <= sum k_i (D - w_i)`.
-/
theorem neyman_pearson_sharp_cutoff_optimal
    {n : Nat} (c k w wStar : Fin n → Int) (D : Int) (m : Fin n)
    (hc : ∀ i, 0 < c i)
    (hk : ∀ i, 0 ≤ k i)
    (hmono : ∀ i j : Fin n, i.val ≤ j.val → k j * c i ≤ k i * c j)
    (hw_lo : ∀ i, 0 ≤ w i)
    (hw_hi : ∀ i, w i ≤ D)
    (hwS_below : ∀ i : Fin n, i.val < m.val → wStar i = D)
    (hwS_above : ∀ i : Fin n, m.val < i.val → wStar i = 0)
    (hwS_m : 0 ≤ wStar m ∧ wStar m ≤ D)
    (hrho : finSum (fun i => c i * w i) ≤ finSum (fun i => c i * wStar i)) :
    (∀ i, 0 ≤ wStar i ∧ wStar i ≤ D) ∧
    finSum (fun i => k i * (D - wStar i)) ≤ finSum (fun i => k i * (D - w i)) := by
  have hD_nonneg : 0 ≤ D := Int.le_trans hwS_m.1 hwS_m.2
  have hwS_box : ∀ i : Fin n, 0 ≤ wStar i ∧ wStar i ≤ D := by
    intro i
    by_cases hlt : i.val < m.val
    · rw [hwS_below i hlt]; exact ⟨hD_nonneg, Int.le_refl D⟩
    · by_cases hgt : m.val < i.val
      · rw [hwS_above i hgt]; exact ⟨Int.le_refl 0, hD_nonneg⟩
      · have heq : i = m := Fin.ext (by omega)
        subst heq
        exact hwS_m
  have hterm : ∀ i : Fin n, 0 ≤ (c m * k i - k m * c i) * (wStar i - w i) := by
    intro i
    by_cases hlt : i.val < m.val
    · have hr := hmono i m (Nat.le_of_lt hlt)
      have h1 : 0 ≤ c m * k i - k m * c i := by
        have hcomm : c m * k i = k i * c m := Int.mul_comm (c m) (k i)
        omega
      have h2 : 0 ≤ wStar i - w i := by
        have hwsi := hwS_below i hlt
        have hwi := hw_hi i
        omega
      exact Int.mul_nonneg h1 h2
    · by_cases hgt : m.val < i.val
      · have hr := hmono m i (Nat.le_of_lt hgt)
        have h1 : 0 ≤ k m * c i - c m * k i := by
          have hcomm : c m * k i = k i * c m := Int.mul_comm (c m) (k i)
          omega
        have h2 : 0 ≤ w i - wStar i := by
          have hwsi := hwS_above i hgt
          have hwi := hw_lo i
          omega
        have hprod : 0 ≤ (k m * c i - c m * k i) * (w i - wStar i) :=
          Int.mul_nonneg h1 h2
        have hneg : (c m * k i - k m * c i) * (wStar i - w i) =
                    (k m * c i - c m * k i) * (w i - wStar i) := by
          have e1 : c m * k i - k m * c i = -(k m * c i - c m * k i) := by omega
          have e2 : wStar i - w i = -(w i - wStar i) := by omega
          rw [e1, e2, Int.neg_mul_neg]
        rw [hneg]
        exact hprod
      · have heq : i = m := Fin.ext (by omega)
        subst heq
        have hz : c i * k i - k i * c i = 0 := by
          rw [Int.mul_comm (c i) (k i)]
          omega
        rw [hz, Int.zero_mul]
        exact Int.le_refl 0
  have hsum : 0 ≤ finSum (fun i => (c m * k i - k m * c i) * (wStar i - w i)) :=
    finSum_nonneg _ hterm
  have hexpand :
      finSum (fun i => (c m * k i - k m * c i) * (wStar i - w i)) =
      c m * (finSum (fun i => k i * wStar i) - finSum (fun i => k i * w i)) -
      k m * (finSum (fun i => c i * wStar i) - finSum (fun i => c i * w i)) := by
    have hpt : ∀ i : Fin n,
        (c m * k i - k m * c i) * (wStar i - w i) =
        c m * (k i * wStar i - k i * w i) - k m * (c i * wStar i - c i * w i) := by
      intro i
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub]
      simp only [Int.mul_assoc]
    rw [finSum_congr hpt, finSum_sub, finSum_mul_left, finSum_mul_left,
        finSum_sub, finSum_sub]
  rw [hexpand] at hsum
  have hkm_rho : 0 ≤ k m * (finSum (fun i => c i * wStar i) - finSum (fun i => c i * w i)) :=
    Int.mul_nonneg (hk m) (by omega)
  have hcm_obs : 0 ≤ c m * (finSum (fun i => k i * wStar i) - finSum (fun i => k i * w i)) := by
    omega
  have hobs_nonneg : 0 ≤ finSum (fun i => k i * wStar i) - finSum (fun i => k i * w i) := by
    have h0 : c m * 0 ≤ c m * (finSum (fun i => k i * wStar i) - finSum (fun i => k i * w i)) := by
      simpa [Int.mul_zero] using hcm_obs
    exact Int.le_of_mul_le_mul_left h0 (hc m)
  have hdefS : finSum (fun i => k i * (D - wStar i)) =
               finSum (fun i => k i * D) - finSum (fun i => k i * wStar i) := by
    rw [← finSum_sub]
    apply finSum_congr
    intro i
    exact Int.mul_sub (k i) D (wStar i)
  have hdefW : finSum (fun i => k i * (D - w i)) =
               finSum (fun i => k i * D) - finSum (fun i => k i * w i) := by
    rw [← finSum_sub]
    apply finSum_congr
    intro i
    exact Int.mul_sub (k i) D (w i)
  exact ⟨hwS_box, by rw [hdefS, hdefW]; omega⟩

/--
  Box-Feasible Cost-Matched Swap Improvement (Anti-Vacuity & Strict Uniqueness).
  Whenever `c i > 0`, the ratio is strictly decreasing (`i < j => k j * c i < k i * c j`),
  `w` is box-feasible (`0 <= w i <= D`), and bins `a < b` admit a positive feasible swap step
  `delta > 0` (`w a + c b * delta <= D` and `c a * delta <= w b`), the swapped weight `w'` is:
    1. Box-feasible everywhere (`∀ i, 0 ≤ w' i ∧ w' i ≤ D`),
    2. Exact vacuum-energy invariant (`finSum (c * w') = finSum (c * w)`), and
    3. Strictly lower in observable deficit (`finSum (k * (D - w')) < finSum (k * (D - w))`).
  In particular, no non-sharp profile with slack below a populated high-energy bin can be optimal.
-/
theorem neyman_pearson_strict_swap_improvement
    {n : Nat} (c k w : Fin n → Int) (D δ : Int) (a b : Fin n)
    (hc : ∀ i, 0 < c i)
    (hw_box : ∀ i, 0 ≤ w i ∧ w i ≤ D)
    (hab : a.val < b.val)
    (hδ : 0 < δ)
    (hstep_a : w a + c b * δ ≤ D)
    (hstep_b : c a * δ ≤ w b)
    (hstrict : ∀ i j : Fin n, i.val < j.val → k j * c i < k i * c j) :
    let w' : Fin n → Int :=
      fun i => if i = a then w a + c b * δ else if i = b then w b - c a * δ else w i
    (∀ i, 0 ≤ w' i ∧ w' i ≤ D) ∧
    finSum (fun i => c i * w' i) = finSum (fun i => c i * w i) ∧
    finSum (fun i => k i * (D - w' i)) < finSum (fun i => k i * (D - w i)) := by
  intro w'
  have hne : a ≠ b := by
    intro h
    have hv := congrArg Fin.val h
    omega
  have hne' : b ≠ a := fun h => hne h.symm
  have hcbδ : 0 < c b * δ := Int.mul_pos (hc b) hδ
  have hcaδ : 0 < c a * δ := Int.mul_pos (hc a) hδ
  have hw'_box : ∀ i : Fin n, 0 ≤ w' i ∧ w' i ≤ D := by
    intro i
    by_cases hia : i = a
    · subst hia
      simp only [w', ite_true]
      have hwa := (hw_box i).1
      exact ⟨by omega, hstep_a⟩
    · by_cases hib : i = b
      · subst hib
        simp only [w', hne', ite_false, ite_true]
        have hwb := (hw_box i).2
        exact ⟨by omega, by omega⟩
      · simp only [w', hia, hib, ite_false]
        exact hw_box i
  have hdiff : ∀ (f : Fin n → Int),
      finSum (fun i => f i * (w' i - w i)) =
      f a * (c b * δ) - f b * (c a * δ) := by
    intro f
    have hsplit : ∀ i : Fin n,
        f i * (w' i - w i) =
        (if i = a then f a * (c b * δ) else 0) +
        (if i = b then -(f b * (c a * δ)) else 0) := by
      intro i
      by_cases hia : i = a
      · subst hia
        simp only [w', hne, ite_true, ite_false]
        have hsub : w i + c b * δ - w i = c b * δ := by omega
        rw [hsub, Int.add_zero]
      · by_cases hib : i = b
        · subst hib
          simp only [w', hne', ite_true, ite_false]
          have hsub : w i - c a * δ - w i = -(c a * δ) := by omega
          rw [hsub, Int.mul_neg, Int.zero_add]
        · simp only [w', hia, hib, ite_false]
          have hsub : w i - w i = 0 := by omega
          rw [hsub, Int.mul_zero, Int.add_zero]
    rw [finSum_congr hsplit, finSum_add, finSum_single, finSum_single]
    omega
  refine ⟨hw'_box, ?_, ?_⟩
  · have hrho_diff :
        finSum (fun i => c i * w' i) - finSum (fun i => c i * w i) = 0 := by
      rw [← finSum_sub]
      have hcongr : finSum (fun i => c i * w' i - c i * w i) =
                    finSum (fun i => c i * (w' i - w i)) :=
        finSum_congr (fun i => (Int.mul_sub (c i) (w' i) (w i)).symm)
      rw [hcongr, hdiff c]
      have hcomm : c a * (c b * δ) = c b * (c a * δ) := by
        rw [← Int.mul_assoc, Int.mul_comm (c a) (c b), Int.mul_assoc]
      omega
    omega
  · have hdef_diff :
        finSum (fun i => k i * (D - w i)) - finSum (fun i => k i * (D - w' i)) =
        (k a * c b - k b * c a) * δ := by
      rw [← finSum_sub]
      have hcongr : finSum (fun i => k i * (D - w i) - k i * (D - w' i)) =
                    finSum (fun i => k i * (w' i - w i)) := by
        apply finSum_congr
        intro i
        rw [Int.mul_sub, Int.mul_sub, Int.mul_sub]
        omega
      rw [hcongr, hdiff k, Int.sub_mul, Int.mul_assoc, Int.mul_assoc]
    have hgap : 0 < k a * c b - k b * c a := by
      have hs := hstrict a b hab
      omega
    have hpos : 0 < (k a * c b - k b * c a) * δ := Int.mul_pos hgap hδ
    omega

/--
  Load-Bearing Check: Non-negativity (`0 <= w i`) is Strictly Necessary.
  Explicit 2-bin witness satisfying EVERY other hypothesis of
  `neyman_pearson_sharp_cutoff_optimal` (positive costs, non-negative kernels,
  strictly decreasing ratio, upper bound `w i <= D`, sharp cutoff `wStar` at pivot `0`,
  and EXACTLY equal vacuum energy `rho(wGhost) = rho(wStar)`), where allowing a single
  negative-weight ghost bin (`wGhost 1 = -1`) strictly beats the sharp-cutoff deficit (`3 < 5`).
-/
theorem neyman_pearson_fails_without_nonnegativity :
    let c : Fin 2 → Int := fun i => if i.val = 0 then 1 else 1
    let k : Fin 2 → Int := fun i => if i.val = 0 then 3 else 1
    let D : Int := 2
    let m : Fin 2 := ⟨0, by omega⟩
    let wStar : Fin 2 → Int := fun i => if i.val = 0 then 1 else 0
    let wGhost : Fin 2 → Int := fun i => if i.val = 0 then 2 else -1
    (∀ i, 0 < c i) ∧
    (∀ i, 0 ≤ k i) ∧
    (∀ i j : Fin 2, i.val < j.val → k j * c i < k i * c j) ∧
    (∀ i, wGhost i ≤ D) ∧
    (∀ i, 0 ≤ wStar i ∧ wStar i ≤ D) ∧
    (∀ i : Fin 2, i.val < m.val → wStar i = D) ∧
    (∀ i : Fin 2, m.val < i.val → wStar i = 0) ∧
    finSum (fun i => c i * wGhost i) = finSum (fun i => c i * wStar i) ∧
    finSum (fun i => k i * (D - wGhost i)) < finSum (fun i => k i * (D - wStar i)) := by
  dsimp only
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro i; match i with | ⟨0, _⟩ => simp | ⟨1, _⟩ => simp
  · intro i; match i with | ⟨0, _⟩ => simp | ⟨1, _⟩ => simp
  · intro i j hij
    match i, j with
    | ⟨0, _⟩, ⟨0, _⟩ => simp at hij
    | ⟨0, _⟩, ⟨1, _⟩ => simp
    | ⟨1, _⟩, ⟨0, _⟩ => simp at hij
    | ⟨1, _⟩, ⟨1, _⟩ => simp at hij
  · intro i; match i with | ⟨0, _⟩ => simp | ⟨1, _⟩ => simp
  · intro i; match i with | ⟨0, _⟩ => simp | ⟨1, _⟩ => simp
  · intro i hi; simp at hi
  · intro i hi; match i with | ⟨0, _⟩ => simp at hi | ⟨1, _⟩ => rfl
  · decide
  · decide


-- ============================================================================
-- Section 2: Finite Discrete-Pole Kallen-Lehmann Unitarity Floor (`p <= 1`)
-- ============================================================================

/--
  Exact Finite Discrete-Pole Kallen-Lehmann IR Floor.
  Scope: Formalizes finite discrete sums of positive-residue poles (`Fin n -> Int`);
  continuous positive spectral measures (such as DGP `p = 1/2` branch cuts) and derivation
  of `C_M > 0` from UV normalization `int_0^inf rho(mu^2) d(mu^2) = 1` are handled
  analytically in Shard G2-B.

  For ANY unitary finite spectral measure `rho : Fin n -> Int` (`rho i >= 0`),
  non-negative squared spectral masses `musq i >= 0`, mass cutoff `Msq > 0`, and
  Euclidean momentum `k2 > 0`, the discrete Stieltjes transform
  `F(k2) / k2 = sum_i rho_i / (k2 + musq_i)` is bounded below by `C_M / (k2 + Msq)`,
  where `C_M = sum_{musq_i <= Msq} rho_i`.
-/
theorem kallen_lehmann_ir_floor
    {n : Nat} (ρ μsq : Fin n → Int) (Msq k2 : Int)
    (hρ : ∀ i, 0 ≤ ρ i)
    (hμ : ∀ i, 0 ≤ μsq i)
    (hM : 0 < Msq)
    (hk2 : 0 < k2) :
    let w : Fin n → Int := fun i => if μsq i ≤ Msq then ρ i else 0
    let C_M : Int := finSum w
    let F_div_k2 : Frac :=
      fracSum (fun i => ⟨ρ i, k2 + μsq i, by have := hμ i; omega⟩)
    Frac.le ⟨C_M, k2 + Msq, by omega⟩ F_div_k2 := by
  intro w C_M F_div_k2
  have hden : 0 < k2 + Msq := by omega
  have h1 : Frac.le ⟨C_M, k2 + Msq, hden⟩
                    (fracSum (fun i => ⟨w i, k2 + Msq, hden⟩)) :=
    fracSum_same_den_le w (k2 + Msq) hden
  have h2 : Frac.le (fracSum (fun i => ⟨w i, k2 + Msq, hden⟩)) F_div_k2 := by
    apply fracSum_le
    intro i
    unfold Frac.le
    by_cases hle : μsq i ≤ Msq
    · simp only [w, hle, ite_true]
      have hdiff : k2 + μsq i ≤ k2 + Msq := by omega
      exact Int.mul_le_mul_of_nonneg_left hdiff (hρ i)
    · simp only [w, hle, ite_false, Int.zero_mul]
      exact Int.mul_nonneg (hρ i) (Int.le_of_lt hden)
  exact Frac.le_trans h1 h2

/--
  All-Rational Super-Unitary (`p > 1`) Impossibility Theorem (Finite Discrete-Pole Spectrum).
  If a unitary finite-pole spectral representation has positive IR spectral weight `C_M > 0`
  below `Msq > 0`, then NO rational super-unitary power law `p = p_num / p_den > 1`
  (`0 < p_den < p_num`) with ANY positive prefactor `A / B` (`A > 0, B > 0`) can upper-bound
  `(F(k2) / k2)^{p_den} <= (A / B) * k2^{p_num - p_den}` at all rational IR momenta `k2 = 1 / N`.
  Concretely, there exists an explicit strictly-IR integer `N > 1` (`k2 = 1 / N < 1`) where
  the exact Stieltjes transform `F_at_invN` directly violates the super-unitary ceiling.
-/
theorem kallen_lehmann_blocks_superunitary_p
    {n : Nat} (ρ μsq : Fin n → Int) (Msq : Int)
    (p_num p_den A B : Nat)
    (hρ : ∀ i, 0 ≤ ρ i)
    (hμ : ∀ i, 0 ≤ μsq i)
    (hM : 0 < Msq)
    (hCpos : 0 < finSum (fun i => if μsq i ≤ Msq then ρ i else 0))
    (hp_den : 0 < p_den)
    (hp_gt : p_den < p_num)
    (hA : 0 < A)
    (hB : 0 < B) :
    let C_M : Int := finSum (fun i => if μsq i ≤ Msq then ρ i else 0)
    ∃ N : Nat, ∃ hN : 1 < N,
      let F_at_invN : Frac :=
        fracSum (fun i => ⟨(N : Int) * ρ i, 1 + (N : Int) * μsq i, by
          have h1 : 0 ≤ (N : Int) * μsq i := Int.mul_nonneg (Int.natCast_nonneg N) (hμ i)
          omega⟩)
      Frac.le ⟨(N : Int) * C_M, 1 + (N : Int) * Msq, by
        have h1 : 0 < (N : Int) * Msq := Int.mul_pos (Int.natCast_pos.mpr (by omega)) hM
        omega⟩ F_at_invN ∧
      (A : Int) * F_at_invN.den ^ p_den <
        (B : Int) * F_at_invN.num ^ p_den * (N : Int) ^ (p_num - p_den) := by
  intro C_M
  let Mnat : Nat := Int.toNat Msq
  have hMnat : (Mnat : Int) = Msq := Int.toNat_of_nonneg (Int.le_of_lt hM)
  have hMnat_pos : 0 < Mnat := by omega
  let Cnat : Nat := Int.toNat C_M
  have hCnat : (Cnat : Int) = C_M := Int.toNat_of_nonneg (Int.le_of_lt hCpos)
  have hCnat_pos : 0 < Cnat := by omega
  let r : Nat := p_num - p_den
  have hr_pos : 1 ≤ r := by omega
  let N : Nat := A * (2 * Mnat) ^ p_den + 1
  -- Both `hA` and `hp_den` are genuinely used to certify `1 < N` (strictly sub-unit IR `k2 = 1/N < 1`).
  have h2M_ge2 : 2 ≤ 2 * Mnat := by omega
  have hpow_ge2 : 2 ≤ (2 * Mnat) ^ p_den := by
    calc 2 = 2 ^ 1 := (Nat.pow_one 2).symm
      _ ≤ (2 * Mnat) ^ 1 := nat_pow_le_pow_left h2M_ge2 1
      _ ≤ (2 * Mnat) ^ p_den := nat_pow_le_pow_right (by omega) hp_den
  have hAprod_ge2 : 2 ≤ A * (2 * Mnat) ^ p_den := by
    calc 2 = 1 * 2 := (Nat.one_mul 2).symm
      _ ≤ A * (2 * Mnat) ^ p_den := Nat.mul_le_mul hA hpow_ge2
  have hN_gt1 : 1 < N := by omega
  have hN_pos : 0 < N := by omega
  have hfloor_invN :
      Frac.le ⟨(N : Int) * C_M, 1 + (N : Int) * Msq, by
        have h1 : 0 < (N : Int) * Msq := Int.mul_pos (Int.natCast_pos.mpr hN_pos) hM
        omega⟩
      (fracSum (fun i => ⟨(N : Int) * ρ i, 1 + (N : Int) * μsq i, by
        have h1 : 0 ≤ (N : Int) * μsq i := Int.mul_nonneg (Int.natCast_nonneg N) (hμ i)
        omega⟩)) := by
    have hρ' : ∀ i, 0 ≤ (N : Int) * ρ i := fun i =>
      Int.mul_nonneg (Int.natCast_nonneg N) (hρ i)
    have hμ' : ∀ i, 0 ≤ (N : Int) * μsq i := fun i =>
      Int.mul_nonneg (Int.natCast_nonneg N) (hμ i)
    have hM' : 0 < (N : Int) * Msq :=
      Int.mul_pos (Int.natCast_pos.mpr hN_pos) hM
    have hfloor := kallen_lehmann_ir_floor
      (fun i => (N : Int) * ρ i) (fun i => (N : Int) * μsq i)
      ((N : Int) * Msq) 1 hρ' hμ' hM' (by omega)
    have hCeq :
        finSum (fun i => if (N : Int) * μsq i ≤ (N : Int) * Msq then (N : Int) * ρ i else 0) =
        (N : Int) * C_M := by
      have hNint : (0 : Int) < (N : Int) := Int.natCast_pos.mpr hN_pos
      have hcongr :
          finSum (fun i => if (N : Int) * μsq i ≤ (N : Int) * Msq then (N : Int) * ρ i else 0) =
          finSum (fun i => (N : Int) * (if μsq i ≤ Msq then ρ i else 0)) := by
        apply finSum_congr
        intro i
        by_cases hle : μsq i ≤ Msq
        · have hle' : (N : Int) * μsq i ≤ (N : Int) * Msq :=
            Int.mul_le_mul_of_nonneg_left hle (Int.le_of_lt hNint)
          simp only [hle', hle, ite_true]
        · have hnot : ¬ ((N : Int) * μsq i ≤ (N : Int) * Msq) := by
            intro hle'
            exact hle (Int.le_of_mul_le_mul_left hle' hNint)
          simp only [hnot, hle, ite_false, Int.mul_zero]
      rw [hcongr, finSum_mul_left]
    simpa [hCeq] using hfloor
  refine ⟨N, hN_gt1, hfloor_invN, ?_⟩
  · let F := fracSum (fun i => (⟨(N : Int) * ρ i, 1 + (N : Int) * μsq i, by
      have h1 : 0 ≤ (N : Int) * μsq i := Int.mul_nonneg (Int.natCast_nonneg N) (hμ i)
      omega⟩ : Frac))
    have hF_le : (N : Int) * C_M * F.den ≤ F.num * (1 + (N : Int) * Msq) := hfloor_invN
    have hFden_pos : 0 < F.den := F.den_pos
    have hNC_pos : (0 : Int) < (N : Int) * C_M :=
      Int.mul_pos (Int.natCast_pos.mpr hN_pos) hCpos
    have hdenM_pos : (0 : Int) < 1 + (N : Int) * Msq := by
      have h1 : 0 < (N : Int) * Msq := Int.mul_pos (Int.natCast_pos.mpr hN_pos) hM
      omega
    have hFnum_pos : 0 < F.num := by
      have hprod_pos : 0 < F.num * (1 + (N : Int) * Msq) :=
        Int.lt_of_lt_of_le (Int.mul_pos hNC_pos hFden_pos) hF_le
      by_cases hfn : 0 < F.num
      · exact hfn
      · exfalso
        have hle0 : F.num ≤ 0 := by omega
        have hmul0 : F.num * (1 + (N : Int) * Msq) ≤ 0 := by
          have := Int.mul_le_mul_of_nonneg_right hle0 (Int.le_of_lt hdenM_pos)
          simpa using this
        omega
    let FnumN : Nat := Int.toNat F.num
    let FdenN : Nat := Int.toNat F.den
    have hFnumN : (FnumN : Int) = F.num := Int.toNat_of_nonneg (Int.le_of_lt hFnum_pos)
    have hFdenN : (FdenN : Int) = F.den := Int.toNat_of_nonneg (Int.le_of_lt hFden_pos)
    have hFdenN_pos : 0 < FdenN := by omega
    have hF_nat_le : N * Cnat * FdenN ≤ FnumN * (1 + N * Mnat) := by
      have hcast : ((N * Cnat * FdenN : Nat) : Int) ≤ ((FnumN * (1 + N * Mnat) : Nat) : Int) := by
        simpa [Int.natCast_mul, Int.natCast_add, hCnat, hMnat, hFnumN, hFdenN] using hF_le
      exact Int.ofNat_le.mp hcast
    have hF_pow_le : (N * Cnat) ^ p_den * FdenN ^ p_den ≤ FnumN ^ p_den * (1 + N * Mnat) ^ p_den := by
      have h1 := nat_pow_le_pow_left hF_nat_le p_den
      simpa [Nat.mul_pow] using h1
    have hnat_ineq :
        A * (1 + N * Mnat) ^ p_den < B * (N * Cnat) ^ p_den * N ^ r := by
      have h1le : 1 ≤ N * Mnat := Nat.mul_pos hN_pos hMnat_pos
      have hbase : 1 + N * Mnat ≤ N * (2 * Mnat) := by
        have : N * (2 * Mnat) = N * Mnat + N * Mnat := by
          rw [Nat.two_mul, Nat.mul_add]
        omega
      have hpow1 : (1 + N * Mnat) ^ p_den ≤ (N * (2 * Mnat)) ^ p_den :=
        nat_pow_le_pow_left hbase p_den
      have hmul_pow : (N * (2 * Mnat)) ^ p_den = N ^ p_den * (2 * Mnat) ^ p_den :=
        Nat.mul_pow N (2 * Mnat) p_den
      have hNpow_le : N ≤ N ^ r := by
        have h1 : N ^ 1 ≤ N ^ r := nat_pow_le_pow_right hN_pos hr_pos
        simpa using h1
      have hCpow : 1 ≤ Cnat ^ p_den := Nat.pow_pos hCnat_pos
      have hLHS : A * (1 + N * Mnat) ^ p_den ≤ A * (2 * Mnat) ^ p_den * N ^ p_den := by
        calc A * (1 + N * Mnat) ^ p_den
            ≤ A * (N * (2 * Mnat)) ^ p_den := Nat.mul_le_mul_left A hpow1
          _ = A * (N ^ p_den * (2 * Mnat) ^ p_den) := by rw [hmul_pow]
          _ = A * (2 * Mnat) ^ p_den * N ^ p_den := by
              rw [Nat.mul_comm (N ^ p_den), ← Nat.mul_assoc]
      have hstrict : A * (2 * Mnat) ^ p_den * N ^ p_den < N * N ^ p_den := by
        have hltN : A * (2 * Mnat) ^ p_den < N := by omega
        exact Nat.mul_lt_mul_of_pos_right hltN (Nat.pow_pos hN_pos)
      have hRHS : N * N ^ p_den ≤ B * (N * Cnat) ^ p_den * N ^ r := by
        have hNC : N ^ p_den ≤ (N * Cnat) ^ p_den := by
          rw [Nat.mul_pow]
          calc N ^ p_den = N ^ p_den * 1 := (Nat.mul_one _).symm
            _ ≤ N ^ p_den * Cnat ^ p_den := Nat.mul_le_mul_left _ hCpow
        have hB1 : 1 * (N * Cnat) ^ p_den ≤ B * (N * Cnat) ^ p_den :=
          Nat.mul_le_mul_right _ hB
        calc N * N ^ p_den
            = N ^ p_den * N := Nat.mul_comm _ _
          _ ≤ (N * Cnat) ^ p_den * N ^ r := Nat.mul_le_mul hNC hNpow_le
          _ = 1 * (N * Cnat) ^ p_den * N ^ r := by rw [Nat.one_mul]
          _ ≤ B * (N * Cnat) ^ p_den * N ^ r := Nat.mul_le_mul_right _ hB1
      exact Nat.lt_of_le_of_lt hLHS (Nat.lt_of_lt_of_le hstrict hRHS)
    have hF_final_nat : A * FdenN ^ p_den < B * FnumN ^ p_den * N ^ r := by
      have h1 : A * (1 + N * Mnat) ^ p_den * FdenN ^ p_den <
                B * (N * Cnat) ^ p_den * N ^ r * FdenN ^ p_den :=
        Nat.mul_lt_mul_of_pos_right hnat_ineq (Nat.pow_pos hFdenN_pos)
      have h2 : B * (N * Cnat) ^ p_den * N ^ r * FdenN ^ p_den =
                B * ((N * Cnat) ^ p_den * FdenN ^ p_den) * N ^ r := by ac_rfl
      have h3 : B * ((N * Cnat) ^ p_den * FdenN ^ p_den) * N ^ r ≤
                B * (FnumN ^ p_den * (1 + N * Mnat) ^ p_den) * N ^ r :=
        Nat.mul_le_mul_right (N ^ r) (Nat.mul_le_mul_left B hF_pow_le)
      have h4 : (1 + N * Mnat) ^ p_den * (A * FdenN ^ p_den) <
                (1 + N * Mnat) ^ p_den * (B * FnumN ^ p_den * N ^ r) := by
        have eL : (1 + N * Mnat) ^ p_den * (A * FdenN ^ p_den) =
                  A * (1 + N * Mnat) ^ p_den * FdenN ^ p_den := by ac_rfl
        have eR : (1 + N * Mnat) ^ p_den * (B * FnumN ^ p_den * N ^ r) =
                  B * (FnumN ^ p_den * (1 + N * Mnat) ^ p_den) * N ^ r := by ac_rfl
        rw [eL, eR]
        exact Nat.lt_of_lt_of_le (h2 ▸ h1) h3
      exact Nat.lt_of_mul_lt_mul_left h4
    have hcast :
        ((A * FdenN ^ p_den : Nat) : Int) <
        ((B * FnumN ^ p_den * N ^ r : Nat) : Int) :=
      Int.ofNat_lt.mpr hF_final_nat
    have hL :
        ((A * FdenN ^ p_den : Nat) : Int) = (A : Int) * F.den ^ p_den := by
      rw [← hFdenN]; simp [Int.natCast_mul, Int.natCast_pow]
    have hR :
        ((B * FnumN ^ p_den * N ^ r : Nat) : Int) =
        (B : Int) * F.num ^ p_den * (N : Int) ^ (p_num - p_den) := by
      rw [← hFnumN]; simp [r, Int.natCast_mul, Int.natCast_pow]
    rw [hL, hR] at hcast
    exact hcast

/--
  Load-Bearing Check: Unitarity (`rho i >= 0`) is Strictly Necessary for `p <= 1`.
  With just ONE negative-residue ghost pole (`rho_0 = -1, musq_0 = 1`; `rho_1 = 2, musq_1 = 2`,
  with UV-normalized total residue `rho_0 + rho_1 = 1`), the exact 2-pole filter satisfies
  `F(k2) / k2 = k2 / ((k2 + 1) * (k2 + 2))` for ALL `k2 > 0`, achieving strictly positive
  `p = 2` super-unitary IR suppression `F(k2) = O(k2^2)`.
-/
theorem kallen_lehmann_ghost_cancels_ir_floor (k2 : Int) (hk2 : 0 < k2) :
    let ρ : Fin 2 → Int := fun i => if i.val = 0 then -1 else 2
    let μsq : Fin 2 → Int := fun i => if i.val = 0 then 1 else 2
    let F_div_k2 : Frac :=
      fracSum (fun i => ⟨ρ i, k2 + μsq i, by
        match i with
        | ⟨0, _⟩ => dsimp [μsq]; omega
        | ⟨1, _⟩ => dsimp [μsq]; omega⟩)
    let target : Frac := ⟨k2, (k2 + 1) * (k2 + 2), Int.mul_pos (by omega) (by omega)⟩
    Frac.le F_div_k2 target ∧ Frac.le target F_div_k2 := by
  intro ρ μsq F_div_k2 target
  have hnum : F_div_k2.num = k2 := by
    simp [F_div_k2, fracSum, Frac.add, Frac.zero, ρ, μsq]
    omega
  have hden : F_div_k2.den = (k2 + 1) * (k2 + 2) := by
    simp [F_div_k2, fracSum, Frac.add, Frac.zero, μsq]
  constructor
  · unfold Frac.le; rw [hnum, hden]; exact Int.le_refl _
  · unfold Frac.le; rw [hnum, hden]; exact Int.le_refl _


-- ============================================================================
-- Section 3: Gravitational-Only Decoupling Dilemma (Exact Quantitative Brackets)
-- ============================================================================

/--
  Pillar C2 QED Three-Channel Vacuum-Energy Density Ratios vs `rho_Lambda = (2.240120 meV)^4`.
  Certifies exact 4th-power integer lower bounds for all three QED g-2 channels:
    - `|delta a_e| <= 1e-12` (`E >= 3.3729 GeV`): `rho_SM / rho_Lambda > 5.1395e48`,
    - Fan '23 `|delta a_e| <= 1.3e-13` (`E >= 9.355 GeV`): `rho_SM / rho_Lambda > 3.041e50`,
    - `|delta a_mu| <= 1e-9` (`E >= 22.0541 GeV`): `rho_SM / rho_Lambda > 9.3944e51`.
-/
theorem case1_qed_three_channel_floors
    (E_Lambda_neV E_ae_eV5 E_fan23_eV6 E_amu_eV5 : Nat)
    (hL : E_Lambda_neV ≤ 2240120)
    (hae : 33729 ≤ E_ae_eV5)
    (hfan : 9355 ≤ E_fan23_eV6)
    (hamu : 220541 ≤ E_amu_eV5) :
    51395 * 10 ^ 44 * E_Lambda_neV ^ 4 < (E_ae_eV5 * 10 ^ 14) ^ 4 ∧
    3041 * 10 ^ 47 * E_Lambda_neV ^ 4 < (E_fan23_eV6 * 10 ^ 15) ^ 4 ∧
    93944 * 10 ^ 47 * E_Lambda_neV ^ 4 < (E_amu_eV5 * 10 ^ 14) ^ 4 := by
  have hL4 : E_Lambda_neV ^ 4 ≤ 2240120 ^ 4 := nat_pow_le_pow_left hL 4
  have hae4 : (33729 * 10 ^ 14) ^ 4 ≤ (E_ae_eV5 * 10 ^ 14) ^ 4 :=
    nat_pow_le_pow_left (Nat.mul_le_mul_right _ hae) 4
  have hfan4 : (9355 * 10 ^ 15) ^ 4 ≤ (E_fan23_eV6 * 10 ^ 15) ^ 4 :=
    nat_pow_le_pow_left (Nat.mul_le_mul_right _ hfan) 4
  have hamu4 : (220541 * 10 ^ 14) ^ 4 ≤ (E_amu_eV5 * 10 ^ 14) ^ 4 :=
    nat_pow_le_pow_left (Nat.mul_le_mul_right _ hamu) 4
  have c1 : 51395 * 10 ^ 44 * 2240120 ^ 4 < (33729 * 10 ^ 14) ^ 4 := by decide
  have c2 : 3041 * 10 ^ 47 * 2240120 ^ 4 < (9355 * 10 ^ 15) ^ 4 := by decide
  have c3 : 93944 * 10 ^ 47 * 2240120 ^ 4 < (220541 * 10 ^ 14) ^ 4 := by decide
  exact ⟨
    Nat.lt_of_le_of_lt (Nat.mul_le_mul_left _ hL4) (Nat.lt_of_lt_of_le c1 hae4),
    Nat.lt_of_le_of_lt (Nat.mul_le_mul_left _ hL4) (Nat.lt_of_lt_of_le c2 hfan4),
    Nat.lt_of_le_of_lt (Nat.mul_le_mul_left _ hL4) (Nat.lt_of_lt_of_le c3 hamu4)
  ⟩

/--
  Case 1 Algebraic Obstruction (Uncanceled QED Vacuum Energy + Non-Negative Graviton Sector).
  Typed over `Int` with EXPLICIT hypotheses `0 < rho_Lambda` and `0 <= rho_grav` (nothing baked
  into `Nat`) and threshold `51395 * 10^44` matching `case1_qed_three_channel_floors` directly.
-/
theorem case1_uncanceled_sm_obstruction
    (rho_Lambda rho_SM rho_grav : Int)
    (hL : 0 < rho_Lambda)
    (hgrav : 0 ≤ rho_grav)
    (hSM : 51395 * 10 ^ 44 * rho_Lambda ≤ rho_SM) :
    51395 * 10 ^ 44 * rho_Lambda ≤ rho_SM + rho_grav ∧
    rho_Lambda < rho_SM + rho_grav := by
  have h1 : 51395 * 10 ^ 44 * rho_Lambda ≤ rho_SM + rho_grav := by omega
  have hbig : (1 : Int) < 51395 * 10 ^ 44 := by decide
  have h2 : rho_Lambda < 51395 * 10 ^ 44 * rho_Lambda := by
    have hmul := Int.mul_lt_mul_of_pos_right hbig hL
    simpa [Int.one_mul] using hmul
  exact ⟨h1, Int.lt_of_lt_of_le h2 h1⟩

/--
  Algebraic Case 1 Composition Check (Eot-Wash Graviton-Only Window vs. Uncanceled QED).
  Note: This is an algebraic Case 1 composition check (Eot-Wash plate-matched force integrals
  are computed in Shard G2-A). For ANY pure-graviton vacuum energy `rho_grav` inside the
  compatible window `0 <= rho_grav <= rho_Lambda` (covering the plate-matched Eot-Wash
  graviton-only window `0.044--0.204 * rho_Lambda` and beyond), adding uncanceled Pillar C2
  QED `rho_SM >= 5.1395e48 * rho_Lambda` still forces `rho_SM + rho_grav >= 5.1395e48 * rho_Lambda`.
-/
theorem case1_eotwash_alone_insufficient
    (rho_Lambda rho_SM rho_grav : Int)
    (hL : 0 < rho_Lambda)
    (hgrav_lo : 0 ≤ rho_grav)
    (hgrav_hi : rho_grav ≤ rho_Lambda)
    (hSM : 51395 * 10 ^ 44 * rho_Lambda ≤ rho_SM) :
    rho_grav ≤ rho_Lambda ∧
    51395 * 10 ^ 44 * rho_Lambda ≤ rho_SM + rho_grav ∧
    rho_Lambda < rho_SM + rho_grav := by
  have hobs := case1_uncanceled_sm_obstruction rho_Lambda rho_SM rho_grav hL hgrav_lo hSM
  exact ⟨hgrav_hi, hobs.1, hobs.2⟩

/--
  Case 2A Unitary Exponent Maximization at `p = 1`.
  For any inverse density ratio `R >= 1`, well-defined unitary rational exponent
  `p = p_num / p_den` (`0 < p_num <= p_den`, hence `0 < p_den`), and `X = (H_eff * L_deg)^{-2}`
  satisfying `X^p >= R` (`R ^ p_den <= X ^ p_num`):
    1. `R ^ p_num <= R ^ p_den`, and
    2. `R <= X` (i.e., `L_deg(p) <= L_deg(1)` — `p = 1` maximizes the unitary screening range).
-/
theorem case2a_unitary_exponent_max_at_one
    (R X p_num p_den : Nat)
    (hR : 1 ≤ R)
    (hp_num : 0 < p_num)
    (hp_den : 0 < p_den)
    (hle : p_num ≤ p_den)
    (hdeg : R ^ p_den ≤ X ^ p_num) :
    R ^ p_num ≤ R ^ p_den ∧ R ≤ X := by
  have hpow : R ^ p_num ≤ R ^ p_den := nat_pow_le_pow_right hR hle
  have hRX : R ≤ X := by
    by_cases hX0 : X = 0
    · exfalso
      subst hX0
      have h0 : (0 : Nat) ^ p_num = 0 := Nat.zero_pow hp_num
      have hpos : 0 < R ^ p_den := Nat.pow_pos (by omega)
      omega
    · have hX1 : 1 ≤ X := by omega
      have hXp : X ^ p_num ≤ X ^ p_den := nat_pow_le_pow_right hX1 hle
      exact nat_le_of_pow_le_pow hp_den (Nat.le_trans hdeg hXp)
  exact ⟨hpow, hRX⟩

/--
  Physical Corollary: Lowering `p < 1` Strictly Shrinks Maximum Allowed `L_deg`.
  Writing `X = (H_eff * L_deg)^{-2}` and `R = rho_SM / rho_Lambda > 1`, any strictly
  sub-unitary exponent `0 < p_num < p_den` satisfying `X^{p_num} >= R^{p_den}` forces
  BOTH `1 < X ^ p_num` (non-degenerate suppression) AND `R < X` (strictly tighter ceiling
  on `L_deg` than at `p = 1`).
-/
theorem case2a_smaller_p_strictly_shrinks_Ldeg
    (X R p_num p_den : Nat)
    (hR : 1 < R)
    (hp_pos : 0 < p_num)
    (hp_lt : p_num < p_den)
    (hdeg : R ^ p_den ≤ X ^ p_num) :
    1 < X ^ p_num ∧ R < X := by
  have hRX : R < X := by
    by_cases h : R < X
    · exact h
    · exfalso
      have hXR : X ≤ R := Nat.le_of_not_lt h
      have h1 : X ^ p_num ≤ R ^ p_num := nat_pow_le_pow_left hXR p_num
      have h2 : R ^ p_num < R ^ p_den := nat_pow_lt_pow_right hR hp_lt
      omega
  have hXgt1 : 1 < X := Nat.lt_trans hR hRX
  have hXp : 1 < X ^ p_num := by
    have h1 := nat_pow_lt_pow_left hXgt1 hp_pos
    simpa [Nat.one_pow] using h1
  exact ⟨hXp, hRX⟩

/--
  Case 2A Contradiction — LVK GWTC-3 Graviton Mass Bound (`m_g <= 1.27e-23 eV`).
  With `M_Pl_red <= 2.436e27 eV` (`M_Pl_red_eV24 <= 2436`) and `m_g <= 1.27e-23 eV`
  (`m_g_em25 <= 127`), the exact `p = 1` unitary degravitation ceiling
  `3 * M_Pl_red^2 * m_g^2` (dropping the physically negligible `+rho_Lambda` term of
  relative size `< 10^-20`, and using the conservative `3.372 GeV <= 3.3729 GeV` floor)
  satisfies:
    1. `3 * M_Pl_red^2 * m_g^2 < (232 eV)^4` (exact bracket for `231.5 eV`), and
    2. `4.5e28 * (3 * M_Pl_red^2 * m_g^2) < (3.372 GeV)^4 <= rho_SM` (`> 4.5e28x` density gap).
-/
theorem case2a_lvk_gwtc3_contradiction
    (M_Pl_red_eV24 m_g_em25 rho_SM_eV4 : Nat)
    (hM : M_Pl_red_eV24 ≤ 2436)
    (hm : m_g_em25 ≤ 127)
    (hQED : (3372 * 10 ^ 6) ^ 4 ≤ rho_SM_eV4) :
    3 * (M_Pl_red_eV24 * m_g_em25) ^ 2 < 100 * 232 ^ 4 ∧
    45 * 10 ^ 27 * (3 * (M_Pl_red_eV24 * m_g_em25) ^ 2) < 100 * rho_SM_eV4 := by
  have hprod : M_Pl_red_eV24 * m_g_em25 ≤ 2436 * 127 := Nat.mul_le_mul hM hm
  have hsq : 3 * (M_Pl_red_eV24 * m_g_em25) ^ 2 ≤ 3 * (2436 * 127) ^ 2 :=
    Nat.mul_le_mul_left 3 (nat_pow_le_pow_left hprod 2)
  have hc1 : 3 * (2436 * 127) ^ 2 < 100 * 232 ^ 4 := by decide
  have hc2 : 45 * 10 ^ 27 * (3 * (2436 * 127) ^ 2) < 100 * (3372 * 10 ^ 6) ^ 4 := by decide
  constructor
  · exact Nat.lt_of_le_of_lt hsq hc1
  · have hleft : 45 * 10 ^ 27 * (3 * (M_Pl_red_eV24 * m_g_em25) ^ 2) ≤
                 45 * 10 ^ 27 * (3 * (2436 * 127) ^ 2) :=
      Nat.mul_le_mul_left _ hsq
    have hright : 100 * (3372 * 10 ^ 6) ^ 4 ≤ 100 * rho_SM_eV4 :=
      Nat.mul_le_mul_left 100 hQED
    exact Nat.lt_of_le_of_lt hleft (Nat.lt_of_lt_of_le hc2 hright)

/--
  Case 2A Contradiction — INPOP21a Solar-System Graviton Mass Bound (`m_g <= 1.01e-24 eV`).
  With `M_Pl_red_eV24 <= 2436` and `m_g_em26 <= 101`, the exact `p = 1` ceiling
  (dropping the negligible `+rho_Lambda` term of relative size `< 10^-18`) satisfies:
    1. `3 * M_Pl_red^2 * m_g^2 < (66 eV)^4` (exact bracket for `65.27 eV`), and
    2. `7.0e30 * (3 * M_Pl_red^2 * m_g^2) < (3.372 GeV)^4 <= rho_SM` (`> 7.0e30x` density gap).
-/
theorem case2a_inpop21a_contradiction
    (M_Pl_red_eV24 m_g_em26 rho_SM_eV4 : Nat)
    (hM : M_Pl_red_eV24 ≤ 2436)
    (hm : m_g_em26 ≤ 101)
    (hQED : (3372 * 10 ^ 6) ^ 4 ≤ rho_SM_eV4) :
    3 * (M_Pl_red_eV24 * m_g_em26) ^ 2 < 10000 * 66 ^ 4 ∧
    70 * 10 ^ 29 * (3 * (M_Pl_red_eV24 * m_g_em26) ^ 2) < 10000 * rho_SM_eV4 := by
  have hprod : M_Pl_red_eV24 * m_g_em26 ≤ 2436 * 101 := Nat.mul_le_mul hM hm
  have hsq : 3 * (M_Pl_red_eV24 * m_g_em26) ^ 2 ≤ 3 * (2436 * 101) ^ 2 :=
    Nat.mul_le_mul_left 3 (nat_pow_le_pow_left hprod 2)
  have hc1 : 3 * (2436 * 101) ^ 2 < 10000 * 66 ^ 4 := by decide
  have hc2 : 70 * 10 ^ 29 * (3 * (2436 * 101) ^ 2) < 10000 * (3372 * 10 ^ 6) ^ 4 := by decide
  constructor
  · exact Nat.lt_of_le_of_lt hsq hc1
  · have hleft : 70 * 10 ^ 29 * (3 * (M_Pl_red_eV24 * m_g_em26) ^ 2) ≤
                 70 * 10 ^ 29 * (3 * (2436 * 101) ^ 2) :=
      Nat.mul_le_mul_left _ hsq
    have hright : 10000 * (3372 * 10 ^ 6) ^ 4 ≤ 10000 * rho_SM_eV4 :=
      Nat.mul_le_mul_left 10000 hQED
    exact Nat.lt_of_le_of_lt hleft (Nat.lt_of_lt_of_le hc2 hright)

/--
  Case 2A Degravitation Length Collapse (Meter Bracket: `L_deg < 74 m`).
  From `3 * M_Pl_red^2 * (hbar_c / L_deg)^2 >= (3.372 GeV)^4` (dropping the negligible
  `-rho_Lambda` shift of relative size `< 2e-49`), with `M_Pl_red <= 2436 * 10^24 eV`
  and `hbar_c <= 1974 * 10^-10 eV*m`, `L_deg` MUST satisfy `L_deg < 74` meters.
-/
theorem case2a_degrav_length_collapse
    (M_Pl_red_eV24 hbar_c_em10 L_deg_m : Nat)
    (hM : M_Pl_red_eV24 ≤ 2436)
    (hhc : hbar_c_em10 ≤ 1974)
    (hdeg : 3372 ^ 4 * L_deg_m ^ 2 ≤ 3 * (M_Pl_red_eV24 * hbar_c_em10) ^ 2 * 10 ^ 4) :
    L_deg_m < 74 := by
  have hprod : M_Pl_red_eV24 * hbar_c_em10 ≤ 2436 * 1974 := Nat.mul_le_mul hM hhc
  have hbound : 3 * (M_Pl_red_eV24 * hbar_c_em10) ^ 2 * 10 ^ 4 ≤
                3 * (2436 * 1974) ^ 2 * 10 ^ 4 :=
    Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 3 (nat_pow_le_pow_left hprod 2))
  have hc : 3 * (2436 * 1974) ^ 2 * 10 ^ 4 < 3372 ^ 4 * 74 ^ 2 := by decide
  have hlt : 3372 ^ 4 * L_deg_m ^ 2 < 3372 ^ 4 * 74 ^ 2 :=
    Nat.lt_of_le_of_lt (Nat.le_trans hdeg hbound) hc
  have hsq : L_deg_m ^ 2 < 74 ^ 2 := Nat.lt_of_mul_lt_mul_left hlt
  exact nat_lt_of_pow_lt_pow hsq

/--
  Sharp Centimeter-Precision Degravitation Length Collapse (`L_deg < 73.17 m`).
  With `M_Pl_red <= 2435365 * 10^21 eV` (covering CODATA `G - 1 sigma`),
  `hbar_c <= 1973270 * 10^-13 eV*m`, and Pillar C2 QED `a_e` floor `33729 * 10^5 eV`
  (`3.3729 GeV`, dropping negligible `-rho_Lambda` of relative size `< 2e-49`),
  `3 * (M_Pl_red * hbar_c)^2 * 10^4 >= rho_SM * L_cm^2` forces `L_cm < 7317` (`73.17 m`).
-/
theorem case2a_degrav_length_collapse_cm
    (M_Pl_red_eV21 hbar_c_em13 L_deg_cm : Nat)
    (hM : M_Pl_red_eV21 ≤ 2435365)
    (hhc : hbar_c_em13 ≤ 1973270)
    (hdeg : 33729 ^ 4 * L_deg_cm ^ 2 ≤ 3 * (M_Pl_red_eV21 * hbar_c_em13) ^ 2) :
    L_deg_cm < 7317 := by
  have hprod : M_Pl_red_eV21 * hbar_c_em13 ≤ 2435365 * 1973270 := Nat.mul_le_mul hM hhc
  have hbound : 3 * (M_Pl_red_eV21 * hbar_c_em13) ^ 2 ≤ 3 * (2435365 * 1973270) ^ 2 :=
    Nat.mul_le_mul_left 3 (nat_pow_le_pow_left hprod 2)
  have hc : 3 * (2435365 * 1973270) ^ 2 < 33729 ^ 4 * 7317 ^ 2 := by decide
  have hlt : 33729 ^ 4 * L_deg_cm ^ 2 < 33729 ^ 4 * 7317 ^ 2 :=
    Nat.lt_of_le_of_lt (Nat.le_trans hdeg hbound) hc
  have hsq : L_deg_cm ^ 2 < 7317 ^ 2 := Nat.lt_of_mul_lt_mul_left hlt
  exact nat_lt_of_pow_lt_pow hsq

/--
  Muon `a_mu` Channel Degravitation Length Collapse (`L_deg < 1.72 m`).
  At Pillar C2 QED `a_mu` floor `22.0541 GeV` (`220541 * 10^5 eV`), `L_cm < 172` (`1.72 m`).
-/
theorem case2a_amu_degrav_length_collapse_cm
    (M_Pl_red_eV21 hbar_c_em13 L_deg_cm : Nat)
    (hM : M_Pl_red_eV21 ≤ 2435365)
    (hhc : hbar_c_em13 ≤ 1973270)
    (hdeg : 220541 ^ 4 * L_deg_cm ^ 2 ≤ 3 * (M_Pl_red_eV21 * hbar_c_em13) ^ 2) :
    L_deg_cm < 172 := by
  have hprod : M_Pl_red_eV21 * hbar_c_em13 ≤ 2435365 * 1973270 := Nat.mul_le_mul hM hhc
  have hbound : 3 * (M_Pl_red_eV21 * hbar_c_em13) ^ 2 ≤ 3 * (2435365 * 1973270) ^ 2 :=
    Nat.mul_le_mul_left 3 (nat_pow_le_pow_left hprod 2)
  have hc : 3 * (2435365 * 1973270) ^ 2 < 220541 ^ 4 * 172 ^ 2 := by decide
  have hlt : 220541 ^ 4 * L_deg_cm ^ 2 < 220541 ^ 4 * 172 ^ 2 :=
    Nat.lt_of_le_of_lt (Nat.le_trans hdeg hbound) hc
  have hsq : L_deg_cm ^ 2 < 172 ^ 2 := Nat.lt_of_mul_lt_mul_left hlt
  exact nat_lt_of_pow_lt_pow hsq

/--
  Universal Rational Vainshtein Geometric-Mean Collapse Theorem.
  For EVERY positive rational Vainshtein scaling power `q = a / b > 1` (`0 < b < a`, covering
  integer `Lambda_3` dRGT/DGP `q = 3` (`3/1`), `Lambda_5` `q = 5` (`5/1`), AND all fractional
  generalized DHK powers `q = 1 + 2p` such as `q = 5/2` and `q = 3/2`) and ALL `r_V, r_s, L_deg`,
  `r_V ^ a <= r_s ^ b * L_deg ^ (a - b)` implies `r_V <= max r_s L_deg`.
-/
theorem vainshtein_universal_geometric_mean_collapse
    (a b : Nat) (hb : 0 < b) (hba : b < a)
    (r_V r_s L_deg : Nat)
    (hV : r_V ^ a ≤ r_s ^ b * L_deg ^ (a - b)) :
    r_V ≤ max r_s L_deg := by
  let M := max r_s L_deg
  have hrs : r_s ≤ M := Nat.le_max_left r_s L_deg
  have hL : L_deg ≤ M := Nat.le_max_right r_s L_deg
  have hpow : r_s ^ b * L_deg ^ (a - b) ≤ M ^ a := by
    calc r_s ^ b * L_deg ^ (a - b)
        ≤ M ^ b * M ^ (a - b) :=
          Nat.mul_le_mul (nat_pow_le_pow_left hrs b) (nat_pow_le_pow_left hL (a - b))
      _ = M ^ (b + (a - b)) := (Nat.pow_add M b (a - b)).symm
      _ = M ^ a := by rw [Nat.add_sub_cancel' (Nat.le_of_lt hba)]
  have hle : r_V ^ a ≤ M ^ a := Nat.le_trans hV hpow
  have ha : 0 < a := Nat.lt_trans hb hba
  exact nat_le_of_pow_le_pow ha hle

/--
  Earth and Sun Vainshtein Collapse Corollaries (All Rational `q = a/b > 1` + Exact `q = 3`).
  At `L_deg <= 74 m` (and sharp `L_deg_cm <= 7317`, i.e., `73.17 m`):
    1. Earth (ALL positive rationals `q = a/b > 1`): `r_V <= 74 m < 6_371_000 m = R_Earth`.
    2. Earth (`q = 3`, `r_s = 9 mm`, `L_deg <= 74 m`): `r_V < 4 m`.
    3. Sun (ALL positive rationals `q = a/b > 1`, `r_s <= 2_954 m`): `r_V <= 2_954 m < R_Sun < 1 AU`.
    4. Sun (`q = 3`, `r_s <= 2_954 m`, `L_deg_cm <= 7317`, i.e., `73.17 m`): `r_V < 252 m`.
-/
theorem vainshtein_earth_sun_collapse_corollaries
    (a b : Nat) (hb : 0 < b) (hba : b < a)
    (r_V_earth r_s_earth r_V_sun r_s_sun L_deg_m : Nat)
    (hL : L_deg_m ≤ 74)
    (hE_rs : r_s_earth ≤ 1)
    (hE_v : r_V_earth ^ a ≤ r_s_earth ^ b * L_deg_m ^ (a - b))
    (hS_rs : r_s_sun ≤ 2954)
    (hS_v : r_V_sun ^ a ≤ r_s_sun ^ b * L_deg_m ^ (a - b))
    (r_V_earth_q3 r_V_sun_q3 L_deg_cm : Nat)
    (hL_cm : L_deg_cm ≤ 7317)
    (hE_q3 : 1000 * r_V_earth_q3 ^ 3 ≤ 9 * L_deg_m ^ 2)
    (hS_q3 : 10000 * r_V_sun_q3 ^ 3 ≤ 2954 * L_deg_cm ^ 2) :
    r_V_earth < 6371000 ∧
    r_V_earth_q3 < 4 ∧
    r_V_sun < 696000000 ∧
    r_V_sun < 149597870700 ∧
    r_V_sun_q3 < 252 := by
  have hE_max : r_V_earth ≤ max r_s_earth L_deg_m :=
    vainshtein_universal_geometric_mean_collapse a b hb hba r_V_earth r_s_earth L_deg_m hE_v
  have hS_max : r_V_sun ≤ max r_s_sun L_deg_m :=
    vainshtein_universal_geometric_mean_collapse a b hb hba r_V_sun r_s_sun L_deg_m hS_v
  have hE_q3_lt : r_V_earth_q3 < 4 := by
    have h1 : 9 * L_deg_m ^ 2 ≤ 9 * 74 ^ 2 :=
      Nat.mul_le_mul_left 9 (nat_pow_le_pow_left hL 2)
    have h2 : 9 * 74 ^ 2 < 1000 * 4 ^ 3 := by decide
    have h3 : 1000 * r_V_earth_q3 ^ 3 < 1000 * 4 ^ 3 :=
      Nat.lt_of_le_of_lt (Nat.le_trans hE_q3 h1) h2
    exact nat_lt_of_pow_lt_pow (Nat.lt_of_mul_lt_mul_left h3)
  have hS_q3_lt : r_V_sun_q3 < 252 := by
    have h1 : 2954 * L_deg_cm ^ 2 ≤ 2954 * 7317 ^ 2 :=
      Nat.mul_le_mul_left 2954 (nat_pow_le_pow_left hL_cm 2)
    have h2 : 2954 * 7317 ^ 2 < 10000 * 252 ^ 3 := by decide
    have h3 : 10000 * r_V_sun_q3 ^ 3 < 10000 * 252 ^ 3 :=
      Nat.lt_of_le_of_lt (Nat.le_trans hS_q3 h1) h2
    exact nat_lt_of_pow_lt_pow (Nat.lt_of_mul_lt_mul_left h3)
  refine ⟨by omega, hE_q3_lt, by omega, by omega, hS_q3_lt⟩

/--
  Case 2B Obstruction — MICROSCOPE Weak Equivalence Principle (Touboul et al. 2022).
  Scope (`P0-1` Precision Boundary): This theorem bounds **connected `q != 0` matter radiative
  self-energy decoupling** (`G_rad_matter != G_bare`, specifically nuclear Uehling QED vacuum
  polarization in PtRh10 vs Ti6Al4V test masses). It does NOT bound pure disconnected `w = -1`
  vacuum bubbles (`G_vac != G_matter`), which yield exact `eta = 0` by von Laue's theorem.

  With 95% CL Eotvos parameter `|eta| <= 6.882e-15 <= 689 / 10^17` and PtRh10 vs Ti6Al4V
  Uehling QED vacuum-polarization fractional mass difference `Delta_f = 7.728e-6 >= 772 / 10^8`,
  ANY radiative-self-energy gravitational coupling shift `dG_num / dG_den` satisfying
  `dG_num * Delta_f_num * 10^9 <= dG_den * eta_num`
  MUST satisfy `10^9 * dG_num < dG_den` (`|delta G_Ueh / G_N| < 10^-9`).
-/
theorem case2b_microscope_wep_obstruction
    (dG_num dG_den eta_num Delta_f_num : Nat)
    (hden : 0 < dG_den)
    (heta : eta_num ≤ 689)
    (hDf : 772 ≤ Delta_f_num)
    (hwep : dG_num * Delta_f_num * 10 ^ 9 ≤ dG_den * eta_num) :
    10 ^ 9 * dG_num < dG_den := by
  have hL : 772 * (10 ^ 9 * dG_num) ≤ dG_num * Delta_f_num * 10 ^ 9 := by
    have heq : 772 * (10 ^ 9 * dG_num) = dG_num * 772 * 10 ^ 9 := by
      rw [Nat.mul_comm (10 ^ 9) dG_num, ← Nat.mul_assoc, Nat.mul_comm 772 dG_num]
    rw [heq]
    exact Nat.mul_le_mul_right (10 ^ 9) (Nat.mul_le_mul_left dG_num hDf)
  have hR : dG_den * eta_num < 772 * dG_den := by
    have h1 : dG_den * eta_num ≤ dG_den * 689 := Nat.mul_le_mul_left dG_den heta
    have h2 : dG_den * 689 < dG_den * 772 := Nat.mul_lt_mul_of_pos_left (by decide) hden
    have h3 : dG_den * 772 = 772 * dG_den := Nat.mul_comm _ _
    omega
  have hlt : 772 * (10 ^ 9 * dG_num) < 772 * dG_den :=
    Nat.lt_of_le_of_lt (Nat.le_trans hL hwep) hR
  exact Nat.lt_of_mul_lt_mul_left hlt

/--
  Minimal Algebraic Consistency Check: Global `k = 0` Decoupling / Bare `Lambda_0` Window.
  Note: This is a minimal algebraic consistency check showing why excluding global `k = 0`
  sequestering or bare-`Lambda_0` cancellation is load-bearing for the local `k > 0`
  filter hypotheses of Section 2 (full field-theoretic sequestering dynamics are discussed
  in Shard G2-B).
  Concretely, the piecewise effective Newton coupling `G_eff(k2) := if k2 = 0 then 0 else G_N`
  (`G_N > 0`) decouples zero-momentum vacuum energy (`G_eff 0 * rho_SM = 0`) while keeping all
  finite-momentum (`k2 > 0`) gravitational propagation equal to `G_N`, and an additive global
  offset `Lambda_0 = rho_Lambda - rho_SM` cancels `rho_SM` to `rho_Lambda`.
-/
theorem surviving_window_global_sequestering_witness
    (G_N rho_SM rho_Lambda : Int)
    (hGN : 0 < G_N) :
    let G_eff : Int → Int := fun k2 => if k2 = 0 then 0 else G_N
    G_eff 0 * rho_SM = 0 ∧
    (∀ k2 : Int, 0 < k2 → G_eff k2 = G_N ∧ 0 < G_eff k2) ∧
    ∃ Lambda_0 : Int, rho_SM + Lambda_0 = rho_Lambda := by
  intro G_eff
  refine ⟨by simp [G_eff], ?_, ⟨rho_Lambda - rho_SM, by omega⟩⟩
  intro k2 hk2
  have hne : k2 ≠ 0 := by omega
  simp [G_eff, hne, hGN]


-- ============================================================================
-- Section 4: Unified Section-3 Quantitative Synthesis Theorem
-- ============================================================================

/--
  Goal G2 Quantitative Synthesis (`g2_dual_nogo_master`).
  Honest Scope: Synthesizes the Section-3 quantitative obstructions into a single unified
  statement sharing ONE reduced Planck mass (`M_Pl_eV21 <= 2435365`), ONE dark-energy scale
  (`0 < E_Lambda_neV <= 2240120`), and ONE Pillar C2 QED `a_e` scale (`E_ae_eV5 >= 33729`),
  chaining directly through:
    - `case1_qed_three_channel_floors` -> `case1_uncanceled_sm_obstruction` (`51395 * 10^44`),
    - `case2a_unitary_exponent_max_at_one` (arbitrary unitary `0 < p_num <= p_den`),
    - `case2a_lvk_gwtc3_contradiction` (`> 4.5e28x` density gap),
    - `case2a_inpop21a_contradiction` (`> 7.0e30x` density gap),
    - `case2a_degrav_length_collapse_cm` (`L_deg < 73.17 m`) ->
      rational `vainshtein_universal_geometric_mean_collapse` (ALL `q = a/b > 1`),
    - `case2b_microscope_wep_obstruction` (`|delta G_Ueh / G_N| < 10^-9` on connected
      `q != 0` matter radiative self-energies).
  (Sections 1 and 2 provide the independent discrete structural Neyman-Pearson and
  Kallen-Lehmann theorems.)
-/
theorem g2_dual_nogo_master
    -- Unified physical energy scales (Pillar C2 QED & Planck/hbar_c)
    (E_Lambda_neV E_ae_eV5 E_fan23_eV6 E_amu_eV5 : Nat)
    (hL_pos : 0 < E_Lambda_neV)
    (hL_hi : E_Lambda_neV ≤ 2240120)
    (hae : 33729 ≤ E_ae_eV5)
    (hfan : 9355 ≤ E_fan23_eV6)
    (hamu : 220541 ≤ E_amu_eV5)
    (rho_grav_scaled : Int)
    (hgrav : 0 ≤ rho_grav_scaled)
    -- Unified Planck mass & graviton mass bounds
    (M_Pl_eV21 hbar_c_em13 m_lvk_em25 m_inpop_em26 L_deg_cm : Nat)
    (hM21 : M_Pl_eV21 ≤ 2435365)
    (hhc13 : hbar_c_em13 ≤ 1973270)
    (hlvk : m_lvk_em25 ≤ 127)
    (hinpop : m_inpop_em26 ≤ 101)
    (hdeg_cm : E_ae_eV5 ^ 4 * L_deg_cm ^ 2 ≤ 3 * (M_Pl_eV21 * hbar_c_em13) ^ 2)
    -- Unitary degravitation exponent `p = p_num / p_den <= 1`
    (R_deg X_deg p_num p_den : Nat)
    (hR_deg : 1 ≤ R_deg)
    (hp_num : 0 < p_num)
    (hp_den : 0 < p_den)
    (hp_le : p_num ≤ p_den)
    (hdeg_exp : R_deg ^ p_den ≤ X_deg ^ p_num)
    -- Rational Vainshtein exponent `q = a / b > 1` for the Sun
    (a b r_V_sun r_s_sun : Nat)
    (hb : 0 < b)
    (hba : b < a)
    (hS_rs : r_s_sun ≤ 2954)
    (hS_v : r_V_sun ^ a ≤ r_s_sun ^ b * (L_deg_cm / 100 + 1) ^ (a - b))
    -- MICROSCOPE WEP bound on connected `q != 0` Uehling radiative self-energy
    (dG_num dG_den eta_num Delta_f_num : Nat)
    (hden : 0 < dG_den)
    (heta : eta_num ≤ 689)
    (hDf : 772 ≤ Delta_f_num)
    (hwep : dG_num * Delta_f_num * 10 ^ 9 ≤ dG_den * eta_num) :
    let rho_Lambda_int : Int := ((E_Lambda_neV ^ 4 : Nat) : Int)
    let rho_SM_int : Int := (((E_ae_eV5 * 10 ^ 14) ^ 4 : Nat) : Int)
    let M_Pl_eV24_ceil : Nat := M_Pl_eV21 / 1000 + 1
    let rho_SM_eV4 : Nat := (E_ae_eV5 * 10 ^ 5) ^ 4
    -- Case 1: Directly chained QED floor -> uncanceled overshoot (> 5.1395e48x)
    (51395 * 10 ^ 44 * rho_Lambda_int ≤ rho_SM_int + rho_grav_scaled ∧
     rho_Lambda_int < rho_SM_int + rho_grav_scaled) ∧
    -- Case 2A (Unitary exponent optimality at `p = 1`)
    (R_deg ^ p_num ≤ R_deg ^ p_den ∧ R_deg ≤ X_deg) ∧
    -- Case 2A (LVK GWTC-3): > 4.5e28x density gap using unified `M_Pl` & `rho_SM`
    45 * 10 ^ 27 * (3 * (M_Pl_eV24_ceil * m_lvk_em25) ^ 2) < 100 * rho_SM_eV4 ∧
    -- Case 2A (INPOP21a): > 7.0e30x density gap using unified `M_Pl` & `rho_SM`
    70 * 10 ^ 29 * (3 * (M_Pl_eV24_ceil * m_inpop_em26) ^ 2) < 10000 * rho_SM_eV4 ∧
    -- Case 2A (Sharp `L_deg < 73.17 m` & all-rational `q = a/b > 1` Vainshtein collapse)
    L_deg_cm < 7317 ∧
    r_V_sun < 696000000 ∧
    -- Case 2B (MICROSCOPE WEP on connected `q != 0` matter Uehling self-energy)
    10 ^ 9 * dG_num < dG_den := by
  intro rho_Lambda_int rho_SM_int M_Pl_eV24_ceil rho_SM_eV4
  -- 1. Chain `case1_qed_three_channel_floors` directly into `case1_uncanceled_sm_obstruction`
  have hqed_ch := case1_qed_three_channel_floors
    E_Lambda_neV E_ae_eV5 E_fan23_eV6 E_amu_eV5 hL_hi hae hfan hamu
  have hL_int_pos : 0 < rho_Lambda_int :=
    Int.natCast_pos.mpr (Nat.pow_pos hL_pos)
  have hSM_int_ge : 51395 * 10 ^ 44 * rho_Lambda_int ≤ rho_SM_int := by
    have hnat : 51395 * 10 ^ 44 * E_Lambda_neV ^ 4 ≤ (E_ae_eV5 * 10 ^ 14) ^ 4 :=
      Nat.le_of_lt hqed_ch.1
    have hcast : ((51395 * 10 ^ 44 * E_Lambda_neV ^ 4 : Nat) : Int) ≤
                 (((E_ae_eV5 * 10 ^ 14) ^ 4 : Nat) : Int) :=
      Int.ofNat_le.mpr hnat
    simpa [rho_Lambda_int, rho_SM_int, Int.natCast_mul] using hcast
  have h1 := case1_uncanceled_sm_obstruction rho_Lambda_int rho_SM_int rho_grav_scaled
    hL_int_pos hgrav hSM_int_ge
  -- 2. Chain `case2a_unitary_exponent_max_at_one`
  have h2 := case2a_unitary_exponent_max_at_one R_deg X_deg p_num p_den
    hR_deg hp_num hp_den hp_le hdeg_exp
  -- 3. Derive unified `M_Pl_eV24_ceil <= 2436` and `(3372 * 10^6)^4 <= rho_SM_eV4`
  have hM24 : M_Pl_eV24_ceil ≤ 2436 := by
    have hdiv : M_Pl_eV21 / 1000 ≤ 2435 := Nat.le_trans (Nat.div_le_div_right hM21) (by decide)
    exact Nat.add_le_add_right hdiv 1
  have hQED_eV4 : (3372 * 10 ^ 6) ^ 4 ≤ rho_SM_eV4 := by
    have hbase : 3372 * 10 ^ 6 ≤ E_ae_eV5 * 10 ^ 5 :=
      Nat.le_trans (by decide : 3372 * 10 ^ 6 ≤ 33729 * 10 ^ 5)
        (Nat.mul_le_mul_right (10 ^ 5) hae)
    exact nat_pow_le_pow_left hbase 4
  have h3 := (case2a_lvk_gwtc3_contradiction M_Pl_eV24_ceil m_lvk_em25 rho_SM_eV4
    hM24 hlvk hQED_eV4).2
  have h4 := (case2a_inpop21a_contradiction M_Pl_eV24_ceil m_inpop_em26 rho_SM_eV4
    hM24 hinpop hQED_eV4).2
  -- 4. Chain `E_ae_eV5 >= 33729` -> `case2a_degrav_length_collapse_cm` -> rational Vainshtein
  have hdeg_cm_33729 : 33729 ^ 4 * L_deg_cm ^ 2 ≤ 3 * (M_Pl_eV21 * hbar_c_em13) ^ 2 :=
    Nat.le_trans (Nat.mul_le_mul_right _ (nat_pow_le_pow_left hae 4)) hdeg_cm
  have h5 := case2a_degrav_length_collapse_cm M_Pl_eV21 hbar_c_em13 L_deg_cm
    hM21 hhc13 hdeg_cm_33729
  have h6_max := vainshtein_universal_geometric_mean_collapse
    a b hb hba r_V_sun r_s_sun (L_deg_cm / 100 + 1) hS_v
  have h6 : r_V_sun < 696000000 := by
    have hL_m : L_deg_cm / 100 + 1 ≤ 74 := by
      have hdiv : L_deg_cm / 100 ≤ 73 :=
        Nat.le_trans (Nat.div_le_div_right (Nat.le_of_lt_succ (Nat.lt_succ_of_lt h5))) (by decide)
      exact Nat.add_le_add_right hdiv 1
    have hmax_le : max r_s_sun (L_deg_cm / 100 + 1) ≤ 2954 :=
      Nat.max_le.mpr ⟨hS_rs, Nat.le_trans hL_m (by decide)⟩
    exact Nat.lt_of_le_of_lt (Nat.le_trans h6_max hmax_le) (by decide)
  -- 5. Chain `case2b_microscope_wep_obstruction`
  have h7 := case2b_microscope_wep_obstruction dG_num dG_den eta_num Delta_f_num
    hden heta hDf hwep
  exact ⟨h1, h2, h3, h4, h5, h6, h7⟩

end G2_Dual_NoGo

-- ============================================================================
-- Axiom Audit (Every Main Theorem Must Depend ONLY on Standard Lean Axioms)
-- ============================================================================

#print axioms G2_Dual_NoGo.neyman_pearson_sharp_cutoff_optimal
#print axioms G2_Dual_NoGo.neyman_pearson_strict_swap_improvement
#print axioms G2_Dual_NoGo.neyman_pearson_fails_without_nonnegativity
#print axioms G2_Dual_NoGo.kallen_lehmann_ir_floor
#print axioms G2_Dual_NoGo.kallen_lehmann_blocks_superunitary_p
#print axioms G2_Dual_NoGo.kallen_lehmann_ghost_cancels_ir_floor
#print axioms G2_Dual_NoGo.case1_qed_three_channel_floors
#print axioms G2_Dual_NoGo.case1_uncanceled_sm_obstruction
#print axioms G2_Dual_NoGo.case1_eotwash_alone_insufficient
#print axioms G2_Dual_NoGo.case2a_unitary_exponent_max_at_one
#print axioms G2_Dual_NoGo.case2a_smaller_p_strictly_shrinks_Ldeg
#print axioms G2_Dual_NoGo.case2a_lvk_gwtc3_contradiction
#print axioms G2_Dual_NoGo.case2a_inpop21a_contradiction
#print axioms G2_Dual_NoGo.case2a_degrav_length_collapse
#print axioms G2_Dual_NoGo.case2a_degrav_length_collapse_cm
#print axioms G2_Dual_NoGo.case2a_amu_degrav_length_collapse_cm
#print axioms G2_Dual_NoGo.vainshtein_universal_geometric_mean_collapse
#print axioms G2_Dual_NoGo.vainshtein_earth_sun_collapse_corollaries
#print axioms G2_Dual_NoGo.case2b_microscope_wep_obstruction
#print axioms G2_Dual_NoGo.surviving_window_global_sequestering_witness
#print axioms G2_Dual_NoGo.g2_dual_nogo_master
