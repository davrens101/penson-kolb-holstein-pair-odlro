#!/usr/bin/env python3
"""
Generate figures for penson-kolb-holstein-pair-odlro from stored manuscript
table data (paper/main.tex Table 2) and stored replay outputs
(replay/probe_xover.txt, replay/probe_static.txt).
"""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

FIG_DIR = Path(__file__).resolve().parent

# Okabe-Ito colorblind-safe palette
NAVY = "#004488"
BLUE = "#0072B2"
TEAL = "#009E73"
ORANGE = "#E69F00"
VERM = "#D55E00"
PURPLE = "#CC79A7"
SLATE = "#4D5560"
LIGHT_BG = "#F5F7FA"
PALE_BLUE = "#EAF2FB"
PALE_GREEN = "#EAF7F2"
PALE_ORANGE = "#FEF4E6"
PALE_RED = "#FDECE8"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9.0,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.0,
        "axes.edgecolor": "#AAB2BD",
        "axes.linewidth": 0.8,
        "savefig.facecolor": "white",
        "figure.facecolor": "white",
    }
)


def draw_box(ax, x, y, w, h, title, body, fc, ec, title_color=NAVY, fs_title=8.4, fs_body=7.4):
    box = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor=fc,
        edgecolor=ec,
        linewidth=1.2,
    )
    ax.add_patch(box)
    ax.text(
        x + w / 2,
        y + h - 0.028,
        title,
        ha="center",
        va="top",
        fontsize=fs_title,
        fontweight="bold",
        color=title_color,
    )
    ax.text(
        x + w / 2,
        y + (h - 0.045) / 2,
        body,
        ha="center",
        va="center",
        fontsize=fs_body,
        color="#1F2933",
        linespacing=1.30,
    )


def make_mechanism_schematic():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.2), gridspec_kw={"width_ratios": [1.06, 1.04]})
    for ax in (ax1, ax2):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")

    # Panel A: Odd-sublattice parity & reflection plane
    ax1.text(
        0.01,
        0.98,
        "A. Bipartite reflection positivity with on-site Holstein phonons",
        ha="left",
        va="top",
        fontsize=10.2,
        fontweight="bold",
        color=NAVY,
    )

    # Reflection plane line
    ax1.plot([0.50, 0.50], [0.47, 0.88], linestyle="--", color=VERM, linewidth=1.6, zorder=1)
    ax1.text(0.50, 0.895, "Reflection plane $P$", ha="center", va="bottom", fontsize=8.2, color=VERM, fontweight="bold")

    # Left half (even site x in Lambda_-)
    draw_box(
        ax1,
        0.02,
        0.53,
        0.41,
        0.27,
        r"Site $x \in \Lambda_- \cap \Lambda_{\mathrm{even}}$",
        r"Fermion pair $\Gamma^{(a)}_x$, charge $n_x - 1$"
        "\n"
        r"Oscillator $q_x$, parity $+1$"
        "\n"
        r"$U_{\mathrm{tot}}: q_x(n_x-1) \mapsto +q_x(n_x-1)$",
        PALE_BLUE,
        BLUE,
        title_color=NAVY,
    )

    # Right half (odd site y = theta(x) in Lambda_+)
    draw_box(
        ax1,
        0.57,
        0.53,
        0.41,
        0.27,
        r"Site $y = \theta(x) \in \Lambda_+ \cap \Lambda_{\mathrm{odd}}$",
        r"Fermion $\tilde{U}_1: n_y-1 \mapsto -(n_y-1)$"
        "\n"
        r"Phonon parity $U^{\mathrm{ph}}_{\mathrm{odd}}: q_y \mapsto -q_y$"
        "\n"
        r"Product $U_{\mathrm{tot}}: (-1)(-1) = +1$ (invariant)",
        PALE_GREEN,
        TEAL,
        title_color="#00664B",
    )

    # Cross-plane bond arrow and label above the two site boxes
    ax1.annotate(
        "",
        xy=(0.56, 0.66),
        xytext=(0.44, 0.66),
        arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.8),
        zorder=3,
    )
    ax1.text(
        0.50,
        0.832,
        r"Cross-plane pair bond $-\frac{J}{2}\sum_a \Gamma^{(a)}_x \vartheta(\Gamma^{(a)}_x)$",
        ha="center",
        va="bottom",
        fontsize=7.6,
        color=NAVY,
        bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#CBD5E1", alpha=0.95),
        zorder=4,
    )

    # Bottom comparison boxes in Panel A (well separated)
    draw_box(
        ax1,
        0.02,
        0.05,
        0.455,
        0.39,
        r"RP holds: on-site Holstein (all $g$, $\omega > 0$)",
        r"• $\mathcal{U} = (U_1 U_{\mathrm{ph,odd}}) \otimes U^{\mathrm{ph}}_{\mathrm{parity,odd}}$"
        "\n"
        r"• Symmetric $\theta_{\mathrm{ph}}(q_x) = +q_{\theta(x)}$"
        "\n"
        r"• Even & odd Gram $\lambda_{\min} \geq 0$ (App. A)"
        "\n"
        r"• Modulated $f(q_x)f(q_y)$ also RP (Prop. 3.8)",
        PALE_GREEN,
        TEAL,
        title_color="#00664B",
        fs_title=8.1,
        fs_body=7.3,
    )

    draw_box(
        ax1,
        0.525,
        0.05,
        0.455,
        0.39,
        r"RP fails: obstructions (App. A)",
        r"• Omit odd phonon parity: $\lambda_{\min} = -0.107$"
        "\n"
        r"• Antisymmetric $\theta_{\mathrm{ph}}(q_x) = -q_{\theta(x)}$: $-0.026$"
        "\n"
        r"• Zero-flux hopping ($\kappa \neq 0$): $-0.439$"
        "\n"
        r"• Bond-shared $q_e O_e$ across $P$: $-3.944$",
        PALE_RED,
        VERM,
        title_color="#9E3B00",
        fs_title=8.1,
        fs_body=7.3,
    )

    # Panel B: Proof and certification pipeline
    ax2.text(
        0.01,
        0.98,
        "B. From unbounded Fock space to certified temperature floors",
        ha="left",
        va="top",
        fontsize=10.2,
        fontweight="bold",
        color=NAVY,
    )

    draw_box(
        ax2,
        0.03,
        0.70,
        0.94,
        0.21,
        "1. Unbounded oscillator bridge (Thm 3.6) & IR bound (Cor. 3.4)",
        r"$N_{\mathrm{ph}} \rightarrow \infty$ at fixed even $L$ in trace norm ($\|\Pi_{N_{\mathrm{ph}}} e^{-\beta H^{(N_{\mathrm{ph}})}} \Pi_{N_{\mathrm{ph}}} - e^{-\beta H}\|_1 \rightarrow 0$);"
        "\n"
        r"Gaussian domination & IR bound $(\hat{\Gamma}^{(a)}_p, \hat{\Gamma}^{(a)}_{-p})_\beta \leq [3\beta J(1+u_p)]^{-1}$ (no $g$-correction).",
        PALE_BLUE,
        BLUE,
        title_color=NAVY,
        fs_title=8.3,
        fs_body=7.3,
    )

    draw_box(
        ax2,
        0.03,
        0.40,
        0.94,
        0.22,
        "2. Double-commutator sum rule + Falk-Bruch (Lemma 4.1, Thm 4.5)",
        r"On-site identity adds $\mathcal{B}_{\mathrm{ph}}/(3J)$ (static $U_{\mathrm{ph}}(1-r)$ + fluctuation) to cost $c$;"
        "\n"
        r"$m_0^2(T) \geq \frac{1}{1+\alpha}\left[\alpha(1-r) + E_1 - \sqrt{J_{\mathrm{sq}}(\alpha)(E_1 + c(r,\beta))}\right]$ as $L \rightarrow \infty$.",
        LIGHT_BG,
        SLATE,
        title_color="#1F2933",
        fs_title=8.3,
        fs_body=7.3,
    )

    draw_box(
        ax2,
        0.03,
        0.05,
        0.94,
        0.27,
        "3. Finite-T closure & 50-digit interval certification (Thm 6.1)",
        r"• Partial Lang-Firsov dimer bound $U_{\mathrm{LF}}(\lambda)$ gives $E_1 \geq E_{\mathrm{lo}}(r)/(3J)$ (Lemma 5.1)"
        "\n"
        r"• Frequency split $\omega = (1-\varepsilon)\omega + \varepsilon\omega$ ($\varepsilon=\frac{1}{2}$) bounds $\bar\nu \leq \bar\nu_{\max}(r, 3Je)$ (Lemma 5.2)"
        "\n"
        r"• $300 \times 16$ outward-rounded cover of $D(\beta_0) \Rightarrow m_0^2(T) \geq m_{0,\mathrm{lo}}^2 > 0$ for all $0 < T \leq T_0$.",
        PALE_ORANGE,
        ORANGE,
        title_color="#8A5400",
        fs_title=8.3,
        fs_body=7.3,
    )

    # Connecting arrows in Panel B
    for y_top, y_bot in [(0.688, 0.632), (0.388, 0.332)]:
        ax2.annotate(
            "",
            xy=(0.50, y_bot),
            xytext=(0.50, y_top),
            arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.8),
        )

    fig.tight_layout(pad=0.5)
    for ext in ("pdf", "png"):
        out = FIG_DIR / f"pk_holstein_mechanism.{ext}"
        dpi = 110 if ext == "png" else 300
        fig.savefig(out, dpi=dpi, bbox_inches="tight")
    plt.close(fig)


def make_results_figure():
    # Data verbatim from paper/main.tex Table 2 (tab:rows)
    rows = [
        (1, "R1: $U=-0.50, \\omega=2, g=0.25$", "shifted", -0.46875, 0.065, 8.7232e-3),
        (2, "R2: $U=-0.52, \\omega=50, g=1.60$", "shifted", -0.4688, 0.050, 1.4148e-2),
        (3, "R3: $U=0, \\omega=0.01, g=0.002$", "sweep", 0.0004, 0.004, 5.0292e-2),
        (4, "R4: $U=0, \\omega=0.10, g=0.025$", "sweep", 0.00625, 0.025, 4.1730e-2),
        (5, "R5: $U=0, \\omega=1.00, g=0.18$", "sweep", 0.0324, 0.075, 1.9195e-2),
        (6, "R6: $U=0, \\omega=5.00, g=0.70$", "sweep", 0.098, 0.060, 4.3915e-3),
        (7, "R7: $U=0, \\omega=25.0, g=1.60$", "sweep", 0.1024, 0.060, 8.3300e-3),
        (8, "R8: $U=4.0, \\omega=2.0, g=0.40$", "attr", 4.08, 0.300, 2.9544e-2),
        (9, "R9: $U=10.0, \\omega=5.0, g=0.75$", "attr", 10.1125, 0.350, 6.7152e-3),
        (10, "R10: $\\kappa=0.02, U=0, \\omega=1$", "piflux", 0.0225, 0.060, 1.1220e-2),
        (11, "R11: $\\kappa=0.05, U=0, \\omega=2$", "piflux", 0.0072, 0.030, 5.7017e-4),
        (12, "R12: $\\kappa=0.10, U=4, \\omega=2$", "piflux", 4.06125, 0.120, 6.1437e-3),
        (13, "R13: $\\kappa=0.20, U=10, \\omega=5$", "piflux", 10.072, 0.160, 5.5618e-3),
        (14, "R14: $\\kappa=0.35, U=12, \\omega=10$", "piflux", 12.01225, 0.060, 6.8403e-3),
        (15, "R15: $\\kappa=0.50, U=20, \\omega=10$", "piflux", 20.02025, 0.080, 5.5839e-4),
    ]

    color_map = {
        "shifted": PURPLE,
        "sweep": BLUE,
        "attr": TEAL,
        "piflux": VERM,
    }
    group_labels = {
        "shifted": r"$\kappa=0$, shifted ($U<0$)",
        "sweep": r"$\kappa=0, U=0$ ($\omega$-sweep)",
        "attr": r"$\kappa=0$, attractive ($U>0$)",
        "piflux": r"$\pi$-flux ($|\kappa|/J \leq 0.50$)",
    }

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(12.2, 5.4), gridspec_kw={"width_ratios": [1.30, 1.0]}
    )

    # Panel A: Certified floors across all 15 rows
    y_pos = np.arange(len(rows))[::-1]
    seen_groups = set()
    for idx, (rnum, lbl, grp, ueff, t0, m0sq) in enumerate(rows):
        y = y_pos[idx]
        c = color_map[grp]
        leg = group_labels[grp] if grp not in seen_groups else None
        seen_groups.add(grp)
        modlro = 0.5 * m0sq
        ax1.hlines(y, modlro, m0sq, color=c, linewidth=2.0, alpha=0.65)
        ax1.scatter([m0sq], [y], color=c, s=46, zorder=4, label=leg)
        ax1.scatter([modlro], [y], color="white", edgecolor=c, linewidth=1.4, s=36, zorder=4)
        ax1.text(
            m0sq * 1.15,
            y,
            f"$T_0={t0:.3f}J$",
            va="center",
            ha="left",
            fontsize=7.3,
            color="#333333",
        )

    ax1.set_xscale("log")
    ax1.set_xlim(1.5e-4, 2.5e-1)
    ax1.set_ylim(-0.7, 14.8)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels([r[1] for r in rows], fontsize=7.8)
    ax1.set_xlabel(r"Certified lower bound ($m_{\mathrm{ODLRO}}^2$ open circle, $m_0^2 = 2 m_{\mathrm{ODLRO}}^2$ filled)")
    ax1.set_title("A. Certified order-parameter floors (Table 2, 15 parameter points)", loc="left", fontweight="bold", color=NAVY)
    ax1.grid(axis="x", which="major", linestyle=":", alpha=0.5)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    # Upper-left region (rows R1..R4 below x=4e-3) is completely empty
    ax1.legend(loc="upper left", frameon=True, framealpha=0.96, edgecolor="#CBD5E1", fontsize=7.2)

    # Panel B: Cost decomposition at the coupling boundary (replay/probe_static.txt & probe_xover.txt)
    omegas = [
        r"$\omega/J=1$" + "\n" + r"$g/J \leq 0.3169$" + "\n" + r"($U_{\mathrm{ph}}/J=0.1004$)",
        r"$\omega/J=2$" + "\n" + r"$g/J \leq 0.4568$" + "\n" + r"($U_{\mathrm{ph}}/J=0.1043$)",
        r"$\omega/J=5$" + "\n" + r"$g/J \leq 0.7499$" + "\n" + r"($U_{\mathrm{ph}}/J=0.1125$)",
    ]
    static_c = np.array([0.02714, 0.02834, 0.03084])
    fluct_c = np.array([0.04467, 0.04669, 0.05024])
    temp_c = np.array([0.00061, 0.00061, 0.00061])
    total_c = np.array([0.07238, 0.07560, 0.08165])
    r_vals = [0.190, 0.186, 0.178]

    x = np.arange(3)
    w = 0.48
    ax2.bar(x, static_c, width=w, color=BLUE, label=r"Static phonon $U_{\mathrm{ph}}(1-r)/(3J)$")
    ax2.bar(x, fluct_c, width=w, bottom=static_c, color=ORANGE, label=r"Fluctuation piece in $\mathcal{B}_{\mathrm{ph}}/(3J)$")
    ax2.bar(x, temp_c, width=w, bottom=static_c + fluct_c, color=SLATE, label=r"Temperature $I_W/(9\beta_0^2 J^2)$")

    for i in range(3):
        ax2.text(x[i], static_c[i] / 2, f"{static_c[i]:.4f}", ha="center", va="center", color="white", fontsize=8.0, fontweight="bold")
        ax2.text(x[i], static_c[i] + fluct_c[i] / 2, f"{fluct_c[i]:.4f}", ha="center", va="center", color="#1F2933", fontsize=8.0, fontweight="bold")
        ax2.text(
            x[i],
            total_c[i] + 0.0025,
            f"total $c={total_c[i]:.4f}$\n($r\\approx{r_vals[i]:.3f}$)",
            ha="center",
            va="bottom",
            fontsize=7.6,
            color="#1F2933",
        )

    ax2.set_xticks(x)
    ax2.set_xticklabels(omegas, fontsize=8.0)
    ax2.set_ylim(0, 0.122)
    ax2.set_ylabel(r"Sum-rule cost $c(r, e, \beta_0)$ at minimising rectangle")
    ax2.set_title(r"B. Cost $c$ at coupling boundary ($U=0,\kappa=0,T_0=0.06J$)", loc="left", fontweight="bold", color=NAVY)
    ax2.grid(axis="y", linestyle=":", alpha=0.5)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.96, edgecolor="#CBD5E1", fontsize=7.3)

    ax2.text(
        0.98,
        0.97,
        "Proximity of table rows:\n"
        "• Row 6 ($\\omega=5J$): 93.3% of max $g/J$\n"
        "• Row 7 ($\\omega=25J$): 87.0% of max $g/J$",
        transform=ax2.transAxes,
        ha="right",
        va="top",
        fontsize=7.3,
        color="#1F2933",
        bbox=dict(boxstyle="round,pad=0.3", fc=LIGHT_BG, ec="#CBD5E1"),
    )

    fig.tight_layout(pad=0.8)
    for ext in ("pdf", "png"):
        out = FIG_DIR / f"pk_holstein_results.{ext}"
        dpi = 110 if ext == "png" else 300
        fig.savefig(out, dpi=dpi, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_mechanism_schematic()
    make_results_figure()
    print("Generated figures in", FIG_DIR)
