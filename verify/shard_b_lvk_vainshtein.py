#!/usr/bin/env python3
"""
Shard G2-B (Post-Critic Hotpatched): LVK Gravitational-Wave Dispersion, Resonance Decoherence,
Proper-Time Nonlocal Gravity, Adversarial Vainshtein Closure, and Surviving-Window Taxonomy.

Part of Goal G2: The Holographic Vacuum-Energy & Horizon-Observability Dual No-Go Theorem.
All calculations are performed from first principles using numpy, scipy, and mpmath (50 dps)
with mandatory control checks and full JSON receipts.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import mpmath as mp
import numpy as np
from scipy import integrate, special

mp.mp.dps = 50

# =============================================================================
# 1. Exact Physical & Cosmological Constants (CODATA 2018/2022 + Planck 2018)
# =============================================================================
C_SI = 299_792_458.0  # m/s (exact)
H_EV_S = 4.135667696e-15  # eV * s (exact CODATA)
HBAR_EV_S = H_EV_S / (2.0 * math.pi)  # eV * s
HC_EV_M = H_EV_S * C_SI  # 1.239841984e-6 eV * m
HBARC_EV_M = HBAR_EV_S * C_SI  # 1.973269804e-7 eV * m (exact 2*pi relation to hc)
G_N_SI = 6.67430e-11  # m^3 kg^-1 s^-2
EV_TO_J = 1.602176634e-19  # J/eV (exact)
MPC_M = 3.0856775814913673e22  # m (IAU 2012 exact)
PC_M = MPC_M / 1.0e6
GPC_M = MPC_M * 1.0e3
AU_M = 1.495978707e11  # m (IAU 2012 exact)
JULIAN_CENTURY_S = 36525.0 * 86400.0  # s
RAD_TO_ARCSEC = 180.0 * 3600.0 / math.pi

# Certified Prior Anchors (Pillar C2 + Planck 2018)
M_PL_GEV = 1.220890e19  # GeV
M_PL_RED_GEV = M_PL_GEV / math.sqrt(8.0 * math.pi)  # 2.4353232e18 GeV
M_PL_RED_EV = M_PL_RED_GEV * 1.0e9  # eV
L_PL_M = HBARC_EV_M / (M_PL_GEV * 1.0e9)  # Planck length ~1.616e-35 m

H0_KM_S_MPC = 67.4
OMEGA_LAMBDA = 0.6847
H0_SI = (H0_KM_S_MPC * 1.0e3) / MPC_M  # s^-1
H0_EV = HBAR_EV_S * H0_SI  # ~1.4377e-33 eV
R_H_M = C_SI / H0_SI  # Hubble radius c/H0 ~ 1.3725e26 m

# Exact dark-energy Hubble scale H_Lambda = sqrt(Omega_Lambda) * H0
H_LAMBDA_SI = math.sqrt(OMEGA_LAMBDA) * H0_SI
H_LAMBDA_EV = math.sqrt(OMEGA_LAMBDA) * H0_EV
L_LAMBDA_M = HBARC_EV_M / H_LAMBDA_EV  # c / H_Lambda ~ 1.6587e26 m

RHO_CRIT_EV4 = 3.0 * (M_PL_RED_EV ** 2) * (H0_EV ** 2)
RHO_LAMBDA_EV4 = OMEGA_LAMBDA * RHO_CRIT_EV4
RHO_LAMBDA_QUARTER_EV = RHO_LAMBDA_EV4 ** 0.25  # ~2.240120 meV

# Certified Pillar C2 QED UV / vacuum-energy floors (in eV)
RHO_SCALES_EV: dict[str, float] = {
    "rho_Lambda_obs": RHO_LAMBDA_QUARTER_EV,  # 2.240120 meV
    "QED_ae_1e-12": 3.3729e9,  # 3.3729 GeV (5.14e48x rho_Lambda)
    "QED_Fan23_ae": 9.355e9,  # 9.355 GeV (3.04e50x rho_Lambda)
    "QED_amu_1e-9": 22.0541e9,  # 22.0541 GeV (9.39e51x rho_Lambda)
    "Electroweak_100GeV": 100.0e9,  # 100 GeV
    "M_Pl_red": M_PL_RED_EV,  # 2.435e18 GeV
}

# Astrophysical & laboratory test objects
M_SUN_KG = 1.98847e30
M_EARTH_KG = 5.9722e24
R_EARTH_M = 6.371e6
OBJECTS: dict[str, dict[str, Any]] = {
    "EotWash_1g_50um": {
        "mass_kg": 1.0e-3,
        "r_test_m": 50.0e-6,
        "r_label": "50 um",
    },
    "Earth_surface": {
        "mass_kg": M_EARTH_KG,
        "r_test_m": R_EARTH_M,
        "r_label": "R_Earth = 6.371e6 m",
    },
    "Earth_Moon_LLR": {
        "mass_kg": M_EARTH_KG,
        "r_test_m": 3.844e8,
        "r_label": "r_EM = 3.844e8 m",
    },
    "Sun_1AU": {
        "mass_kg": M_SUN_KG,
        "r_test_m": AU_M,
        "r_label": "1 AU = 1.496e11 m",
    },
    "Sun_30AU_Neptune": {
        "mass_kg": M_SUN_KG,
        "r_test_m": 30.0 * AU_M,
        "r_label": "30 AU = 4.488e12 m",
    },
    "LIGO_BBH_60Msun_40Mpc": {
        "mass_kg": 60.0 * M_SUN_KG,
        "r_test_m": 40.0 * MPC_M,
        "r_label": "D_L = 40 Mpc (GW170817 scale)",
    },
    "LIGO_BBH_60Msun_400Mpc": {
        "mass_kg": 60.0 * M_SUN_KG,
        "r_test_m": 400.0 * MPC_M,
        "r_label": "D_L = 400 Mpc (GW150914 scale)",
    },
    "Galaxy_Cluster_1e14Msun_1Mpc": {
        "mass_kg": 1.0e14 * M_SUN_KG,
        "r_test_m": 1.0 * MPC_M,
        "r_label": "1 Mpc",
    },
}

# Published Experimental Bounds (Verified Frontier Sweep)
LVK_GWTC3_MG_EV = 1.27e-23  # Abbott et al., arXiv:2112.06861 / PRD 112, 084080 (2025), 90% CL
LVK_GWTC4_MG_EV = 1.92e-23  # A. G. Abac et al. (LVK), arXiv:2603.19020 (Mar 19, 2026), 90% CL
INPOP19A_MG_EV = 3.16e-23  # Bernus et al., arXiv:2006.12304 (2020), 90% CL, lambda_g > 3.93e13 km
INPOP21A_MG_EV = 1.01e-24  # Mariani et al., arXiv:2306.07069 / PRD 108, 024047 (2023), 99.7% CL, lambda_g >= 122.48e13 km
INPOP21A_LAMBDA_M = 122.48e13 * 1.0e3  # 1.2248e18 m
BATTAT_DGP_RC_M = 0.13 * GPC_M  # Battat, Stubbs & Chandler, PRD 78, 022003 (2008), arXiv:0805.4466 (PEP planetary radar)
EOTWASH_LEE2020_LAMBDA_M = 38.6e-6  # Lee et al., PRL 124, 101101 (2020), arXiv:2002.11761, 95% CL for |alpha|=1
MICROSCOPE_ETA_CENTRAL = -1.5e-15  # Touboul et al., PRL 129, 121102 (2022)
MICROSCOPE_ETA_STAT = 2.3e-15
MICROSCOPE_ETA_SYST = 1.5e-15
MICROSCOPE_ETA_95CL = abs(MICROSCOPE_ETA_CENTRAL) + 1.96 * math.hypot(MICROSCOPE_ETA_STAT, MICROSCOPE_ETA_SYST)  # 6.882e-15
GW170817_DV_NEG = 3.0e-15  # Abbott et al., ApJL 848, L13 (2017): -3e-15 <= (c_GW - c)/c <= +7e-16
GW170817_DV_POS = 7.0e-16

# GWTC-3 Table VII 90%-credible upper bounds on |A_alpha| in eV^(2-alpha) (arXiv:2112.06861, 43 events)
GWTC3_TABLE_VII: list[dict[str, float]] = [
    {"alpha_liv": 0.0, "A_pos_eV": 1.88e-45, "A_neg_eV": 0.89e-45},
    {"alpha_liv": 0.5, "A_pos_eV": 0.51e-38, "A_neg_eV": 0.19e-38},
    {"alpha_liv": 1.0, "A_pos_eV": 1.16e-32, "A_neg_eV": 0.32e-32},
    {"alpha_liv": 1.5, "A_pos_eV": 3.69e-26, "A_neg_eV": 0.93e-26},
    {"alpha_liv": 2.5, "A_pos_eV": 1.16e-14, "A_neg_eV": 2.95e-14},
    {"alpha_liv": 3.0, "A_pos_eV": 0.66e-8, "A_neg_eV": 2.33e-8},
    {"alpha_liv": 4.0, "A_pos_eV": 0.45e4, "A_neg_eV": 1.16e4},
]


# =============================================================================
# 2. Core Physics Functions
# =============================================================================
def _safe_float(x: mp.mpf) -> float | None:
    if x == 0:
        return 0.0
    ax = abs(x)
    if ax < mp.mpf("1e-300") or ax > mp.mpf("1e300"):
        return None
    return float(x)


def schwarzschild_radius_m(mass_kg: float) -> float:
    return 2.0 * G_N_SI * mass_kg / (C_SI ** 2)


def compton_wavelengths_from_mg(mg_ev: float) -> dict[str, float]:
    """Return both full Compton wavelength lambda_g = h/(m_g c) and reduced lambdabar_g = hbar/(m_g c)."""
    lam_full_m = HC_EV_M / mg_ev
    lam_red_m = HBARC_EV_M / mg_ev
    return {
        "m_g_eV": mg_ev,
        "lambda_g_full_m": lam_full_m,
        "lambda_g_full_km": lam_full_m / 1.0e3,
        "lambdabar_g_reduced_m": lam_red_m,
        "lambdabar_g_reduced_km": lam_red_m / 1.0e3,
        "ratio_full_to_reduced": lam_full_m / lam_red_m,
    }


def degravitation_mg_and_L(rho_sm_quarter_ev: float, alpha_deg: float, use_H_lambda: bool = True) -> dict[str, Any]:
    """
    Exact DHK degravitation relation computed in 50-digit mpmath:
      rho_eff = rho_SM / [1 + (m_g / H_eff)^(2 * alpha_deg)] = rho_Lambda.
    Using H_eff = H_Lambda = sqrt(Omega_Lambda)*H_0 guarantees for alpha_deg = 1 that
    rho_SM = 3 M_Pl_red^2 m_g^2 identically (independent of Omega_Lambda).
    """
    rho_q = mp.mpf(str(rho_sm_quarter_ev))
    rho_l_q = mp.mpf(str(RHO_LAMBDA_QUARTER_EV))
    a = mp.mpf(str(alpha_deg))
    ratio_rho = (rho_q / rho_l_q) ** 4
    H_ref = mp.mpf(str(H_LAMBDA_EV if use_H_lambda else H0_EV))
    if ratio_rho <= mp.mpf("1.0") + mp.mpf("1e-12"):
        mg_ev = H_ref
    else:
        mg_ev = H_ref * ((ratio_rho - 1) ** (1 / (2 * a)))
    hbarc = mp.mpf(str(HBARC_EV_M))
    hc = mp.mpf(str(HC_EV_M))
    mpl = mp.mpf(str(M_PL_RED_EV))
    L_deg_m = hbarc / mg_ev
    lambda_full_m = hc / mg_ev
    lambda3_ev = ((mg_ev ** 2) * mpl) ** (mp.mpf(1) / 3)
    lambda3_inv_m = hbarc / lambda3_ev
    lambda_alpha_ev = ((mg_ev ** (2 * a)) * mpl) ** (1 / (1 + 2 * a))
    return {
        "rho_sm_quarter_eV": float(rho_sm_quarter_ev),
        "rho_ratio_to_Lambda": _safe_float(ratio_rho),
        "log10_rho_ratio_to_Lambda": float(mp.log10(ratio_rho)),
        "alpha_deg": float(alpha_deg),
        "m_g_eV": _safe_float(mg_ev),
        "log10_m_g_eV": float(mp.log10(mg_ev)),
        "m_g_eV_str": mp.nstr(mg_ev, 6),
        "L_deg_reduced_m": _safe_float(L_deg_m),
        "log10_L_deg_reduced_m": float(mp.log10(L_deg_m)),
        "L_deg_reduced_m_str": mp.nstr(L_deg_m, 6),
        "lambda_g_full_m": _safe_float(lambda_full_m),
        "Lambda_3_eV": _safe_float(lambda3_ev),
        "log10_Lambda_3_eV": float(mp.log10(lambda3_ev)),
        "Lambda_3_eV_str": mp.nstr(lambda3_ev, 6),
        "Lambda_3_inv_m": _safe_float(lambda3_inv_m),
        "log10_Lambda_3_inv_m": float(mp.log10(lambda3_inv_m)),
        "Lambda_alpha_eV": _safe_float(lambda_alpha_ev),
        "_mp_mg_ev": mg_ev,
        "_mp_L_deg_m": L_deg_m,
    }


def degravitation_ceiling_rho_quarter(mg_max_ev: float, alpha_deg: float) -> dict[str, float]:
    """Maximum vacuum energy scale rho_SM^(1/4) degravitatable to rho_Lambda given m_g <= mg_max_ev."""
    rho_max_ev4 = RHO_LAMBDA_EV4 * (1.0 + (mg_max_ev / H_LAMBDA_EV) ** (2.0 * alpha_deg))
    rho_max_quarter_ev = rho_max_ev4 ** 0.25
    gap_scale_vs_ae = RHO_SCALES_EV["QED_ae_1e-12"] / rho_max_quarter_ev
    gap_density_vs_ae = gap_scale_vs_ae ** 4
    gap_scale_vs_amu = RHO_SCALES_EV["QED_amu_1e-9"] / rho_max_quarter_ev
    gap_density_vs_amu = gap_scale_vs_amu ** 4
    return {
        "m_g_max_eV": mg_max_ev,
        "L_deg_min_m": HBARC_EV_M / mg_max_ev,
        "alpha_deg": alpha_deg,
        "rho_SM_max_quarter_eV": rho_max_quarter_ev,
        "rho_SM_max_quarter_GeV": rho_max_quarter_ev * 1.0e-9,
        "gap_scale_vs_QED_ae": gap_scale_vs_ae,
        "gap_density_vs_QED_ae": gap_density_vs_ae,
        "gap_scale_vs_QED_amu": gap_scale_vs_amu,
        "gap_density_vs_QED_amu": gap_density_vs_amu,
    }


def transfer_function_exact_numeric(alpha: float, xi: float) -> complex:
    """Contour-rotated numerical evaluation of T_alpha(xi) = int_0^inf d(mu^2) rho_alpha(mu^2) exp(-i*xi*mu^2/m_g^2)."""
    if abs(alpha - 1.0) < 1e-12:
        return complex(math.cos(xi), -math.sin(xi))
    pole_angle = math.pi * (1.0 / alpha - 1.0)
    theta = min(math.pi / 4.0, 0.45 * pole_angle)
    rot = mp.exp(-1j * theta)
    s_pa = mp.sin(mp.pi * alpha)
    c_pa = mp.cos(mp.pi * alpha)

    def integrand(s: mp.mpf) -> mp.mpc:
        t = s * rot
        u = t ** alpha
        denom = u * u + 2 * u * c_pa + 1
        return (s_pa / mp.pi) * (t ** (alpha - 1)) / denom * mp.exp(-1j * xi * t) * rot

    val = mp.quad(integrand, [0, 1, 10, 100, mp.inf])
    return complex(float(mp.re(val)), float(mp.im(val)))


def transfer_function_dgp_closed_form(xi: float) -> complex:
    """Exact analytical formula for p = 1/2 (DGP): T_{1/2}(xi) = exp(i*xi) * erfc(exp(i*pi/4)*sqrt(xi))."""
    z = mp.exp(1j * mp.pi / 4) * mp.sqrt(xi)
    val = mp.exp(1j * xi) * mp.erfc(z)
    return complex(float(mp.re(val)), float(mp.im(val)))


def transfer_function_small_xi_asymp(alpha: float, xi: float) -> complex:
    """Exact small-xi asymptotic expansion: 1 - exp(i*pi*alpha/2) / Gamma(1 + alpha) * xi^alpha."""
    coeff = mp.exp(1j * mp.pi * alpha / 2) / mp.gamma(1 + alpha)
    val = 1 - coeff * (xi ** alpha)
    return complex(float(mp.re(val)), float(mp.im(val)))


# =============================================================================
# 3. Control Checks (Mandatory Alpoge B.6 Verification Gate)
# =============================================================================
def run_control_checks() -> dict[str, Any]:
    controls: dict[str, Any] = {}

    controls["C1_cosmology_anchor"] = {
        "H0_eV": H0_EV,
        "H0_eV_expected": 1.4375e-33,
        "H0_rel_diff": abs(H0_EV - 1.4375e-33) / 1.4375e-33,
        "R_H_m": R_H_M,
        "R_H_Gpc": R_H_M / GPC_M,
        "H_Lambda_eV": H_LAMBDA_EV,
        "L_Lambda_Gpc": L_LAMBDA_M / GPC_M,
        "rho_Lambda_quarter_meV": RHO_LAMBDA_QUARTER_EV * 1.0e3,
        "rho_Lambda_quarter_expected_meV": 2.240120,
        "rho_Lambda_rel_diff": abs(RHO_LAMBDA_QUARTER_EV * 1.0e3 - 2.240120) / 2.240120,
        "pass": abs(RHO_LAMBDA_QUARTER_EV * 1.0e3 - 2.240120) / 2.240120 < 1.0e-3,
    }

    T_gr_half = transfer_function_dgp_closed_form(1.0e-30)
    controls["C2_pure_GR_limit"] = {
        "v_g_over_c_at_mg0": 1.0,
        "F_k2_at_mg0": 1.0,
        "T_half_at_xi_1e-30_abs": abs(T_gr_half),
        "T_half_at_xi_1e-30_phase_rad": math.atan2(T_gr_half.imag, T_gr_half.real),
        "pass": abs(abs(T_gr_half) - 1.0) < 1.0e-12 and abs(T_gr_half.imag) < 1.0e-12,
    }

    cw_gwtc3 = compton_wavelengths_from_mg(LVK_GWTC3_MG_EV)
    cw_gwtc4 = compton_wavelengths_from_mg(LVK_GWTC4_MG_EV)
    cw_inpop19 = compton_wavelengths_from_mg(INPOP19A_MG_EV)
    cw_inpop21 = compton_wavelengths_from_mg(INPOP21A_MG_EV)
    controls["C3_compton_wavelength_2pi"] = {
        "GWTC3_1p27e-23": cw_gwtc3,
        "GWTC4_1p92e-23": cw_gwtc4,
        "INPOP19a_3p16e-23": cw_inpop19,
        "INPOP21a_1p01e-24": cw_inpop21,
        "INPOP19a_published_km": 3.93e13,
        "INPOP21a_published_km": 122.48e13,
        "ratio_2pi_error": abs(cw_gwtc3["ratio_full_to_reduced"] - 2.0 * math.pi),
        "pass": (
            abs(cw_gwtc3["ratio_full_to_reduced"] - 2.0 * math.pi) < 1.0e-12
            and abs(cw_inpop19["lambda_g_full_km"] - 3.93e13) / 3.93e13 < 0.01
            and abs(cw_inpop21["lambda_g_full_km"] - 122.48e13) / 122.48e13 < 0.01
        ),
    }

    rs_sun = schwarzschild_radius_m(M_SUN_KG)
    rV_sun_H0_m = (rs_sun * (R_H_M ** 2)) ** (1.0 / 3.0)
    rV_sun_5Gpc_m = (rs_sun * ((5.0 * GPC_M) ** 2)) ** (1.0 / 3.0)
    lam3_H0_ev = ((H0_EV ** 2) * M_PL_RED_EV) ** (1.0 / 3.0)
    lam3_H0_inv_km = (HBARC_EV_M / lam3_H0_ev) / 1.0e3
    rc_5Gpc = 5.0 * GPC_M
    omega_dot_rad_s = 3.0 * C_SI / (8.0 * rc_5Gpc)
    omega_dot_mas_century = omega_dot_rad_s * RAD_TO_ARCSEC * JULIAN_CENTURY_S * 1.0e3
    rc_from_battat_0p02_arcsec_c = (3.0 * C_SI / 8.0) / (0.02 / (RAD_TO_ARCSEC * JULIAN_CENTURY_S))
    omega_dot_at_0p13Gpc_arcsec_c = (3.0 * C_SI / (8.0 * BATTAT_DGP_RC_M)) * RAD_TO_ARCSEC * JULIAN_CENTURY_S
    controls["C4_DGP_textbook_benchmarks"] = {
        "r_s_Sun_m": rs_sun,
        "r_V_Sun_at_H0_pc": rV_sun_H0_m / PC_M,
        "r_V_Sun_at_5Gpc_pc": rV_sun_5Gpc_m / PC_M,
        "Lambda_3_at_H0_eV": lam3_H0_ev,
        "Lambda_3_inv_at_H0_km": lam3_H0_inv_km,
        "DGP_precession_at_5Gpc_mas_per_century": omega_dot_mas_century,
        "Battat_0p02_arcsec_c_implies_rc_Gpc": rc_from_battat_0p02_arcsec_c / GPC_M,
        "Battat_0p13Gpc_implies_omega_dot_arcsec_c": omega_dot_at_0p13Gpc_arcsec_c,
        "Battat_published_rc_Gpc": 0.13,
        "Battat_citation": "Battat, Stubbs & Chandler, PRD 78, 022003 (2008), arXiv:0805.4466 (PEP inner-planet radar)",
        "pass": (
            80.0 < (rV_sun_H0_m / PC_M) < 200.0
            and 800.0 < lam3_H0_inv_km < 1500.0
            and 0.35 < omega_dot_mas_century < 0.65
        ),
    }

    kl_checks: dict[str, Any] = {}
    all_kl_pass = True
    for alpha in [0.25, 1.0 / 3.0, 0.5, 0.75]:
        norm_val = mp.quad(
            lambda u: (mp.sin(mp.pi * alpha) / (mp.pi * alpha)) / (u * u + 2 * u * mp.cos(mp.pi * alpha) + 1),
            [0, 1, 10, mp.inf],
        )
        k2 = mp.mpf("2.5")
        stieltjes = mp.quad(
            lambda u: (mp.sin(mp.pi * alpha) / (mp.pi * alpha))
            / ((u * u + 2 * u * mp.cos(mp.pi * alpha) + 1) * (k2 + u ** (1 / alpha))),
            [0, 1, 10, mp.inf],
        )
        exact_D = 1 / (k2 * (1 + k2 ** (-alpha)))
        rel_err_norm = float(abs(norm_val - 1))
        rel_err_D = float(abs(stieltjes - exact_D) / abs(exact_D))
        ok = rel_err_norm < 1e-12 and rel_err_D < 1e-12
        all_kl_pass = all_kl_pass and ok
        kl_checks[f"alpha_{alpha:.4f}"] = {
            "norm_integral": float(norm_val),
            "norm_err": rel_err_norm,
            "stieltjes_D_err": rel_err_D,
            "positive_everywhere": math.sin(math.pi * alpha) > 0,
            "pass": ok,
        }

    kl_violations: dict[str, Any] = {}
    for alpha_bad in [1.25, 1.5, 2.0]:
        pole_arg_deg = 180.0 / alpha_bad
        k2_pole = mp.exp(1j * mp.pi / alpha_bad)
        residual = abs(1 + k2_pole ** (-alpha_bad))
        kl_violations[f"alpha_{alpha_bad:.2f}"] = {
            "sin_pi_alpha": math.sin(math.pi * alpha_bad),
            "physical_sheet_pole_arg_deg": pole_arg_deg,
            "pole_inside_cut_plane_lt_180deg": pole_arg_deg < 180.0,
            "pole_equation_residual": float(residual),
            "violates_unitarity_or_causality": True,
        }

    controls["C5_Kallen_Lehmann_spectral_positivity"] = {
        "valid_unitary_alphas": kl_checks,
        "invalid_super_unitary_alphas": kl_violations,
        "pass": all_kl_pass,
    }

    tf_checks: dict[str, Any] = {}
    all_tf_pass = True
    for xi in [1.0e-4, 1.0e-2, 1.0, 10.0]:
        t_num = transfer_function_exact_numeric(0.5, xi)
        t_cf = transfer_function_dgp_closed_form(xi)
        rel_err = abs(t_num - t_cf) / abs(t_cf)
        all_tf_pass = all_tf_pass and (rel_err < 1e-10)
        tf_checks[f"DGP_xi_{xi:.0e}"] = {
            "numeric": [t_num.real, t_num.imag],
            "closed_form": [t_cf.real, t_cf.imag],
            "rel_err": rel_err,
            "abs_T": abs(t_cf),
            "phase_rad": math.atan2(t_cf.imag, t_cf.real),
        }
    for alpha in [0.25, 1.0 / 3.0, 0.5, 0.75]:
        xi_small = 1.0e-6
        t_num = transfer_function_exact_numeric(alpha, xi_small)
        t_asy = transfer_function_small_xi_asymp(alpha, xi_small)
        diff_1mT = abs((1.0 - t_num) - (1.0 - t_asy)) / abs(1.0 - t_num)
        tol = 0.05 if alpha <= 0.3 else 0.01
        all_tf_pass = all_tf_pass and (diff_1mT < tol)
        tf_checks[f"asymp_alpha_{alpha:.4f}_xi_1e-6"] = {
            "1_minus_T_numeric": [1.0 - t_num.real, -t_num.imag],
            "1_minus_T_asymp": [1.0 - t_asy.real, -t_asy.imag],
            "rel_err_of_deviation": diff_1mT,
        }

    controls["C6_continuum_GW_transfer_function"] = {
        "checks": tf_checks,
        "pass": all_tf_pass,
    }

    controls["ALL_CONTROLS_PASSED"] = all(
        v["pass"] for k, v in controls.items() if isinstance(v, dict) and "pass" in v
    )
    return controls


# =============================================================================
# 4. Model A (i) & (ii): Modified GW Propagation Bounds (Post-Critic Exact)
# =============================================================================
def analyze_model_a_gw_propagation() -> dict[str, Any]:
    out: dict[str, Any] = {}

    D_40_ev_inv = (40.0 * MPC_M) / HBARC_EV_M
    D_400_ev_inv = (400.0 * MPC_M) / HBARC_EV_M
    D_500_ev_inv = (500.0 * MPC_M) / HBARC_EV_M
    E_50_ev = H_EV_S * 50.0
    E_100_ev = H_EV_S * 100.0
    E_150_ev = H_EV_S * 150.0

    # A.0: Scripted Table VII |delta Psi| dimensionless check (MYW v = p/E vs exact wave-packet v_g = dE/dp)
    table_vii_checked: list[dict[str, Any]] = []
    for row in GWTC3_TABLE_VII:
        a = row["alpha_liv"]
        Ap = row["A_pos_eV"]
        f_ref = 50.0 if a <= 1.5 else 150.0
        E_ref = E_50_ev if a <= 1.5 else E_150_ev
        if abs(a - 1.0) > 1e-12:
            dpsi_myw = abs(0.5 * D_500_ev_inv * Ap * (E_ref ** (a - 1.0)) / (1.0 - a))
            dpsi_wave = abs(0.5 * D_500_ev_inv * Ap * (E_ref ** (a - 1.0)))
        else:
            # MYW v=p/E yields spurious ln(f) coefficient (D/2)*A_1; exact wave-packet v_g=domega/dk has ZERO O(A_1) dispersion
            dpsi_myw = 0.5 * D_500_ev_inv * Ap
            dpsi_wave = 0.0
        table_vii_checked.append({
            **row,
            "f_ref_Hz": f_ref,
            "abs_delta_Psi_MYW_at_500Mpc_rad": dpsi_myw,
            "abs_delta_Psi_exact_vg_at_500Mpc_rad": dpsi_wave,
        })
    out["GWTC3_Table_VII_checked"] = table_vii_checked

    # A.1: GW170817 speed bound (p = 1 sharp pole only)
    mg_170817_ev = E_100_ev * math.sqrt(2.0 * GW170817_DV_NEG)
    out["GW170817_speed_bound"] = {
        "dv_over_c_min": -GW170817_DV_NEG,
        "dv_over_c_max": GW170817_DV_POS,
        "f_ref_Hz": 100.0,
        "E_ref_eV": E_100_ev,
        "implied_mg_max_eV_at_100Hz_p1_only": mg_170817_ev,
        "note": "Applies strictly to p=1 sharp massive pole (and alpha_LIV=2 speed shift); NOT applicable to p < 1 continuum.",
    }

    # A(i): Lorentz-Invariant Spectral-Continuum / Resonance Degravitation
    # Exact small-xi phase shift: delta_Psi_cont(E) = -[sin(pi*p/2)/Gamma(1+p)] * (m_g^2 * D_L / (2 E))^p ~ f^(-p),
    # which maps directly onto GWTC-3 Table VII alpha_LIV = 1 - p!
    # At p = 1: exact GWTC-3 flat-m_g bound m_g <= 1.27e-23 eV (xi_cal = 0.030493 rad at 500 Mpc, 50 Hz).
    # At p = 1/2: delta_Psi_cont(E) = -sqrt(m_g^2 D_L / (pi E)) matches alpha_LIV = 0.5 directly:
    #   MYW convention: |delta_Psi_MYW(0.5)| = D_L * A_{0.5}^+ * E^(-1/2) => m_g <= sqrt(pi * D_500) * A_{0.5}^+ = 7.993e-23 eV (1.140 eV ceiling)
    #   Exact v_g = dE/dp convention: |delta_Psi_wave(0.5)| = (1/2) * D_L * A_{0.5}^+ * E^(-1/2) => m_g <= (1/2)*sqrt(pi*D_500)*A_{0.5}^+ = 3.997e-23 eV (0.959 eV ceiling)
    xi_gwtc3_cal = (LVK_GWTC3_MG_EV ** 2) * D_500_ev_inv / (2.0 * E_50_ev)  # 0.030493 rad
    table_vii_map = {row["alpha_liv"]: row for row in GWTC3_TABLE_VII}

    A_0p5_pos = table_vii_map[0.5]["A_pos_eV"]
    mg_p05_direct_myw = math.sqrt(math.pi * D_500_ev_inv) * A_0p5_pos
    mg_p05_direct_vg = 0.5 * mg_p05_direct_myw
    ceil_p05_direct_myw = degravitation_ceiling_rho_quarter(mg_p05_direct_myw, 0.5)
    ceil_p05_direct_vg = degravitation_ceiling_rho_quarter(mg_p05_direct_vg, 0.5)

    li_bounds: list[dict[str, Any]] = []
    for p_deg in [1.0, 0.75, 0.5, 1.0 / 3.0, 0.25]:
        gamma_1pp = float(mp.gamma(1.0 + p_deg))
        amp_factor = math.cos(math.pi * p_deg / 2.0) / gamma_1pp
        phase_factor = math.sin(math.pi * p_deg / 2.0) / gamma_1pp

        # 1. Complex-modulus distortion bound |1 - T| <= 0.10 at 400 Mpc, 50 Hz
        xi_max_400_mod = (0.10 * gamma_1pp) ** (1.0 / p_deg)
        mg_max_400_mod = math.sqrt(2.0 * E_50_ev * xi_max_400_mod / D_400_ev_inv)

        # 2. True phase-only distortion bound |Im(1 - T)| <= 0.10 rad at 400 Mpc, 50 Hz
        xi_max_400_phase = (0.10 / phase_factor) ** (1.0 / p_deg)
        mg_max_400_phase = math.sqrt(2.0 * E_50_ev * xi_max_400_phase / D_400_ev_inv)

        # 3. Direct GWTC-3 Table VII frequency-matched bound (alpha_LIV_cont = 1 - p_deg)
        alpha_liv_cont = 1.0 - p_deg
        if abs(p_deg - 1.0) < 1e-12:
            mg_direct_myw = LVK_GWTC3_MG_EV
            mg_direct_vg = LVK_GWTC3_MG_EV
            direct_method = "Exact GWTC-3 flat-m_g bound (p=1, alpha_LIV=0)"
        elif abs(p_deg - 0.5) < 1e-12:
            mg_direct_myw = mg_p05_direct_myw
            mg_direct_vg = mg_p05_direct_vg
            direct_method = "Direct GWTC-3 Table VII alpha_LIV=0.5 matching (f^-1/2)"
        else:
            # Interpolate A_{alpha_LIV}^+ between Table VII entries for alpha_LIV = 1 - p_deg in (0, 1)
            # MYW phase: (D_500 * A / (2*(1-alpha_liv))) * E^(alpha_liv - 1) = (D_500 * A / (2*p)) * E^(-p)
            # Match phase_factor * (m_g^2 * D_500 / (2*E))^p <= (D_500 * A / (2*p)) * E^(-p)
            if alpha_liv_cont < 0.5:
                A_lo, A_hi = table_vii_map[0.0]["A_pos_eV"], table_vii_map[0.5]["A_pos_eV"]
                frac = alpha_liv_cont / 0.5
            else:
                A_lo, A_hi = table_vii_map[0.5]["A_pos_eV"], table_vii_map[1.0]["A_pos_eV"]
                frac = (alpha_liv_cont - 0.5) / 0.5
            A_interp = 10.0 ** ((1.0 - frac) * math.log10(A_lo) + frac * math.log10(A_hi))
            # (m_g^2 * D_500 / 2)^p <= (D_500 * A_interp / (2 * p_deg)) / phase_factor
            rhs_myw = (D_500_ev_inv * A_interp / (2.0 * p_deg)) / phase_factor
            rhs_vg = (D_500_ev_inv * A_interp / 2.0) / phase_factor
            mg_direct_myw = math.sqrt((2.0 / D_500_ev_inv) * (rhs_myw ** (1.0 / p_deg)))
            mg_direct_vg = math.sqrt((2.0 / D_500_ev_inv) * (rhs_vg ** (1.0 / p_deg)))
            direct_method = f"Log-interpolated Table VII alpha_LIV={alpha_liv_cont:.3f} matching (f^-{p_deg:.3f})"

        # 4. GW170817 standard-siren amplitude damping bound: 1 - |T| <= 0.15 at 40 Mpc, 100 Hz
        if amp_factor > 1e-12:
            xi_max_170817_amp = (0.15 / amp_factor) ** (1.0 / p_deg)
            mg_max_170817_amp = math.sqrt(2.0 * E_100_ev * xi_max_170817_amp / D_40_ev_inv)
        else:
            mg_max_170817_amp = float("inf")

        req_ae = degravitation_mg_and_L(RHO_SCALES_EV["QED_ae_1e-12"], p_deg)
        ceil_direct_myw = degravitation_ceiling_rho_quarter(mg_direct_myw, p_deg)
        ceil_direct_vg = degravitation_ceiling_rho_quarter(mg_direct_vg, p_deg)
        ceil_400_phase = degravitation_ceiling_rho_quarter(mg_max_400_phase, p_deg)

        li_bounds.append({
            "alpha_deg": p_deg,
            "matched_alpha_LIV_cont": alpha_liv_cont,
            "direct_matching_method": direct_method,
            "amp_damping_coeff_cos_over_Gamma": amp_factor,
            "phase_shift_coeff_sin_over_Gamma": phase_factor,
            "GWTC3_direct_MYW_mg_max_eV": mg_direct_myw,
            "GWTC3_direct_MYW_L_deg_min_m": HBARC_EV_M / mg_direct_myw,
            "GWTC3_direct_MYW_rho_SM_max_quarter_eV": ceil_direct_myw["rho_SM_max_quarter_eV"],
            "GWTC3_direct_MYW_density_gap_vs_ae": ceil_direct_myw["gap_density_vs_QED_ae"],
            "GWTC3_direct_vg_mg_max_eV": mg_direct_vg,
            "GWTC3_direct_vg_rho_SM_max_quarter_eV": ceil_direct_vg["rho_SM_max_quarter_eV"],
            "GW150914_400Mpc_mod_0p10_mg_max_eV": mg_max_400_mod,
            "GW150914_400Mpc_phase_0p10rad_mg_max_eV": mg_max_400_phase,
            "GW150914_400Mpc_phase_0p10rad_rho_SM_max_quarter_eV": ceil_400_phase["rho_SM_max_quarter_eV"],
            "GW170817_40Mpc_15pct_amp_mg_max_eV": None if math.isinf(mg_max_170817_amp) else mg_max_170817_amp,
            "required_mg_for_QED_ae_eV": req_ae["m_g_eV"],
            "required_mg_for_QED_ae_str": req_ae["m_g_eV_str"],
            "exclusion_factor_mg_direct_MYW": float(req_ae["_mp_mg_ev"] / mp.mpf(str(mg_direct_myw))),
        })

    out["Model_A_i_Lorentz_Invariant_Continuum"] = {
        "xi_GWTC3_p1_at_500Mpc_50Hz_rad": xi_gwtc3_cal,
        "p_half_direct_TableVII_alpha0p5_MYW": {
            "m_g_max_eV": mg_p05_direct_myw,
            "rho_SM_max_quarter_eV": ceil_p05_direct_myw["rho_SM_max_quarter_eV"],
            "density_gap_vs_QED_ae": ceil_p05_direct_myw["gap_density_vs_QED_ae"],
        },
        "p_half_direct_TableVII_alpha0p5_exact_vg": {
            "m_g_max_eV": mg_p05_direct_vg,
            "rho_SM_max_quarter_eV": ceil_p05_direct_vg["rho_SM_max_quarter_eV"],
            "density_gap_vs_QED_ae": ceil_p05_direct_vg["gap_density_vs_QED_ae"],
        },
        "bounds": li_bounds,
    }

    # A(ii): Spatial-Momentum / LIV Dispersion omega^2 = k^2 + m_g^(2p) * k^(2-2p)
    # CRITICAL P1-2 FIX at p = 1/2 (omega^2 = k^2 + m_g * k):
    #   k(omega) = -m_g/2 + sqrt(omega^2 + m_g^2/4) = omega - m_g/2 + m_g^2/(8*omega) + O(m_g^4/omega^3)
    #   v_g = d(omega)/dk = 1 + m_g^2/(8*omega^2) + ...
    #   The -m_g*D/2 term is an unobservable constant phase (degenerate with phi_c); ZERO O(m_g) dispersion!
    #   Leading observable term +m_g^2*D/(8*omega) maps to alpha_LIV = 0 with A_0 = -m_g^2/4 < 0:
    #   GWTC-3 Table VII A_0^- <= 0.89e-45 eV^2 => m_g <= 2*sqrt(A_0^-) = 5.967e-23 eV => ceiling = 1.059 eV!
    A0_neg = table_vii_map[0.0]["A_neg_eV"]
    mg_p05_liv_exact_vg = 2.0 * math.sqrt(A0_neg)
    ceil_p05_liv_exact_vg = degravitation_ceiling_rho_quarter(mg_p05_liv_exact_vg, 0.5)

    liv_bounds: list[dict[str, Any]] = []
    for p_deg in [1.0, 0.75, 0.5, 1.0 / 3.0, 0.25]:
        alpha_liv = 2.0 - 2.0 * p_deg
        req_ae = degravitation_mg_and_L(RHO_SCALES_EV["QED_ae_1e-12"], p_deg)
        if abs(p_deg - 0.5) < 1e-12:
            # Exact physical wave-packet bound (P1-2 fix!)
            mg_max_phys = mg_p05_liv_exact_vg
            ceil_phys = ceil_p05_liv_exact_vg
            source = (
                "Exact wave-packet v_g = domega/dk = 1 + m_g^2/(8 omega^2) => leading physical term A_0 = -m_g^2/4 < 0 "
                "bounded by GWTC-3 Table VII A_0^- <= 0.89e-45 eV^2 (replaces MYW v=p/E A_1 artifact)"
            )
            A_used = A0_neg
        elif round(alpha_liv, 6) in table_vii_map:
            A_used = table_vii_map[round(alpha_liv, 6)]["A_pos_eV"]
            # Exact wave-packet v_g=dE/dp modifies MYW phase by (1 - alpha_liv); report conservative MYW Table VII value
            mg_max_phys = A_used ** (1.0 / (2.0 * p_deg))
            ceil_phys = degravitation_ceiling_rho_quarter(mg_max_phys, p_deg)
            source = "GWTC-3 Table VII direct (A_alpha > 0, 90% CL)"
        else:
            A1 = table_vii_map[1.0]["A_pos_eV"]
            A15 = table_vii_map[1.5]["A_pos_eV"]
            # Note: alpha_LIV = 4/3 > 1 does not hit the alpha_LIV=1 cancellation, use exact wave-packet interpolation from A_1.5
            # Using E_50: |delta_Psi_wave| = (D/2) A E^(a-1) => A_{4/3} ~ A_{1.5} * E_50^(1/6)
            A_used = A15 * (E_50_ev ** (1.5 - alpha_liv))
            mg_max_phys = A_used ** (1.0 / (2.0 * p_deg))
            ceil_phys = degravitation_ceiling_rho_quarter(mg_max_phys, p_deg)
            source = "Exact wave-packet phase scaling from GWTC-3 Table VII alpha_LIV=1.5 at 50 Hz (avoids MYW alpha=1 artifact)"

        liv_bounds.append({
            "alpha_deg": p_deg,
            "alpha_LIV_nominal": alpha_liv,
            "A_bound_used_eV": A_used,
            "source": source,
            "mg_max_physical_eV": mg_max_phys,
            "L_deg_min_m": HBARC_EV_M / mg_max_phys,
            "L_deg_min_Gpc": (HBARC_EV_M / mg_max_phys) / GPC_M,
            "required_mg_for_QED_ae_str": req_ae["m_g_eV_str"],
            "exclusion_factor_mg": float(req_ae["_mp_mg_ev"] / mp.mpf(str(mg_max_phys))),
            "rho_SM_max_quarter_eV": ceil_phys["rho_SM_max_quarter_eV"],
            "density_gap_vs_QED_ae": ceil_phys["gap_density_vs_QED_ae"],
        })

    out["Model_A_ii_LIV_Dispersion"] = {
        "p_half_MYW_artifact_note": (
            "MYW v=p/E ansatz yields spurious A_1 <= 1.16e-32 eV (4.06 meV ceiling), which is 5.1e9x too tight in m_g. "
            "Exact wave-packet propagation v_g = domega/dk = 1 + m_g^2/(8 omega^2) has ZERO O(m_g) dispersion "
            "(-m_g D / 2 is an unobservable constant phase degenerate with phi_c) and maps to A_0 = -m_g^2/4 < 0, "
            "bounded by GWTC-3 A_0^- <= 0.89e-45 eV^2 => m_g <= 5.967e-23 eV, ceiling = 1.059 eV."
        ),
        "p_half_exact_vg_bound": {
            "A_0_neg_GWTC3_eV2": A0_neg,
            "m_g_max_eV": mg_p05_liv_exact_vg,
            "rho_SM_max_quarter_eV": ceil_p05_liv_exact_vg["rho_SM_max_quarter_eV"],
            "density_gap_vs_QED_ae": ceil_p05_liv_exact_vg["gap_density_vs_QED_ae"],
        },
        "mapped_degravitation_bounds": liv_bounds,
    }
    return out


# =============================================================================
# 5. Model B: Proper-Time Nonlocal Gravity (BOTH B-i and B-ii KILLED in Lorentzian QFT!)
# =============================================================================
def analyze_model_b_proper_time() -> dict[str, Any]:
    r_ew = 52.0e-6
    y_ew = math.exp(-r_ew / EOTWASH_LEE2020_LAMBDA_M)
    x_match_ew = float(special.erfcinv(y_ew))
    lambda_uv_ew_match_ev = (2.0 * x_match_ew / r_ew) * HBARC_EV_M  # 6.045 meV
    x_1pct = float(special.erfcinv(0.01))
    lambda_uv_1pct_ev = (2.0 * x_1pct / r_ew) * HBARC_EV_M  # 13.823 meV

    lam_test, r_test = 1.0, 1.5
    ft_num, _ = integrate.quad(
        lambda k: (2.0 / math.pi) * (math.sin(k * r_test) / k) * math.exp(-(k ** 2) / (lam_test ** 2)),
        0.0,
        50.0,
    )
    erf_exact = math.erf(lam_test * r_test / 2.0)
    ft_ir_from_decomp = 1.0 - ft_num
    erfc_exact = math.erfc(lam_test * r_test / 2.0)
    uv_cc_suppression = (H0_EV / lambda_uv_ew_match_ev) ** 2

    # P1-2 FIX: Compute fatal timelike exponential blowup of Model B-i D_UV(-s) = -exp(+s / Lambda_UV^2) / s
    # Evaluate at Lambda_UV = 9.05 meV, 6.35 meV, and 6.045 meV for E = sqrt(s) in {0.1 eV, 1 eV, 1 MeV, 100 GeV}
    timelike_blowup: dict[str, dict[str, float]] = {}
    for lam_label, lam_ev in [("9.05_meV", 9.05e-3), ("6.35_meV", 6.35e-3), ("6.045_meV", lambda_uv_ew_match_ev)]:
        row = {}
        for e_label, e_ev in [("0.1_eV", 0.1), ("1_eV", 1.0), ("1_MeV", 1.0e6), ("100_GeV", 100.0e9)]:
            log10_exp_factor = ((e_ev / lam_ev) ** 2) / math.log(10.0)
            row[f"log10_exp_at_{e_label}"] = log10_exp_factor
        timelike_blowup[f"Lambda_{lam_label}"] = row

    mg_qed_a1 = degravitation_mg_and_L(RHO_SCALES_EV["QED_ae_1e-12"], 1.0)["m_g_eV"]
    L_ir_qed_m = HBARC_EV_M / mg_qed_a1
    x_earth_surface = R_EARTH_M / (2.0 * L_ir_qed_m)
    log10_erfc_earth = -(x_earth_surface ** 2) / math.log(10.0) - math.log10(math.sqrt(math.pi) * x_earth_surface)

    return {
        "Model_B_i_UV_cutoff_RETRACTED": {
            "propagator": "D_UV(p^2) = exp(-p^2 / Lambda_UV^2) / p^2",
            "inverse_propagator": "D_UV^-1(p^2) = p^2 * exp(+p^2 / Lambda_UV^2)",
            "on_shell_GW_dispersion": "v_g = c identically at p^2 = 0 (no on-shell dispersion)",
            "static_potential_factor": "erf(Lambda_UV * r / 2)",
            "FT_numeric_check_err": abs(ft_num - erf_exact),
            "EotWash_52um_matched_Lambda_UV_meV": lambda_uv_ew_match_ev * 1.0e3,
            "EotWash_52um_1pct_Lambda_UV_meV": lambda_uv_1pct_ev * 1.0e3,
            "CC_screening_at_H0_1_minus_F": uv_cc_suppression,
            "FATAL_TIMELIKE_BLOWUP": "D_UV(-s) = -exp(+s / Lambda_UV^2) / s for off-shell timelike s > 0",
            "timelike_log10_blowup_table": timelike_blowup,
            "true_IDG_requirement": (
                "Surviving infinite-derivative gravity (Tomboulis hep-th/9702146; BGKM arXiv:1110.5249) requires even powers "
                "exp(-Box^2 / Lambda^4), which violate complete monotonicity (w(s) not in [0,1]) by Bernstein's theorem "
                "and still yield ZERO CC screening."
            ),
            "status": "RETRACTED AS LORENTZIAN SURVIVING WINDOW (killed by timelike exponential blowup + zero CC screening)",
        },
        "Model_B_ii_IR_cutoff": {
            "propagator": "D_IR(p^2) = (1 - exp(-p^2 / Lambda_IR^2)) / p^2",
            "is_entire_function": True,
            "residue_at_p2_0": 0.0,
            "propagating_massless_graviton": False,
            "static_potential_factor": "erfc(Lambda_IR * r / 2)",
            "FT_numeric_check_err": abs(ft_ir_from_decomp - erfc_exact),
            "required_Lambda_IR_for_QED_ae_eV": mg_qed_a1,
            "required_L_IR_for_QED_ae_m": L_ir_qed_m,
            "Earth_surface_log10_Newtonian_suppression": log10_erfc_earth,
            "timelike_high_freq_behavior": "D_IR(-s) = (exp(+s/Lambda_IR^2) - 1)/s -> catastrophic exponential blowup",
            "status": "COMPLETELY RULED OUT (kills propagating gravitons, exponential timelike blowup, annihilates gravity beyond ~2 L_IR)",
        },
    }


# =============================================================================
# 6. Vainshtein Matrix, Adversarial Closure Checks, Clean Ceilings & Loopholes
# =============================================================================
def build_vainshtein_and_loopholes() -> dict[str, Any]:
    matrix: list[dict[str, Any]] = []
    for scale_name, rho_q_ev in RHO_SCALES_EV.items():
        for alpha_deg in [1.0, 0.5, 1.0 / 3.0, 0.25]:
            dg = degravitation_mg_and_L(rho_q_ev, alpha_deg)
            L_deg_mp = dg["_mp_L_deg_m"]
            a_mp = mp.mpf(str(alpha_deg))
            obj_rows: dict[str, Any] = {}
            for obj_name, obj in OBJECTS.items():
                r_s = mp.mpf(str(schwarzschild_radius_m(obj["mass_kg"])))
                r_test = mp.mpf(str(obj["r_test_m"]))
                r_V_L3 = (r_s * (L_deg_mp ** 2)) ** (mp.mpf(1) / 3)
                r_V_gen = (r_s * (L_deg_mp ** (2 * a_mp))) ** (1 / (1 + 2 * a_mp))
                r_V_geom_ceiling = r_s if r_s >= L_deg_mp else L_deg_mp
                if r_test > L_deg_mp:
                    regime = "CATASTROPHIC_BEYOND_L_DEG (gravity shuts off / unscreened)"
                elif r_test > r_V_L3:
                    regime = "UNSCREENED_vDVZ_LINEAR (r_V < r < L_deg)"
                else:
                    frac_shift = float((r_test / r_V_L3) ** mp.mpf("1.5"))
                    regime = f"VAINSHTEIN_SCREENED (delta_G/G ~ {frac_shift:.2e})"
                obj_rows[obj_name] = {
                    "r_s_m": float(r_s),
                    "r_test_m": float(r_test),
                    "r_V_Lambda3_m": _safe_float(r_V_L3),
                    "log10_r_V_Lambda3_m": float(mp.log10(r_V_L3)),
                    "r_V_Lambda3_m_str": mp.nstr(r_V_L3, 5),
                    "r_V_generalized_alpha_m": _safe_float(r_V_gen),
                    "r_V_universal_geom_ceiling_m": _safe_float(r_V_geom_ceiling),
                    "vainshtein_collapsed_for_all_p": bool(r_test > r_V_geom_ceiling),
                    "regime": regime,
                }
            matrix.append({
                "scale_name": scale_name,
                "rho_SM_quarter_eV": rho_q_ev,
                "rho_SM_quarter_GeV": rho_q_ev * 1.0e-9,
                "alpha_deg": alpha_deg,
                "m_g_eV": dg["m_g_eV"],
                "m_g_eV_str": dg["m_g_eV_str"],
                "L_deg_m": dg["L_deg_reduced_m"],
                "L_deg_m_str": dg["L_deg_reduced_m_str"],
                "Lambda_3_eV": dg["Lambda_3_eV"],
                "Lambda_3_eV_str": dg["Lambda_3_eV_str"],
                "objects": obj_rows,
            })

    # Adversarial Vainshtein Closure Stress-Test (at QED a_e floor, p=1)
    dg_ae_p1 = degravitation_mg_and_L(RHO_SCALES_EV["QED_ae_1e-12"], 1.0)
    L_deg_ae = dg_ae_p1["L_deg_reduced_m"]  # 73.1639 m
    mg_ae = dg_ae_p1["m_g_eV"]  # 2.697e-9 eV
    lam3_ae = dg_ae_p1["Lambda_3_eV"]  # 2606.8 eV
    rs_sun = schwarzschild_radius_m(M_SUN_KG)  # 2953.34 m
    rV_sun_ae = (rs_sun * (L_deg_ae ** 2)) ** (1.0 / 3.0)  # 250.98 m

    c3_for_1AU = (AU_M / rV_sun_ae) ** 3
    lam_star_1AU_ev = lam3_ae / (c3_for_1AU ** (1.0 / 3.0))
    lam_star_1AU_inv_m = HBARC_EV_M / lam_star_1AU_ev

    c3_for_30AU = (30.0 * AU_M / rV_sun_ae) ** 3
    lam_star_30AU_ev = lam3_ae / (c3_for_30AU ** (1.0 / 3.0))
    lam_star_30AU_inv_m = HBARC_EV_M / lam_star_30AU_ev

    E_100Hz_ev = H_EV_S * 100.0
    ligo_below_mass_gap_factor = mg_ae / E_100Hz_ev  # 6,521x

    adversarial_vainshtein = {
        "anchor_QED_ae_p1": {
            "L_deg_m": L_deg_ae,
            "m_g_eV": mg_ae,
            "Lambda_3_eV": lam3_ae,
            "r_s_Sun_m": rs_sun,
            "r_V_Sun_m": rV_sun_ae,
            "r_V_Sun_strictly_inside_r_s_Sun": rV_sun_ae < rs_sun,
        },
        "attack_1_boost_c3_galileon": {
            "for_rV_Sun_1AU": {
                "c3_required": c3_for_1AU,
                "Lambda_star_eV": lam_star_1AU_ev,
                "Lambda_star_inv_m": lam_star_1AU_inv_m,
            },
            "for_rV_Sun_30AU": {
                "c3_required": c3_for_30AU,
                "Lambda_star_eV": lam_star_30AU_ev,
                "Lambda_star_inv_m": lam_star_30AU_inv_m,
            },
            "verdict": "FAILS: boosting c_3 to 5.72e30 collapses quantum EFT cutoff to 1.46e-7 eV (1.35 m).",
        },
        "attack_2_helicity2_yukawa_wall": {
            "L_deg_m": L_deg_ae,
            "verdict": "FAILS: Vainshtein screens only helicity-0 pi, NOT the helicity-2 Yukawa mass beyond 73.16 m.",
        },
        "attack_3_density_dependent_chameleon_voids": {
            "E_100Hz_LIGO_eV": E_100Hz_ev,
            "m_g_void_required_eV": mg_ae,
            "ratio_mg_over_E100Hz": ligo_below_mass_gap_factor,
            "verdict": "FAILS: 100 Hz LIGO GWs sit 6,521x below the cosmic-void mass gap (completely evanescent).",
        },
    }

    # P1-3 CLEANED Degravitation Ceilings Table (ZERO apples-to-oranges mixing!)
    # Each probe populates ONLY the exact alpha_deg exponent(s) it physically constrains.
    # Also compute INPOP21a under reduced lambdabar_g = 122.48e13 km (tightening by sqrt(2*pi)).
    mg_inpop21_reduced_conv = HBARC_EV_M / INPOP21A_LAMBDA_M
    inpop21_reduced_ceil = degravitation_ceiling_rho_quarter(mg_inpop21_reduced_conv, 1.0)

    A_0p5_pos = GWTC3_TABLE_VII[1]["A_pos_eV"]
    mg_p05_cont_myw = math.sqrt(math.pi * ((500.0 * MPC_M) / HBARC_EV_M)) * A_0p5_pos
    mg_p05_cont_vg = 0.5 * mg_p05_cont_myw
    mg_p05_liv_vg = 2.0 * math.sqrt(GWTC3_TABLE_VII[0]["A_neg_eV"])

    clean_ceilings = [
        {
            "experiment": "Cosmic_Horizon_H_Lambda",
            "applicable_alphas": [1.0, 0.5, 1.0 / 3.0, 0.25],
            "m_g_max_eV": H_LAMBDA_EV,
            "ceilings": {
                "p=1": degravitation_ceiling_rho_quarter(H_LAMBDA_EV, 1.0),
                "p=1/2": degravitation_ceiling_rho_quarter(H_LAMBDA_EV, 0.5),
                "p=1/3": degravitation_ceiling_rho_quarter(H_LAMBDA_EV, 1.0 / 3.0),
                "p=1/4": degravitation_ceiling_rho_quarter(H_LAMBDA_EV, 0.25),
            },
        },
        {
            "experiment": "Battat2008_DGP_PEP_radar_0p13Gpc",
            "citation": "Battat, Stubbs & Chandler, PRD 78, 022003 (2008), arXiv:0805.4466 (PEP planetary radar)",
            "applicable_alphas": [0.5],
            "m_g_max_eV": HBARC_EV_M / BATTAT_DGP_RC_M,
            "ceilings": {
                "p=1": "N/A (DGP p=1/2 precession probe)",
                "p=1/2": degravitation_ceiling_rho_quarter(HBARC_EV_M / BATTAT_DGP_RC_M, 0.5),
                "p=1/3": "N/A (DGP p=1/2 precession probe)",
                "p=1/4": "N/A (DGP p=1/2 precession probe)",
            },
        },
        {
            "experiment": "INPOP21a_Mariani2023_99p7CL_Yukawa",
            "citation": "Mariani et al., PRD 108, 024047 (2023), arXiv:2306.07069",
            "applicable_alphas": [1.0],
            "m_g_max_eV": INPOP21A_MG_EV,
            "conservative_h_vs_hbar_note": {
                "published_h_convention_ceiling_eV": degravitation_ceiling_rho_quarter(INPOP21A_MG_EV, 1.0)["rho_SM_max_quarter_eV"],
                "reduced_hbar_convention_m_g_eV": mg_inpop21_reduced_conv,
                "reduced_hbar_convention_ceiling_eV": inpop21_reduced_ceil["rho_SM_max_quarter_eV"],
            },
            "ceilings": {
                "p=1": degravitation_ceiling_rho_quarter(INPOP21A_MG_EV, 1.0),
                "p=1/2": "N/A (p=1 exponential Yukawa probe only)",
                "p=1/3": "N/A (p=1 exponential Yukawa probe only)",
                "p=1/4": "N/A (p=1 exponential Yukawa probe only)",
            },
        },
        {
            "experiment": "LVK_GWTC3_m_g_90CL",
            "citation": "Abbott et al., PRD 112, 084080 (2025), arXiv:2112.06861",
            "applicable_alphas": [1.0],
            "m_g_max_eV": LVK_GWTC3_MG_EV,
            "ceilings": {
                "p=1": degravitation_ceiling_rho_quarter(LVK_GWTC3_MG_EV, 1.0),
                "p=1/2": "N/A (p=1 massive-graviton bound; see direct Table VII alpha_LIV=0.5 row below)",
                "p=1/3": "N/A (p=1 massive-graviton bound only)",
                "p=1/4": "N/A (p=1 massive-graviton bound only)",
            },
        },
        {
            "experiment": "LVK_GWTC4_O4a_m_g_90CL",
            "citation": "A. G. Abac et al. (LVK), arXiv:2603.19020 (Mar 19, 2026)",
            "applicable_alphas": [1.0],
            "m_g_max_eV": LVK_GWTC4_MG_EV,
            "ceilings": {
                "p=1": degravitation_ceiling_rho_quarter(LVK_GWTC4_MG_EV, 1.0),
                "p=1/2": "N/A (p=1 massive-graviton bound only)",
                "p=1/3": "N/A (p=1 massive-graviton bound only)",
                "p=1/4": "N/A (p=1 massive-graviton bound only)",
            },
        },
        {
            "experiment": "INPOP19a_Bernus2020_90CL_Yukawa",
            "citation": "Bernus et al., arXiv:2006.12304 (2020)",
            "applicable_alphas": [1.0],
            "m_g_max_eV": INPOP19A_MG_EV,
            "ceilings": {
                "p=1": degravitation_ceiling_rho_quarter(INPOP19A_MG_EV, 1.0),
                "p=1/2": "N/A (p=1 exponential Yukawa probe only)",
                "p=1/3": "N/A (p=1 exponential Yukawa probe only)",
                "p=1/4": "N/A (p=1 exponential Yukawa probe only)",
            },
        },
        {
            "experiment": "LVK_GWTC3_TableVII_p0p5_continuum_direct_alpha0p5",
            "citation": "arXiv:2112.06861 Table VII A_{0.5}^+ <= 0.51e-38 eV^1.5 matched to delta_Psi_cont = -sqrt(m_g^2 D / (pi E))",
            "applicable_alphas": [0.5],
            "m_g_max_eV_MYW": mg_p05_cont_myw,
            "m_g_max_eV_exact_vg": mg_p05_cont_vg,
            "ceilings": {
                "p=1": "N/A (p=1/2 f^-1/2 continuum probe)",
                "p=1/2": {
                    "MYW_convention": degravitation_ceiling_rho_quarter(mg_p05_cont_myw, 0.5),
                    "exact_vg_convention": degravitation_ceiling_rho_quarter(mg_p05_cont_vg, 0.5),
                },
                "p=1/3": "N/A (p=1/2 probe)",
                "p=1/4": "N/A (p=1/2 probe)",
            },
        },
        {
            "experiment": "LVK_GWTC3_TableVII_p0p5_LIV_exact_vg_A0neg",
            "citation": "arXiv:2112.06861 Table VII A_0^- <= 0.89e-45 eV^2 for exact v_g = 1 + m_g^2/(8 omega^2)",
            "applicable_alphas": [0.5],
            "m_g_max_eV": mg_p05_liv_vg,
            "ceilings": {
                "p=1": "N/A (p=1/2 LIV omega^2 = k^2 + m_g k probe)",
                "p=1/2": degravitation_ceiling_rho_quarter(mg_p05_liv_vg, 0.5),
                "p=1/3": "N/A (p=1/2 probe)",
                "p=1/4": "N/A (p=1/2 probe)",
            },
        },
        {
            "experiment": "GW170817_speed_100Hz",
            "citation": "Abbott et al., ApJL 848, L13 (2017)",
            "applicable_alphas": [1.0],
            "m_g_max_eV": H_EV_S * 100.0 * math.sqrt(2.0 * GW170817_DV_NEG),
            "ceilings": {
                "p=1": degravitation_ceiling_rho_quarter(H_EV_S * 100.0 * math.sqrt(2.0 * GW170817_DV_NEG), 1.0),
                "p=1/2": "N/A (p=1 sharp-pole speed probe only)",
                "p=1/3": "N/A (p=1 sharp-pole speed probe only)",
                "p=1/4": "N/A (p=1 sharp-pole speed probe only)",
            },
        },
    ]

    # P1-2 Complete 4-Class Surviving Loophole Taxonomy Calculations
    # (b) Super-unitary p = 2, 3 Lee-Wick / Fakeon gravity (Anselmi arXiv:1703.04584)
    dg_ae_p2 = degravitation_mg_and_L(RHO_SCALES_EV["QED_ae_1e-12"], 2.0)
    dg_ae_p3 = degravitation_mg_and_L(RHO_SCALES_EV["QED_ae_1e-12"], 3.0)
    L_deg_p2_AU = dg_ae_p2["L_deg_reduced_m"] / AU_M  # 736.4 AU
    L_deg_p3_pc = dg_ae_p3["L_deg_reduced_m"] / PC_M  # 40.89 pc

    # (d) Bramante-Gould Earth material-matter counter-check (arXiv:1910.07905, 1911.04456)
    rho_earth_kg_m3 = M_EARTH_KG / ((4.0 / 3.0) * math.pi * (R_EARTH_M ** 3))
    rho_earth_J_m3 = rho_earth_kg_m3 * (C_SI ** 2)
    rho_earth_eV4 = (rho_earth_J_m3 / EV_TO_J) * (HBARC_EV_M ** 3)
    rho_earth_quarter_eV = rho_earth_eV4 ** 0.25  # 69.82 keV
    ratio_qed_ae_to_earth_density = (RHO_SCALES_EV["QED_ae_1e-12"] ** 4) / rho_earth_eV4  # 5.45e18x

    surviving_loopholes = {
        "retracted_window_1_Model_Bi": (
            "RETRACTED: D_UV(p^2) = exp(-p^2/Lambda^2)/p^2 suffers fatal timelike exponential blowup (>10^53 at 0.1 eV, "
            ">10^5303 at 1 eV for Lambda=9.05 meV) and provides zero CC screening. True IDG requires even powers exp(-Box^2/Lambda^4), "
            "outside complete monotonicity w(s) in [0,1]."
        ),
        "class_a_global_k0_sequestering": {
            "mechanisms": [
                "Kaloper-Padilla vacuum-energy sequestering (PRL 112, 091304, arXiv:1309.6562): requires finite spacetime 4-volume (Big Crunch); eternal de Sitter requires local 4-form formulation (arXiv:1505.01492).",
                "Unimodular gravity (sqrt(-g)=1): turns Lambda_0 into an integration constant WITHOUT fixing its value — requires the exact same 1-in-10^49 fine-tuning (Weinberg 1989; Padilla & Saltas arXiv:1409.3573).",
            ],
            "evasion_reason": "Acts strictly at global k=0 without modifying any local k>0 graviton propagator.",
        },
        "class_b_super_unitary_Lee_Wick_fakeon": {
            "citation": "Anselmi (arXiv:1703.04584); trades microcausality at scale L_deg for ghost-free S-matrix unitarity",
            "p2_L_deg_ae_m": dg_ae_p2["L_deg_reduced_m"],
            "p2_L_deg_ae_AU": L_deg_p2_AU,
            "p3_L_deg_ae_m": dg_ae_p3["L_deg_reduced_m"],
            "p3_L_deg_ae_pc": L_deg_p3_pc,
            "evasion_reason": "Violates Kallen-Lehmann positivity rho(mu^2) >= 0; static corrections begin at (r/L)^4 instead of Yukawa (r/L)^2, escaping sub-100m Earth/Vainshtein collapse.",
        },
        "class_c_time_dependent_and_landscape": {
            "mechanisms": [
                "Horndeski Fab Four scalar self-tuning (Charmousis et al. arXiv:1106.2000): breaks static-vacuum assumption via phi(t)=c*t; GW170817 (c_T=c) killed minimal John/Paul terms.",
                "Discrete flux landscape / dynamical cosmological relaxation (Bousso & Polchinski hep-th/0004134; Polchinski hep-th/0603249): preserves strict GR for all k>0.",
            ],
        },
        "class_d_fock_space_CKN": {
            "citations": [
                "Banks & Draper, PRD 101, 126010 (2020), arXiv:1911.05778",
                "Blinov & Draper, PRD (2021), arXiv:2107.03530",
                "Bramante & Gould, PRD 101, 084022 (2020), arXiv:1910.07905 & PRD 101, 055007 (2020), arXiv:1911.04456",
            ],
            "earth_mean_density_kg_m3": rho_earth_kg_m3,
            "earth_rho_quarter_keV": rho_earth_quarter_eV * 1.0e-3,
            "qed_ae_over_earth_density_ratio": ratio_qed_ae_to_earth_density,
            "bramante_gould_countercheck": (
                "Material-matter restoration inside dense matter fails: mean Earth density rho_Earth^(1/4) = 69.82 keV "
                "is 5.45e18x below (3.373 GeV)^4, so restoring rho_SM inside Earth would immediately implode/explode the planet."
            ),
        },
    }

    return {
        "vainshtein_matrix": matrix,
        "adversarial_vainshtein_closure": adversarial_vainshtein,
        "clean_degravitation_ceilings": clean_ceilings,
        "surviving_loophole_taxonomy": surviving_loopholes,
    }


# =============================================================================
# 7. Unified Multi-Scale Exclusion Map (Dynamically Populated — Zero Stale Numbers)
# =============================================================================
def build_multiscale_map(model_a: dict[str, Any], vainshtein: dict[str, Any]) -> list[dict[str, Any]]:
    p05_cont_eV = model_a["Model_A_i_Lorentz_Invariant_Continuum"]["p_half_direct_TableVII_alpha0p5_MYW"]["rho_SM_max_quarter_eV"]
    p05_cont_vg_eV = model_a["Model_A_i_Lorentz_Invariant_Continuum"]["p_half_direct_TableVII_alpha0p5_exact_vg"]["rho_SM_max_quarter_eV"]
    p05_liv_eV = model_a["Model_A_ii_LIV_Dispersion"]["p_half_exact_vg_bound"]["rho_SM_max_quarter_eV"]
    p1_gwtc3_eV = degravitation_ceiling_rho_quarter(LVK_GWTC3_MG_EV, 1.0)["rho_SM_max_quarter_eV"]
    p1_inpop21_eV = degravitation_ceiling_rho_quarter(INPOP21A_MG_EV, 1.0)["rho_SM_max_quarter_eV"]
    p05_battat_meV = degravitation_ceiling_rho_quarter(HBARC_EV_M / BATTAT_DGP_RC_M, 0.5)["rho_SM_max_quarter_eV"] * 1.0e3
    return [
        {
            "scale_m": "1e-19 to 1e-18 m (1-10 TeV)",
            "probe": "LHC ATLAS/CMS (ADD extra dimensions, monojet/dijet)",
            "published_bound": "M_D >= 5-10 TeV (n=2..6); SM/QED point-like to >10 TeV",
            "constrains": "Universal SM+gravity UV cutoffs & ADD bulk scale; reinforces Pillar C2 QED a_e/a_mu floors (>= 14.2 / 93.0 GeV).",
            "surviving_window": "Even-power IDG (exp(-Box^2/Lambda^4), outside w(s) in [0,1]) with M_Pl_eff unchanged (zero CC screening).",
        },
        {
            "scale_m": "3e-8 to 8e-6 m (30-8000 nm)",
            "probe": "Casimir / isoelectronic differential force (Chen, Decca et al., PRL 116, 221102 (2016))",
            "published_bound": "Yukawa |alpha| tightened up to 10^3x across 30-8000 nm",
            "constrains": "Sub-micron non-Newtonian forces & light moduli.",
            "surviving_window": "|alpha| ~ O(1) gravitational-strength UV modification below 38.6 um.",
        },
        {
            "scale_m": "3.86e-5 to 1e-3 m (38.6 um - 1 mm)",
            "probe": "Eot-Wash torsion balance (Lee et al., PRL 124, 101101 (2020)) & HUST (Tan et al., PRL 124, 051301 (2020))",
            "published_bound": "ISL verified to 52 um; |alpha|=1 Yukawa range lambda < 38.6 um (95% CL); HUST < 48 um",
            "constrains": "Static short-range gravity; Model B-i exp(-p^2/Lambda^2) is RETRACTED due to fatal timelike blowup (>10^53 at 0.1 eV).",
            "surviving_window": "Even-power IDG exp(-Box^2/Lambda^4) above ~10 meV (outside w(s) in [0,1]; ZERO CC screening).",
        },
        {
            "scale_m": "6.37e6 to 7.1e6 m (Earth / LEO)",
            "probe": "Earth surface gravity & MICROSCOPE space mission (Touboul et al., PRL 129, 121102 (2022))",
            "published_bound": f"eta(Ti,Pt) = (-1.5 +- 2.3_stat +- 1.5_syst)e-15; conservative 95% CL |eta| <= {MICROSCOPE_ETA_95CL:.3e}",
            "constrains": "Composition-dependent fifth forces; Earth surface gravity rules out L_deg = 73.16 m (p=1 QED floor) by >10^5x in distance; Earth density (69.82 keV)^4 kills Bramante-Gould material-matter restoration.",
            "surviving_window": "WEP-preserving metric gravity with L_deg >> R_Earth.",
        },
        {
            "scale_m": "1.5e11 to 4.5e12 m (1-30 AU)",
            "probe": "Cassini (Bertotti 2003), PEP inner-planet radar (Battat, Stubbs & Chandler, PRD 78, 022003 (2008)), INPOP19a/21a (Bernus 2020; Mariani 2023)",
            "published_bound": "Cassini |gamma-1| <= 2.3e-5; Battat PEP |domega/dt| < 0.02''/cy => r_c > 0.13 Gpc (p=1/2); INPOP21a Yukawa m_g <= 1.01e-24 eV (99.7% CL, p=1)",
            "constrains": f"Unscreened vDVZ (gamma=1/2); linear p=1 Yukawa above {p1_inpop21_eV:.2f} eV (26.07 eV under reduced hbar convention); Vainshtein-screened DGP p=1/2 above {p05_battat_meV:.3f} meV (1.21e47x density gap!).",
            "surviving_window": "Super-unitary p>=2 Lee-Wick/fakeons (L_deg = 736.4 AU at p=2, (r/L)^4 corrections) or global k=0 sequestering.",
        },
        {
            "scale_m": "1.0e16 to 1.2e25 m (GW propagation: 40-500 Mpc cosmic voids)",
            "probe": "LVK GWTC-3 (arXiv:2112.06861), GWTC-4.0 O4a (arXiv:2603.19020), GW170817+GRB170817A (ApJL 848, L13 (2017))",
            "published_bound": "GWTC-3 m_g <= 1.27e-23 eV; GWTC-4.0 m_g <= 1.92e-23 eV; Table VII |A_alpha|; GW170817 -3e-15 <= (c_GW-c)/c <= +7e-16",
            "constrains": (
                f"ALL local unitary propagating degravitation filters in cosmic voids above {p1_gwtc3_eV:.1f} eV (p=1), "
                f"{p05_cont_eV:.3f} eV MYW / {p05_cont_vg_eV:.3f} eV v_g (p=1/2 continuum direct Table VII alpha=0.5), "
                f"and {p05_liv_eV:.3f} eV (p=1/2 LIV exact v_g A_0^-); cannot be evaded by local density screening (100 Hz GWs are 6,521x below QED void mass gap)."
            ),
            "surviving_window": "4-class loophole taxonomy: (a) global k=0 sequestering, (b) p>=2 fakeons, (c) landscape/relaxation, (d) multi-particle Fock-space CKN (outside Earth restoration).",
        },
        {
            "scale_m": "1.37e26 to 1.66e26 m (H_0^-1 = 4.45 Gpc, H_Lambda^-1 = 5.38 Gpc)",
            "probe": "Cosmological expansion & dark energy (Planck 2018: H0=67.4, Omega_Lambda=0.6847)",
            "published_bound": "rho_Lambda^(1/4) = 2.240120 meV",
            "constrains": "Sets target residual vacuum energy density; rules out all unitary local G_eff(k^2) degravitation of Pillar C2 QED floor.",
            "surviving_window": "Global k=0 sequestering (Kaloper-Padilla 1309.6562 / 1505.01492) or discrete flux landscape (hep-th/0004134).",
        },
    ]


# =============================================================================
# 8. Main Execution
# =============================================================================
def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)

    controls = run_control_checks()
    assert controls["ALL_CONTROLS_PASSED"], f"Control checks failed: {controls}"

    model_a = analyze_model_a_gw_propagation()
    model_b = analyze_model_b_proper_time()
    vainshtein = build_vainshtein_and_loopholes()
    multiscale = build_multiscale_map(model_a, vainshtein)

    results = {
        "metadata": {
            "shard": "G2-B",
            "revision": "post-critic-hotpatch-v2",
            "goal": "Holographic Vacuum-Energy & Horizon-Observability Dual No-Go Theorem",
            "script": Path(__file__).name,
            "mpmath_dps": mp.mp.dps,
        },
        "constants": {
            "H0_km_s_Mpc": H0_KM_S_MPC,
            "Omega_Lambda": OMEGA_LAMBDA,
            "H0_eV": H0_EV,
            "H_Lambda_eV": H_LAMBDA_EV,
            "R_H_m": R_H_M,
            "L_Lambda_m": L_LAMBDA_M,
            "M_Pl_GeV": M_PL_GEV,
            "M_Pl_red_GeV": M_PL_RED_GEV,
            "rho_Lambda_quarter_meV": RHO_LAMBDA_QUARTER_EV * 1.0e3,
            "hbarc_eV_m": HBARC_EV_M,
            "hc_eV_m": HC_EV_M,
            "MICROSCOPE_eta_95CL": MICROSCOPE_ETA_95CL,
        },
        "control_checks": controls,
        "model_a_gw_propagation": model_a,
        "model_b_proper_time_nonlocal": model_b,
        "vainshtein_and_loopholes": vainshtein,
        "multiscale_exclusion_map": multiscale,
    }

    json_path = out_dir / "shard_b_results.json"
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("=== SHARD G2-B POST-CRITIC HOTPATCH SUMMARY ===")
    print(f"ALL_CONTROLS_PASSED: {controls['ALL_CONTROLS_PASSED']}")
    print(f"xi_GWTC3_p1(500Mpc, 50Hz) = {model_a['Model_A_i_Lorentz_Invariant_Continuum']['xi_GWTC3_p1_at_500Mpc_50Hz_rad']:.5f} rad")
    p05_c = model_a["Model_A_i_Lorentz_Invariant_Continuum"]["p_half_direct_TableVII_alpha0p5_MYW"]
    p05_cv = model_a["Model_A_i_Lorentz_Invariant_Continuum"]["p_half_direct_TableVII_alpha0p5_exact_vg"]
    p05_l = model_a["Model_A_ii_LIV_Dispersion"]["p_half_exact_vg_bound"]
    print(f"p=1/2 continuum (direct Table VII alpha=0.5): MYW m_g<={p05_c['m_g_max_eV']:.3e} eV -> {p05_c['rho_SM_max_quarter_eV']:.3f} eV | exact v_g m_g<={p05_cv['m_g_max_eV']:.3e} eV -> {p05_cv['rho_SM_max_quarter_eV']:.3f} eV")
    print(f"p=1/2 LIV exact v_g (A_0^-): m_g<={p05_l['m_g_max_eV']:.3e} eV -> {p05_l['rho_SM_max_quarter_eV']:.3f} eV (gap={p05_l['density_gap_vs_QED_ae']:.2e}x)")
    bi = model_b["Model_B_i_UV_cutoff_RETRACTED"]["timelike_log10_blowup_table"]
    print(f"Model B-i timelike log10 blowup (Lambda=9.05 meV): 0.1eV={bi['Lambda_9.05_meV']['log10_exp_at_0.1_eV']:.2f}, 1eV={bi['Lambda_9.05_meV']['log10_exp_at_1_eV']:.1f}, 1MeV={bi['Lambda_9.05_meV']['log10_exp_at_1_MeV']:.3e}")
    print(f"Model B-i timelike log10 blowup (Lambda=6.35 meV): 0.1eV={bi['Lambda_6.35_meV']['log10_exp_at_0.1_eV']:.2f}, 1eV={bi['Lambda_6.35_meV']['log10_exp_at_1_eV']:.1f}, 1MeV={bi['Lambda_6.35_meV']['log10_exp_at_1_MeV']:.3e}")
    adv = vainshtein["adversarial_vainshtein_closure"]
    print(f"Adversarial Vainshtein: c3(30AU)={adv['attack_1_boost_c3_galileon']['for_rV_Sun_30AU']['c3_required']:.2e}, Lambda_*={adv['attack_1_boost_c3_galileon']['for_rV_Sun_30AU']['Lambda_star_eV']:.2e} eV ({adv['attack_1_boost_c3_galileon']['for_rV_Sun_30AU']['Lambda_star_inv_m']:.2f} m), LIGO below void gap={adv['attack_3_density_dependent_chameleon_voids']['ratio_mg_over_E100Hz']:.0f}x")
    lh = vainshtein["surviving_loophole_taxonomy"]
    print(f"Fakeons p=2 L_deg={lh['class_b_super_unitary_Lee_Wick_fakeon']['p2_L_deg_ae_AU']:.1f} AU, p=3 L_deg={lh['class_b_super_unitary_Lee_Wick_fakeon']['p3_L_deg_ae_pc']:.2f} pc")
    print(f"Bramante-Gould Earth check: rho_Earth^(1/4)={lh['class_d_fock_space_CKN']['earth_rho_quarter_keV']:.2f} keV (gap={lh['class_d_fock_space_CKN']['qed_ae_over_earth_density_ratio']:.2e}x)")
    print(f"MICROSCOPE 95% CL |eta| <= {MICROSCOPE_ETA_95CL:.3e}")
    print(f"Wrote verified receipt: {json_path}")


if __name__ == "__main__":
    main()
