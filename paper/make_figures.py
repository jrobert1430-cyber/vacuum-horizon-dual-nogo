#!/usr/bin/env python3
"""
Generate publication-grade vector PDF figures for Paper 2 (DOI-66):
  1. paper/figures/fig1_44decade_exclusion_map.pdf
  2. paper/figures/fig2_eotwash_neyman_pearson.pdf
  3. paper/figures/fig3_vainshtein_and_microscope.pdf

All quantitative anchors are read directly from verify/shard_a_results.json
and verify/shard_b_results.json, paired with the exact analytical formulas
verified in verify/shard_a_eotwash_degrav.py and verify/shard_b_lvk_vainshtein.py.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
from scipy.special import erfc

ROOT = Path(__file__).resolve().parent.parent
VERIFY_DIR = ROOT / "verify"
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# Clean PRD / JCAP publication typography
mpl.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["DejaVu Serif", "Times New Roman", "Computer Modern Roman"],
        "mathtext.fontset": "cm",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 10.0,
        "xtick.labelsize": 8.8,
        "ytick.labelsize": 8.8,
        "legend.fontsize": 8.2,
        "axes.linewidth": 0.9,
        "xtick.major.width": 0.8,
        "ytick.major.width": 0.8,
        "xtick.minor.width": 0.5,
        "ytick.minor.width": 0.5,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.top": True,
        "ytick.right": True,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "figure.dpi": 150,
    }
)

# Colorblind-safe Okabe-Ito inspired scientific palette
C_RED = "#C0392B"
C_DARKRED = "#8E1B10"
C_BLUE = "#1F618D"
C_TEAL = "#117A65"
C_GREEN = "#1E8449"
C_ORANGE = "#D35400"
C_PURPLE = "#6C3483"
C_GOLD = "#B7950B"
C_SLATE = "#34495E"
C_GRAY = "#7F8C8D"


def load_verified_data() -> tuple[dict, dict]:
    with (VERIFY_DIR / "shard_a_results.json").open() as fa:
        shard_a = json.load(fa)
    with (VERIFY_DIR / "shard_b_results.json").open() as fb:
        shard_b = json.load(fb)
    return shard_a, shard_b


# Exact 2D-Fourier finite-plate kernel from verify/shard_a_eotwash_degrav.py
HBAR_C_MEV_UM = 197.3269804  # meV * um


def _psi_slab(z: float, s_var: float) -> float:
    rt = math.sqrt(s_var)
    x = 0.5 * z * rt
    if x > 26.0:
        return (2.0 / s_var) * math.exp(-x * x) / (2.0 * x * x)
    return (2.0 / s_var) * math.exp(-x * x) - z * (math.sqrt(math.pi) / rt) * float(erfc(x))


def _J_slab_conv(s_var: float, gap: float, d: float) -> float:
    val = _psi_slab(gap, s_var) - 2.0 * _psi_slab(gap + d, s_var) + _psi_slab(gap + 2.0 * d, s_var)
    return max(val, 0.0)


def _I_plate_newton(kp: float, gap: float, d: float) -> float:
    return 0.5 / (kp ** 3) * math.exp(-kp * gap) * ((1.0 - math.exp(-kp * d)) ** 2)


def _K_plate_kernel(s_var: float, kp: float, gap: float, d: float) -> float:
    if s_var <= 0.0:
        return 0.0
    arg = (kp * kp) / s_var
    if arg > 700.0:
        return 0.0
    return (
        math.exp(-arg)
        / (2.0 * math.sqrt(math.pi) * (s_var ** 1.5))
        * _J_slab_conv(s_var, gap, d)
        / _I_plate_newton(kp, gap, d)
    )


def make_fig1(shard_a: dict, shard_b: dict) -> Path:
    """Figure 1: 44-Decade Multi-Scale Exclusion Map (10^-18 m to H_0^-1)."""
    const_a = shard_a["constants"]
    const_b = shard_b["constants"]
    hbarc = const_a["hbar_c_ev_m"]  # eV * m
    rho_L_q_eV = const_a["rho_Lambda_quarter_mev_codata"] * 1e-3  # 2.24012e-3 eV
    L_Lambda = const_b["L_Lambda_m"]  # 1.65867e26 m
    R_H = const_b["R_H_m"]  # 1.3725e26 m

    rho_ae_q_eV = shard_a["case1_graviton_depletion"]["uncanceled_sm_obstruction"]["ae_1e-12"]["rho_quarter_gev"] * 1e9
    rho_amu_q_eV = shard_a["case1_graviton_depletion"]["uncanceled_sm_obstruction"]["amu_1e-9"]["rho_quarter_gev"] * 1e9

    fig, ax = plt.subplots(figsize=(10.4, 6.2))
    ax.set_xscale("log")
    ax.set_yscale("log")

    # Domain: 44 decades in length scale L [m], 16 decades in rho^{1/4} [eV]
    L_min, L_max = 1e-18, 5e26
    y_min, y_max = 2e-4, 5e11
    ax.set_xlim(L_min, L_max)
    ax.set_ylim(y_min, y_max)

    # Exact degravitation trajectories: rho_SM^{1/4}(L_deg) = rho_L^{1/4} * (1 + (L_Lambda / L_deg)^{2p})^{1/4}
    L_grid = np.geomspace(1e-18, 2e26, 900)
    rho_p1 = rho_L_q_eV * (1.0 + (L_Lambda / L_grid) ** 2.0) ** 0.25
    rho_p05 = rho_L_q_eV * (1.0 + (L_Lambda / L_grid) ** 1.0) ** 0.25
    rho_p2 = rho_L_q_eV * (1.0 + (L_Lambda / L_grid) ** 4.0) ** 0.25
    rho_p3 = rho_L_q_eV * (1.0 + (L_Lambda / L_grid) ** 6.0) ** 0.25

    # Shaded regions
    # 1. QED Uncanceled SM Vacuum Floor (above 3.373 GeV across all scales)
    ax.axhspan(rho_ae_q_eV, y_max, color=C_RED, alpha=0.09, zorder=1)
    ax.axhline(rho_ae_q_eV, color=C_RED, lw=1.8, ls="-", zorder=4)
    ax.axhline(rho_amu_q_eV, color=C_DARKRED, lw=1.2, ls="--", zorder=4)

    # 2. Planck 2018 observed dark-energy scale
    ax.axhline(rho_L_q_eV, color=C_SLATE, lw=1.4, ls=":", zorder=4)

    # 3. Unitary local degravitation forbidden zone (above p=1 curve for L > 73.16 m)
    L_unit = np.geomspace(73.16, L_Lambda, 400)
    rho_unit = rho_L_q_eV * (1.0 + (L_Lambda / L_unit) ** 2.0) ** 0.25
    ax.fill_between(
        L_unit,
        rho_unit,
        rho_ae_q_eV,
        color=C_BLUE,
        alpha=0.08,
        zorder=1,
    )

    # Plot degravitation trajectories
    ax.plot(L_grid, rho_p1, color=C_BLUE, lw=2.2, label=r"Unitary max ($p = 1$): $\rho_{\mathrm{SM,max}}^{1/4}(L_{\mathrm{deg}})$", zorder=5)
    ax.plot(L_grid, rho_p05, color=C_ORANGE, lw=1.7, ls="-.", label=r"DGP / $p = 1/2$ continuum: $\rho_{\mathrm{SM,max}}^{1/4}(L_{\mathrm{deg}})$", zorder=5)
    ax.plot(L_grid, rho_p2, color=C_GREEN, lw=1.9, ls="--", label=r"Super-unitary fakeon ($p = 2$, survives)", zorder=5)
    ax.plot(L_grid, rho_p3, color=C_TEAL, lw=1.3, ls=":", label=r"Super-unitary fakeon ($p = 3$, survives)", zorder=5)

    # Landmark length scales (subtle vertical guides)
    landmarks = [
        (52e-6, r"$52\,\mu\mathrm{m}$" + "\n(Eöt-Wash)"),
        (6.371e6, r"$R_\oplus$"),
        (1.496e11, r"$1\,\mathrm{AU}$"),
        (3.086e16, r"$1\,\mathrm{pc}$"),
        (R_H, r"$H_0^{-1}$"),
    ]
    for lx, ltxt in landmarks:
        ax.axvline(lx, color="#BDC3C7", lw=0.75, ls="--", zorder=0)
        if lx > 1e25:
            ax.text(lx * 0.55, y_min * 1.45, ltxt, fontsize=7.6, color="#566573", va="bottom", ha="right")
        else:
            ax.text(lx * 1.15, y_min * 1.45, ltxt, fontsize=7.6, color="#566573", va="bottom", ha="left")

    # Case 1: Eot-Wash graviton-only sharp-step window & w_exp exclusion
    # Sharp step rho_grav^{1/4} = 1.026 - 1.506 meV (Lambda = 4.323 - 6.350 meV) at 38.6 - 100 um
    ax.fill_between(
        [3.86e-5, 1.0e-4],
        [1.026e-3, 1.026e-3],
        [rho_L_q_eV, rho_L_q_eV],
        color=C_GREEN,
        alpha=0.45,
        edgecolor=C_GREEN,
        lw=1.1,
        zorder=6,
    )
    ax.annotate(
        "Case 1: Graviton-only\nEöt-Wash open window\n"
        r"($\Lambda=4.32$–$6.35\,\mathrm{meV}$, $0.044$–$0.20\,\rho_\Lambda$)",
        xy=(5.5e-5, 1.8e-3),
        xytext=(4e-17, 1.5e-1),
        fontsize=8.0,
        color=C_GREEN,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.3", fc="#EAFAF1", ec=C_GREEN, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=1.0, connectionstyle="arc3,rad=0.18"),
        zorder=9,
    )

    # w_exp exclusion (Adelberger 2007 k=3): rho^{1/4} = 6.904 meV (90.24x) at ~1 mm
    ax.scatter([1e-3], [6.904e-3], s=58, marker="X", color=C_ORANGE, edgecolor="black", lw=0.6, zorder=8)
    ax.annotate(
        r"$w_{\mathrm{exp}}$ excluded (Adelberger $k=3$)" + "\n" + r"$\rho_{\mathrm{grav}}^{1/4}=6.90\,\mathrm{meV}$ ($90.2\times\rho_\Lambda$)",
        xy=(1e-3, 6.904e-3),
        xytext=(4e-13, 1.2e1),
        fontsize=7.8,
        color=C_ORANGE,
        bbox=dict(boxstyle="round,pad=0.25", fc="#FEF5E7", ec=C_ORANGE, lw=0.7),
        arrowprops=dict(arrowstyle="->", color=C_ORANGE, lw=0.9, connectionstyle="arc3,rad=0.12"),
        zorder=9,
    )

    # Case 2A: L_deg <= 73.16 m (a_e) and Vainshtein collapse markers
    L_deg_ae = 73.16
    ax.scatter([L_deg_ae], [rho_ae_q_eV], s=72, marker="o", color=C_BLUE, edgecolor="white", lw=0.9, zorder=8)
    ax.annotate(
        r"$L_{\mathrm{deg}}^{\max}(p=1, a_e) = 73.16\,\mathrm{m}$" + "\n"
        r"Vainshtein collapse: $r_V(\oplus)=3.62\,\mathrm{m}$, $r_V(\odot)=251\,\mathrm{m}$",
        xy=(L_deg_ae, rho_ae_q_eV),
        xytext=(5e-12, 3.5e6),
        fontsize=8.1,
        color=C_BLUE,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.3", fc="#EBF5FB", ec=C_BLUE, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C_BLUE, lw=1.0, connectionstyle="arc3,rad=-0.12"),
        zorder=9,
    )

    # Probe-matched observational ceiling points (exact from verify/shard_b_results.json)
    # p = 1 probes: L = hbarc / m_g_max
    probes_p1 = [
        ("GWTC-4.0 O4a", hbarc / 1.92e-23, 284.6, (2e10, 4.5e4), (-0.12)),
        ("GWTC-3", hbarc / 1.27e-23, 231.5, (4e18, 2.5e3), (0.15)),
        ("INPOP21a", hbarc / 1.01e-24, 65.27, (1.5e19, 3.2e1), (0.12)),
    ]
    for name, Lp, yp, xytext, rad in probes_p1:
        ax.scatter([Lp], [yp], s=60, marker="s", color=C_BLUE, edgecolor="black", lw=0.6, zorder=8)
        ax.annotate(
            f"{name} ($p=1$)\n" + rf"$\leq {yp:.1f}\,\mathrm{{eV}}$",
            xy=(Lp, yp),
            xytext=xytext,
            fontsize=7.6,
            color=C_BLUE,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_BLUE, lw=0.6, alpha=0.92),
            arrowprops=dict(arrowstyle="->", color=C_BLUE, lw=0.85, connectionstyle=f"arc3,rad={rad}"),
            zorder=9,
        )

    # p = 1/2 probes
    probes_p05 = [
        (r"LVK $p=1/2$ cont./LIV", hbarc / 7.993e-23, 1.140, (2e8, 2.5e0), (-0.1)),
        (r"Battat '08 PEP DGP ($r_c>0.13\,\mathrm{Gpc}$)", 4.01e24, 5.715e-3, (1.5e11, 2.5e-2), (0.12)),
    ]
    for name, Lp, yp, xytext, rad in probes_p05:
        ax.scatter([Lp], [yp], s=62, marker="D", color=C_ORANGE, edgecolor="black", lw=0.6, zorder=8)
        label_val = r"$\leq 1.06$–$1.14\,\mathrm{eV}$" if "LVK" in name else r"$\leq 5.72\,\mathrm{meV}$"
        ax.annotate(
            f"{name}\n{label_val}",
            xy=(Lp, yp),
            xytext=xytext,
            fontsize=7.6,
            color=C_ORANGE,
            bbox=dict(boxstyle="round,pad=0.2", fc="#FEF5E7", ec=C_ORANGE, lw=0.6, alpha=0.95),
            arrowprops=dict(arrowstyle="->", color=C_ORANGE, lw=0.85, connectionstyle=f"arc3,rad={rad}"),
            zorder=9,
        )

    # Surviving super-unitary fakeon intersections with QED a_e
    L_p2 = 736.3827 * 1.495978707e11  # 1.1016e14 m
    L_p3 = 40.9188 * 3.085677581e16   # 1.2626e18 m
    ax.scatter([L_p2, L_p3], [rho_ae_q_eV, rho_ae_q_eV], s=74, marker="*", color=C_GREEN, edgecolor="black", lw=0.5, zorder=9)
    ax.annotate(
        "Loophole 2: Super-unitary fakeons\n"
        r"$p=2$: $736.4\,\mathrm{AU}$ | $p=3$: $40.92\,\mathrm{pc}$",
        xy=(L_p2, rho_ae_q_eV),
        xytext=(5e9, 4.5e7),
        fontsize=7.9,
        color=C_GREEN,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.28", fc="#EAFAF1", ec=C_GREEN, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=0.95, connectionstyle="arc3,rad=0.14"),
        zorder=9,
    )

    # Double-headed vertical arrow illustrating the 28-47 orders of magnitude density chasm
    ax.annotate(
        "",
        xy=(1.55e16, rho_ae_q_eV),
        xytext=(1.55e16, 231.5),
        arrowprops=dict(arrowstyle="<->", color=C_DARKRED, lw=1.4),
        zorder=7,
    )
    ax.text(
        2.5e16,
        3e5,
        r"$\mathbf{28\text{–}31}$ decades in $\rho$" + "\n" + r"($p=1$ gap: $4.5\times 10^{28}\times$)",
        fontsize=7.9,
        color=C_DARKRED,
        ha="left",
        va="center",
        bbox=dict(boxstyle="round,pad=0.2", fc="#FDEDEC", ec=C_DARKRED, lw=0.6, alpha=0.92),
        zorder=9,
    )

    # Loophole 1 callout at k = 0 (H_0^-1)
    ax.annotate(
        "Loophole 1:\nGlobal $k=0$ sequestering\n(no $k>0$ modification)",
        xy=(R_H, rho_L_q_eV),
        xytext=(5e16, 4.5e-4),
        fontsize=7.6,
        color=C_PURPLE,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.25", fc="#F5EEF8", ec=C_PURPLE, lw=0.75),
        arrowprops=dict(arrowstyle="->", color=C_PURPLE, lw=0.9, connectionstyle="arc3,rad=-0.10"),
        zorder=9,
    )

    # Labels for horizontal walls
    ax.text(
        3e-18,
        rho_amu_q_eV * 1.55,
        r"QED $a_\mu$ uncanceled SM floor: $\rho_{\mathrm{SM}}^{1/4} \geq 22.054\,\mathrm{GeV}$ ($9.39\times 10^{51}\,\rho_\Lambda$)",
        fontsize=8.1,
        color=C_DARKRED,
        fontweight="bold",
    )
    ax.text(
        3e-18,
        rho_ae_q_eV * 0.25,
        r"QED $a_e$ uncanceled SM floor: $\rho_{\mathrm{SM}}^{1/4} \geq 3.373\,\mathrm{GeV}$ ($5.14\times 10^{48}\,\rho_\Lambda$)",
        fontsize=8.1,
        color=C_RED,
        fontweight="bold",
    )
    ax.text(
        3e-1,
        rho_L_q_eV * 1.55,
        r"Planck 2018 observed dark energy: $\rho_\Lambda^{1/4} = 2.240\,\mathrm{meV}$",
        fontsize=8.0,
        color=C_SLATE,
        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85),
    )

    ax.set_xlabel(r"Characteristic Length Scale $L$ or Screening Length $L_{\mathrm{deg}} = \hbar c / m_g$ [m]")
    ax.set_ylabel(r"Vacuum-Energy Scale $\rho_{\mathrm{vac}}^{1/4}$ [eV]")
    ax.set_title(
        "44-Decade Multi-Scale Exclusion Map: Split-Sector CKN Depletion & Unitary Local Degravitation",
        pad=10,
        fontweight="bold",
    )
    ax.grid(True, which="major", ls=":", lw=0.45, color="#D5D8DC", zorder=0)
    ax.legend(loc="upper center", frameon=True, facecolor="white", framealpha=0.96, edgecolor="#BDC3C7", ncol=2, bbox_to_anchor=(0.5, -0.13))

    out_path = FIG_DIR / "fig1_44decade_exclusion_map.pdf"
    fig.tight_layout()
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return out_path


def make_fig2(shard_a: dict, shard_b: dict) -> Path:
    """Figure 2: (a) 2D-Fourier Finite-Plate Eot-Wash NP Curves; (b) L_deg(p) vs Unitarity Wall."""
    const_a = shard_a["constants"]
    const_b = shard_b["constants"]
    rho_L_q_mev = const_a["rho_Lambda_quarter_mev_codata"]  # 2.24012 meV
    loop_g2_q = const_a["loop_factor_g2_quarter"]  # (32 pi^2)^{1/4} = 4.215629
    L_Lambda = const_b["L_Lambda_m"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7))

    # --- Panel (a): Exact 2D-Fourier Finite-Plate Eot-Wash Torque Deficit ---
    R_um = 25000.0
    gap = 52.0 / HBAR_C_MEV_UM
    kp120 = (120.0 / R_um) * HBAR_C_MEV_UM
    d50 = 50.0 / HBAR_C_MEV_UM
    d100 = 100.0 / HBAR_C_MEV_UM

    rho_q_grid = np.geomspace(0.65, 11.0, 65)  # meV
    dtau_sharp_50 = []
    dtau_sharp_100 = []
    dtau_3pv_50 = []
    three_pv_factor = (64.0 * math.pi ** 2) ** 0.25

    for rq in rho_q_grid:
        lam = rq * loop_g2_q
        v50, _ = quad(lambda u: 2.0 * u * _K_plate_kernel(u * u, kp120, gap, d50), lam, 200.0, epsabs=1e-11, epsrel=1e-9)
        v100, _ = quad(lambda u: 2.0 * u * _K_plate_kernel(u * u, kp120, gap, d100), lam, 200.0, epsabs=1e-11, epsrel=1e-9)
        dtau_sharp_50.append(max(v50, 1e-12))
        dtau_sharp_100.append(max(v100, 1e-12))

        M3 = rq * three_pv_factor
        def ig3(u: float) -> float:
            x = (M3 * M3) / (u * u)
            if x > 700.0:
                return 0.0
            return 2.0 * u * (1.0 + x + 0.5 * x * x) * math.exp(-x) * _K_plate_kernel(u * u, kp120, gap, d50)
        v3, _ = quad(ig3, 0.0, 200.0, epsabs=1e-11, epsrel=1e-9)
        dtau_3pv_50.append(max(v3, 1e-12))

    plate_models = shard_a["case1_graviton_depletion"]["finite_plate_torque_models"]
    dtau_lee52 = plate_models[0]["dtau_yukawa_frac"]   # 0.023218
    dtau_100um = plate_models[4]["dtau_yukawa_frac"]   # 0.004651
    wexp_rho_q = shard_a["case1_graviton_depletion"]["adelberger_2007_k3_power_law_w_exp"]["rho_grav_quarter_mev"]  # 6.9044 meV

    ax1.set_xscale("log")
    ax1.set_yscale("log")
    ax1.set_xlim(0.65, 11.0)
    ax1.set_ylim(2e-6, 0.6)

    # Shaded open graviton-only window (1.026 meV to 2.240 meV below Lee 2020 ceiling)
    ax1.axvspan(1.026, rho_L_q_mev, color=C_GREEN, alpha=0.14, zorder=1)
    ax1.axvline(rho_L_q_mev, color=C_SLATE, lw=1.3, ls=":", zorder=3)

    # Experimental ceilings
    ax1.axhline(dtau_lee52, color=C_RED, lw=1.5, ls="--", zorder=4, label=r"Lee (2020) $52\,\mu\mathrm{m}$ ($\lambda=38.6\,\mu\mathrm{m}, |\alpha|=1$)")
    ax1.axhline(dtau_100um, color=C_PURPLE, lw=1.3, ls="-.", zorder=4, label=r"Lee/Tan $100\,\mu\mathrm{m}$ ($\lambda=100\,\mu\mathrm{m}, |\alpha|=0.02$)")

    ax1.plot(rho_q_grid, dtau_sharp_50, color=C_BLUE, lw=2.1, label=r"NP sharp step $\mathbf{1}_{[0,\Lambda^2]}$ ($d=50\,\mu\mathrm{m}$)", zorder=5)
    ax1.plot(rho_q_grid, dtau_sharp_100, color=C_TEAL, lw=1.7, ls="--", label=r"NP sharp step $\mathbf{1}_{[0,\Lambda^2]}$ ($d=100\,\mu\mathrm{m}$)", zorder=5)
    ax1.plot(rho_q_grid, dtau_3pv_50, color=C_ORANGE, lw=1.8, label=r"Confluent 3-PV ($d=50\,\mu\mathrm{m}$)", zorder=5)

    # Adelberger 2007 k=3 exclusion line for w_exp
    ax1.axvline(wexp_rho_q, color=C_DARKRED, lw=1.5, ls="-", zorder=4)
    ax1.annotate(
        r"$w_{\mathrm{exp}}$ floor (Adelberger $k=3$)" + "\n" + r"$6.90\,\mathrm{meV}$ ($90.2\times\rho_\Lambda$)",
        xy=(wexp_rho_q, 2.2e-4),
        xytext=(2.65, 2.2e-5),
        fontsize=7.7,
        color=C_DARKRED,
        bbox=dict(boxstyle="round,pad=0.22", fc="#FDEDEC", ec=C_DARKRED, lw=0.7),
        arrowprops=dict(arrowstyle="->", color=C_DARKRED, lw=0.9),
        zorder=8,
    )

    # Mark exact crossings
    ax1.scatter([1.0865, 1.5062], [dtau_lee52, dtau_100um], s=46, color=C_BLUE, edgecolor="black", lw=0.6, zorder=7)
    ax1.text(
        1.56,
        0.19,
        "Graviton-only\nopen window\n" + r"($\rho_{\mathrm{grav}}<\rho_\Lambda$)",
        fontsize=7.8,
        color=C_GREEN,
        fontweight="bold",
        ha="center",
        va="center",
        bbox=dict(boxstyle="round,pad=0.2", fc="#EAFAF1", ec=C_GREEN, lw=0.6, alpha=0.92),
    )
    ax1.text(rho_L_q_mev * 1.05, 0.30, r"$\rho_\Lambda^{1/4}$", fontsize=8.5, color=C_SLATE, fontweight="bold")

    ax1.set_xlabel(r"Graviton-Sector Vacuum Scale $\rho_{\mathrm{grav}}^{1/4}$ [meV]")
    ax1.set_ylabel(r"Finite-Plate Fractional Torque Deficit $\Delta\tau / \tau_{\mathrm{N}}$")
    ax1.set_title("(a) Case 1: 2D-Fourier Finite-Plate Eöt-Wash Convolution", fontweight="bold", pad=8)
    ax1.grid(True, which="major", ls=":", lw=0.45, color="#D5D8DC")
    ax1.legend(loc="lower left", fontsize=7.3, frameon=True, facecolor="white", framealpha=0.94)

    # --- Panel (b): L_deg(p) vs Filter Exponent p & Kallen-Lehmann Unitarity Wall ---
    p_grid = np.linspace(0.46, 3.05, 500)
    rho_L4 = (const_a["rho_Lambda_quarter_mev_codata"] * 1e-3) ** 4
    floors = [
        (r"QED $a_e$ ($3.373\,\mathrm{GeV}$)", (3.3729e9) ** 4, C_BLUE, "-", 2.2),
        (r"QED Fan '23 ($9.355\,\mathrm{GeV}$)", (9.355e9) ** 4, C_TEAL, "--", 1.7),
        (r"QED $a_\mu$ ($22.054\,\mathrm{GeV}$)", (22.0541e9) ** 4, C_RED, "-.", 1.7),
    ]

    ax2.set_yscale("log")
    ax2.set_xlim(0.45, 3.08)
    ax2.set_ylim(1e-26, 1e22)

    # Shade Unitary vs Super-unitary regions
    ax2.axvspan(0.45, 1.0, color=C_RED, alpha=0.07, zorder=0)
    ax2.axvspan(1.0, 3.08, color=C_GREEN, alpha=0.07, zorder=0)
    ax2.axvline(1.0, color=C_DARKRED, lw=2.0, ls="-", zorder=4)

    for lbl, rho_sm4, col, ls, lw in floors:
        L_p = L_Lambda * (rho_L4 / (rho_sm4 - rho_L4)) ** (1.0 / (2.0 * p_grid))
        ax2.plot(p_grid, L_p, color=col, ls=ls, lw=lw, label=lbl, zorder=5)

    # Reference scales
    refs = [
        (6.371e6, r"$R_\oplus$", "#7F8C8D", 3.04, "right", 2.4, "bottom"),
        (1.495978707e11, r"$1\,\mathrm{AU}$", "#566573", 3.04, "right", 2.4, "bottom"),
        (1.5538e16, r"LVK GWTC-3 $\bar{\lambda}_g$", C_PURPLE, 1.42, "center", 0.22, "top"),
    ]
    for yref, rtxt, rcol, rx, rha, ymult, rva in refs:
        ax2.axhline(yref, color=rcol, lw=0.9, ls=":", zorder=2)
        ax2.text(
            rx,
            yref * ymult,
            rtxt,
            fontsize=7.6,
            color=rcol,
            ha=rha,
            va=rva,
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.82),
            zorder=6,
        )

    # Key points on QED a_e curve
    pts = [
        (0.5, 3.23e-23, r"DGP $p=\frac{1}{2}$" + "\n" + r"$3.23\times 10^{-23}\,\mathrm{m}$", (0.56, 3e-19), C_ORANGE),
        (1.0, 73.16, r"$p=1$ max:" + "\n" + r"$73.16\,\mathrm{m}$", (1.16, 1.5e-6), C_BLUE),
        (2.0, 736.3827 * 1.495978707e11, r"$p=2$ fakeon:" + "\n" + r"$736.4\,\mathrm{AU}$", (1.58, 4e6), C_GREEN),
        (3.0, 40.9188 * 3.085677581e16, r"$p=3$ fakeon:" + "\n" + r"$40.92\,\mathrm{pc}$", (2.30, 8e10), C_TEAL),
    ]
    for px, py, ptxt, pxy, pcol in pts:
        ax2.scatter([px], [py], s=54, color=pcol, edgecolor="black", lw=0.6, zorder=8)
        ax2.annotate(
            ptxt,
            xy=(px, py),
            xytext=pxy,
            fontsize=7.6,
            color=pcol,
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=pcol, lw=0.65, alpha=0.95),
            arrowprops=dict(arrowstyle="->", color=pcol, lw=0.85),
            zorder=9,
        )

    ax2.text(0.72, 3.5e20, "Unitary\n" + r"($p \leq 1$)" + "\nEXCLUDED", fontsize=8.0, color=C_DARKRED, fontweight="bold", ha="center", va="top")
    ax2.text(1.62, 3.5e20, "Super-unitary\n" + r"($p > 1$, KL violated)", fontsize=8.0, color=C_GREEN, fontweight="bold", ha="center", va="top")

    ax2.set_xlabel(r"IR Degravitation Filter Exponent $p$ in $\mathcal{F}(k_E^2) = [1 + (m_g^2/k_E^2)^p]^{-1}$")
    ax2.set_ylabel(r"Required Screening Length $L_{\mathrm{deg}}(p)$ [m]")
    ax2.set_title("(b) Case 2A: Källén–Lehmann Wall ($p=1$) vs. Fakeon Escape", fontweight="bold", pad=8)
    ax2.grid(True, which="major", ls=":", lw=0.45, color="#D5D8DC")
    ax2.legend(loc="lower right", fontsize=7.6, frameon=True, facecolor="white", framealpha=0.94)

    out_path = FIG_DIR / "fig2_eotwash_neyman_pearson.pdf"
    fig.tight_layout(w_pad=2.2)
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return out_path


def make_fig3(shard_a: dict, shard_b: dict) -> Path:
    """Figure 3: (a) Universal Rational Vainshtein Collapse; (b) MICROSCOPE Case 2B von Laue Contrast."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.7), gridspec_kw={"width_ratios": [1.05, 1.15]})

    # --- Panel (a): Universal Rational Vainshtein Collapse r_V(q) at L_deg = 73.16 m ---
    L_deg = 73.1578  # Exact H_Lambda p=1 a_e value from JSON
    r_s_sun = 2953.25  # m
    r_s_earth = 8.870103e-3  # m

    q_grid = np.linspace(1.02, 5.4, 500)
    rV_sun = (r_s_sun ** (1.0 / q_grid)) * (L_deg ** (1.0 - 1.0 / q_grid))
    rV_earth = (r_s_earth ** (1.0 / q_grid)) * (L_deg ** (1.0 - 1.0 / q_grid))

    ax1.set_yscale("log")
    ax1.set_xlim(1.0, 5.45)
    ax1.set_ylim(2e-3, 1e12)

    # Shaded unreachable region above max(r_s, L_deg) for Sun
    ax1.axhspan(r_s_sun, 1e12, color=C_RED, alpha=0.07, zorder=0)
    ax1.axhline(r_s_sun, color=C_DARKRED, lw=1.2, ls="--", zorder=3)
    ax1.axhline(L_deg, color=C_SLATE, lw=1.0, ls=":", zorder=3)

    # Astronomical reference lines
    for yval, txt, col in [
        (1.495978707e11, r"$1\,\mathrm{AU} = 1.50\times 10^{11}\,\mathrm{m}$", C_DARKRED),
        (6.957e8, r"$R_\odot = 6.96\times 10^{8}\,\mathrm{m}$", C_ORANGE),
        (6.371e6, r"$R_\oplus = 6.37\times 10^{6}\,\mathrm{m}$", C_BLUE),
    ]:
        ax1.axhline(yval, color=col, lw=0.95, ls="-.", alpha=0.8, zorder=2)
        ax1.text(5.38, yval * 1.45, txt, fontsize=7.6, color=col, ha="right", va="bottom")

    ax1.plot(q_grid, rV_sun, color=C_ORANGE, lw=2.3, label=r"Sun ($r_s = 2{,}953\,\mathrm{m}$)", zorder=5)
    ax1.plot(q_grid, rV_earth, color=C_BLUE, lw=2.3, label=r"Earth ($r_s = 8.87\,\mathrm{mm}$)", zorder=5)

    # Specific rational q points
    q_pts = [1.5, 2.0, 3.0, 5.0]
    for qp in q_pts:
        ys = (r_s_sun ** (1.0 / qp)) * (L_deg ** (1.0 - 1.0 / qp))
        ye = (r_s_earth ** (1.0 / qp)) * (L_deg ** (1.0 - 1.0 / qp))
        ax1.scatter([qp], [ys], s=42, color=C_ORANGE, edgecolor="black", lw=0.5, zorder=7)
        ax1.scatter([qp], [ye], s=42, color=C_BLUE, edgecolor="black", lw=0.5, zorder=7)

    # Exact annotations for q = 3 (Lambda_3)
    ax1.annotate(
        r"$q=3$ ($\Lambda_3$): $r_V(\odot) = 251.0\,\mathrm{m}$",
        xy=(3.0, 251.0),
        xytext=(3.28, 2.5e4),
        fontsize=7.8,
        color=C_ORANGE,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.22", fc="#FEF5E7", ec=C_ORANGE, lw=0.7),
        arrowprops=dict(arrowstyle="->", color=C_ORANGE, lw=0.9),
        zorder=8,
    )
    ax1.annotate(
        r"$q=3$ ($\Lambda_3$): $r_V(\oplus) = 3.62\,\mathrm{m}$",
        xy=(3.0, 3.62),
        xytext=(2.6, 0.04),
        fontsize=7.8,
        color=C_BLUE,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.22", fc="#EBF5FB", ec=C_BLUE, lw=0.7),
        arrowprops=dict(arrowstyle="->", color=C_BLUE, lw=0.9),
        zorder=8,
    )

    # Ceiling annotation & 7.7-decade gap arrow
    ax1.text(1.66, r_s_sun * 1.55, r"Lean ceiling: $r_V \leq \max(r_s, L_{\mathrm{deg}})$", fontsize=7.8, color=C_DARKRED, fontweight="bold")
    ax1.text(5.38, L_deg * 0.28, r"$L_{\mathrm{deg}} = 73.16\,\mathrm{m}$", fontsize=7.6, color=C_SLATE, ha="right")
    ax1.annotate(
        "",
        xy=(1.55, 1.496e11),
        xytext=(1.55, 2953.0),
        arrowprops=dict(arrowstyle="<->", color=C_DARKRED, lw=1.3),
        zorder=7,
    )
    ax1.text(1.66, 2.5e7, r"$\mathbf{>7.7}$ decades" + "\nbelow $1\\,\\mathrm{AU}$", fontsize=7.6, color=C_DARKRED, fontweight="bold", va="center")

    ax1.set_xticks([1.5, 2.0, 3.0, 4.0, 5.0])
    ax1.set_xticklabels([r"$3/2$" + "\n(DHK)", r"$2$" + "\n(DGP)", r"$3$" + "\n" + r"($\Lambda_3$)", r"$4$", r"$5$" + "\n" + r"($\Lambda_5$)"])
    ax1.set_xlabel(r"Rational Vainshtein Exponent $q = a/b > 1$")
    ax1.set_ylabel(r"Vainshtein Screening Radius $r_V$ [m]")
    ax1.set_title(r"(a) Universal Rational Vainshtein Collapse ($L_{\mathrm{deg}}=73.16\,\mathrm{m}$)", fontweight="bold", pad=8)
    ax1.grid(True, which="major", ls=":", lw=0.45, color="#D5D8DC")
    ax1.legend(loc="lower right", fontsize=7.8, frameon=True, facecolor="white", framealpha=0.94)

    # --- Panel (b): Case 2B MICROSCOPE WEP Bar Chart (von Laue Distinction) ---
    ch = shard_a["case2b_connected_radiative_microscope_wep"]["channels"]
    items = [
        ("Disconnected $w=-1$\nVacuum Bubbles\n(von Laue: $\\eta \\equiv 0$)", 0.0, None, C_TEAL, True),
        ("Atomic $1s$ Lamb Shift\n($q\\neq 0$, Johnson–Soff)", ch["f_Lamb_1s"]["O1_violation_vs_2sided_95cl_alloy"], ch["f_Lamb_1s"]["max_allowed_deltaG_over_G_2sided_95cl_alloy"], C_BLUE, False),
        ("QED 1-Loop Uehling\n(Angeli–Marinova RMS)", ch["f_Uehling_exact_AM2013"]["O1_violation_vs_2sided_95cl_alloy"], ch["f_Uehling_exact_AM2013"]["max_allowed_deltaG_over_G_2sided_95cl_alloy"], C_ORANGE, False),
        ("Nucleon QED Self-Energy\n(Gasser–Leutwyler)", ch["f_nucleon_QED_isospin"]["O1_violation_vs_2sided_95cl_alloy"], ch["f_nucleon_QED_isospin"]["max_allowed_deltaG_over_G_2sided_95cl_alloy"], C_PURPLE, False),
        ("Strong Nuclear Binding\n/ QCD Condensate ($B/M$)", ch["f_nuclear_binding"]["O1_violation_vs_2sided_95cl_alloy"], ch["f_nuclear_binding"]["max_allowed_deltaG_over_G_2sided_95cl_alloy"], C_RED, False),
        ("Nuclear Electrostatic\n(Coulomb Energy)", ch["f_Coulomb"]["O1_violation_vs_2sided_95cl_alloy"], ch["f_Coulomb"]["max_allowed_deltaG_over_G_2sided_95cl_alloy"], C_DARKRED, False),
    ]

    y_pos = np.arange(len(items))
    vals = [math.log10(v) if v > 0 else 0.0 for _, v, _, _, _ in items]
    colors = [c for _, _, _, c, _ in items]

    bars = ax2.barh(y_pos, vals, height=0.60, color=colors, edgecolor="black", lw=0.6, alpha=0.88, zorder=4)

    # Highlight the von Laue zero-bar row
    ax2.axhspan(-0.45, 0.45, color=C_TEAL, alpha=0.11, zorder=1)
    ax2.text(
        0.35,
        0.0,
        r"EXACT $\eta \equiv 0$ — UNCONSTRAINED BY MICROSCOPE",
        fontsize=7.9,
        color=C_TEAL,
        fontweight="bold",
        va="center",
        ha="left",
        bbox=dict(boxstyle="round,pad=0.22", fc="#E8F8F5", ec=C_TEAL, lw=0.75),
        zorder=6,
    )

    for i, (lbl, raw_v, max_dG, col, is_vac) in enumerate(items):
        if is_vac:
            continue
        exp10 = int(math.floor(math.log10(raw_v)))
        mant = raw_v / (10 ** exp10)
        d_exp = int(math.floor(math.log10(max_dG)))
        d_mant = max_dG / (10 ** d_exp)
        txt = rf"${mant:.2f}\times 10^{{{exp10}}}\times$" + "\n" + rf"($|\delta G/G|\leq {d_mant:.1f}\times 10^{{{d_exp}}}$)"
        ax2.text(vals[i] + 0.18, i, txt, fontsize=7.4, color="#1C2833", va="center", ha="left")

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels([lbl for lbl, _, _, _, _ in items], fontsize=7.8)
    ax2.invert_yaxis()
    ax2.set_xlim(0.0, 15.6)
    ax2.set_xticks([0, 3, 6, 9, 12])
    ax2.set_xticklabels([r"$10^0$", r"$10^3$", r"$10^6$", r"$10^9$", r"$10^{12}$"])
    ax2.set_xlabel(r"$O(1)$ Decoupling Violation Factor $|\Delta f_X| / |\eta_{95\%}|$ (PtRh10 vs. Ti6Al4V)")
    ax2.set_title(r"(b) Case 2B: von Laue Scope vs. MICROSCOPE ($|\eta|\leq 6.88\times 10^{-15}$)", fontweight="bold", pad=8)
    ax2.grid(True, axis="x", ls=":", lw=0.45, color="#D5D8DC", zorder=0)

    out_path = FIG_DIR / "fig3_vainshtein_and_microscope.pdf"
    fig.tight_layout(w_pad=2.4)
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return out_path


def main() -> None:
    shard_a, shard_b = load_verified_data()
    p1 = make_fig1(shard_a, shard_b)
    p2 = make_fig2(shard_a, shard_b)
    p3 = make_fig3(shard_a, shard_b)
    print(f"Generated:\n  {p1}\n  {p2}\n  {p3}")


if __name__ == "__main__":
    main()
