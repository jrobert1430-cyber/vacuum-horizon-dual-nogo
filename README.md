# Holographic Vacuum-Energy Depletion, Unitary Local Degravitation, and Horizon Observability: A Dual No-Go Theorem and Exact Loophole Classification (`DOI-66`)

**Author:** Josh Roberts  
**Date:** 2026-12-10  
**License:** Dual `Apache-2.0` (code, verification scripts, Lean 4 proofs) + `CC-BY-4.0` (manuscript & audit prose)

Standalone manuscript, first-principles Python/SciPy/mpmath verification suite, Blind-Critic certification, and zero-Mathlib **Lean 4.36.0** formal proof archive establishing a unified dual no-go theorem over split-sector holographic vacuum-energy depletion ($w_{\mathrm{grav}} \neq w_{\mathrm{QED}}$) and unitary local infrared degravitation across 44 decades of distance, together with an exact four-class classification of surviving loopholes.

---

## Why This Matters (Plain-English Intuition — Register A)

Once precision QED ($a_e, a_\mu$) closes universal Schwinger proper-time holographic depletion by `48–52` orders of magnitude, proposals to rescue vacuum-energy suppression routinely invoke one of three escapes:

1. **Graviton-only UV depletion (Case 1):** Suppress only graviton loops at sub-millimeter scales. We show that **Eöt-Wash alone does NOT close this**: an exact 2D-Fourier finite-plate convolution preserves Neyman–Pearson sharp-cutoff optimality and leaves an open sub-$\rho_\Lambda$ graviton-only window (`4.323–4.580 meV` at `52 μm`, `6.350 meV` at `100 μm`; while smooth exponential depletion $w_{\mathrm{exp}}$ is killed at `24.48 meV` / `90.24×`). Case 1 fails fatally strictly because uncanceled Standard Model loops still force $\rho_{\mathrm{tot}} \ge 5.140\times 10^{48}\,\rho_\Lambda$ ($a_e$).
2. **Unitary local IR degravitation + Vainshtein screening (Case 2A):** Filter out long-wavelength vacuum energy via a modified graviton propagator $\mathcal{F}(k^2)$ and hide fifth forces using nonlinear Vainshtein screening. Källén–Lehmann unitarity forces exponent $p \le 1$, which bounds the degravitation length to $L_{\mathrm{deg}} \le 73.16\text{ m}$ ($a_e$), colliding with probe-matched observational ceilings by `28–47` orders of magnitude (LVK GWTC-3 `231.5 eV`, GWTC-4.0 O4a `284.6 eV`, INPOP21a `65.27 eV`, Battat PEP radar DGP `5.715 meV`). Moreover, our **Universal Rational Vainshtein Collapse** theorem proves that for *every* rational exponent $q = a/b > 1$, Vainshtein screening collapses to $r_V(\oplus) = 3.62\text{ m}$ and $r_V(\odot) = 251.0\text{ m}$ rather than shielding the Solar System.
3. **Vacuum-energy decoupling vs. MICROSCOPE (Case 2B):** We correct a widespread error: by von Laue's theorem ($\int d^3x\,T_{ij} = 0$), disconnected $w = -1$ vacuum bubbles yield $\eta \equiv 0$ identically and are **not** constrained by MICROSCOPE. Instead, MICROSCOPE rigorously constrains non-universal gravitational coupling of connected ($q \neq 0$) matter radiative self-energies by `2.30e5×` to `1.12e11×` (Uehling vacuum polarization, nucleon QED, $1s$ Lamb shift, QCD binding).

---

## Verified Specification & Surviving Loophole Classes (Register B)

- **Lean 4.36.0 Kernel Archive:** [`G2_Dual_NoGo_Theorem.lean`](G2_Dual_NoGo_Theorem.lean) (`1,345` LOC, `21/21` main theorems, `0 sorry`, `0` warnings, `0` Mathlib dependencies, standard axioms only, SHA-256 `1de0690a7be69fd1ea260863562166a096498e87ad2453ddd6ff1db782d58d94`). Proves discrete Neyman–Pearson sharp-cutoff optimality + ghost counterexample, finite-pole Källén–Lehmann blocking of all rational $p > 1$ + explicit $p = 2$ ghost witness, Universal Rational Vainshtein Collapse $\forall q = a/b > 1$, and the unified single-input `g2_dual_nogo_master`.
- **Independent Python Verification (`verify/`):**
  - `shard_a_eotwash_degrav.py`: Exact 2D-Fourier finite-plate Eöt-Wash convolution (`14/14` controls, `2,500`-bin HiGHS LP optimality gap `1.20e-5`), Adelberger 2007 $k=3$ bound, Källén–Lehmann degravitation limits, and non-asymptotic Angeli–Marinova MICROSCOPE Uehling/Lamb/QCD bounds.
  - `shard_b_lvk_vainshtein.py`: Probe-matched LVK GWTC-3 / GWTC-4.0 O4a (`arXiv:2603.19020`) / INPOP21a / PEP radar DGP exclusions, physical-$v_g$ LIV bounds, adversarial large-$c_3$ / chameleon / nonlocal timelike-blowup closures (`6/6` controls).
- **Exact Four Surviving Loophole Classes (Explicit Scope Boundaries):**
  1. Strictly global $k = 0$ non-propagating sequestering (Kaloper–Padilla; unimodular gravity retains the 1-in-$10^{49}$ fine-tuning).
  2. Super-unitary $p \ge 2$ Lee–Wick / fakeon gravity ($L_{\mathrm{deg}}(a_e) = 736.4\text{ AU}$ at $p = 2$, $40.92\text{ pc}$ at $p = 3$).
  3. Time-dependent scalar self-tuning beyond GW170817-excluded minimal Fab Four, and discrete flux landscapes.
  4. Multi-particle Fock-space Cohen–Kaplan–Nelson bounds outside single-particle Schwinger proper-time weights.

---

## Repository Layout

- `G2_Dual_NoGo_Theorem.lean` — Zero-Mathlib Lean 4.36.0 master no-go theorem archive (`21/21` theorems).
- `lean-toolchain`, `lakefile.toml` — Pinned Lean `v4.36.0` toolchain and Lake build descriptor.
- `paper/main.tex`, `paper/references.bib`, `paper/main.pdf`, `paper/paper.md` — Publication manuscript and compiled PDF.
- `verify/` — Standalone Python/SciPy/mpmath verification scripts, regenerated JSON outputs, and `verification_receipt.json`.
- `audit/CRITIC_G2_SIGNOFF.md`, `audit/REPORT_G2.md` — Blind-Critic sign-off (`CERTIFIED`, `0 P0 / 0 P1`) and technical dossier.
- `CITATION.cff`, `LICENSE` — Citation metadata and dual Apache-2.0 / CC-BY-4.0 license.

---

## Reproducing All Verification Checks

### 1. Lean 4.36.0 Kernel Verification (`0 sorry`, `0` warnings)

```bash
lean G2_Dual_NoGo_Theorem.lean
```

### 2. Independent Python Verification (`14/14` + `6/6` controls)

```bash
python3 verify/shard_a_eotwash_degrav.py
python3 verify/shard_b_lvk_vainshtein.py
```

### 3. LaTeX Manuscript Build

```bash
cd paper && pdflatex -interaction=nonstopmode main.tex && pdflatex -interaction=nonstopmode main.tex
```
