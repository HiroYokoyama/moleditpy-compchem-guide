"""Draw the figures of the guide into img/. Needs matplotlib."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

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
