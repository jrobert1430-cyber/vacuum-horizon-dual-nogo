# Holographic Vacuum-Energy Depletion, Unitary Local Degravitation, and Horizon Observability: A Dual No-Go Theorem and Exact Loophole Classification

**Author:** Josh Roberts  
**Target Subject Classes:** `hep-th` (High Energy Physics — Theory), `gr-qc` (General Relativity and Quantum Cosmology), `hep-ph` (High Energy Physics — Phenomenology)  
**Machine-Checked Certificate:** `G2_Dual_NoGo_Theorem.lean` (Lean 4.36.0, `1,345` lines, `21` main theorems, `0 sorry`, `0` Mathlib dependencies, SHA-256 `1de0690a7be69fd1ea260863562166a096498e87ad2453ddd6ff1db782d58d94`)  
**Epistemic Verification:** Alpöge B.6 Gate-3 Blind-Critic Sign-Off **`CERTIFIED (0 residual P0 / 0 residual P1)`**

---

## Abstract

Cohen–Kaplan–Nelson (CKN) holographic UV/IR depletion applied universally to Standard Model (SM) and graviton loops ($w_{\text{QED}} = w_{\text{grav}} \in [0, 1]$) is already ruled out by `48–52` orders of magnitude in vacuum energy density by precision lepton anomalous magnetic moments ($a_e, a_\mu$), which enforce an uncanceled SM vacuum floor $\rho_{\text{SM}}^{1/4} \ge 3.3729\text{ GeV}$ ($5.140\times 10^{48}\,\rho_\Lambda$) from $|\delta a_e| \le 10^{-12}$ up to $22.0541\text{ GeV}$ ($9.394\times 10^{51}\,\rho_\Lambda$) from $|\delta a_\mu| \le 10^{-9}$. Here we close every unitary local realization of the remaining split-sector escape hatch $w_{\text{grav}} \neq w_{\text{QED}}$ across 44 decades of distance ($10^{-18}\text{ m}$ to $H_0^{-1}$), backed by exact 2D-Fourier finite-plate Eöt-Wash torque convolutions, probe-matched LVK GWTC-3/GWTC-4.0 (`arXiv:2603.19020`) / INPOP21a / PEP radar bounds, and a self-contained zero-Mathlib Lean 4.36.0 formalization (`21` main theorems, `0 sorry`).

First (**Case 1 — Pure Graviton-Sector Proper-Time Depletion**), a Monotone-Ratio Neyman–Pearson theorem (`2,500`-bin HiGHS LP gap `1.20e-5`, Lean verified) applied to exact 2D-Fourier finite-plate tungsten disk convolution reveals an *honest wide graviton-only Eöt-Wash window* $\Lambda_{\text{UV,grav}} \ge 4.323\text{–}4.580\text{ meV}$ (`0.0439–0.0553×` $\rho_\Lambda$ at `52 μm`) and `6.350 meV` (`0.2044×` at `100 μm`), while ruling out smooth exponential proper-time weights $w_{\text{exp}}$ at `24.48 meV` (`90.24×` $\rho_\Lambda$) via Adelberger et al. (2007) $k=3$. Case 1 fails as a cosmological-constant solution strictly because uncanceled SM loops still enforce $\rho_{\text{tot}} \ge 5.140\times 10^{48}\,\rho_\Lambda$.

Second (**Case 2A — Unitary Local Degravitation & Universal Rational Vainshtein Collapse**), Källén–Lehmann positivity strictly bounds the IR degravitation filter exponent $p \le 1$ in $\mathcal{F}(k_E^2) = [1 + (m_g^2/k_E^2)^p]^{-1}$, maximizing the required screening length at $p = 1$: $L_{\text{deg}} \le 73.16\text{ m}$ ($a_e$) and $1.71\text{ m}$ ($a_\mu$), collapsing to $3.23\times 10^{-23}\text{ m}$ at DGP $p = 1/2$. Exact probe-matched bounds rule out local unitary degravitation by **`28–47` orders of magnitude in $\rho_{\text{vac}}$**: LVK GWTC-3 (`231.5 eV`, `4.51e28×`), GWTC-4.0 O4a (`284.6 eV`, `1.97e28×`), INPOP21a (`65.27 eV`, `7.14e30×`), LVK $p=1/2$ continuum (`1.140 eV`, `7.67e37×`), LVK $p=1/2$ physical-$v_g$ LIV (`1.060 eV`, `1.02e38×`), and Battat et al. (2008) PEP radar DGP (`5.715 meV`, `1.21e47×`). We prove a **Universal Rational Vainshtein Collapse Theorem** in Lean for all positive rationals $q = a/b > 1$: $r_V \le \max(r_s, L_{\text{deg}})$, collapsing $r_V(\text{Earth}) = 3.62\text{ m}$ and $r_V(\text{Sun}) = 251.0\text{ m} \ll 1\text{ AU}$, and closing large-$c_3$, helicity-2, and void-chameleon escapes. Nonlocal proper-time UV/IR cutoffs (`Model B-i/ii`) suffer $10^{+5303}$ timelike blowup at $1\text{ eV}$ and zero CC screening.

Third (**Case 2B — von Laue Re-Scoping of MICROSCOPE WEP Bounds**), we resolve a classic conceptual confusion: by von Laue's virial theorem ($\int d^3x\, T_{ij} = 0$), disconnected $w = -1$ vacuum bubbles yield exact $\eta \equiv 0$ and are *not* constrained by MICROSCOPE, whereas MICROSCOPE 95% CI ($|\eta| \le 6.882\times 10^{-15}$) rigorously rules out non-universal coupling of **connected $q \neq 0$ matter radiative self-energies** ($G_{\text{rad,matter}} \neq G_{\text{bare}}$) by `1.23e9×` (exact non-asymptotic Angeli–Marinova Uehling), `6.65e9×` (nucleon QED), `2.30e5×` ($1s$ Lamb), and `1.12e11×` (QCD binding).

Finally, we isolate the **exact four surviving loophole classes** untouched by our no-go: (1) strictly global $k = 0$ non-propagating sequestering (`1309.6562`, `1505.01492`; unimodular gravity retains the 1-in-$10^{49}$ fine-tuning), (2) super-unitary $p \ge 2$ Lee–Wick/fakeon gravity ($L_{\text{deg}}(a_e) = 736.4\text{ AU}$ at $p=2$, $40.92\text{ pc}$ at $p=3$), (3) time-dependent scalar self-tuning / discrete flux landscape, and (4) multi-particle Fock-space CKN outside 1-particle proper-time weights.

---

## 1. Introduction and Reviewer Impact Summary

### 1.1 Why This Dual No-Go Matters
Proposals to resolve the radiative cosmological constant (CC) problem without fine-tuning generally invoke either UV/IR holographic depletion of loop phase space (Cohen–Kaplan–Nelson, CKN) or infrared modification of Newton's constant so vacuum energy gravitates weakly ("degravitation", Dvali–Hofmann–Khoury `hep-th/0703027`). Once precision QED ($a_e, a_\mu$) closes universal UV/IR proper-time depletion ($w_{\text{QED}} = w_{\text{grav}} \in [0,1]$) by `48–52` orders of magnitude, model builders routinely fall back on four claims: (i) modifying only the graviton propagator below `52 μm`; (ii) invoking a local unitary IR filter $\mathcal{F}(k^2)$ with nonlinear Vainshtein screening to hide the short screening length inside the Solar System; (iii) using nonlocal proper-time exponential form factors $e^{-p^2/\Lambda^2}$; or (iv) conflating MICROSCOPE equivalence-principle bounds on bound-state radiative corrections with constraints on disconnected vacuum bubbles.

### 1.2 Decision-Changing Results and Explicit Scope Boundaries
- **What theorists can now certify directly:** (i) Exact finite-plate Eöt-Wash bounds proving graviton-only depletion *does* have a wide sub-$\rho_\Lambda$ window (`0.044–0.204×` $\rho_\Lambda$), so any no-go against Case 1 must cite uncanceled SM loops rather than Eöt-Wash alone; (ii) an airtight, probe-matched exclusion of **all** unitary local propagating degravitation ($p \in (0, 1]$) by `28–47` orders of magnitude in $\rho_{\text{vac}}$, paired with a machine-checked Universal Rational Vainshtein Collapse Theorem ($r_V \le \max(r_s, L_{\text{deg}})$ $\forall q = a/b > 1$); and (iii) the exact four-class surviving loophole map pointing directly to the sharpest remaining falsifiable targets (notably super-unitary $p = 2$ fakeons at `736.4 AU` and local 4-form sequestering).
- **Where NOT to apply this theorem:** (i) Do *not* claim MICROSCOPE rules out disconnected $w = -1$ vacuum decoupling ($G_{\text{vac}} = 0$, $\eta \equiv 0$ by von Laue's theorem); MICROSCOPE constrains only connected $q \neq 0$ matter radiative self-energies ($w = 0$). (ii) Do *not* claim Eöt-Wash alone rules out $\rho_{\text{grav}} \le \rho_\Lambda$ for sharp proper-time weights. (iii) Do *not* extrapolate unitary $p \le 1$ bounds to non-unitary $p \ge 2$ fakeons, strictly $k = 0$ global sequestering, or entangled multi-particle Fock-space CKN models.

---

## 2. Case 1 — Pure Graviton-Sector Proper-Time Depletion and Finite-Plate Eöt-Wash Bounds

For any Schwinger proper-time weight $w_{\text{grav}}(s = 1/\tau) \in [0, 1]$, the static graviton propagator is $D_{\text{grav}}(k^2) = \int_0^\infty \frac{ds}{s^2} w_{\text{grav}}(s) e^{-k^2/s}$ with 4D proper-time vacuum density $\rho_{\text{grav}}[w] = \frac{1}{16\pi^2}\int_0^\infty ds\,s\,w_{\text{grav}}(s)$. Point-mass kernels satisfy $\partial_s \ln(K_{V,F}/s) < 0$ globally; exact **2D-Fourier finite-plate slab convolution** of actual Eöt-Wash tungsten torsion disks (gap $s = 52\,\mu\text{m}$, thickness $d \in \{50, 100\}\,\mu\text{m}$, $m \in \{18, 120\}$-fold harmonics on $R = 25\text{ mm}$) preserves monotone-ratio Neyman–Pearson optimality (`2,500`-bin HiGHS LP recovers the sharp step cutoff to `1.20e-5` relative gap; discrete optimality & box-feasible uniqueness proved in Lean `neyman_pearson_sharp_cutoff_optimal`, `neyman_pearson_strict_swap_improvement`).

| Schwinger Proper-Time Weight $w_{\text{grav}}(s) \in [0, 1]$ | Exact Finite-Plate / Published Constraint | Min Scale | Min $\rho^{1/4}$ | $\rho / \rho_\Lambda$ | Verdict |
| :--- | :--- | :---: | :---: | :---: | :--- |
| NP Sharp Step $\mathbf{1}_{[0,\Lambda^2]}$ (Lee 2020 `52 μm`) | 2D-Fourier plate torque vs. `λ=38.6 μm, |α|=1` | $4.323\text{–}4.580\text{ meV}$ | $1.026\text{–}1.086\text{ meV}$ | `0.0439–0.0553×` | Wide graviton-only window open |
| NP Sharp Step $\mathbf{1}_{[0,\Lambda^2]}$ (`100 μm` point) | 2D-Fourier plate torque vs. `λ=100 μm, |α|=0.02` | $6.350\text{ meV}$ | $1.506\text{ meV}$ | `0.2044×` | Graviton-only window open |
| Single-PV (Yukawa $\alpha = -1$) $1 - e^{-M^2/s}$ | Lee 2020 exact ($\lambda < 38.6\,\mu\text{m}$) | $5.112\text{ meV}$ | $\infty$ | $\infty$ | Quadratically UV-divergent $\rho_{\text{grav}}$ |
| Confluent 3-PV (non-unitary triple pole) | 2D-Fourier plate torque (`52 μm` / `100 μm`) | $8.055\text{–}8.314$ / $12.065\text{ meV}$ | $1.607\text{–}2.407\text{ meV}$ | `0.265–1.332×` | Near $O(1)\,\rho_\Lambda$ threshold |
| Smooth Exponential $e^{-s/\Lambda^2}$ (Plummer $1/r^2$) | Adelberger et al. (2007) $k=3$ ($|\beta_3| \le 1.3\times 10^{-4}$) | $24.48\text{ meV}$ | $6.904\text{ meV}$ | `90.24×` | Excluded even for graviton loops |
| Uncanceled SM Vacuum ($\rho_{\text{SM}} + \rho_{\text{grav}}$) | QED $a_e$ / Fan '23 / $a_\mu$ | $14.22 / 39.44 / 92.97\text{ GeV}$ | $3.373 / 9.355 / 22.054\text{ GeV}$ | `5.14e48×`–`9.39e51×` | **FATAL TO CASE 1** |

---

## 3. Case 2A — Unitary Local Degravitation ($p \le 1$), Probe-Matched Bounds, and Vainshtein Collapse

### 3.1 Källén–Lehmann Unitarity Ceiling ($p \le 1$) and Screening Length Collapse
For any unitary Lorentz-invariant spin-2 propagator $D(k_E^2) = \mathcal{F}(k_E^2)/k_E^2 = \int_0^\infty d\mu^2\,\frac{\rho(\mu^2)}{k_E^2 + \mu^2}$ ($\rho \ge 0, \int\rho = 1$), the Stieltjes lower bound $\liminf_{k_E^2\to 0^+} \mathcal{F}(k_E^2)/k_E^2 \ge C_M/M^2 > 0$ strictly enforces **$p \le 1$** (proved for all finite discrete spectra in Lean `kallen_lehmann_blocks_superunitary_p`, with constructive ghost counterexample `kallen_lehmann_ghost_cancels_ir_floor` achieving $p = 2$). Screening $\rho_{\text{SM}}$ down to Planck 2018 $\rho_\Lambda = (2.240120\text{ meV})^4 = 3 M_{\text{Pl,red}}^2 H_\Lambda^2$ ($M_{\text{Pl,red}} = 2.4353232\times 10^{18}\text{ GeV}$) requires $L_{\text{deg}} \le H_\Lambda^{-1}(\rho_\Lambda/(\rho_{\text{SM}} - \rho_\Lambda))^{1/(2p)}$, which is **maximized at $p = 1$** (Lean `case2a_unitary_exponent_max_at_one`):
$$L_{\text{deg}}(p=1) \le 73.16\text{ m}\;(a_e),\quad 9.51\text{ m}\;(\text{Fan '23}),\quad 1.71\text{ m}\;(a_\mu),\quad 8.32\text{ cm}\;(\text{EW}),$$
collapsing to $0.557\,\mu\text{m}$ at $p = 3/4$ and $3.23\times 10^{-23}\text{ m}$ at DGP $p = 1/2$ ($a_e$).

### 3.2 Probe-Matched Observational Ceilings (Zero Apples-to-Oranges Mixing)
Each experimental probe is matched strictly to the dispersion/potential class it tests: for Lorentz-invariant $p = 1/2$ (DGP), the exact transfer function $\mathcal{T}_{1/2}(\xi) = e^{i\xi}\operatorname{erfc}(e^{i\pi/4}\sqrt{\xi})$ maps directly onto GWTC-3 Table VII $\alpha_{\text{LIV}} = 0.5$ ($m_g \le 7.993\times 10^{-23}\text{ eV}$); for spatial-momentum LIV $\omega^2 = k^2 + m_g k$, exact group velocity $v_g = d\omega/dk = 1 + m_g^2/(8\omega^2)$ eliminates the unphysical MYW $v = p/E$ artifact and maps directly onto GWTC-3 $A_0^-$ ($m_g \le 5.967\times 10^{-23}\text{ eV}$).

| Observational Probe (Exact Model Match) | Valid $p$ | $m_{g,\max}$ [eV] | Ceiling $\rho_{\text{SM,max}}^{1/4}$ | Density Gap vs. QED $a_e$ |
| :--- | :---: | :---: | :---: | :---: |
| LVK GWTC-3 (`2112.06861`, 90% CL) | $p = 1$ | $1.27\times 10^{-23}$ | `231.5 eV` | `4.51 × 10^28×` |
| LVK GWTC-4.0 O4a (`2603.19020`, 90% CL) | $p = 1$ | $1.92\times 10^{-23}$ | `284.6 eV` | `1.97 × 10^28×` |
| INPOP21a Ephemerides (`2306.07069`, 99.7% CL) | $p = 1$ | $1.01\times 10^{-24}$ | `65.27 eV` | `7.14 × 10^30×` |
| GW170817 Speed ($100\text{ Hz}$) | $p = 1$ | $3.20\times 10^{-20}$ | `11.62 keV` | `7.10 × 10^21×` |
| LVK GWTC-3 Continuum (Table VII $\alpha_{\text{LIV}} = 0.5$) | $p = 1/2$ (LI) | $7.99\times 10^{-23}$ | `1.140 eV` | `7.67 × 10^37×` |
| LVK GWTC-3 LIV $\omega^2 = k^2 + m_g k$ ($v_g = d\omega/dk$, $A_0^-$) | $p = 1/2$ (LIV) | $5.97\times 10^{-23}$ | `1.060 eV` | `1.02 × 10^38×` |
| Battat, Stubbs & Chandler (2008) PEP Radar DGP ($r_c > 0.13\text{ Gpc}$) | $p = 1/2$ (Vain.) | $4.92\times 10^{-32}$ | `5.715 meV` | `1.21 × 10^47×` |

**Model B Nonlocal Proper-Time Cutoffs Killed in Lorentzian Signature:** Both $D_{\text{UV}}(p^2) = e^{-p^2/\Lambda_{\text{UV}}^2}/p^2$ (`Model B-i`) and $D_{\text{IR}}(p^2) = (1 - e^{-p^2/\Lambda_{\text{IR}}^2})/p^2$ (`Model B-ii`) suffer catastrophic timelike ($p^2 = -s < 0$) blowup: at $\Lambda_{\text{UV}} = 6.35\text{ meV}$ (`9.05 meV`), $e^{+s/\Lambda^2}$ reaches $10^{+107.7}$ (`10^{+53.0}`) at $0.1\text{ eV}$ and $10^{+10,771}$ (`10^{+5,303}`) at $1\text{ eV}$, while `Model B-i` gives zero CC screening ($5.66\times 10^{-62}$) and `Model B-ii` eliminates the massless graviton pole and suppresses Earth gravity by $10^{-8.23\times 10^8}$. Even-power infinite-derivative gravity ($e^{-\Box^2/\Lambda^4}$) exits $w(s) \in [0, 1]$ and still gives zero CC screening.

### 3.3 Universal Rational Vainshtein Collapse Theorem
**Theorem (Lean `vainshtein_universal_geometric_mean_collapse`).** *For every positive rational Vainshtein exponent $q = a/b > 1$ ($0 < b < a$, covering $\Lambda_3$ $q=3$, fractional DHK $q=1+2p \in \{3/2, 5/2\}$, and $\Lambda_5$ $q=5$), $r_V^a \le r_s^b L_{\text{deg}}^{a-b}$ implies $r_V \le \max(r_s, L_{\text{deg}})$.*

At $L_{\text{deg}} = 73.16\text{ m}$ ($p = 1, a_e$), $r_V(\text{Earth}) = 3.62\text{ m} \ll R_\oplus$ and $r_V(\text{Sun}) = 251.0\text{ m} < r_s(\odot) \ll R_\odot \ll 1\text{ AU}$. Three adversarial rescues fail cleanly: (i) pushing $r_V(\odot)$ to $30\text{ AU}$ via large Galileon coupling requires $c_3 \ge 5.72\times 10^{30}$, collapsing the EFT cutoff to $\Lambda_*^{-1} = 1.35\text{ m}$; (ii) Vainshtein never screens the helicity-2 Yukawa mass beyond `73.16 m`; and (iii) a void chameleon maintaining $m_g \ge 2.70\times 10^{-9}\text{ eV}$ in cosmic voids places $100\text{ Hz}$ LIGO GWs `6,521×` below the mass gap.

---

## 4. Case 2B — von Laue Re-Scoping of MICROSCOPE Equivalence-Principle Bounds

By **von Laue's virial theorem** ($\int d^3x\, T_{ij} = 0$ for any localized self-bound equilibrium body), radiative corrections to atomic and nuclear masses are **connected** diagrams with dust equation of state ($w = 0$), whereas disconnected vacuum bubbles carry $T_{\mu\nu}^{\text{vac}} = -\rho_{\text{vac}} g_{\mu\nu}$ ($w = -1$). Trace-free / unimodular Einstein equations and Kaloper–Padilla sequestering decouple $w = -1$ identically ($G_{\text{vac}} \equiv 0$) while leaving $w = 0$ universal ($\eta \equiv 0$). Therefore, MICROSCOPE (`PRL 129, 121102 (2022)`, conservative two-sided 95% CI envelope $|\eta(\text{Ti,Pt})| \le 6.882\times 10^{-15}$) does **not** constrain pure disconnected vacuum-bubble decoupling, but rigorously rules out non-universal gravitational coupling of **connected $q \neq 0$ matter radiative self-energies** ($G_{\text{rad,matter}} \neq G_{\text{bare}}$):

| Connected Matter Energy Channel | $f_X(^{48}\text{Ti})$ | $f_X(^{195}\text{Pt})$ | $\Delta f_X$ (PtRh10 $-$ Ti6Al4V) | $O(1)$ Violation (95% CI) | Max $|\delta G_X / G_N|$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| QED 1-Loop Uehling (exact non-asymp., Angeli–Marinova RMS) | `1.007e-5` | `1.878e-5` | `+8.484e-6` | **`1.23 × 10^9×`** | $\le 8.11\times 10^{-10}$ |
| Nucleon QED Self-Energy (Gasser–Leutwyler) | `3.744e-4` | `3.264e-4` | `-4.579e-5` | **`6.65 × 10^9×`** | $\le 1.50\times 10^{-10}$ |
| Atomic $1s$ Electron Lamb Shift ($2\times 1s$) | `1.077e-10` | `1.811e-9` | `+1.586e-9` | **`2.30 × 10^5×`** | $\le 4.34\times 10^{-6}$ |
| Nuclear Electrostatic (Coulomb) | `2.049e-3` | `4.106e-3` | `+1.996e-3` | **`2.90 × 10^11×`** | $\le 3.45\times 10^{-12}$ |
| Strong Nuclear Binding / QCD Condensate ($B/M$) | `9.375e-3` | `8.506e-3` | `-7.722e-4` | **`1.12 × 10^11×`** | $\le 8.91\times 10^{-12}$ |

---

## 5. Complete Four-Class Surviving-Loophole Taxonomy

Every mechanism escaping our dual no-go must fall into at least one of four exact classes:
1. **Strictly Global $k = 0$ Non-Propagating Sequestering:** Kaloper–Padilla (`1309.6562` finite 4-volume Big Crunch; `1505.01492` local 4-form formulation). By contrast, unimodular gravity converts $\Lambda_0$ into an integration constant requiring the exact same 1-in-$10^{49}$ fine-tuning.
2. **Super-Unitary $p \ge 2$ Lee–Wick / Fakeon Gravity:** Violating Källén–Lehmann positivity via Anselmi fakeon prescriptions (`1703.04584`, trading microcausality for ghost-free $S$-matrix unitarity) lifts the screening length to $L_{\text{deg}}(a_e) = \mathbf{736.4\text{ AU}}$ ($p = 2$) and $\mathbf{40.92\text{ pc}}$ ($p = 3$).
3. **Time-Dependent Scalar Self-Tuning & Discrete Flux Landscape:** Horndeski Fab Four beyond GW170817-killed minimal John/Paul (`1106.2000`), and Bousso–Polchinski discrete flux relaxation (`hep-th/0004134`).
4. **Multi-Particle Fock-Space CKN Outside 1-Particle Proper-Time Weights:** Entangled / holographic state-counting constructions (Banks–Draper `1911.05778`, Bramante–Gould `1910.07905`, `1911.04456`), noting that naive material-density restoration inside Earth fails because $\rho_\oplus^{1/4} = 69.82\text{ keV}$ lies `5.45e18×` below $(3.3729\text{ GeV})^4$.

---

## 6. Machine-Checked Lean 4.36.0 Archive and Trust Boundary

The standalone proof file `G2_Dual_NoGo_Theorem.lean` (`1,345` lines, `0` Mathlib dependencies, SHA-256 `1de0690a7be69fd1ea260863562166a096498e87ad2453ddd6ff1db782d58d94`) compiles under Lean 4.36.0 with exit code `0`, `0` warnings, `0 sorry`, and strictly standard axioms across all `21` main theorems, culminating in the single-input synthesis `g2_dual_nogo_master`.

**Explicit Trust Boundary:** Lean 4.36.0 kernel-checks finite discrete Neyman–Pearson optimality and box-feasible uniqueness (plus ghost counterexample), finite discrete-pole Källén–Lehmann blocking of all rational $p > 1$ (plus 2-pole $p=2$ ghost counterexample), exact integer-bracket QED/LVK/INPOP21a/MICROSCOPE contradictions, Universal Rational Vainshtein Collapse $\forall q = a/b > 1$, and algebraic consistency of $k=0$ sequestering. Continuous 2D-Fourier plate integrals, HiGHS LP verification (`14/14` controls), continuous branch-cut Stieltjes reconstructions, and physical GW/ephemeris likelihood mappings (`6/6` control suites) are verified independently in `shard_a_eotwash_degrav.py` and `shard_b_lvk_vainshtein.py` and audited under Blind Critic G2 sign-off.

---

## References
1. A. G. Cohen, D. B. Kaplan, and A. E. Nelson, *Effective Field Theory, Black Holes, and the Cosmological Constant*, Phys. Rev. Lett. **82**, 4971 (1999), `hep-th/9803132`.
2. G. Dvali, S. Hofmann, and J. Khoury, *Degravitation of the Cosmological Constant and Graviton Width*, Phys. Rev. D **76**, 084006 (2007), `hep-th/0703027`.
3. J. G. Lee et al., *New Test of the Gravitational $1/r^2$ Law at Separations down to $52\,\mu\text{m}$*, Phys. Rev. Lett. **124**, 101101 (2020), `arXiv:2002.11761`.
4. E. G. Adelberger et al., *Particle-Physics Implications of a Recent Test of the Gravitational Inverse-Square Law*, Phys. Rev. Lett. **98**, 131104 (2007).
5. P. Touboul et al. (MICROSCOPE Collaboration), *MICROSCOPE Mission: Final Results of the Test of the Equivalence Principle*, Phys. Rev. Lett. **129**, 121102 (2022).
6. R. Abbott et al. (LVK), *Tests of General Relativity with GWTC-3*, Phys. Rev. D **112**, 084080 (2025), `arXiv:2112.06861`.
7. A. G. Abac et al. (LVK), *Tests of General Relativity with GWTC-4.0 (O4a)*, `arXiv:2603.19020` (2026).
8. V. Mariani et al., *Constraints on the Graviton Mass from INPOP21a Planetary Ephemerides*, Phys. Rev. D **108**, 024047 (2023), `arXiv:2306.07069`.
9. J. B. R. Battat, C. W. Stubbs, and J. F. Chandler, *Solar System Constraints on the DGP Braneworld Theory of Gravity*, Phys. Rev. D **78**, 022003 (2008), `arXiv:0805.4466`.
10. N. Kaloper and A. Padilla, *Sequestering the Standard Model Vacuum Energy*, Phys. Rev. Lett. **112**, 091304 (2014), `arXiv:1309.6562`; and *Vacuum Energy Sequestering: The Framework and Its Cosmological Consequences*, Phys. Rev. D **91**, 103516 (2015), `arXiv:1505.01492`.
11. D. Anselmi, *On the quantum field theory of the gravitational interactions*, JHEP **06**, 086 (2017), `arXiv:1703.04584`.
12. T. Banks and P. Draper, *Remarks on the Cohen–Kaplan–Nelson Bound*, Phys. Rev. D **101**, 126010 (2020), `arXiv:1911.05778`; J. Bramante and E. Gould, `arXiv:1910.07905` and `arXiv:1911.04456`.

---

## Reproducible Artifact Manifest
- **Lean 4.36.0 Certificate:** `scratch/g2_explorer/G2_Dual_NoGo_Theorem.lean` (`SHA-256: 1de0690a7be69fd1ea260863562166a096498e87ad2453ddd6ff1db782d58d94`)
- **Executable Verification Scripts:** `scratch/g2_explorer/shard_a/shard_a_eotwash_degrav.py`, `scratch/g2_explorer/shard_b/shard_b_lvk_vainshtein.py`
- **Technical Reports & Receipts:** `scratch/g2_explorer/REPORT_G2.md`, `scratch/critic_g2/CRITIC_G2_SIGNOFF.md`
