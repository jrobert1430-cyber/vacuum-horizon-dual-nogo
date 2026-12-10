#!/usr/bin/env python3
"""
Shard G2-A (Post-Critic Hotpatched):
- Exact 2D-Fourier Finite-Plate Periodic-Attractor Eot-Wash Torque Convolution
  + Adelberger et al. (2007) PRL 98, 131104 k=3 Power-Law Bound
- Schwinger Proper-Time Graviton Mode Depletion w_grav(s = 1/tau) in [0, 1]
  + HiGHS LP Verification of Monotone-Ratio Neyman-Pearson Optimality
- Linear / Proper-Time / Kallen-Lehmann Degravitation (DHK hep-th/0703027 & ADDG)
- MICROSCOPE WEP Bounds on Connected q != 0 Matter Radiative Self-Energies
  (Explicitly Separated from von Laue w = -1 Disconnected Vacuum Bubbles)

Part of Goal G2 (Holographic Vacuum-Energy & Horizon-Observability Dual No-Go Theorem)
under the Alpoge B.6 Epistemic Contract.

Self-contained verification script using numpy, scipy, and mpmath (< 5s runtime).
Outputs: shard_a_results.json in the same directory.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, linprog
from scipy.special import erfc, k1, sici
from scipy.stats import norm

MP_DPS = 25
mp.mp.dps = MP_DPS  # 25 decimal digits for fast, exact analytical control checks

# =============================================================================
# 1. Exact Physical Constants (CODATA 2018 / Planck 2018) & Pillar C2 Anchors
# =============================================================================
HBAR_C_EV_M = 1.973269804e-7          # eV * m  (= 197.3269804 MeV * fm)
HBAR_C_GEV_M = 1.973269804e-16        # GeV * m
HBAR_C_MEV_UM = 197.3269804           # meV * um
HBAR_EV_S = 6.582119569e-16           # eV * s
C_M_S = 2.99792458e8                  # m / s
MPC_M = 3.0856775814913673e22         # m

# Harmonized CODATA 2018 exact Planck mass & reduced Planck mass from G_N = 6.67430e-11
M_PL_GEV = 1.220890e19                # GeV
M_PL_RED_GEV = M_PL_GEV / math.sqrt(8.0 * math.pi)  # 2.43532346e18 GeV (CODATA exact)
M_PL_RED_EV = M_PL_RED_GEV * 1e9      # eV

H0_KM_S_MPC = 67.4                    # km / s / Mpc (Planck 2018)
OMEGA_LAMBDA = 0.6847                 # Planck 2018
H0_S_INV = (H0_KM_S_MPC * 1e3) / MPC_M
H0_EV = HBAR_EV_S * H0_S_INV
L_HUBBLE_M = C_M_S / H0_S_INV         # c / H0 in meters

# Verify rho_Lambda^{1/4} from CODATA M_Pl_red, H0, Omega_Lambda
RHO_LAMBDA_EV4 = 3.0 * (M_PL_RED_EV ** 2) * (H0_EV ** 2) * OMEGA_LAMBDA
RHO_LAMBDA_QUARTER_MEV = (RHO_LAMBDA_EV4 ** 0.25) * 1e3  # 2.240120 meV (matches anchor to 5e-9!)
RHO_LAMBDA_GEV4 = RHO_LAMBDA_EV4 * 1e-36
H_LAMBDA_EV = H0_EV * math.sqrt(OMEGA_LAMBDA)  # sqrt(rho_Lambda / (3 M_Pl_red^2))
LAMBDA_DE_UM = HBAR_C_MEV_UM / RHO_LAMBDA_QUARTER_MEV

LOOP_FACTOR_G2 = 32.0 * (math.pi ** 2)         # rho_vac = Lambda_UV^4 / (32 pi^2) for g_dof = 2
LOOP_FACTOR_G2_QUARTER = LOOP_FACTOR_G2 ** 0.25

ALPHA_EM = 1.0 / 137.035999084
M_E_MEV = 0.51099895000               # MeV
LAMBDA_C_E_FM = 197.3269804 / M_E_MEV # Reduced electron Compton wavelength (386.159 fm)
AMU_MEV = 931.49410242                # MeV / c^2

# Certified Pillar C2 QED anchors (g_dof = 2)
PILLAR_C2_ANCHORS = {
    "ae_1e-12": {
        "label": "|delta a_e| <= 1e-12",
        "lambda_uv_gev": 14.2189,
        "rho_quarter_gev": 3.3729,
        "ratio_to_rho_lambda": (3.3729 ** 4) / RHO_LAMBDA_GEV4,
    },
    "ae_fan23_1.3e-13": {
        "label": "Fan '23 |delta a_e| <= 1.3e-13",
        "lambda_uv_gev": 39.44,
        "rho_quarter_gev": 9.355,
        "ratio_to_rho_lambda": (9.355 ** 4) / RHO_LAMBDA_GEV4,
    },
    "amu_1e-9": {
        "label": "|delta a_mu| <= 1e-9",
        "lambda_uv_gev": 92.9718,
        "rho_quarter_gev": 22.0541,
        "ratio_to_rho_lambda": (22.0541 ** 4) / RHO_LAMBDA_GEV4,
    },
}

# Macroscopic gravitational range bounds (strictly distinguishing reduced lambdabar_g = hbar/(m_g c)
# from full Compton wavelength lambda_g = h/(m_g c) = 2 pi * lambdabar_g)
MACRO_RANGE_BOUNDS = {
    "earth_radius_m": 6.371e6,
    "earth_moon_llr_m": 3.844e8,
    "cassini_1au_m": 1.495978707e11,
    "inpop19a_bernus_2020_lambda_g_m": 3.93e16,       # Bernus et al. (2020) PRD 102, 021501: lambda_g >= 3.93e16 m
    "inpop19a_bernus_2020_lambdabar_g_m": 3.93e16 / (2.0 * math.pi),
    "will_2018_mars_lambda_g_low_m": 1.2e17,          # Will (2018) CQG 35, 17LT01: lambda_g >= 1.2-2.2e17 m
    "will_2018_mars_lambda_g_high_m": 2.2e17,
    "will_2018_mars_lambdabar_g_low_m": 1.2e17 / (2.0 * math.pi),
    "ligo_gwtc3_lambdabar_g_m": HBAR_C_EV_M / 1.27e-23,              # 1.5538e16 m (reduced hbar/(m_g c))
    "ligo_gwtc3_lambda_g_m": 2.0 * math.pi * HBAR_C_EV_M / 1.27e-23, # 9.7625e16 m (full h/(m_g c))
}


# =============================================================================
# 2. Exact Proper-Time Graviton Kernels & 25-Digit mpmath Control Checks
# =============================================================================
def K_V_mp(r: mp.mpf, s: mp.mpf) -> mp.mpf:
    """Exact Schwinger proper-time potential kernel K_V(r, s) = r / (2 sqrt(pi s)) * exp(-r^2 s / 4)."""
    return r / (2 * mp.sqrt(mp.pi * s)) * mp.exp(-(r ** 2) * s / 4)


def K_F_mp(r: mp.mpf, s: mp.mpf) -> mp.mpf:
    """Exact Schwinger proper-time force kernel K_F(r, s) = r^3 sqrt(s) / (4 sqrt(pi)) * exp(-r^2 s / 4)."""
    return (r ** 3) * mp.sqrt(s) / (4 * mp.sqrt(mp.pi)) * mp.exp(-(r ** 2) * s / 4)


def run_control_checks() -> dict[str, Any]:
    """Run all exact analytical & numerical control checks to < 1e-14 relative error (MP_DPS=25)."""
    r_test = mp.mpf("2.3")
    M_test = mp.mpf("1.7")
    Lam_test = mp.mpf("1.9")

    # Control A: w(s) = 1 GR limit (exact normalization of K_V and K_F via s = u^2)
    norm_V = mp.quad(lambda u: 2 * u * K_V_mp(r_test, u ** 2), [0, mp.inf])
    norm_F = mp.quad(lambda u: 2 * u * K_F_mp(r_test, u ** 2), [0, mp.inf])
    err_norm_V = abs(norm_V - 1)
    err_norm_F = abs(norm_F - 1)

    # Control B: Direct 3D Fourier integral vs swapped proper-time kernel for w_exp(s)=exp(-s/Lam^2)
    r_f = float(r_test)
    Lam_f = float(Lam_test)
    V_ratio_fourier_val, _ = quad(
        lambda k: (math.sin(k * r_f) / k) * (2.0 * k / Lam_f) * float(k1(2.0 * k / Lam_f))
        if k > 1e-12
        else r_f,
        0.0,
        40.0 * Lam_f,
        epsabs=1e-15,
        epsrel=1e-14,
        limit=400,
    )
    V_ratio_fourier = mp.mpf(str((2.0 / math.pi) * V_ratio_fourier_val))
    V_ratio_kernel = mp.quad(
        lambda u: 2 * u * mp.exp(-(u ** 2) / (Lam_test ** 2)) * K_V_mp(r_test, u ** 2),
        [0, mp.inf],
    )
    V_ratio_exact = r_test / mp.sqrt(r_test ** 2 + 4 / (Lam_test ** 2))
    err_fourier_vs_exact = abs(V_ratio_fourier - V_ratio_exact) / V_ratio_exact
    err_kernel_vs_exact = abs(V_ratio_kernel - V_ratio_exact) / V_ratio_exact

    F_ratio_kernel = mp.quad(
        lambda u: 2 * u * mp.exp(-(u ** 2) / (Lam_test ** 2)) * K_F_mp(r_test, u ** 2),
        [0, mp.inf],
    )
    F_ratio_exact = (r_test ** 3) / ((r_test ** 2 + 4 / (Lam_test ** 2)) ** mp.mpf("1.5"))
    err_F_exp = abs(F_ratio_kernel - F_ratio_exact) / F_ratio_exact

    # Control C: Pauli-Villars / Yukawa alpha = -1 smoking gun: w_PV(s) = 1 - exp(-M^2/s)
    dV_PV_num = mp.quad(
        lambda u: 2 * u * mp.exp(-(M_test ** 2) / (u ** 2)) * K_V_mp(r_test, u ** 2),
        [0, mp.inf],
    )
    dV_PV_exact = mp.exp(-M_test * r_test)
    err_dV_PV = abs(dV_PV_num - dV_PV_exact) / dV_PV_exact

    dF_PV_num = mp.quad(
        lambda u: 2 * u * mp.exp(-(M_test ** 2) / (u ** 2)) * K_F_mp(r_test, u ** 2),
        [0, mp.inf],
    )
    dF_PV_exact = (1 + M_test * r_test) * mp.exp(-M_test * r_test)
    err_dF_PV = abs(dF_PV_num - dF_PV_exact) / dF_PV_exact

    # Control D: Confluent 3-PV proper-time weight: w_3PV(s) = 1 - (1 + x + x^2/2) exp(-x), x = M^2/s
    # Note: corresponds to D_3PV(k^2) = M^6 / (k^2 (k^2 + M^2)^3) (non-unitary triple ghost pole at k^2 = -M^2).
    def one_minus_w3pv(s: mp.mpf) -> mp.mpf:
        x = (M_test ** 2) / s
        return (1 + x + (x ** 2) / 2) * mp.exp(-x)

    dV_3PV_num = mp.quad(
        lambda u: 2 * u * one_minus_w3pv(u ** 2) * K_V_mp(r_test, u ** 2),
        [0, mp.inf],
    )
    Mr = M_test * r_test
    dV_3PV_exact = (1 + mp.mpf("5") / 8 * Mr + (Mr ** 2) / 8) * mp.exp(-Mr)
    err_dV_3PV = abs(dV_3PV_num - dV_3PV_exact) / dV_3PV_exact

    dF_3PV_num = mp.quad(
        lambda u: 2 * u * one_minus_w3pv(u ** 2) * K_F_mp(r_test, u ** 2),
        [0, mp.inf],
    )
    dF_3PV_exact = (1 + Mr + (Mr ** 2) / 2 + (Mr ** 3) / 8) * mp.exp(-Mr)
    err_dF_3PV = abs(dF_3PV_num - dF_3PV_exact) / dF_3PV_exact

    def w3pv_x_integrand(x: mp.mpf) -> mp.mpf:
        if x < mp.mpf("1e-2"):
            s_val = mp.mpf(0)
            term = mp.mpf(1)
            for n in range(14):
                s_val += ((-1) ** n) * (n + 1) * (n + 2) * term / (2 * mp.factorial(n + 3))
                term *= x
            return s_val
        return (1 - (1 + x + (x ** 2) / 2) * mp.exp(-x)) / (x ** 3)

    rho_3PV_num = (M_test ** 4) * mp.quad(w3pv_x_integrand, [0, mp.mpf("1e-2"), 1, 10, mp.inf])
    rho_3PV_exact = (M_test ** 4) / 4
    err_rho_3PV = abs(rho_3PV_num - rho_3PV_exact) / rho_3PV_exact

    # Control E: Sharp proper-time UV cutoff w*(s) = 1_{[0, Lam^2]} (smooth Gaussian W(k^2)=exp(-k^2/Lam^2))
    # and IR cutoff w_IR(s) = 1_{[Lam_IR^2, inf)}
    x_uv = r_test * Lam_test / 2
    dV_sharp_num = mp.quad(lambda u: 2 * u * K_V_mp(r_test, u ** 2), [Lam_test, mp.inf])
    dV_sharp_exact = mp.erfc(x_uv)
    err_dV_sharp = abs(dV_sharp_num - dV_sharp_exact) / dV_sharp_exact

    dF_sharp_num = mp.quad(lambda u: 2 * u * K_F_mp(r_test, u ** 2), [Lam_test, mp.inf])
    dF_sharp_exact = mp.erfc(x_uv) + (2 / mp.sqrt(mp.pi)) * x_uv * mp.exp(-(x_uv ** 2))
    err_dF_sharp = abs(dF_sharp_num - dF_sharp_exact) / dF_sharp_exact

    k_test = mp.mpf("0.7")
    W_ir_num = (k_test ** 2) * mp.quad(
        lambda tau: mp.exp(-(k_test ** 2) * tau), [0, 1 / (Lam_test ** 2)]
    )
    W_ir_exact = 1 - mp.exp(-(k_test ** 2) / (Lam_test ** 2))
    err_W_ir = abs(W_ir_num - W_ir_exact) / W_ir_exact

    # Control F: True sharp 3D momentum cutoff W(k) = 1_{k <= Lam_mom} (Gibbs force oscillation check)
    # V/V_N = (2/pi) Si(Lam r), F/F_N = (2/pi) [Si(Lam r) - sin(Lam r)]
    V_mom_num, _ = quad(lambda k: (2.0 / math.pi) * math.sin(k * r_f) / k, 0.0, Lam_f, epsabs=1e-13, epsrel=1e-13)
    si_val, _ = sici(Lam_f * r_f)
    V_mom_exact = (2.0 / math.pi) * float(si_val)
    err_V_mom = abs(V_mom_num - V_mom_exact) / V_mom_exact
    F_mom_at_100 = (2.0 / math.pi) * (float(sici(100.0)[0]) - math.sin(100.0))

    all_errors = {
        "norm_KV_err": float(err_norm_V),
        "norm_KF_err": float(err_norm_F),
        "fourier_vs_exact_wexp_rel_err": float(err_fourier_vs_exact),
        "kernel_vs_exact_wexp_V_rel_err": float(err_kernel_vs_exact),
        "kernel_vs_exact_wexp_F_rel_err": float(err_F_exp),
        "yukawa_PV_dV_rel_err": float(err_dV_PV),
        "yukawa_PV_dF_rel_err": float(err_dF_PV),
        "yukawa_3PV_dV_rel_err": float(err_dV_3PV),
        "yukawa_3PV_dF_rel_err": float(err_dF_3PV),
        "yukawa_3PV_rho_rel_err": float(err_rho_3PV),
        "sharp_UV_dV_rel_err": float(err_dV_sharp),
        "sharp_UV_dF_rel_err": float(err_dF_sharp),
        "sharp_IR_W_rel_err": float(err_W_ir),
        "sharp_3D_momentum_V_rel_err": float(err_V_mom),
    }
    max_err = max(all_errors.values())
    assert max_err < 1e-14, f"Control check failed: max_err={max_err}"
    return {
        "mp_dps": MP_DPS,
        "errors": all_errors,
        "max_rel_err": max_err,
        "all_pass_1e_14": True,
        "sharp_3D_momentum_gibbs_F_ratio_at_Lam_r_100": F_mom_at_100,
    }


# =============================================================================
# 3. Case 1: Exact 2D-Fourier Finite-Plate Eot-Wash Torque Convolution,
#    Adelberger (2007) k=3 Bound, & HiGHS LP Verification
# =============================================================================
def _psi_slab(z: float, s_var: float) -> float:
    """
    Exact second complementary antiderivative of exp(-z^2 * s_var / 4):
      Psi(z; s) = int_z^inf du int_u^inf dv exp(-v^2 s / 4)
                = (2/s) exp(-z^2 s / 4) - z sqrt(pi/s) erfc(z sqrt(s) / 2).
    """
    rt = math.sqrt(s_var)
    x = 0.5 * z * rt
    if x > 26.0:
        # Asymptotic expansion for numerical stability when erfc underflows:
        # Psi = (2/s) exp(-x^2) * [1/(2 x^2) - 3/(4 x^4) + ...]
        return (2.0 / s_var) * math.exp(-x * x) / (2.0 * x * x)
    return (2.0 / s_var) * math.exp(-x * x) - z * (math.sqrt(math.pi) / rt) * float(erfc(x))


def J_slab_conv(s_var: float, gap: float, d: float) -> float:
    """Exact closed-form slab integral int_{-d}^0 dz1 int_{gap}^{gap+d} dz2 exp(-(z2-z1)^2 s / 4)."""
    val = _psi_slab(gap, s_var) - 2.0 * _psi_slab(gap + d, s_var) + _psi_slab(gap + 2.0 * d, s_var)
    return max(val, 0.0)


def I_plate_newton(kp: float, gap: float, d: float) -> float:
    """Exact 2D-Fourier Newtonian slab torque normalization I_N = exp(-kp*gap)*(1-exp(-kp*d))^2 / (2 kp^3)."""
    return 0.5 / (kp ** 3) * math.exp(-kp * gap) * ((1.0 - math.exp(-kp * d)) ** 2)


def dtau_yukawa_plate_frac(kp: float, gap: float, d: float, alpha_abs: float, lambda_um: float) -> float:
    """Exact 2D-Fourier finite-plate fractional Yukawa torque deficit Delta_tau_Yuk / tau_N."""
    M_mev = HBAR_C_MEV_UM / lambda_um
    kap = math.hypot(kp, M_mev)
    return (
        alpha_abs
        * ((kp / kap) ** 3)
        * math.exp(-(kap - kp) * gap)
        * (((1.0 - math.exp(-kap * d)) / (1.0 - math.exp(-kp * d))) ** 2)
    )


def K_plate_kernel(s_var: float, kp: float, gap: float, d: float) -> float:
    """
    Exact normalized 2D-Fourier finite-plate proper-time torque kernel K_plate(s'; k_parallel, gap, d):
      tau[w] / tau_N = int_0^inf ds' w(s') K_plate(s').
    """
    if s_var <= 0.0:
        return 0.0
    arg = (kp * kp) / s_var
    if arg > 700.0:
        return 0.0
    return (
        math.exp(-arg)
        / (2.0 * math.sqrt(math.pi) * (s_var ** 1.5))
        * J_slab_conv(s_var, gap, d)
        / I_plate_newton(kp, gap, d)
    )


def run_case1_eotwash_plate_and_lp() -> dict[str, Any]:
    """
    Compute rigorous Case 1 bounds on Schwinger proper-time weights w_grav(s = 1/tau) in [0, 1]:
    (1) Exact 2D-Fourier finite-plate periodic-attractor Eot-Wash torque convolution
        for m in {120, 18}, d in {50, 100} um, R = 25 mm, gap s = 52 um, matched to
        Lee et al. (2020) PRL 124, 101101 exact published (|alpha|=1, lambda=38.6 um)
        AND to (|alpha|=0.02, lambda=100 um) envelope reference.
    (2) Published Adelberger et al. (2007) PRL 98, 131104 k=3 power-law bound
        (|beta_3| <= 1.3e-4 at r_0 = 1 mm) for smooth proper-time exponential w_exp(s) = exp(-s/Lam^2).
    (3) Independent HiGHS LP verifying Monotone-Ratio Neyman-Pearson optimality on K_plate(s)
        for all UV scales s > s_peak ~ 0.4 k_parallel^2 (with macroscopic IR anchored).
    """
    lam_uv_for_rho_lambda_mev = LOOP_FACTOR_G2_QUARTER * RHO_LAMBDA_QUARTER_MEV
    lam_len_for_rho_lambda_um = HBAR_C_MEV_UM / lam_uv_for_rho_lambda_mev

    R_um = 25000.0  # Eot-Wash attractor/detector ring radius ~ 25 mm
    gap_um = 52.0   # Lee et al. (2020) minimum detector-attractor separation
    gap = gap_um / HBAR_C_MEV_UM
    M_lee_mev = HBAR_C_MEV_UM / 38.6

    plate_configs = [
        (120, 50.0, 1.0, 38.6, "Lee 2020 exact (|a|=1, lam=38.6 um), 120-fold, d=50 um", True),
        (120, 100.0, 1.0, 38.6, "Lee 2020 exact (|a|=1, lam=38.6 um), 120-fold, d=100 um", True),
        (18, 50.0, 1.0, 38.6, "Lee 2020 exact (|a|=1, lam=38.6 um), 18-fold, d=50 um", True),
        (18, 100.0, 1.0, 38.6, "Lee 2020 exact (|a|=1, lam=38.6 um), 18-fold, d=100 um", True),
        (120, 50.0, 0.02, 100.0, "Lee/Tan 2020 (|a|=0.02, lam=100 um), 120-fold, d=50 um", False),
    ]

    plate_results = []
    for m_fold, d_um, alpha_abs, lam_um, label, is_exact in plate_configs:
        kp = (m_fold / R_um) * HBAR_C_MEV_UM  # transverse wavenumber in meV
        d = d_um / HBAR_C_MEV_UM

        # Control 1: Normalization \int_0^\infty K_plate(s) ds = 1
        norm_plate, _ = quad(lambda u: 2.0 * u * K_plate_kernel(u * u, kp, gap, d), 0.0, 200.0, epsabs=1e-13, epsrel=1e-13)
        assert abs(norm_plate - 1.0) < 1e-11, f"Plate kernel norm failed: {norm_plate}"

        # Control 2: Single-PV smoking gun matching exact 2D-Fourier Yukawa slab formula
        M_ref = HBAR_C_MEV_UM / lam_um
        dtau_yuk = dtau_yukawa_plate_frac(kp, gap, d, alpha_abs, lam_um)
        dtau_pv_num, _ = quad(
            lambda u: 2.0 * u * alpha_abs * math.exp(-(M_ref ** 2) / (u * u)) * K_plate_kernel(u * u, kp, gap, d),
            0.0,
            200.0,
            epsabs=1e-13,
            epsrel=1e-13,
        )
        pv_rel_err = abs(dtau_pv_num - dtau_yuk) / dtau_yuk
        assert pv_rel_err < 1e-12, f"Plate PV smoking gun failed: {pv_rel_err}"

        # Sharp proper-time cutoff w*(s) = 1_{[0, Lam^2]}
        def dtau_sharp(lam_mev: float) -> float:
            val, _ = quad(lambda u: 2.0 * u * K_plate_kernel(u * u, kp, gap, d), lam_mev, 200.0, epsabs=1e-12, epsrel=1e-11)
            return val

        dtau_at_rho_lambda = dtau_sharp(lam_uv_for_rho_lambda_mev)
        dtau_at_old_724 = dtau_sharp(7.24341)
        lam_sharp_min = brentq(lambda L: dtau_sharp(L) - dtau_yuk, 0.5, 30.0)
        rho_sharp_q = lam_sharp_min / LOOP_FACTOR_G2_QUARTER
        rho_sharp_ratio = (rho_sharp_q / RHO_LAMBDA_QUARTER_MEV) ** 4

        # Confluent 3-PV proper-time weight w_3PV(s) = 1 - (1 + x + x^2/2) exp(-x)
        def dtau_3pv(M_val: float) -> float:
            def ig(u: float) -> float:
                x = (M_val * M_val) / (u * u)
                if x > 700.0:
                    return 0.0
                return 2.0 * u * (1.0 + x + 0.5 * x * x) * math.exp(-x) * K_plate_kernel(u * u, kp, gap, d)

            val, _ = quad(ig, 0.0, 200.0, epsabs=1e-12, epsrel=1e-11)
            return val

        M_3pv_min = brentq(lambda M: dtau_3pv(M) - dtau_yuk, 1.0, 40.0)
        rho_3pv_q = M_3pv_min / ((64.0 * math.pi ** 2) ** 0.25)
        rho_3pv_ratio = (rho_3pv_q / RHO_LAMBDA_QUARTER_MEV) ** 4

        # Monotonicity check of K_plate(s)/s for s > s_peak
        s_scan = np.geomspace(1e-4, 1e3, 1500)
        ratio_scan = np.array([K_plate_kernel(float(sv), kp, gap, d) / float(sv) for sv in s_scan])
        idx_peak = int(np.argmax(ratio_scan))
        s_peak = float(s_scan[idx_peak])
        monotone_above_peak = bool(np.all(np.diff(ratio_scan[idx_peak:]) <= 0.0))
        assert monotone_above_peak, "K_plate(s)/s failed monotonicity above s_peak!"

        plate_results.append({
            "label": label,
            "m_fold": m_fold,
            "d_um": d_um,
            "k_parallel_mm_inv": m_fold / 25.0,
            "k_parallel_mev": kp,
            "alpha_abs": alpha_abs,
            "lambda_um": lam_um,
            "exact_published": is_exact,
            "norm_err": abs(norm_plate - 1.0),
            "pv_smoking_gun_rel_err": pv_rel_err,
            "dtau_yukawa_frac": dtau_yuk,
            "dtau_sharp_at_rho_lambda_frac": dtau_at_rho_lambda,
            "ratio_sharp_at_rho_lambda_to_yukawa": dtau_at_rho_lambda / dtau_yuk,
            "ratio_sharp_at_old_7.24meV_to_yukawa": dtau_at_old_724 / dtau_yuk,
            "sharp_lam_min_mev": lam_sharp_min,
            "sharp_rho_quarter_mev": rho_sharp_q,
            "sharp_rho_ratio_to_rho_lambda": rho_sharp_ratio,
            "three_pv_M_min_mev": M_3pv_min,
            "three_pv_rho_quarter_mev": rho_3pv_q,
            "three_pv_rho_ratio_to_rho_lambda": rho_3pv_ratio,
            "s_peak_mev2": s_peak,
            "sqrt_s_peak_mev": math.sqrt(s_peak),
            "monotone_ratio_above_s_peak": monotone_above_peak,
        })

    # Published Adelberger et al. (2007) PRL 98, 131104 k=3 power-law bound on w_exp(s) = exp(-s/Lam^2)
    # V(r)/V_N(r) = (1 + 4/(Lam r)^2)^(-1/2) = 1 - 2/(Lam r)^2 + O(r^-4)
    # Published 95% CL bound for k=3 (1/r^3 potential, i.e. beta_3 (r0/r)^2): |beta_3| <= 1.3e-4 at r0 = 1 mm
    r0_mm_in_um = 1000.0
    beta3_max = 1.3e-4
    lam_exp_adelberger07_mev = (HBAR_C_MEV_UM / r0_mm_in_um) * math.sqrt(2.0 / beta3_max)
    rho_exp_adelberger07_q_mev = lam_exp_adelberger07_mev / ((16.0 * math.pi ** 2) ** 0.25)
    rho_exp_adelberger07_ratio = (rho_exp_adelberger07_q_mev / RHO_LAMBDA_QUARTER_MEV) ** 4

    # Independent HiGHS LP verification for the finite-plate torque kernel K_plate(s)
    # Benchmark: m=120, d=50 um, gap=52 um, Lee 2020 exact (|a|=1, lam=38.6 um)
    # Anchored on IR scales s <= s_peak by w(s) = 1 (macroscopic Newtonian gravity);
    # UV domain s in [s_peak, 1e4 meV^2] where K_plate(s)/s is strictly decreasing.
    ref_cfg = plate_results[0]
    kp_ref = ref_cfg["k_parallel_mev"]
    d_ref = ref_cfg["d_um"] / HBAR_C_MEV_UM
    s_peak_ref = ref_cfg["s_peak_mev2"]
    dtau_yuk_ref = ref_cfg["dtau_yukawa_frac"]

    # Compute exact integral below s_peak (where w(s) = 1 is fixed by macroscopic gravity)
    ir_mass_below_peak, _ = quad(
        lambda u: 2.0 * u * K_plate_kernel(u * u, kp_ref, gap, d_ref),
        0.0,
        math.sqrt(s_peak_ref),
        epsabs=1e-13,
        epsrel=1e-13,
    )
    ir_rho_below_peak = 0.5 * (s_peak_ref ** 2) / (16.0 * math.pi ** 2)

    N_bins = 2500
    s_edges = np.geomspace(s_peak_ref, 1e4, N_bins + 1)
    s_mid = np.sqrt(s_edges[:-1] * s_edges[1:])
    ds = s_edges[1:] - s_edges[:-1]
    c_obj = 0.5 * (s_edges[1:] ** 2 - s_edges[:-1] ** 2) / (16.0 * math.pi ** 2)

    # Accurate Simpson-3pt integration of K_plate over each log bin
    k_bins = np.empty(N_bins, dtype=float)
    for j in range(N_bins):
        a, b = float(s_edges[j]), float(s_edges[j + 1])
        m = 0.5 * (a + b)
        k_bins[j] = ((b - a) / 6.0) * (
            K_plate_kernel(a, kp_ref, gap, d_ref)
            + 4.0 * K_plate_kernel(m, kp_ref, gap, d_ref)
            + K_plate_kernel(b, kp_ref, gap, d_ref)
        )

    res_lp = linprog(
        c=c_obj,
        A_ub=-k_bins[None, :],
        b_ub=np.array([-(1.0 - dtau_yuk_ref - ir_mass_below_peak)]),
        bounds=(0.0, 1.0),
        method="highs",
    )
    assert res_lp.success, f"Plate LP failed: {res_lp.message}"
    w_opt = res_lp.x
    rho_lp_total = float(res_lp.fun) + ir_rho_below_peak
    rho_np_exact = (ref_cfg["sharp_lam_min_mev"] ** 4) / LOOP_FACTOR_G2
    lp_vs_np_rel_gap = abs(rho_lp_total - rho_np_exact) / rho_np_exact
    n_frac = int(np.sum((w_opt > 1e-6) & (w_opt < 1.0 - 1e-6)))
    n_trans = int(np.sum(np.abs(np.diff(w_opt > 0.5))))
    assert n_trans == 1 and n_frac <= 1, f"Expected sharp step function: trans={n_trans}, frac={n_frac}"

    # Also verify single-plate LP at 100 um (|a|=0.02, lam=100 um)
    ref_100 = plate_results[4]
    res_lp_100 = linprog(
        c=c_obj,
        A_ub=-k_bins[None, :],
        b_ub=np.array([-(1.0 - ref_100["dtau_yukawa_frac"] - ir_mass_below_peak)]),
        bounds=(0.0, 1.0),
        method="highs",
    )
    assert res_lp_100.success
    rho_lp_100 = float(res_lp_100.fun) + ir_rho_below_peak
    rho_np_100 = (ref_100["sharp_lam_min_mev"] ** 4) / LOOP_FACTOR_G2
    lp_vs_np_100_gap = abs(rho_lp_100 - rho_np_100) / rho_np_100

    return {
        "terminology_note": (
            "All Case 1 weights w_grav(s = 1/tau) in [0, 1] are Schwinger proper-time weights "
            "(NOT 3D sharp momentum cutoffs, which yield unattenuated O(1) Gibbs force oscillations). "
            "Confluent 3-PV has a non-unitary triple ghost pole at k^2 = -M^2; its finite rho_grav = M^4/(64 pi^2) "
            "holds under the proper-time weight functional (1/(16 pi^2)) int ds s w(s)."
        ),
        "lambda_uv_for_rho_lambda_mev": lam_uv_for_rho_lambda_mev,
        "lambda_len_for_rho_lambda_um": lam_len_for_rho_lambda_um,
        "single_pv_direct_benchmarks": {
            "lee_2020_M_min_mev": M_lee_mev,
            "tan_2020_M_min_mev": HBAR_C_MEV_UM / 48.0,
            "kapner_2007_M_min_mev": HBAR_C_MEV_UM / 56.0,
            "note": "Single-PV w_PV(s)=1-exp(-M^2/s) has quadratically UV-divergent rho_grav = infinity.",
        },
        "finite_plate_torque_models": plate_results,
        "plate_exact_lee2020_summary": {
            "sharp_lam_range_mev": [
                min(x["sharp_lam_min_mev"] for x in plate_results[:4]),
                max(x["sharp_lam_min_mev"] for x in plate_results[:4]),
            ],
            "sharp_rho_ratio_range": [
                min(x["sharp_rho_ratio_to_rho_lambda"] for x in plate_results[:4]),
                max(x["sharp_rho_ratio_to_rho_lambda"] for x in plate_results[:4]),
            ],
            "three_pv_M_range_mev": [
                min(x["three_pv_M_min_mev"] for x in plate_results[:4]),
                max(x["three_pv_M_min_mev"] for x in plate_results[:4]),
            ],
            "three_pv_rho_ratio_range": [
                min(x["three_pv_rho_ratio_to_rho_lambda"] for x in plate_results[:4]),
                max(x["three_pv_rho_ratio_to_rho_lambda"] for x in plate_results[:4]),
            ],
        },
        "adelberger_2007_k3_power_law_w_exp": {
            "citation": "Adelberger et al. (2007), PRL 98, 131104 (k=3 power-law bound)",
            "r0_mm": 1.0,
            "beta3_max_95cl": beta3_max,
            "lambda_min_mev": lam_exp_adelberger07_mev,
            "rho_grav_quarter_mev": rho_exp_adelberger07_q_mev,
            "rho_grav_ratio_to_rho_lambda": rho_exp_adelberger07_ratio,
        },
        "highs_lp_plate_verification": {
            "lee2020_120fold_d50um": {
                "lp_rho_grav_mev4": rho_lp_total,
                "np_rho_grav_mev4": rho_np_exact,
                "lp_rho_ratio_to_rho_lambda": rho_lp_total / (RHO_LAMBDA_QUARTER_MEV ** 4),
                "lp_vs_np_rel_gap": lp_vs_np_rel_gap,
                "n_step_transitions": n_trans,
                "n_fractional_bins": n_frac,
            },
            "lam100um_120fold_d50um": {
                "lp_rho_grav_mev4": rho_lp_100,
                "np_rho_grav_mev4": rho_np_100,
                "lp_rho_ratio_to_rho_lambda": rho_lp_100 / (RHO_LAMBDA_QUARTER_MEV ** 4),
                "lp_vs_np_rel_gap": lp_vs_np_100_gap,
            },
        },
        "uncanceled_sm_obstruction": PILLAR_C2_ANCHORS,
    }


# =============================================================================
# 4. Case 2A: Linear / Proper-Time / Kallen-Lehmann Degravitation (DHK / ADDG)
# =============================================================================
def kallen_lehmann_spectral_density(mu2: float, mg2: float, p: float) -> float:
    sin_pp = math.sin(math.pi * p)
    cos_pp = math.cos(math.pi * p)
    term = (mg2 ** p) * (mu2 ** (1.0 - p))
    re_D = -mu2 - term * cos_pp
    im_D = -term * sin_pp
    return (term * sin_pp) / (math.pi * (re_D * re_D + im_D * im_D))


def run_case2_degravitation() -> dict[str, Any]:
    mu2_grid = np.geomspace(1e-4, 1e4, 200)
    kl_checks = {}
    for p_test in [0.25, 0.5, 0.75, 0.99, 1.1, 1.5]:
        vals = [kallen_lehmann_spectral_density(float(m2), 1.0, p_test) for m2 in mu2_grid]
        kl_checks[f"p={p_test}"] = {
            "alpha_DHK": round(1.0 - p_test, 4),
            "min_rho": min(vals),
            "max_rho": max(vals),
            "unitary_positive": bool(min(vals) >= 0.0),
        }

    # Verify spectral sum rule via exact finite-interval map mu^2 = tan^2(theta)
    kl_sum_rule_errors = {}
    for p_test in [0.5, 0.75]:
        k2_f = 2.5
        mg2_f = 1.3

        def kl_integrand(th: float) -> float:
            t = math.tan(th)
            mu2 = t * t
            dmu2_dth = 2.0 * t / (math.cos(th) ** 2)
            return dmu2_dth * kallen_lehmann_spectral_density(mu2, mg2_f, p_test) / (k2_f + mu2)

        lhs_val, _ = quad(kl_integrand, 0.0, 0.5 * math.pi, epsabs=1e-14, epsrel=1e-13, limit=200)
        rhs_val = 1.0 / (k2_f + (mg2_f ** p_test) * (k2_f ** (1.0 - p_test)))
        kl_sum_rule_errors[f"p={p_test}"] = abs(lhs_val - rhs_val) / rhs_val
        assert kl_sum_rule_errors[f"p={p_test}"] < 1e-12

    sm_sources = [
        ("ae_1e-12", "QED |da_e|<=1e-12", 3.3729),
        ("ae_fan23", "QED Fan '23 |da_e|<=1.3e-13", 9.355),
        ("amu_1e-9", "QED |da_mu|<=1e-9", 22.0541),
        ("ew_100gev", "Electroweak 100 GeV", 100.0),
        ("planck_red", "M_Pl,red (CODATA)", M_PL_RED_GEV),
    ]

    p_values = [
        (1.0, 0.0, "Fierz-Pauli / Yukawa (max unitary p=1, alpha_DHK=0)"),
        (0.75, 0.25, "DHK degravitation window (p=3/4, alpha_DHK=1/4)"),
        (0.60, 0.40, "DHK degravitation window (p=3/5, alpha_DHK=2/5)"),
        (0.50, 0.50, "DGP boundary (p=1/2, alpha_DHK=1/2)"),
        (1.0 / 3.0, 2.0 / 3.0, "Sub-DGP (p=1/3, alpha_DHK=2/3)"),
        (0.25, 0.75, "Sub-DGP (p=1/4, alpha_DHK=3/4)"),
        (0.10, 0.90, "Sub-DGP (p=1/10, alpha_DHK=9/10)"),
    ]

    grid_results = []
    for src_key, src_label, rho_q_gev in sm_sources:
        rho_sm_ev4 = (rho_q_gev * 1e9) ** 4
        ratio = rho_sm_ev4 / RHO_LAMBDA_EV4
        H_bare_ev = math.sqrt(rho_sm_ev4 / (3.0 * M_PL_RED_EV ** 2))
        for p_val, alpha_dhk, p_label in p_values:
            ratio_mp = mp.mpf(str(ratio)) - 1
            exp_mp = mp.mpf(1) / (2 * mp.mpf(str(p_val)))
            factor_mp = ratio_mp ** exp_mp

            mg_A_ev = mp.mpf(str(H0_EV)) * factor_mp
            L_A_m = mp.mpf(str(HBAR_C_EV_M)) / mg_A_ev

            mg_B_ev = mp.mpf(str(H_LAMBDA_EV)) * factor_mp
            L_B_m = mp.mpf(str(HBAR_C_EV_M)) / mg_B_ev

            grid_results.append({
                "source_key": src_key,
                "source_label": src_label,
                "rho_sm_quarter_gev": rho_q_gev,
                "rho_sm_over_rho_lambda": ratio,
                "H_bare_ev": H_bare_ev,
                "p": p_val,
                "alpha_DHK": alpha_dhk,
                "p_label": p_label,
                "mg_convA_H0_ev_str": mp.nstr(mg_A_ev, 8),
                "L_deg_convA_H0_m_str": mp.nstr(L_A_m, 8),
                "log10_L_deg_convA_m": float(mp.log10(L_A_m)),
                "mg_convB_HLambda_ev_str": mp.nstr(mg_B_ev, 8),
                "L_deg_convB_HLambda_m_str": mp.nstr(L_B_m, 8),
                "log10_L_deg_convB_m": float(mp.log10(L_B_m)),
                "exclusion_vs_earth_R_orders": float(mp.log10(mp.mpf(str(MACRO_RANGE_BOUNDS["earth_radius_m"])) / L_B_m)),
                "exclusion_vs_1au_orders": float(mp.log10(mp.mpf(str(MACRO_RANGE_BOUNDS["cassini_1au_m"])) / L_B_m)),
                "exclusion_vs_ligo_lambdabar_orders": float(mp.log10(mp.mpf(str(MACRO_RANGE_BOUNDS["ligo_gwtc3_lambdabar_g_m"])) / L_B_m)),
                "exclusion_vs_will2018_lambdabar_orders": float(mp.log10(mp.mpf(str(MACRO_RANGE_BOUNDS["will_2018_mars_lambdabar_g_low_m"])) / L_B_m)),
            })

    # Verify exact CODATA consistency at p=1: L_deg(Conv B) == sqrt(3) M_Pl_red hbar*c / sqrt(rho_SM)
    L_direct_ae = HBAR_C_EV_M * math.sqrt(3.0) * M_PL_RED_EV / ((3.3729e9) ** 2)
    L_grid_ae = float(grid_results[0]["L_deg_convB_HLambda_m_str"])
    assert abs(L_direct_ae - L_grid_ae) / L_direct_ae < 1e-6

    ir_cutoff_ae_L_m = 2.0 * L_direct_ae
    ir_cutoff_amu_L_m = 2.0 * HBAR_C_EV_M * math.sqrt(3.0) * M_PL_RED_EV / ((22.0541e9) ** 2)

    return {
        "kallen_lehmann_positivity_checks": kl_checks,
        "kallen_lehmann_sum_rule_rel_errors": kl_sum_rule_errors,
        "degravitation_grid": grid_results,
        "proper_time_ir_cutoff_mapping": {
            "ir_scaling": "W(k^2) = 1 - exp(-k^2/Lam_IR^2) = k^2/Lam_IR^2 + O(k^4/Lam_IR^4) => p = 1 (alpha_DHK = 0)",
            "position_space": "V(r)/V_N(r) = erfc(r * Lam_IR / 2) (Gaussian cutoff at r_cut = 2/Lam_IR)",
            "r_cut_ae_1e-12_m": ir_cutoff_ae_L_m,
            "r_cut_amu_1e-9_m": ir_cutoff_amu_L_m,
        },
        "macro_range_bounds_m": MACRO_RANGE_BOUNDS,
    }


# =============================================================================
# 5. Case 2B: MICROSCOPE WEP Bounds on Connected q != 0 Matter Radiative
#    Self-Energies (Strictly Separated from w = -1 Vacuum-Bubble Decoupling)
# =============================================================================
def _M_yuk_uniform_sphere(a: float) -> float:
    """
    Exact closed-form Coulomb-weighted Yukawa average <exp(-a r / R)>_{1/r} over a uniform sphere:
      M(a) = (5/6) * int_0^2 (3u - 9u^2/4 + 3u^4/16) exp(-a u) du
           = (5 / (2 a^5)) * [a^3 - (3/2) a^2 + (3/2) - exp(-2a) * ((3/2) + 3a + (3/2) a^2)]?
    Let's compute the exact coefficients cleanly via analytical integration:
      int_0^2 3u e^{-au} du = (3/a^2) [1 - (1 + 2a) e^{-2a}]
      int_0^2 (-9/4) u^2 e^{-au} du = (-9/(2a^3)) [1 - (1 + 2a + 2a^2) e^{-2a}]
      int_0^2 (3/16) u^4 e^{-au} du = (9/(2a^5)) [1 - (1 + 2a + 2a^2 + 4a^3/3 + 2a^4/3) e^{-2a}]
    Sum: (3/a^2 - 9/(2a^3) + 9/(2a^5)) - e^{-2a} * (9/(2a^5) + 9/a^4 + 9/(2a^3))
    Divided by 6/5:
      M(a) = (5 / (4 a^5)) * [2 a^3 - 3 a^2 + 3 - e^{-2a} * (3 + 6 a + 3 a^2)]?
    WAIT: check coefficient of e^{-2a}/a^2: -6a/a^2 + 9a^2/a^3 - 6a^3/a^5 ...
      From u:   -3/a^2 - 6/a
      From u^2: +9/(2a^3) + 9/a^2 + 9/a
      From u^4: -9/(2a^5) - 9/a^4 - 9/a^3 - 6/a^2 - 3/a
      Total e^{-2a}: (-3+9-6)/a^2 = 0, (-6+9-3)/a = 0, (9/2 - 9)/a^3 = -9/(2a^3), -9/a^4, -9/(2a^5)!
      So M(a) = (5 / (4 a^5)) * [2 a^3 - 3 a^2 + 3 - e^{-2a} * (3 + 6 a + 3 a^2)]!
    Use exact Taylor series for small a < 0.05 to avoid catastrophic cancellation.
    """
    if a < 0.05:
        # Exact power series of (5/6) * int_0^2 (3u - 9u^2/4 + 3u^4/16) sum_{n>=0} (-a u)^n / n! du
        total = 0.0
        pow_a = 1.0
        fact = 1.0
        for n in range(12):
            if n > 0:
                pow_a *= -a
                fact *= n
            p2 = 2.0 ** (n + 2)
            term_int = (
                3.0 * p2 / (n + 2)
                - 2.25 * (p2 * 2.0) / (n + 3)
                + 0.1875 * (p2 * 8.0) / (n + 5)
            )
            total += (pow_a / fact) * term_int
        return (5.0 / 6.0) * total
    e2a = math.exp(-2.0 * a)
    num = 2.0 * (a ** 3) - 3.0 * (a ** 2) + 3.0 - e2a * (3.0 + 6.0 * a + 3.0 * (a ** 2))
    return (5.0 / (4.0 * (a ** 5))) * num


def uehling_asymptotic_r0_120(Z: int, A: int, M_mev: float) -> tuple[float, float, float]:
    """
    Baseline uniform-sphere (R = 1.20 A^{1/3} fm) short-distance asymptotic Uehling formula
    using the exact closed-form Coulomb-weighted average <ln(R/r)>_C = 31/30 - ln 2.
    """
    R_fm = 1.20 * (A ** (1.0 / 3.0))
    E_C_mev = 0.6 * Z * (Z - 1) * ALPHA_EM * 197.3269804 / R_fm
    f_C = E_C_mev / M_mev
    avg_ln_R_over_r = 31.0 / 30.0 - math.log(2.0)
    gamma_E = 0.5772156649015329
    log_bracket = math.log(LAMBDA_C_E_FM / R_fm) + avg_ln_R_over_r - gamma_E - 5.0 / 6.0
    ueh_over_coul = (2.0 * ALPHA_EM / (3.0 * math.pi)) * log_bracket
    return f_C, f_C * ueh_over_coul, ueh_over_coul


def uehling_exact_nonasymptotic(Z: int, R_rms_fm: float, M_mev: float) -> tuple[float, float, float]:
    """
    Exact non-asymptotic 1-loop Uehling integral over equivalent uniform charge sphere
    R_eq = sqrt(5/3) * R_rms (Angeli & Marinova 2013 experimental nuclear RMS charge radii).
    """
    R_eq_fm = math.sqrt(5.0 / 3.0) * R_rms_fm
    E_C_mev = 0.6 * Z * (Z - 1) * ALPHA_EM * 197.3269804 / R_eq_fm
    f_C = E_C_mev / M_mev

    def ig(y: float) -> float:
        t = math.cosh(y)
        s = math.sinh(y)
        a = 2.0 * R_eq_fm * t / LAMBDA_C_E_FM
        if a > 500.0:
            return 0.0
        return (1.0 + 0.5 / (t * t)) * (s * s) / (t * t) * _M_yuk_uniform_sphere(a)

    u_int, _ = quad(ig, 0.0, 12.0, epsabs=1e-12, epsrel=1e-11, limit=200)
    ueh_over_coul = (2.0 * ALPHA_EM / (3.0 * math.pi)) * u_int
    return f_C, f_C * ueh_over_coul, ueh_over_coul


def lamb_shift_1s_fraction(Z: int, M_mev: float, F_Zalpha: float) -> float:
    dE_mev = 2.0 * (ALPHA_EM / math.pi) * ((Z * ALPHA_EM) ** 4) * M_E_MEV * F_Zalpha
    return dE_mev / M_mev


def run_microscope_wep() -> dict[str, Any]:
    """
    MICROSCOPE WEP analysis for CONNECTED q != 0 matter radiative self-energies (w = 0 via
    von Laue's theorem), strictly distinguished from pure w = -1 disconnected vacuum bubbles
    (T^{vac}_{mu nu} = -rho_vac g_{mu nu}, which yield exact eta == 0 in unimodular / sequestered GR).
    """
    # Verify exact closed form of _M_yuk_uniform_sphere against numerical quad
    for a_chk in [0.01, 0.5, 5.0]:
        num_m, _ = quad(lambda u: (3.0 * u - 2.25 * u * u + 0.1875 * u ** 4) * math.exp(-a_chk * u), 0.0, 2.0, epsabs=1e-13, epsrel=1e-12)
        assert abs(_M_yuk_uniform_sphere(a_chk) - num_m / 1.2) < 1e-13

    eta_central = -1.5e-15
    eta_stat = 2.3e-15
    eta_syst = 1.5e-15
    eta_1sigma = math.hypot(eta_stat, eta_syst)                 # 2.7459e-15
    eta_95cl_two_sided_env = abs(eta_central) + 1.96 * eta_1sigma  # 6.8820e-15
    eta_95cl_folded_gauss = brentq(
        lambda x15: (norm.cdf((x15 * 1e-15 - eta_central) / eta_1sigma) - norm.cdf((-x15 * 1e-15 - eta_central) / eta_1sigma)) - 0.95,
        0.0,
        20.0,
    ) * 1e-15  # 6.0939e-15

    # (Z, A, mass_u, B/A [MeV], F_Zalpha_1s, R_rms_fm [Angeli & Marinova 2013])
    isotopes = {
        "Ti48":  (22, 48,  47.94794, 8.723, 3.05, 3.5921),
        "Al27":  (13, 27,  26.98154, 8.332, 3.85, 3.0610),
        "V51":   (23, 51,  50.94396, 8.742, 2.98, 3.6002),
        "Pt195": (78, 195, 194.96479, 7.922, 1.32, 5.4270),
        "Rh103": (45, 103, 102.90550, 8.584, 2.05, 4.4945),
    }

    iso_fracs = {}
    for name, (Z, A, mass_u, B_A, F_za, R_rms) in isotopes.items():
        M_mev = mass_u * AMU_MEV
        f_C, f_Ueh, ueh_ratio = uehling_asymptotic_r0_120(Z, A, M_mev)
        f_C_am, f_Ueh_am, ueh_ratio_am = uehling_exact_nonasymptotic(Z, R_rms, M_mev)
        f_Lamb = lamb_shift_1s_fraction(Z, M_mev, F_za)
        f_bind = (A * B_A) / M_mev
        f_nuc_qed = (Z * 0.76) / M_mev  # Gasser-Leutwyler (1982); Borsanyi et al. (2015) ~ 1.00 MeV (+32%)
        iso_fracs[name] = {
            "Z": Z, "A": A, "M_mev": M_mev, "R_rms_fm": R_rms,
            "f_Coulomb": f_C,
            "f_Uehling_QED_vacpol": f_Ueh,
            "uehling_over_coulomb": ueh_ratio,
            "f_Coulomb_AM2013": f_C_am,
            "f_Uehling_exact_AM2013": f_Ueh_am,
            "uehling_over_coulomb_AM2013": ueh_ratio_am,
            "f_Lamb_1s": f_Lamb,
            "f_nucleon_QED_isospin": f_nuc_qed,
            "f_nuclear_binding": f_bind,
        }

    keys = [
        "f_Coulomb",
        "f_Uehling_QED_vacpol",
        "f_Uehling_exact_AM2013",
        "f_Lamb_1s",
        "f_nucleon_QED_isospin",
        "f_nuclear_binding",
    ]

    def alloy_mix(weights: dict[str, float]) -> dict[str, float]:
        return {k: sum(w * iso_fracs[iso][k] for iso, w in weights.items()) for k in keys}

    ti_alloy = alloy_mix({"Ti48": 0.90, "Al27": 0.06, "V51": 0.04})
    pt_alloy = alloy_mix({"Pt195": 0.90, "Rh103": 0.10})

    channels = {}
    for key in keys:
        signed_pure = iso_fracs["Pt195"][key] - iso_fracs["Ti48"][key]
        signed_alloy = pt_alloy[key] - ti_alloy[key]
        d_pure = abs(signed_pure)
        d_alloy = abs(signed_alloy)
        channels[key] = {
            "Ti48": iso_fracs["Ti48"][key],
            "Pt195": iso_fracs["Pt195"][key],
            "signed_delta_pure_Pt_minus_Ti": signed_pure,
            "signed_delta_alloy_PtRh10_minus_Ti6Al4V": signed_alloy,
            "abs_delta_flight_alloy": d_alloy,
            "O1_violation_vs_2sided_95cl_alloy": d_alloy / eta_95cl_two_sided_env,
            "O1_violation_vs_folded_95cl_alloy": d_alloy / eta_95cl_folded_gauss,
            "max_allowed_deltaG_over_G_2sided_95cl_alloy": eta_95cl_two_sided_env / d_alloy,
            "max_allowed_deltaG_over_G_folded_95cl_alloy": eta_95cl_folded_gauss / d_alloy,
        }

    return {
        "von_laue_scope_note": (
            "CRITICAL SCOPE DISTINCTION (von Laue's Theorem): Every channel below is a CONNECTED q != 0 "
            "radiative self-energy inside a localized bound state (int d^3x T_ij = 0 => w = 0). "
            "Pure disconnected vacuum bubbles (T^{vac}_{mu nu} = -rho_vac g_{mu nu}, w = -1) satisfy "
            "T^{vac}_{mu nu} - (1/4) T^{vac} g_{mu nu} == 0 identically, so unimodular / trace-free GR, "
            "Kaloper-Padilla sequestering (1309.6562), and flat-space normal ordering achieve G_vac == 0 "
            "with EXACT eta == 0. MICROSCOPE constrains connected matter radiative self-energy decoupling "
            "(G_rad,matter != G_bare), NOT pure w = -1 disconnected vacuum-bubble decoupling."
        ),
        "microscope_touboul_2022": {
            "citation": "Touboul et al. (2022), PRL 129, 121102",
            "eta_central": eta_central,
            "eta_stat": eta_stat,
            "eta_syst": eta_syst,
            "eta_1sigma_combined": eta_1sigma,
            "eta_95cl_two_sided_envelope": eta_95cl_two_sided_env,
            "eta_95cl_folded_gaussian": eta_95cl_folded_gauss,
        },
        "isotopes": iso_fracs,
        "channels": channels,
    }


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_json = out_dir / "shard_a_results.json"

    controls = run_control_checks()
    case1 = run_case1_eotwash_plate_and_lp()
    case2 = run_case2_degravitation()
    wep = run_microscope_wep()

    payload = {
        "constants": {
            "hbar_c_ev_m": HBAR_C_EV_M,
            "M_Pl_gev": M_PL_GEV,
            "M_Pl_red_gev_codata": M_PL_RED_GEV,
            "H0_km_s_Mpc": H0_KM_S_MPC,
            "Omega_Lambda": OMEGA_LAMBDA,
            "H0_ev": H0_EV,
            "H_Lambda_ev": H_LAMBDA_EV,
            "L_Hubble_m": L_HUBBLE_M,
            "rho_Lambda_quarter_mev_codata": RHO_LAMBDA_QUARTER_MEV,
            "lambda_DE_planck18_um": LAMBDA_DE_UM,
            "loop_factor_g2_quarter": LOOP_FACTOR_G2_QUARTER,
        },
        "control_checks": controls,
        "case1_graviton_depletion": case1,
        "case2a_linear_degravitation": case2,
        "case2b_connected_radiative_microscope_wep": wep,
    }

    out_json.write_text(json.dumps(payload, indent=2) + "\n")

    print("=== SHARD G2-A POST-CRITIC HOTPATCHED VERIFICATION SUMMARY ===")
    print(f"CODATA M_Pl,red = {M_PL_RED_GEV:.8e} GeV => rho_Lambda^(1/4) = {RHO_LAMBDA_QUARTER_MEV:.6f} meV, lambda_DE = {LAMBDA_DE_UM:.4f} um")
    print(f"All 14 mpmath {MP_DPS}-digit + Fourier control checks PASS: max_rel_err = {controls['max_rel_err']:.3e}")
    print()
    print("--- CASE 1: 2D-FOURIER FINITE-PLATE EOT-WASH TORQUE & ADELBERGER (2007) k=3 ---")
    for pr in case1["finite_plate_torque_models"]:
        print(
            f"  {pr['label']:58s} | sharp={pr['sharp_lam_min_mev']:.3f} meV ({pr['sharp_rho_ratio_to_rho_lambda']:.4f}x) "
            f"| 3PV={pr['three_pv_M_min_mev']:.3f} meV ({pr['three_pv_rho_ratio_to_rho_lambda']:.3f}x) | PV_err={pr['pv_smoking_gun_rel_err']:.2e}"
        )
    ad07 = case1["adelberger_2007_k3_power_law_w_exp"]
    print(f"  Adelberger 2007 k=3 (|beta_3|<=1.3e-4 @ 1mm) w_exp: Lam_min={ad07['lambda_min_mev']:.2f} meV, rho_grav^(1/4)={ad07['rho_grav_quarter_mev']:.3f} meV ({ad07['rho_grav_ratio_to_rho_lambda']:.2f}x rho_L)")
    lp120 = case1["highs_lp_plate_verification"]["lee2020_120fold_d50um"]
    print(f"  Plate HiGHS LP (120-fold, d=50um): rho/rho_L={lp120['lp_rho_ratio_to_rho_lambda']:.5f}, LP-NP gap={lp120['lp_vs_np_rel_gap']:.2e}, trans={lp120['n_step_transitions']}, frac={lp120['n_fractional_bins']}")
    print()
    print("--- CASE 2A: LINEAR / KALLEN-LEHMANN DEGRAVITATION ---")
    for row in case2["degravitation_grid"]:
        if row["source_key"] in ("ae_1e-12", "amu_1e-9", "ew_100gev") and row["p"] in (1.0, 0.75, 0.50):
            print(f"  {row['source_key']:10s} | p={row['p']:.2f} (a_DHK={row['alpha_DHK']:.2f}): L_deg(H0)={row['L_deg_convA_H0_m_str']:>12s} m | L_deg(H_L)={row['L_deg_convB_HLambda_m_str']:>12s} m")
    print()
    print("--- CASE 2B: CONNECTED q!=0 RADIATIVE SELF-ENERGIES vs MICROSCOPE ---")
    mstat = wep["microscope_touboul_2022"]
    print(f"  MICROSCOPE 95% CL: two-sided env={mstat['eta_95cl_two_sided_envelope']:.4e}, folded-Gaussian={mstat['eta_95cl_folded_gaussian']:.4e}")
    for k, v in wep["channels"].items():
        print(
            f"  {k:24s}: Ti48={v['Ti48']:.4e}, Pt195={v['Pt195']:.4e}, signed_alloy={v['signed_delta_alloy_PtRh10_minus_Ti6Al4V']:+.4e}, "
            f"viol(2s)={v['O1_violation_vs_2sided_95cl_alloy']:.2e}x, viol(FG)={v['O1_violation_vs_folded_95cl_alloy']:.2e}x"
        )
    print(f"\nWrote {out_json}")


if __name__ == "__main__":
    main()
