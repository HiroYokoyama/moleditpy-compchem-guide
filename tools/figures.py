"""Draw the figures of the guide into img/. Needs matplotlib and scipy."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
from scipy.interpolate import CubicSpline

OUT = Path(__file__).resolve().parent.parent / "img"

# name, atoms (log10), simulated time in s (log10), color; typical ranges, not limits
MD = [
    ("Ab initio MD", (1, 3), (-13, -10), "#1f5fa8"),
    ("Semiempirical MD", (1.3, 3.5), (-12, -8.7), "#2a9d8f"),
    ("MD with machine-\nlearning potentials", (2, 6), (-11.5, -7), "#c8641b"),
    ("Classical MD", (3.3, 7.3), (-9.5, -5), "#8a4fbf"),
    ("Coarse-grained MD", (4.3, 8), (-7.5, -3), "#666666"),
]
LABEL = [(1.12, -12.75), (1.42, -9.25), (2.5, -10.95), (4.5, -8.6), (5.7, -3.65)]
STATIC = [("CCSD(T)", (0.2, 1.5), "#1f5fa8"), ("DFT", (0.2, 2.9), "#4b86c6"), ("Semiempirical (xTB)", (0.2, 3.7), "#2a9d8f")]


def scales():
    fig, (top, low) = plt.subplots(2, 1, figsize=(7.2, 6.4), sharex=True, height_ratios=(3.6, 1))
    for (name, x, y, color), (lx, ly) in zip(MD, LABEL):
        top.add_patch(FancyBboxPatch((x[0], y[0]), x[1] - x[0], y[1] - y[0], boxstyle="round,pad=0,rounding_size=0.18",
                                     fc=color + "22", ec=color, lw=1.4))
        top.text(lx, ly, name, color=color, fontsize=9.5, va="center", weight="bold")
    top.set_ylim(-13.5, -2.6)
    top.set_yticks([-12, -9, -6, -3], ["ps", "ns", "µs", "ms"])
    top.set_ylabel("simulated time")
    top.set_title("Dynamics", loc="left", fontsize=10)
    for i, (name, x, color) in enumerate(STATIC):
        low.barh(-i, x[1] - x[0], left=x[0], height=0.62, color=color + "33", edgecolor=color)
        low.text(x[1] + 0.12, -i, name, va="center", fontsize=9.5, color=color, weight="bold")
    low.set_yticks([])
    low.set_title("Single structures", loc="left", fontsize=10)
    low.set_xlim(0, 8.4)
    low.set_xticks(range(0, 9), ["1", "10", "10²", "10³", "10⁴", "10⁵", "10⁶", "10⁷", "10⁸"])
    low.set_xlabel("number of atoms")
    for ax in (top, low):
        ax.grid(alpha=0.25)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "scales.png", dpi=130)


# name, length in m (log10), time in s (log10), color, label position; gray: beyond the scope of the guide
LADDER = [
    ("DFT (molecules)", (-10, -8.6), (-15, -12.2), "#1f5fa8", (-9.95, -14.5)),
    ("DFT (periodic)", (-9.4, -8), (-13.6, -10.2), "#2a9d8f", (-9.35, -10.7)),
    ("Molecular dynamics", (-8.9, -7), (-12.8, -5.5), "#c8641b", (-8.85, -6.1)),
    ("Coarse-grained MD", (-7.9, -6), (-9, -2.6), "#8a4fbf", (-7.82, -3.2)),
    ("Mesoscale models", (-7.2, -4), (-6, 1), "#8c8c8c", (-7.1, 0.4)),
    ("Continuum models", (-5.3, 0), (-3, 5), "#8c8c8c", (-5.2, 4.4)),
]
OBJECTS = [(-10, "atom"), (-9, "molecule"), (-8.2, "protein"), (-7, "virus"), (-5, "cell"), (-4, "hair")]


def ladder():
    fig, ax = plt.subplots(figsize=(8.4, 5.6))
    for name, x, y, color, at in LADDER:
        ax.add_patch(FancyBboxPatch((x[0], y[0]), x[1] - x[0], y[1] - y[0], boxstyle="round,pad=0,rounding_size=0.22",
                                    fc=color + "26", ec=color, lw=1.5))
        ax.text(*at, name, color=color, fontsize=10, va="center", weight="bold")
    for x, name in OBJECTS:
        ax.text(x, 6.0, name, ha="center", fontsize=9, color="#444444")
        ax.plot([x, x], [5.35, 5.75], color="#888888", lw=0.9)
    ax.set_xlim(-10.3, -2.7)
    ax.set_ylim(-15.6, 6.6)
    ax.set_xticks([-10, -9, -8, -7, -6, -5, -4, -3], ["1 Å", "1 nm", "10 nm", "100 nm", "1 µm", "10 µm", "100 µm", "1 mm"])
    ax.set_yticks([-15, -12, -9, -6, -3, 0, 3.556], ["fs", "ps", "ns", "µs", "ms", "s", "h"])
    ax.set_xlabel("length")
    ax.set_ylabel("time")
    ax.grid(alpha=0.25)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "ladder.png", dpi=130)


RUNGS = [
    ("LDA", r"density $\rho$", "SVWN", "#9bb8dc"),
    ("GGA", r"+ gradient $\nabla\rho$", "PBE, BLYP", "#6f9bd1"),
    ("meta-GGA", r"+ kinetic energy density $\tau$", "TPSS, r²SCAN", "#4a80c4"),
    ("Hybrid", "+ HF exchange (occupied orbitals)", "B3LYP, PBE0, ωB97X-D", "#2c64ad"),
    ("Double hybrid", "+ MP2-type correlation (virtual orbitals)", "B2PLYP", "#184a8c"),
]


def jacob():
    fig, ax = plt.subplots(figsize=(8.4, 4.9))
    for x in (0, 10):
        ax.plot([x, x], [-0.45, 5.0], color="#8a6d4b", lw=7, solid_capstyle="round", zorder=1)
    for k, (name, adds, examples, color) in enumerate(RUNGS):
        ax.add_patch(FancyBboxPatch((0, k - 0.32), 10, 0.64, boxstyle="round,pad=0,rounding_size=0.1", fc=color, ec="none", zorder=2))
        dark = k == 0
        ax.text(0.3, k, f"{k + 1}  {name}", color="#15253c" if dark else "white", fontsize=12, weight="bold", va="center", zorder=3)
        ax.text(3.6, k, adds, color="#15253c" if dark else "white", fontsize=10, va="center", zorder=3)
        ax.text(10.3, k, examples, color="#333333", fontsize=10.5, va="center")
    ax.text(5, 5.1, "chemical accuracy", ha="center", fontsize=11, color="#555555")
    ax.text(5, -0.95, "Hartree (no exchange, no correlation)", ha="center", fontsize=11, color="#555555")
    ax.set_xlim(-0.3, 14)
    ax.set_ylim(-1.25, 5.4)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(OUT / "jacobs_ladder.png", dpi=130)


# energy of HF relative to R = 0.917 angstrom in kcal/mol, cc-pVDZ; from orca_calculations.py
BOND_R = [0.75, 0.85, 0.917, 1.0, 1.15, 1.3, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0]
BOND = {
    "RHF": [27.2, 2.2, 0.0, 6.0, 28.6, 56.1, 92.0, 130.9, 162.7, 188.2, 208.6, 224.7, 237.4],
    "MP2": [31.9, 4.1, 0.0, 3.8, 22.5, 46.2, 76.6, 107.6, 129.8, 144.0, 151.1, 152.5, 149.0],
    "CCSD": [31.6, 4.0, 0.0, 3.8, 22.4, 45.5, 74.2, 101.5, 119.2, 129.2, 134.6, 137.3, 138.8],
    "CCSD(T)": [31.8, 4.1, 0.0, 3.7, 22.0, 44.7, 72.4, 97.6, 111.6, 116.5, 116.0, 113.0, 109.6],
    "NEVPT2": [34.1, 4.7, 0.0, 3.3, 21.6, 44.8, 73.7, 100.4, 116.2, 124.0, 127.5, 129.1, 129.7],
    "FCI": [31.9, 4.1, 0.0, 3.7, 21.9, 44.4, 72.1, 97.5, 112.6, 120.3, 123.8, 125.3, 126.0],
}


def bond():
    style = {
        "RHF": ("#8a8f98", "-"),
        "MP2": ("#2a9d8f", "-"),
        "CCSD": ("#8a4fbf", "-"),
        "CCSD(T)": ("#c8641b", "-"),
        "NEVPT2": ("#1f5fa8", "--"),
        "FCI": ("#15253c", "-"),
    }
    dy = {"MP2": 6, "CCSD": 4.5, "NEVPT2": 2, "FCI": -5, "CCSD(T)": -1}
    x = np.linspace(BOND_R[0], BOND_R[-1], 300)
    fig, ax = plt.subplots(figsize=(6.8, 4.4))
    for name, e in BOND.items():
        color, ls = style[name]
        ax.plot(x, CubicSpline(BOND_R, e)(x), color=color, ls=ls, lw=2.6 if name == "FCI" else 1.8)
        ax.text(3.05, e[-1] + dy.get(name, 0), name, color="#15253c", va="center", fontsize=10)
    ax.set_xlabel("H\u2013F distance (\u00c5)")
    ax.set_ylabel("Energy (kcal/mol)")
    ax.set_xlim(0.7, 3.5)
    ax.set_xticks([1.0, 1.5, 2.0, 2.5, 3.0])
    ax.set_ylim(-5, 245)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "bond_methods.png", dpi=130)


# error of the energy of helium in kcal/mol against -2.903724 hartree, cc-pVXZ; from
# orca_calculations.py; limit: X^-3 from 5 and 6 plus the HF limit -2.861680 hartree
METHOD_BASIS = {
    "HF": [30.5, 26.7, 26.5, 26.4, 26.4, 26.4],
    "MP2": [14.3, 5.9, 4.2, 3.6, 3.3, 2.9],
    "FCI": [10.1, 2.2, 0.8, 0.4, 0.2, 0.0],
}


def method_basis():
    cols = ["D", "T", "Q", "5", "6", "limit"]
    z = np.array(list(METHOD_BASIS.values()))
    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.pcolormesh(np.log10(z + 0.3), cmap="Blues", vmin=-0.7, vmax=2.1, edgecolor="white", lw=3)
    for i, row in enumerate(z):
        for j, v in enumerate(row):
            ax.text(j + 0.5, i + 0.5, f"{v:.1f}", ha="center", va="center", fontsize=12,
                    color="white" if v > 20 else "#15253c")
    ax.add_patch(plt.Rectangle((5.03, 2.03), 0.94, 0.94, fill=False, ec="#c8641b", lw=2.5))
    ax.annotate("exact", (5.5, 3.0), (5.5, 3.28), ha="center", color="#15253c", fontsize=11)
    arrow = dict(arrowstyle="-|>", color="#15253c", lw=1.6)
    ax.annotate("", (6, -0.55), (0, -0.55), arrowprops=arrow, annotation_clip=False)
    ax.annotate("", (-0.85, 3), (-0.85, 0), arrowprops=arrow, annotation_clip=False)
    ax.text(3, -0.85, "Larger basis set", ha="center", va="center", fontsize=11)
    ax.text(-1.08, 1.5, "Better method", ha="center", va="center", rotation=90, fontsize=11)
    ax.set_xticks(np.arange(6) + 0.5, cols)
    ax.set_yticks(np.arange(3) + 0.5, list(METHOD_BASIS))
    ax.tick_params(length=0, labelsize=11)
    ax.spines[:].set_visible(False)
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 3.45)
    fig.tight_layout()
    fig.savefig(OUT / "method_basis.png", dpi=130, bbox_inches="tight")


def sto_gto():
    r = np.linspace(-4, 4, 1601)
    sto = np.exp(-abs(r)) / np.sqrt(np.pi)

    def gauss(a):
        return (2 * a / np.pi) ** 0.75 * np.exp(-a * r**2)

    one = gauss(8 / (9 * np.pi))  # best single Gaussian for the energy of H
    three = 0.444635 * gauss(0.109818) + 0.535328 * gauss(0.405771) + 0.154329 * gauss(2.22766)
    fig, ax = plt.subplots(figsize=(6.4, 3.9))
    ax.plot(r, sto, color="#15253c", lw=2.2, label="STO")
    ax.plot(r, three, color="#c8641b", lw=1.8, ls="--", label="STO-3G (3 GTO)")
    ax.plot(r, one, color="#4b86c6", lw=1.8, label="1 GTO")
    ax.set_xlabel(r"$x$ (bohr)")
    ax.set_ylabel(r"$\chi$")
    ax.set_xlim(-4, 4)
    ax.set_ylim(0, 0.6)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "sto_gto.png", dpi=130)


if __name__ == "__main__":
    scales()
    ladder()
    jacob()
    sto_gto()
    bond()
    method_basis()
