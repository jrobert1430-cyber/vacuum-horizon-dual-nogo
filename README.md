# Holographic Vacuum-Energy Depletion, Unitary Local Degravitation, and Horizon Observability: A Dual No-Go Theorem and Exact Loophole Classification (`DOI-66`)

[![DOI](https://zenodo.org/badge/github/1491756325.svg)](https://doi.org/10.5281/zenodo.25069395)

**Provenance:** Autonomous AI Research Agents (Heuristic Guidance & Curation: Josh Roberts — no human authorship of derivations, proofs, code, or prose; not yet human peer-reviewed)  
**Zenodo Archive:** Concept DOI [`10.5281/zenodo.25069395`](https://doi.org/10.5281/zenodo.25069395) · `v1.0.1` DOI [`10.5281/zenodo.25069396`](https://zenodo.org/records/25069396)  
**Date:** 2026-12-10  
**License:** Dual `Apache-2.0` (code, verification scripts, Lean 4 proofs) + `CC-BY-4.0` (manuscript & audit prose)

Complete, self-contained **19-page** journal-ready LaTeX manuscript (`paper/main.pdf`, 3 publication-grade vector PDF figures, 56 live-verified BibTeX references), first-principles Python/SciPy/mpmath verification suite, Blind-Critic certification, and zero-Mathlib **Lean 4.36.0** formal proof archive establishing a unified dual no-go theorem over split-sector holographic vacuum-energy depletion ($w_{\mathrm{grav}} \neq w_{\mathrm{QED}}$) and unitary local infrared degravitation across 44 decades of distance ($10^{-18}\,\mathrm{m}$ to $H_0^{-1}$), together with an exact four-class classification of surviving loopholes.

---

## Physical Summary

Once precision QED ($a_e, a_\mu$) closes universal Schwinger proper-time holographic depletion by `48–52` orders of magnitude, proposals to rescue vacuum-energy suppression routinely invoke one of three escapes:

1. **Graviton-only UV depletion (Case 1):** Suppress only graviton loops at sub-millimeter scales. We show that **Eöt-Wash alone does NOT close this**: an exact 2D-Fourier finite-plate convolution preserves Neyman–Pearson sharp-cutoff optimality and leaves an open sub-$\rho_\Lambda$ graviton-only window (`4.323–4.580 meV` / `0.044–0.055×` $\rho_\Lambda$ at `52 μm`, `6.350 meV` / `0.204×` at `100 μm`; while smooth exponential depletion $w_{\mathrm{exp}}$ is ruled out at `24.48 meV` / `90.24×` by Adelberger et al. 2007 $k=3$). Case 1 fails fatally strictly because uncanceled Standard Model loops still force $\rho_{\mathrm{tot}} \ge 5.140\times 10^{48}\,\rho_\Lambda$ ($a_e$).
2. **Unitary local IR degravitation + Vainshtein screening (Case 2A):** Filter out long-wavelength vacuum energy via a modified graviton propagator $\mathcal{F}(k_E^2) = [1 + (m_g^2/k_E^2)^p]^{-1}$ and hide fifth forces using nonlinear Vainshtein screening. Källén–Lehmann spectral positivity forces exponent $p \le 1$, which bounds the degravitation length to $L_{\mathrm{deg}} \le 73.16\,\mathrm{m}$ ($a_e$), colliding with probe-matched observational ceilings by `28–47` orders of magnitude in $\rho_{\mathrm{vac}}$ (LVK GWTC-3 `231.5 eV`, GWTC-4.0 O4a `284.6 eV`, INPOP21a `65.27 eV`, LVK $p=1/2$ continuum `1.140 eV` & LIV `1.060 eV`, Battat PEP radar DGP `5.715 meV`). Moreover, our **Universal Rational Vainshtein Collapse** theorem proves that for *every* rational exponent $q = a/b > 1$, Vainshtein screening collapses to $r_V \le \max(r_s, L_{\mathrm{deg}})$ ($r_V(\oplus) = 3.62\,\mathrm{m}$, $r_V(\odot) = 251.0\,\mathrm{m} \ll 1\,\mathrm{AU}$).
3. **Vacuum-energy decoupling vs. MICROSCOPE (Case 2B):** We correct a widespread conflation: by von Laue's virial theorem ($\int d^3x\,T_{ij} = 0$), disconnected $w = -1$ vacuum bubbles yield $\eta \equiv 0$ identically and are **not** constrained by MICROSCOPE. Instead, MICROSCOPE rigorously constrains non-universal gravitational coupling of connected ($q \neq 0$) matter radiative self-energies by `2.30e5×` to `2.90e11×` (exact Angeli–Marinova Uehling vacuum polarization `1.23e9×`, nucleon QED `6.65e9×`, $1s$ Lamb shift `2.30e5×`, QCD binding `1.12e11×`).

---

## Verified Specification & Surviving Loophole Classes

- **Lean 4.36.0 Kernel Archive:** [`G2_Dual_NoGo_Theorem.lean`](G2_Dual_NoGo_Theorem.lean) (`1,345` LOC, `21/21` main theorems, `0 sorry`, `0` warnings, `0` Mathlib dependencies, standard axioms only, SHA-256 `1de0690a7be69fd1ea260863562166a096498e87ad2453ddd6ff1db782d58d94`). Proves discrete Neyman–Pearson sharp-cutoff optimality + box-feasible uniqueness + ghost counterexample, finite-pole Källén–Lehmann blocking of all rational $p > 1$ + explicit $p = 2$ ghost witness, Universal Rational Vainshtein Collapse $\forall q = a/b > 1$, and the unified single-input `g2_dual_nogo_master`.
- **Independent Python Verification (`verify/`):**
  - `verify/shard_a_eotwash_degrav.py` (`14/14` controls, `max_rel_err = 2.560e-16`): Exact 2D-Fourier finite-plate Eöt-Wash convolution (`2,500`-bin HiGHS LP optimality gap `1.20e-5`), Adelberger 2007 $k=3$ bound, Källén–Lehmann degravitation limits, and exact non-asymptotic Angeli–Marinova MICROSCOPE Uehling/Lamb/QCD bounds.
  - `verify/shard_b_lvk_vainshtein.py` (`6/6` control suites, `mpmath.dps = 50`, `ALL_CONTROLS_PASSED = True`): Probe-matched LVK GWTC-3 / GWTC-4.0 O4a (`arXiv:2603.19020`) / INPOP21a / PEP radar DGP exclusions, physical-$v_g$ LIV bounds, adversarial large-$c_3$ / chameleon / nonlocal timelike-blowup closures.
- **Publication Manuscript, Figures, & Live Bibliography Audit (`paper/`, `audit/`):**
  - `paper/main.tex` → `paper/main.pdf` (`19` pages, `0` errors, `0` undefined citations/references, `9` tables, `3` vector PDF figures, full derivations, Lean trust boundary, Methodology & Provenance Disclosure, and Appendices A & B).
  - `paper/make_figures.py` → `paper/figures/fig1_44decade_exclusion_map.pdf`, `paper/figures/fig2_eotwash_neyman_pearson.pdf`, `paper/figures/fig3_vainshtein_and_microscope.pdf`.
  - `paper/references.bib` (`56` live-verified entries against arXiv API & CrossRef REST API) + [`audit/CITATION_AUDIT.md`](audit/CITATION_AUDIT.md) (documenting all `6` mismatches caught and fixed from the original bibliography).
- **Exact Four Surviving Loophole Classes (Explicit Scope Boundaries):**
  1. Strictly global $k = 0$ non-propagating sequestering (Kaloper–Padilla `1309.6562`, `1406.0711`, `1505.01492`; unimodular gravity retains the 1-in-$10^{49}$ fine-tuning).
  2. Super-unitary $p \ge 2$ Lee–Wick / fakeon gravity (Anselmi `1703.04584`, `1704.07728`, `1801.00915`, `1806.03605`; $L_{\mathrm{deg}}(a_e) = 736.4\,\mathrm{AU}$ at $p = 2$, $40.92\,\mathrm{pc}$ at $p = 3$).
  3. Time-dependent scalar self-tuning beyond GW170817-excluded minimal Fab Four (`1106.2000`), and discrete flux landscapes (`hep-th/0004134`).
  4. Multi-particle Fock-space Cohen–Kaplan–Nelson bounds outside single-particle Schwinger proper-time weights (`1911.05778`, `2107.03530`, `1910.07905`, `1911.04456`; noting Earth density $\rho_\oplus^{1/4} = 69.82\,\mathrm{keV}$ kills naive material-matter restoration).

---

## Repository Layout

- `Makefile` — One-command verification and build (`make all`, `verify-lean`, `verify-py`, `figures`, `paper`, `clean`).
- `G2_Dual_NoGo_Theorem.lean` — Zero-Mathlib Lean 4.36.0 master no-go theorem archive (`21/21` theorems).
- `lean-toolchain`, `lakefile.toml` — Pinned Lean `v4.36.0` toolchain and Lake build descriptor.
- `paper/main.tex`, `paper/references.bib`, `paper/main.pdf`, `paper/make_figures.py`, `paper/figures/*.pdf` — Journal-ready manuscript, vector figures, and live-verified bibliography (audited in [`audit/CITATION_AUDIT.md`](audit/CITATION_AUDIT.md)).
- `verify/` — Standalone Python/SciPy/mpmath verification scripts, regenerated JSON outputs, and `verification_receipt.json`.
- `audit/CRITIC_G2_SIGNOFF.md`, `audit/REPORT_G2.md`, `audit/CITATION_AUDIT.md` — Blind-Critic sign-off (`CERTIFIED`, `0 P0 / 0 P1`), technical dossier, and live citation audit.
- `CITATION.cff`, `LICENSE` — Citation metadata and dual Apache-2.0 / CC-BY-4.0 license.

---

## One-Command Reproduction

Run the entire end-to-end verification and manuscript pipeline (Lean kernel proof check, both Python/SciPy/mpmath verification shards, vector figure generation, and full `pdflatex` + `bibtex` manuscript build):

```bash
make all
```

Or run individual stages:

```bash
make verify-lean   # Lean 4.36.0 kernel check (exit 0, 0 sorry, 0 warnings)
make verify-py     # 14/14 Shard A + 6/6 Shard B numerical controls via uv
make figures       # Generate 3 vector PDF figures in paper/figures/
make paper         # Compile 18-page paper/main.pdf with BibTeX
make clean         # Remove LaTeX auxiliary intermediates
```
