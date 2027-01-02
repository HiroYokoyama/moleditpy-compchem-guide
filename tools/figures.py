"""Draw the figures of the guide into img/. Needs matplotlib, scipy and RDKit."""
import json
import re
from math import factorial
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
from scipy.interpolate import CubicSpline

plt.rcParams["figure.max_open_warning"] = 0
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


EXAMPLES = OUT.parent / "examples"
INK = "#15253c"
BLUE = "#1f5fa8"
ORANGE = "#c8641b"

# H-C-C-H angle in degrees and energy in hartree, relaxed scan of ethane with r2SCAN-3c
ETHANE = [(-60, -79.79184680), (-30, -79.78974712), (0, -79.78743272), (30, -79.78974733), (60, -79.79184785)]


def plain(ax):
    ax.spines[["top", "right"]].set_visible(False)


def rotation():
    angle, e = np.array(ETHANE).T
    e = (e - e.min()) * 627.5095
    x = np.linspace(-60, 60, 241)
    fig, ax = plt.subplots(figsize=(5.8, 3.7))
    ax.plot(x, e.max() / 2 * (1 + np.cos(np.radians(3 * x))), color=BLUE, lw=1.8)
    ax.plot(angle, e, "o", color=BLUE, ms=7)
    ax.text(0, e.max() + 0.13, "eclipsed", ha="center", color=INK, fontsize=10)
    for s in (-1, 1):
        ax.text(s * 61, 0.62, "staggered", ha="center", color=INK, fontsize=10)
    ax.set_xlabel("H\u2013C\u2013C\u2013H angle (degrees)")
    ax.set_ylabel("Energy (kcal/mol)")
    ax.set_xticks(range(-60, 61, 30))
    ax.set_xlim(-76, 76)
    ax.set_ylim(-0.12, 3.3)
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "ethane_rotation.png", dpi=130)


def irc():
    """Energy against the mass-weighted path length, from the trajectory written by ORCA."""
    mass = {"H": 1.00783, "C": 12.0, "N": 14.00307}
    lines = (EXAMPLES / "orca_hcn_irc" / "irc_IRC_Full_trj.xyz").read_text().splitlines()
    n = int(lines[0]) + 2
    frames = [lines[i : i + n] for i in range(0, len(lines) - n + 1, n)]
    e = np.array([float(re.search(r"-\d+\.\d+", f[1])[0]) for f in frames])
    w = np.sqrt([mass[row.split()[0]] for row in frames[0][2:]])[:, None]
    xyz = [w * np.array([row.split()[1:4] for row in f[2:]], float) for f in frames]
    s = np.concatenate([[0], np.cumsum([np.linalg.norm(b - a) for a, b in zip(xyz, xyz[1:])])])
    top = e.argmax()
    s = s - s[top]
    e = (e - e.min()) * 627.5095
    if e[0] > e[-1]:
        s, e = -s[::-1], e[::-1]
    fig, ax = plt.subplots(figsize=(5.8, 3.8))
    ax.plot(s, e, "-o", color=BLUE, lw=1.8, ms=3.5)
    ax.text(0, e.max() + 2, "transition state", ha="center", color=INK, fontsize=10)
    ax.text(s[0], e[0] + 5, "HCN", ha="left", color=INK, fontsize=10)
    ax.text(s[-1], e[-1] + 5, "HNC", ha="right", color=INK, fontsize=10)
    ax.set_xlabel("Path length (amu$^{1/2}$ \u00c5)")
    ax.set_ylabel("Energy (kcal/mol)")
    ax.set_ylim(-2, e.max() + 7)
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "irc_hcn.png", dpi=130)
    print("IRC: barrier %.1f, HNC %.1f kcal/mol" % (e.max(), e[-1]))


def bands():
    text = (EXAMPLES / "qe_silicon" / "si.bands.gnu").read_text().strip()
    b = [np.array([row.split() for row in block.split("\n")], float) for block in text.split("\n\n")]
    vbm, cbm = b[3][:, 1].max(), b[4][:, 1].min()
    x = b[0][:, 0]
    fig, ax = plt.subplots(figsize=(5.8, 4.4))
    ax.axhspan(0, cbm - vbm, color="#c8641b", alpha=0.18, lw=0)
    for k, band in enumerate(b):
        ax.plot(x, band[:, 1] - vbm, color=BLUE if k < 4 else "#c8641b", lw=1.7)
    ticks = [x[0], x[40], x[86], x[102], x[-1]]
    for t in ticks[1:-1]:
        ax.axvline(t, color="#b5b9c0", lw=0.8, zorder=0)
    ax.set_xticks(ticks, ["L", "\u0393", "X", "U, K", "\u0393"])
    ax.set_xlim(x[0], x[-1])
    ax.set_ylim(-13, 7)
    ax.set_ylabel("Energy (eV)")
    ax.text(0.03, -12.3, "occupied", color=BLUE, fontsize=10)
    ax.text(0.03, 5.9, "empty", color="#c8641b", fontsize=10)
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "si_bands.png", dpi=130)
    print("Si: gap %.2f eV, at Gamma %.2f eV" % (cbm - vbm, b[4][40, 1] - b[3][40, 1]))


def rdf():
    rows = [row.split() for row in (EXAMPLES / "gromacs_water" / "rdf.xvg").read_text().splitlines() if row[:1] not in "#@"]
    r, g = np.array(rows, float).T
    r *= 10
    fig, ax = plt.subplots(figsize=(5.8, 3.7))
    ax.axhline(1, color="#b5b9c0", lw=1)
    ax.plot(r, g, color=BLUE, lw=1.8)
    ax.text(3.0, 2.95, "nearest neighbors", color=INK, fontsize=10)
    ax.text(4.5, 1.2, "second shell", ha="center", color=INK, fontsize=10)
    ax.set_xlabel("O\u2013O distance $r$ (\u00c5)")
    ax.set_ylabel("$g(r)$")
    ax.set_xlim(2, 9)
    ax.set_ylim(0, 3.3)
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "rdf_water.png", dpi=130)
    print("RDF: first peak", r[g.argmax()], g.max())


def chain():
    """Hueckel levels of open chains of N hydrogen atoms, and the band of the infinite chain."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.7), sharey=True, gridspec_kw={"width_ratios": [1.25, 1]})
    sizes = [2, 4, 8, 16, 32]
    for x, n in enumerate(sizes):
        for j in range(1, n + 1):
            e = -2 * np.cos(np.pi * j / (n + 1))
            a.plot([x - 0.32, x + 0.32], [e, e], color=BLUE if j <= n // 2 else ORANGE, lw=1.6 if n < 16 else 1.1)
    a.set_xticks(range(len(sizes)), sizes)
    a.set_xlabel("Number of atoms $N$")
    a.set_ylabel(r"$(\varepsilon - \alpha)\,/\,|\beta|$")
    k = np.linspace(-1, 1, 201)
    e = -2 * np.cos(np.pi * k)
    b.plot(k, np.where(np.abs(k) <= 0.5, e, np.nan), color=BLUE, lw=2)
    for side in (k <= -0.5, k >= 0.5):
        b.plot(k[side], e[side], color=ORANGE, lw=2)
    b.set_xticks([-1, 0, 1], ["\u2212\u03c0/$a$", "0", "\u03c0/$a$"])
    b.set_xlabel("$k$")
    b.text(0, -0.9, "bonding", ha="center", color=INK, fontsize=10)
    b.text(0, 1.6, "antibonding", ha="center", color=INK, fontsize=10)
    for ax in (a, b):
        plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "chain_band.png", dpi=130)


def qe_energy(name):
    """Total energy in Ry from the output of pw.x."""
    text = (EXAMPLES / "qe_convergence" / (name + ".out")).read_text()
    return float(re.findall(r"^!.*=\s*(\S+) Ry", text, re.M)[-1])


def convergence():
    mev = 13605.693
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.7), sharey=True)
    cut = [15, 20, 25, 30, 35, 40, 50, 60]
    e = {c: (qe_energy(f"ecut_{c}_5.4709"), qe_energy(f"ecut_{c}_5.3600")) for c in cut + [80]}
    total = [(e[c][0] - e[80][0]) * mev / 2 for c in cut]
    diff = [abs((e[c][1] - e[c][0]) - (e[80][1] - e[80][0])) * mev / 2 for c in cut]
    a.semilogy(cut, total, "-o", color=BLUE, lw=1.8, ms=5)
    a.semilogy(cut, diff, "-s", color=ORANGE, lw=1.8, ms=5)
    a.text(27, 9, "total energy", color=INK, fontsize=10)
    a.text(15, 0.07, "energy\ndifference", color=INK, fontsize=10)
    a.set_xlabel("Cutoff (Ry)")
    a.set_ylabel("Error (meV per atom)")
    a.set_title("(a) silicon, cutoff", fontsize=11, color=INK)
    n_si, n_cu = [2, 3, 4, 5, 6, 8, 10, 12], [2, 3, 4, 5, 6, 8, 10, 12, 14, 16]
    si = [abs(qe_energy(f"ksi_{n}") - qe_energy("ksi_14")) * mev / 2 for n in n_si]
    cu = [abs(qe_energy(f"kcu_{n}") - qe_energy("kcu_20")) * mev for n in n_cu]
    b.semilogy(n_si, si, "-o", color=BLUE, lw=1.8, ms=5)
    b.semilogy(n_cu, cu, "-s", color=ORANGE, lw=1.8, ms=5)
    b.text(6.0, 2.2, "Si", color=INK, fontsize=11, ha="right")
    b.text(10.4, 19, "Cu", color=INK, fontsize=11)
    b.set_xlabel("$N$ of the $N$ \u00d7 $N$ \u00d7 $N$ grid")
    b.set_title("(b) $k$ points", fontsize=11, color=INK)
    b.set_xticks(range(2, 17, 2))
    for ax in (a, b):
        ax.axhline(1, color="#8d939c", lw=1, ls="--", zorder=0)
        ax.yaxis.set_major_formatter(lambda v, _: f"{v:g}")
        ax.tick_params(labelleft=True)
        plain(ax)
    a.text(60, 1.15, "1 meV", color="#5b616b", fontsize=9, ha="right")
    a.set_ylim(0.007, 3000)
    fig.tight_layout()
    fig.savefig(OUT / "convergence.png", dpi=130)
    print("Convergence: Si 30 Ry %.1f, difference %.2f; N=10 %.2f; Cu N=16 %.2f meV" % (total[3], diff[3], si[6], cu[-1]))


def copper():
    folder = EXAMPLES / "qe_dos"
    lines = (folder / "cu.dos").read_text().splitlines()
    fermi = float(re.search(r"EFermi =\s*(\S+)", lines[0])[1])
    e, d, _ = np.array([row.split() for row in lines[1:]], float).T
    e -= fermi
    bands_ = [np.array([row.split() for row in block.split("\n")], float) for block in (folder / "cu.bands.gnu").read_text().strip().split("\n\n")]
    x = bands_[0][:, 0]
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.8, 4.4), sharey=True, gridspec_kw={"width_ratios": [2.6, 1]})
    for band in bands_:
        a.plot(x, band[:, 1] - fermi, color=BLUE, lw=1.7)
    ticks = [x[0], x[40], x[86], x[102], x[-1]]
    for t in ticks[1:-1]:
        a.axvline(t, color="#b5b9c0", lw=0.8, zorder=0)
    a.set_xticks(ticks, ["L", "\u0393", "X", "U, K", "\u0393"])
    a.set_xlim(x[0], x[-1])
    a.set_ylim(-10, 6)
    a.set_ylabel("Energy (eV)")
    b.plot(d, e, color=BLUE, lw=1.3)
    b.fill_betweenx(e, d, where=e <= 0, color=BLUE, alpha=0.25, lw=0)
    b.text(4.4, -4.6, "3d", color=INK, fontsize=11)
    b.set_xticks([])
    b.set_xlim(0, None)
    b.set_xlabel("DOS")
    for ax in (a, b):
        ax.axhline(0, color="#8d939c", lw=1, ls="--", zorder=0)
        plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "cu_bands_dos.png", dpi=130)


def phonon():
    folder = EXAMPLES / "qe_phonon"
    head, body = (folder / "si.freq").read_text().split("/", 1)
    nb, nk = map(int, re.search(r"nbnd=\s*(\d+), nks=\s*(\d+)", head).groups())
    w = np.array(body.split(), float).reshape(nk, 4 + nb)
    q, w = w[:, :3], w[:, 4:]
    step = np.linalg.norm(np.diff(q, axis=0), axis=1)
    step[102] = 0  # X and U, K lie side by side: the path jumps to an equivalent point
    x = np.concatenate([[0], np.cumsum(step)])
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.8, 4.2), sharey=True, gridspec_kw={"width_ratios": [4, 1]})
    a.plot(x, w, color=BLUE, lw=1.7)
    ticks = [x[0], x[40], x[86], x[102], x[-1]]
    for t in ticks[1:-1]:
        a.axvline(t, color="#b5b9c0", lw=0.8, zorder=0)
    a.set_xticks(ticks, ["L", "\u0393", "X", "U, K", "\u0393"])
    a.set_xlim(x[0], x[-1])
    a.set_ylim(0, 530)
    a.set_ylabel("Frequency (cm$^{-1}$)")
    mid = 63
    a.text(x[mid], w[mid, 0] - 34, "TA", color=INK, fontsize=10)
    a.text(x[mid] - 0.02, w[mid, 2] + 14, "LA", color=INK, fontsize=10, ha="right")
    a.text(x[mid], 503, "optical", color=INK, fontsize=10)
    d = np.loadtxt(folder / "si.phdos")
    b.plot(d[:, 1], d[:, 0], color=BLUE, lw=1.3)
    b.fill_betweenx(d[:, 0], d[:, 1], color=BLUE, alpha=0.2, lw=0)
    b.set_xticks([])
    b.set_xlim(0, None)
    b.set_xlabel("DOS")
    for ax in (a, b):
        plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "si_phonon.png", dpi=130)
    print("Phonons: optical at Gamma %.0f, TA at X %.0f cm-1" % (w[40, -1], w[86, 0]))


GREEN = "#2a9d8f"


def nbo_formamide():
    """Resonance of formamide and its main donor-acceptor pair, from the NBO output."""
    text = (EXAMPLES / "orca_analysis" / "charges_formamide.out").read_text(encoding="utf-8", errors="ignore")
    summary = text[text.index("NATURAL BOND ORBITALS (Summary)") :]

    def nbo(label):
        line = next(x for x in summary.splitlines() if label in x)
        occupation, energy = line.split(label)[1].split()[:2]
        return float(occupation), float(energy) * 27.2114

    lone, anti = nbo("LP ( 1) N  1"), nbo("BD*( 1) C  2- O  3")
    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.5), gridspec_kw={"width_ratios": [1.25, 1]})
    a.set_xlim(0, 10)
    a.set_ylim(0, 4.6)
    a.set_aspect("equal")
    a.axis("off")
    a.set_title("(a)", fontsize=11)

    def bond(p, q, double=False, c=INK):
        p, q = np.array(p, float), np.array(q, float)
        u = (q - p) / np.hypot(*(q - p))
        side = np.array([-u[1], u[0]]) * 0.1
        for s in (side, -side) if double else (0 * side,):
            a.plot(*zip(p + 0.3 * u + s, q - 0.3 * u + s), color=c, lw=2, solid_capstyle="round")

    for x, charged in ((0, False), (5.9, True)):
        n, c, o, hc = (x + 1.0, 1.7), (x + 2.1, 2.4), (x + 2.1, 3.7), (x + 3.2, 1.7)
        h1, h2 = (x + 0.0, 2.4), (x + 1.0, 0.5)
        bond(n, c, charged, ORANGE if charged else INK)
        bond(c, o, not charged, INK if charged else BLUE)
        for p, q in ((c, hc), (n, h1), (n, h2)):
            bond(p, q)
        for p, t in ((n, "N"), (c, "C"), (o, "O"), (hc, "H"), (h1, "H"), (h2, "H")):
            a.text(*p, t, ha="center", va="center", fontsize=13, color=INK)
        if charged:
            a.text(n[0] + 0.3, n[1] - 0.28, "+", ha="center", va="center", fontsize=12, color=INK)
            a.text(o[0] + 0.35, o[1] + 0.25, "−", ha="center", va="center", fontsize=12, color=INK)
        else:
            a.plot([n[0] + 0.27, n[0] + 0.43], [n[1] - 0.33, n[1] - 0.17], "o", ms=4.5, color=ORANGE)
    a.annotate("", (5.3, 2.3), (3.9, 2.3), arrowprops={"arrowstyle": "<->", "color": INK, "lw": 1.5})
    for (occupation, energy), name, c, x in ((lone, "N lone pair", ORANGE, 0), (anti, r"C=O $\pi$*", BLUE, 1.7)):
        b.plot([x, x + 1], [energy, energy], color=c, lw=3)
        b.text(x + 0.5, energy + (0.4 if x else -0.4), f"{name}\n{occupation:.2f} electrons", ha="center", va="bottom" if x else "top", fontsize=10, color=INK)
    b.annotate("", (1.66, anti[1] - 0.15), (1.04, lone[1] + 0.15), arrowprops={"arrowstyle": "->", "color": INK, "lw": 1.4, "ls": "--"})
    b.set_xlim(-0.3, 3)
    b.set_ylim(-11, 3.5)
    b.set_xticks([])
    b.set_ylabel("Energy (eV)")
    b.set_title("(b)", fontsize=11)
    plain(b)
    b.spines["bottom"].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "nbo_formamide.png", dpi=130)
    print("Formamide NBO: lone pair", lone, "antibond", anti)


def range_separation():
    """Share of HF exchange as a function of the distance between two electrons."""
    from math import erf

    r = np.linspace(0, 8, 400)
    bohr = 0.529177
    f = np.vectorize(erf)
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.7), sharey=True)
    for share, name, c in ((54, "M06-2X", ORANGE), (25, "PBE0", GREEN), (20, "B3LYP", INK), (0, "PBE", BLUE)):
        a.axhline(share, color=c, lw=2)
        a.text(7.9, share + (-7 if name == "B3LYP" else 1.5), name, ha="right", fontsize=10, color=INK)
    for lo, hi, w, name, c, ls, at in (
        (0, 100, 0.33, "LC-BLYP", ORANGE, "-", (1.55, 89)),
        (19.57, 100, 0.25, r"$\omega$B97X-D3", BLUE, "-", (4.4, 88)),
        (19, 65, 0.33, "CAM-B3LYP", GREEN, "-", (5.6, 57)),
        (25, 0, 0.11, "HSE06", INK, "--", (5.6, 7)),
    ):
        b.plot(r, lo + (hi - lo) * f(w * r / bohr), color=c, lw=2, ls=ls)
        b.text(*at, name, fontsize=10, color=INK, ha="right" if name == "LC-BLYP" else "left")
    for ax, t in ((a, "(a)"), (b, "(b)")):
        ax.set_title(t, fontsize=11)
        ax.set_xlim(0, 8)
        ax.set_ylim(-3, 104)
        ax.set_xlabel("Distance between electrons (Å)")
        plain(ax)
    a.set_ylabel("HF exchange (%)")
    fig.tight_layout()
    fig.savefig(OUT / "range_separation.png", dpi=130)


def enhancement():
    """Exchange enhancement factors for a density without spin polarization."""
    s = np.linspace(0, 4, 400)
    x = 2 * (6 * np.pi**2) ** (1 / 3) * s  # gradient variable of B88 for one spin
    lda = 1.5 * (3 / (4 * np.pi)) ** (1 / 3)
    b88 = 1 + 0.0042 * x**2 / (lda * (1 + 6 * 0.0042 * x * np.arcsinh(x)))
    pbe = 1.804 - 0.804 / (1 + 0.2195149727645171 * s**2 / 0.804)
    sol = 1.804 - 0.804 / (1 + 10 / 81 * s**2 / 0.804)
    fig, ax = plt.subplots(figsize=(5.8, 3.9))
    ax.axhline(1.804, color="#8d939c", lw=1, ls="--")
    for y, c, name, dy in ((b88, ORANGE, "B88", 0), (pbe, BLUE, "PBE", 0), (sol, GREEN, "PBEsol", 0), (np.ones_like(s), INK, "LDA", 0)):
        ax.plot(s, y, color=c, lw=2)
        ax.text(4.06, y[-1] + dy, name, color=INK, fontsize=10, va="center")
    ax.set_xlabel("Reduced gradient $s$")
    ax.set_ylabel(r"$F_{\mathrm{x}}(s)$")
    ax.set_xlim(0, 4)
    ax.set_ylim(0.9, None)
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "enhancement.png", dpi=130)
    print("F_x at s = 4: B88 %.3f, PBE %.3f, PBEsol %.3f; B88 crosses 1.804 at s = %.2f" % (b88[-1], pbe[-1], sol[-1], s[np.argmax(b88 > 1.804)]))


def fractional():
    """Schematic energy against the number of electrons."""
    level = [0.0, -1.0, -1.35]
    fig, ax = plt.subplots(figsize=(5.8, 3.7))
    for i in (0, 1):
        d = np.linspace(0, 1, 60)
        line = level[i] + (level[i + 1] - level[i]) * d
        ax.plot(i + d, line - 0.4 * d * (1 - d), color=BLUE, lw=1.8)
        ax.plot(i + d, line + 0.4 * d * (1 - d), color=ORANGE, lw=1.8)
        ax.plot(i + d, line, color=INK, lw=2)
    ax.plot([0, 1, 2], level, "o", color=INK, ms=7)
    ax.text(0.33, -0.66, "GGA", color=INK, fontsize=11, ha="right")
    ax.text(0.60, -0.40, "HF", color=INK, fontsize=11)
    ax.annotate("exact", (1.62, -1.217), (1.75, -0.8), color=INK, fontsize=11, arrowprops={"arrowstyle": "-", "color": "#8d939c"})
    ax.set_xticks([0, 1, 2], ["$N-1$", "$N$", "$N+1$"])
    ax.set_yticks([])
    ax.set_xlabel("Number of electrons")
    ax.set_ylabel("Energy")
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "fractional.png", dpi=130)


def orca_energy(name):
    text = (EXAMPLES / "orca_dft_errors" / "energies.txt").read_text()
    return float(re.search("^" + re.escape(name) + r"\s+(\S+)", text, re.M)[1])


def dissociation():
    def curve(prefix, zero):
        text = (EXAMPLES / "orca_dft_errors" / "energies.txt").read_text()
        r = sorted(float(x) for x in re.findall("^" + prefix + r"_(\S+)", text, re.M))
        e = [(orca_energy("%s_%s" % (prefix, x)) - zero) * 627.5095 for x in r]
        fine = np.linspace(r[0], r[-1], 400)
        return fine, CubicSpline(r, e)(fine)

    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 4))
    for f, c, name, dy in (("HF", INK, "HF", 3), ("wB97X", GREEN, r"$\omega$B97X", 3), ("PBE0", ORANGE, "PBE0", 3), ("PBE", BLUE, "PBE", -7)):
        r, e = curve("h2p_" + f, orca_energy("h_" + f))
        a.plot(r, e, color=c, lw=1.9)
        a.text(9.9, e[-1] + dy, name, color=INK, fontsize=10, ha="right")
    for f, c in (("CCSD", INK), ("RKS", BLUE), ("UKS", ORANGE)):
        zero = -0.999966595576 if f == "CCSD" else 2 * orca_energy("h_PBE")
        r, e = curve("h2_" + f, zero)
        b.plot(r, e, color=c, lw=1.9, ls="--" if f == "UKS" else "-")
    b.text(5.9, 38, "PBE, restricted", color=INK, fontsize=10, ha="right")
    b.text(5.9, 5, "PBE, unrestricted", color=INK, fontsize=10, ha="right")
    b.text(5.9, -14, "exact (FCI)", color=INK, fontsize=10, ha="right")
    for ax, title, xmax, y in ((a, "(a) H$_2^+$", 10, (-75, 40)), (b, "(b) H$_2$", 6, (-120, 70))):
        ax.axhline(0, color="#8d939c", lw=0.8, zorder=0)
        ax.set_title(title, fontsize=11, color=INK)
        ax.set_xlabel("H\u2013H distance (\u00c5)")
        ax.set_xlim(0.4, xmax)
        ax.set_ylim(*y)
        plain(ax)
    a.set_ylabel("Energy (kcal/mol)")
    fig.tight_layout()
    fig.savefig(OUT / "dissociation.png", dpi=130)


def franck_condon():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 4.1), gridspec_kw={"width_ratios": [1.15, 1]})
    q = np.linspace(-3.2, 5.1, 400)
    w, shift, top = 0.16, 1.9, 3.4
    low, high = 0.5 * w * q**2, top + 0.5 * w * (q - shift) ** 2
    a.plot(q[low < 0.82], low[low < 0.82], color=INK, lw=2)
    a.plot(q[high < top + 0.82], high[high < top + 0.82], color=BLUE, lw=2)
    for n in range(5):
        for x0, e0, c in ((0, 0, INK), (shift, top, BLUE)):
            half = np.sqrt(2 * n + 1)
            a.plot([x0 - half, x0 + half], [e0 + (n + 0.5) * w] * 2, color=c, lw=0.7, alpha=0.6)
    arrow = {"arrowstyle": "-|>", "lw": 1.6, "shrinkA": 0, "shrinkB": 0}
    a.annotate("", (0, top + 0.5 * w * shift**2), (0, 0.5 * w), arrowprops={**arrow, "color": ORANGE})
    a.annotate("", (shift, 0.5 * w * shift**2), (shift, top + 0.5 * w), arrowprops={**arrow, "color": GREEN})
    a.text(-0.12, 1.9, "vertical\nabsorption", ha="right", fontsize=9, color=INK)
    a.text(shift + 0.12, 1.9, "vertical\nemission", ha="left", fontsize=9, color=INK)
    a.text(-3.35, 0.7, "ground\nstate", fontsize=9, color=INK, ha="right", va="center")
    a.text(5.3, 4.1, "excited\nstate", fontsize=9, color=INK, ha="left", va="center")
    a.set_xlim(-5.2, 7.4)
    a.set_xticks([])
    a.set_yticks([])
    a.set_xlabel("Structure")
    a.set_ylabel("Energy")
    a.set_title("(a)", fontsize=11, color=INK)
    s = shift**2 / 2
    grid = np.linspace(-1.7, 1.7, 900)
    for sign, c, name, at in ((1, ORANGE, "absorption", 0.75), (-1, GREEN, "emission", -0.75)):
        band = np.zeros_like(grid)
        for n in range(12):
            height = np.exp(-s) * s**n / factorial(n)
            b.vlines(sign * n * w, 0, height, color=c, lw=1.5)
            band += height * np.exp(-(((grid - sign * n * w) / 0.075) ** 2))
        b.plot(grid, band, color=c, lw=1.6)
        b.text(at, 0.33, name, fontsize=9, color=INK, ha="center")
    b.annotate("0-0", (0, 0.17), (0, 0.4), fontsize=9, color=INK, ha="center", arrowprops={"arrowstyle": "-", "color": "#8d939c"})
    b.set_xlim(-1.15, 1.15)
    b.set_ylim(0, 0.45)
    b.set_yticks([])
    b.set_xlabel("Energy from the 0-0 line (eV)")
    b.set_ylabel("Intensity")
    b.set_title("(b)", fontsize=11, color=INK)
    plain(a)
    plain(b)
    fig.tight_layout()
    fig.savefig(OUT / "franck_condon.png", dpi=130)


def excited_table(prefix):
    text = (EXAMPLES / "orca_excited" / "energies.txt").read_text()
    rows = sorted((float(x), float(e)) for x, e in re.findall("^" + re.escape(prefix) + r"_([\d.]+)\s+(\S+)", text, re.M))
    return np.array(rows).T


def charge_transfer():
    fig, ax = plt.subplots(figsize=(5.8, 4.1))
    for name, c, label in CT_LINES:
        r, e = excited_table("ct_" + name)
        ax.plot(r, e, "o-", color=c, lw=1.9, ms=4.5)
        ax.text(12.2, e[-1], label, color=INK, fontsize=10, va="center")
    ax.set_xlabel("Distance between the molecules (\u00c5)")
    ax.set_ylabel("Energy of the charge-transfer state (eV)")
    ax.set_xlim(4.7, 15.4)
    ax.set_ylim(4, 13.5)
    ax.set_xticks([5, 6, 7, 8, 10, 12])
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "charge_transfer.png", dpi=130)


CT_LINES = [("ref", INK, r"$I_\mathrm{D} - A_\mathrm{A} - 1/R$"), ("wB97X", GREEN, r"$\omega$B97X"), ("PBE0", ORANGE, "PBE0"), ("PBE", BLUE, "PBE")]


def triplet_energies():
    """Triplet energies of three molecules (examples/orca_triplet/results.txt)."""
    rows = [line.split() for line in (EXAMPLES / "orca_triplet" / "results.txt").read_text().splitlines() if "PBE0" in line]
    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    for x, (row, name) in enumerate(zip(rows, ("formaldehyde", "ethylene", "naphthalene"))):
        for k, (v, c) in enumerate(zip(map(float, row[2:6]), (ORANGE, BLUE, INK, GREEN))):
            ax.hlines(v, x - 0.36 + 0.18 * k, x - 0.2 + 0.18 * k, color=c, lw=3.5)
            ax.text(x - 0.28 + 0.18 * k, v + (0.08 if k != 2 else -0.24), f"{v:.2f}", color=c, ha="center", fontsize=9)
    for k, (c, text) in enumerate(((ORANGE, "vertical excitation"), (BLUE, "adiabatic"), (INK, "0-0"), (GREEN, "vertical emission"))):
        ax.plot([], [], color=c, lw=3.5, label=text)
    for x, v in ((0, 3.12), (2, 2.63)):
        ax.hlines(v, x - 0.42, x + 0.42, color="#888888", lw=1.1, ls="--", zorder=0, label="measured 0-0" if x == 0 else None)
    ax.set_xticks(range(3), ("formaldehyde", "ethylene", "naphthalene"), fontsize=10.5)
    ax.set_xlim(-0.55, 2.55)
    ax.set_ylim(0, 5.6)
    ax.set_ylabel("Energy above the ground state (eV)")
    ax.legend(frameon=False, ncol=3, fontsize=9.5, loc="upper center")
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "triplet_energies.png", dpi=130)


def triplet_h2():
    fig, ax = plt.subplots(figsize=(5.8, 4.1))
    for name, c, label, x, y in (("exact", INK, "exact (FCI)", 0.95, 9.0), ("tda", ORANGE, "TDA", 2.2, -1.1), ("full", BLUE, "TD-DFT", 1.0, 1.3)):
        r, e = excited_table("h2_" + name)
        ax.plot(r, e, "o-", color=c, lw=1.9, ms=4)
        ax.text(x, y, label, color=INK, fontsize=10)
    ax.set_xlabel("H\u2013H distance (\u00c5)")
    ax.set_ylabel("Lowest triplet excitation (eV)")
    ax.axhline(0, color="#8d939c", lw=0.8, zorder=0)
    ax.set_ylim(-1.6, 13)
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "triplet_h2.png", dpi=130)


def surface():
    """Potential energy surface of collinear H + H2, its saddle point and the mass-weighted path of steepest descent."""
    from scipy.interpolate import RectBivariateSpline
    from scipy.optimize import brentq

    rows = np.loadtxt(EXAMPLES / "orca_h3" / "energies.txt")
    r = np.unique(rows[:, 0])
    zero = -1.173869740224 - 0.4999832978
    e = np.zeros((len(r), len(r)))
    for a, b, v in rows:
        i, j = np.searchsorted(r, [a - 1e-6, b - 1e-6])
        e[i, j] = e[j, i] = (v - zero) * 627.5095
    f = RectBivariateSpline(r, r, e, kx=3, ky=3, s=0)
    top = brentq(lambda x: f(x, x, dx=1)[0, 0], 0.8, 1.1)
    # equal masses on a line: the inverse mass matrix of the two distances is proportional to [[2, -1], [-1, 2]]
    metric = np.array([[2.0, -1.0], [-1.0, 2.0]])
    path = [np.array([top, top]) + s * np.array([1, -1]) / np.sqrt(2) for s in (0, 0.01)]
    for _ in range(4000):
        g = metric @ np.array([f(*path[-1], dx=1)[0, 0], f(*path[-1], dy=1)[0, 0]])
        path.append(path[-1] - 0.002 * g / np.linalg.norm(g))
        if path[-1][0] > 2.6:
            break
    path = np.array(path)
    print("H3: saddle at %.3f A, barrier %.1f kcal/mol, end of path at %.3f A, %.1f kcal/mol" % (top, f(top, top)[0, 0], path[-1][1], f(*path[-1])[0, 0]))
    x = np.linspace(0.6, 2.6, 201)
    z = f(x, x).T
    fig, ax = plt.subplots(figsize=(5.6, 4.8))
    levels = [0, 2, 4, 6, 8, 10, 15, 20, 30, 40, 60, 80]
    ax.contourf(x, x, z, levels=[-5] + levels[1:] + [400], colors=plt.cm.Blues(np.linspace(0.02, 0.62, len(levels))))
    box = dict(fc="white", ec="none", alpha=0.75, pad=1.5)
    lines = ax.contour(x, x, z, levels=levels[1:], colors="#6b7a90", linewidths=0.7)
    ax.clabel(lines, levels=[4, 8, 20, 40, 80], fontsize=8, fmt="%d")
    for p in (path, path[:, ::-1]):
        ax.plot(p[:, 0], p[:, 1], color=ORANGE, lw=2.4)
    ax.plot(top, top, "o", color=INK, ms=8, mec="white", mew=1.5)
    ax.annotate("transition state", (top, top), (1.22, 1.3), color=INK, fontsize=10, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8, shrinkB=5))
    ax.text(2.55, 0.83, "H$_a$ + H$_b$H$_c$", color=INK, fontsize=10, ha="right", bbox=box)
    ax.text(0.83, 2.46, "H$_a$H$_b$ + H$_c$", color=INK, fontsize=10, bbox=box)
    ax.set_xlabel("H$_a$\u2013H$_b$ distance (\u00c5)")
    ax.set_ylabel("H$_b$\u2013H$_c$ distance (\u00c5)")
    ax.set_xlim(0.6, 2.6)
    ax.set_ylim(0.6, 2.6)
    ax.set_aspect("equal")
    fig.tight_layout()
    fig.savefig(OUT / "surface_h3.png", dpi=130)


def sn2_path():
    """Energy along the IRC of Cl- + CH3Cl. One half was calculated; the path is symmetric."""
    mass = {"H": 1.00783, "C": 12.0, "Cl": 34.96885}
    lines = (EXAMPLES / "orca_sn2" / "sn2_irc_trj.xyz").read_text().splitlines()
    n = int(lines[0]) + 2
    frames = [lines[i : i + n] for i in range(0, len(lines) - n + 1, n)]
    energy = lambda name: float(re.findall(r"FINAL SINGLE POINT ENERGY\s+(\S+)", (EXAMPLES / "orca_sn2" / (name + ".out")).read_text())[-1])
    zero = energy("cl") + energy("ch3cl")
    top, well = [(energy(k) - zero) * 627.5095 for k in ("sn2_ts", "sn2_complex")]
    e = np.array([top] + [(float(re.search(r"-\d+\.\d+", f[1])[0]) - zero) * 627.5095 for f in frames])
    w = np.sqrt([mass[row.split()[0]] for row in frames[0][2:]])[:, None]
    ts = (EXAMPLES / "orca_sn2" / "sn2_ts.xyz").read_text().splitlines()
    xyz = [w * np.array([row.split()[1:4] for row in f[2:]], float) for f in [ts[:n]] + frames]
    s = np.concatenate([[0], np.cumsum([np.linalg.norm(b - a) for a, b in zip(xyz, xyz[1:])])])
    s, e = np.concatenate([-s[:0:-1], s]), np.concatenate([e[:0:-1], e])
    print("SN2: transition state %.1f, end of the IRC %.1f, complex %.1f kcal/mol" % (top, e[-1], well))
    fine = np.linspace(s[0], s[-1], 400)
    fig, ax = plt.subplots(figsize=(5.8, 3.8))
    ax.plot(fine, CubicSpline(s, e)(fine), color=BLUE, lw=1.8)
    ax.plot(s, e, "o", color=BLUE, ms=4)
    ax.axhline(0, color="#8d939c", lw=1, ls="--", zorder=0)
    ax.text(0, top + 0.8, "transition state", ha="center", color=INK, fontsize=10)
    ax.text(s[0], 0.5, "Cl$^-$ + CH$_3$Cl", color=INK, fontsize=10)
    ax.text(s[-1], 0.5, "ClCH$_3$ + Cl$^-$", ha="right", color=INK, fontsize=10)
    ax.text(s[0], well - 1.3, "complex", color=INK, fontsize=10)
    ax.text(s[-1], well - 1.3, "complex", ha="right", color=INK, fontsize=10)
    ax.set_xlabel("Path length (amu$^{1/2}$ \u00c5)")
    ax.set_ylabel("Energy (kcal/mol)")
    ax.set_ylim(-13, 8)
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "sn2_path.png", dpi=130)


def entropy():
    """Entropy of one vibration at 298.15 K: harmonic, and interpolated to a free rotor (quasi-RRHO)."""
    h, k, c, t, gas = 6.62607015e-34, 1.380649e-23, 2.99792458e10, 298.15, 1.98720425864e-3
    w = np.geomspace(5, 500, 300)
    x = h * c * w / (k * t)
    vib = gas * t * (x / np.expm1(x) - np.log1p(-np.exp(-x)))
    mu = h / (8 * np.pi**2 * c * w)
    mu = mu * 1e-44 / (mu + 1e-44)
    rot = gas * t * (0.5 + 0.5 * np.log(8 * np.pi**3 * mu * k * t / h**2))
    share = 1 / (1 + (100 / w) ** 4)
    fig, ax = plt.subplots(figsize=(5.8, 3.8))
    ax.plot(w, vib, color=BLUE, lw=1.9)
    ax.plot(w, rot, color="#8d939c", lw=1.4, ls="--")
    ax.plot(w, share * vib + (1 - share) * rot, color=ORANGE, lw=1.9)
    ax.set_xscale("log")
    ax.set_xticks([5, 10, 20, 50, 100, 200, 500], ["5", "10", "20", "50", "100", "200", "500"])
    ax.minorticks_off()
    ax.text(13, 2.4, "harmonic", color=INK, fontsize=10)
    ax.text(5.4, 1.36, "quasi-RRHO", color=INK, fontsize=10)
    ax.text(480, 0.72, "free rotor", color=INK, fontsize=10, ha="right")
    ax.set_xlabel("Wavenumber (cm$^{-1}$)")
    ax.set_ylabel("$TS$ of the vibration (kcal/mol)")
    ax.set_xlim(5, 500)
    ax.set_ylim(0, 3)
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "quasi_rrho.png", dpi=130)


def mp_series():
    """Two-configuration model of H2 (STO-3G): orbital energies, E(HF), E2 and K in hartree."""
    data = {"0.7414": (-0.577975, 0.669699, -1.116684, 0.4593, 0.1813), "3.0": (-0.180539, 0.018071, -0.656048, -0.6111, 0.2992)}
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.6))
    for ax, (r, (e1, e2, hf, high, k)), title in zip(axes, data.items(), ("(a) 0.7414 \u00c5", "(b) 3.0 \u00c5")):
        v = np.array([[hf - 2 * e1, k], [k, high - 2 * e2]])
        energy, c = [2 * e1], [np.array([1.0, 0.0])]
        for n in range(1, 9):
            energy.append((v @ c[-1])[0])
            rest = (v @ c[-1])[1] - sum(energy[m] * c[n - m][1] for m in range(1, n))
            c.append(np.array([0.0, rest / (2 * e1 - 2 * e2)]))
        exact = (hf + high) / 2 - np.hypot((high - hf) / 2, k)
        order = np.arange(1, 9)
        ax.plot(order, (np.cumsum(energy)[1:] - exact) * 627.5095, "o-", color=BLUE, lw=1.9, ms=6)
        ax.axhline(0, color="#8d939c", lw=0.8, zorder=0)
        ax.set_title(title, fontsize=11, color=INK)
        ax.set_xticks(order, ["HF"] + ["MP%d" % n for n in order[1:]], fontsize=8.5)
        plain(ax)
    axes[0].set_ylabel("Error (kcal/mol)")
    fig.tight_layout()
    fig.savefig(OUT / "mp_series.png", dpi=130)


def n2_dissociation():
    rows = [q.split() for q in (EXAMPLES / "orca_wavefunction_details" / "n2.txt").read_text().splitlines() if q[0] != "#"]
    atom = {m: 2 * float(e) for m, e in zip(("rhf", "uhf", "ccsd", "ccsdt", "nevpt2"), rows[0][1:6])}
    data = np.array(rows[1:], float)
    r, fine = data[:, 0], np.linspace(0.9, 3, 300)
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 4))
    for i, (m, name, color, x, y) in enumerate((("rhf", "RHF", ORANGE, 1.42, 170), ("uhf", "UHF", GREEN, 1.72, 22), ("ccsd", None, None, 0, 0), ("ccsdt", "CCSD(T)", BLUE, 1.78, -150), ("nevpt2", "NEVPT2", INK, 2.4, -42))):
        if name:
            a.plot(fine, CubicSpline(r, (data[:, i + 1] - atom[m]) * 627.5095)(fine), color=color, lw=1.9)
            a.text(x, y, name, color=INK, fontsize=10)
    a.axhline(0, color="#8d939c", lw=0.8, zorder=0)
    a.set_ylim(-230, 230)
    a.set_ylabel("Energy (kcal/mol)")
    for i, name, color, y in ((6, r"$\sigma$", INK, 1.33), (7, r"$\pi$", BLUE, 1.115), (9, r"$\pi^*$", ORANGE, 0.80), (11, r"$\sigma^*$", GREEN, 0.60)):
        b.plot(fine, CubicSpline(r, data[:, i])(fine), color=color, lw=1.9)
        b.text(2.52, y, name, color=INK, fontsize=11)
    b.set_ylim(0, 2.05)
    b.set_ylabel("Occupation number")
    for ax, title in ((a, "(a)"), (b, "(b)")):
        ax.set_title(title, fontsize=11, color=INK)
        ax.set_xlabel("N\u2013N distance (\u00c5)")
        ax.set_xlim(0.9, 3)
        plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "n2_dissociation.png", dpi=130)


def forces_table(name):
    text = (EXAMPLES / "orca_intermolecular" / "results.txt").read_text()
    block = text.split("# " + name + "\n")[1].split("\n#")[0].strip().splitlines()[1:]
    return np.array([[float(x) for x in line.split()] for line in block])


def methane_dimer():
    r, pbe, d3, cc = forces_table("methane dimer").T
    fine = np.linspace(r[0], r[-1], 400)
    fig, ax = plt.subplots(figsize=(5.8, 4))
    for y, c, name, marker in ((pbe, ORANGE, "PBE", "o"), (cc, INK, "CCSD(T)", "s"), (d3, BLUE, "PBE-D3(BJ)", "^")):
        ax.plot(fine, CubicSpline(r, y)(fine), color=c, lw=1.9)
        ax.plot(r, y, marker, color=c, ms=4.5)
        ax.plot([], [], marker + "-", color=c, lw=1.9, ms=4.5, label=name)
    ax.legend(frameon=False)
    ax.axhline(0, color="#8d939c", lw=0.8, zorder=0)
    ax.set_xlim(3.1, 8)
    ax.set_ylim(-0.8, 1.2)
    ax.set_xlabel("C\u2013C distance (\u00c5)")
    ax.set_ylabel("Interaction energy (kcal/mol)")
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "methane_dimer.png", dpi=130)


def counterpoise():
    rows = forces_table("water dimer")
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.9), sharey=True)
    for ax, title, raw, cp in ((axes[0], "(a) MP2", 1, 2), (axes[1], "(b) PBE0", 3, 4)):
        for col, c, name in ((raw, ORANGE, "uncorrected"), (cp, BLUE, "counterpoise")):
            ax.plot(rows[:, 0], rows[:, col], "o-", color=c, lw=1.9, ms=5, label=name)
        ax.set_title(title, fontsize=11, color=INK)
        ax.set_xticks([2, 3, 4, 5], ["DZ", "TZ", "QZ", "5Z"])
        ax.set_xlabel("Basis set (cc-pV$X$Z)")
        plain(ax)
    axes[0].set_ylabel("Interaction energy (kcal/mol)")
    axes[1].legend(frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(OUT / "counterpoise.png", dpi=130)


def permittivity():
    eps, na, cl, water = forces_table("continuum").T
    fig, ax = plt.subplots(figsize=(5.8, 3.9))
    x = np.linspace(1, 80, 400)
    ax.plot(x, 1 - 1 / x, color="#8d939c", lw=1.4, zorder=0)
    ax.text(27, 0.905, r"Born: $1-1/\varepsilon$", color=INK, fontsize=10)
    for y, c, name, marker in ((na, BLUE, "Na$^+$", "o"), (cl, GREEN, "Cl$^-$", "s"), (water, ORANGE, "water", "^")):
        ax.plot(eps, y / y[-1] * (1 - 1 / eps[-1]), marker, color=c, ms=6, label=name)
    ax.set_xlabel(r"Relative permittivity $\varepsilon$")
    ax.set_ylabel("Share of the limit")
    ax.set_xlim(0, 82)
    ax.set_ylim(0, 1.05)
    ax.legend(frameon=False, loc="lower right")
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "permittivity.png", dpi=130)


def mlip_table(kind):
    """Rows of energies.txt: distance, then the energies by method in kcal/mol."""
    text = (EXAMPLES / "mlip_details" / "energies.txt").read_text()
    rows = [line.split() for line in text.splitlines() if line.startswith(kind + " ")]
    return {float(r[1]): {k: float(v) for k, v in zip(r[2::2], r[3::2])} for r in rows}


def ml_curves(ax, table, styles, reference=None):
    x = np.array(sorted(table))
    fine = np.linspace(x[0], x[-1], 400)
    for method, color, ls in styles:
        y = np.array([table[d][method] - (table[reference][method] if reference else 0) for d in x])
        ax.plot(fine, CubicSpline(x, y)(fine) if method == "dft" or reference else np.interp(fine, x, y), color=color, lw=1.8, ls=ls)
        ax.plot(x, y, "o", color=color, ms=3.5)


def ml_water_dimer():
    t = mlip_table("dimer")
    fig, ax = plt.subplots(figsize=(6, 3.9))
    ml_curves(ax, t, (("dft", INK, "-"), ("polar", GREEN, "-"), ("small", ORANGE, "-"), ("medium", BLUE, "-")))
    gap = next(iter(sorted(t))) - t[min(t)]["nearest"]
    for rc, c in ((4.5, ORANGE), (5.0, BLUE)):
        ax.axvline(rc + gap, color=c, lw=1, ls=":")
    ax.axhline(0, color="#8d939c", lw=0.8, zorder=0)
    ax.set_xlim(3.5, 8)
    ax.set_ylim(-3.2, 0.25)
    for y, c, s in ((-2.9, INK, "DFT"), (-2.6, GREEN, "MACE-POLAR-1-M"), (-2.3, BLUE, "MACE-OFF23 medium"), (-2.0, ORANGE, "MACE-OFF23 small")):
        ax.plot([5.75, 6.0], [y, y], color=c, lw=2)
        ax.text(6.08, y, s, color=INK, fontsize=9.5, va="center")
    ax.set_xlabel("O\u00b7\u00b7\u00b7O distance (\u00c5)")
    ax.set_ylabel("Interaction energy (kcal/mol)")
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "ml_water_dimer.png", dpi=130)


def ml_ethane():
    t = mlip_table("ethane")
    fig, ax = plt.subplots(figsize=(6, 3.9))
    ml_curves(ax, t, (("dft", INK, "-"), ("small", ORANGE, "-"), ("medium", BLUE, "-"), ("large", GREEN, "-")), 1.52)
    for y, c, s in ((104, ORANGE, "MACE-OFF23 small"), (95, BLUE, "MACE-OFF23 medium"), (86, GREEN, "MACE-OFF23 large"), (77, INK, "DFT")):
        ax.plot([1.36, 1.41], [y, y], color=c, lw=2)
        ax.text(1.425, y, s, color=INK, fontsize=9.5, va="center")
    ax.set_xlim(1.28, 2.22)
    ax.set_xlabel("C\u2013C distance (\u00c5)")
    ax.set_ylabel("Energy (kcal/mol)")
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "ml_ethane.png", dpi=130)


def ml_learning_curve():
    text = (EXAMPLES / "mlip_details" / "learn.out").read_text()
    fig, ax = plt.subplots(figsize=(6, 3.9))
    for tag, c, s in (("E", ORANGE, "Energies"), ("EF", BLUE, "Energies and forces"), ("EF_sym", GREEN, "Energies and forces,\nequal H exchanged")):
        p = [(int(n), float(e)) for n, e in re.findall(r"curve %s (\d+) energy (\S+)" % tag, text)]
        ax.loglog(*zip(*p), "o-", color=c, lw=1.8, ms=4.5)
        ax.text(p[-1][0] * 1.08, p[-1][1], s, color=INK, fontsize=9.5, va="center")
    ax.set_xlim(9, 1500)
    ax.set_ylim(0.07, 13)
    ax.set_xticks([10, 25, 50, 100, 200, 400], ["10", "25", "50", "100", "200", "400"])
    ax.minorticks_off()
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: "%g" % v))
    ax.set_xlabel("Number of training structures")
    ax.set_ylabel("Error of the energy (kcal/mol)")
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "ml_learning_curve.png", dpi=130)


def md_columns(name):
    return np.loadtxt(EXAMPLES / "gromacs_details" / name, comments=("#", "@"))


def md_timestep():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.9))
    d = md_columns("nve.txt")
    for flexible, color, marker, name in ((0, BLUE, "o", "rigid"), (1, ORANGE, "s", "flexible")):
        s = d[d[:, 0] == flexible]
        a.loglog(s[:, 1], s[:, 2], marker=marker, color=color, lw=0, ms=6)
        k = 2.0 if not flexible else 1.0
        ref = s[s[:, 1] == k][0, 2] / k**2
        x = np.array([0.22, 7.6]) if flexible else np.array([0.4, 7.6])
        a.plot(x, ref * x**2, color=color, lw=1, ls="--", zorder=0)
        a.text(*((0.42, 9) if flexible else (3.3, 1.2)), name, color=INK, fontsize=10)
    a.set_ylim(0.15, 200)
    a.set_xticks([0.25, 0.5, 1, 2, 4, 7], ["0.25", "0.5", "1", "2", "4", "7"])
    a.minorticks_off()
    a.set_yticks([1, 10, 100], ["1", "10", "100"])
    a.set_xlabel("Time step (fs)")
    a.set_ylabel("Fluctuation (kJ/mol)")
    a.set_title("(a)", fontsize=11, color=INK)
    e = md_columns("nve_energy.txt")
    for i, (dt, color) in enumerate(((2, BLUE), (5, GREEN), (6, ORANGE), (7, INK)), 1):
        b.plot(e[:, 0], e[:, i], color=color, lw=1.4)
    for text, x, y in (("2 and 5 fs", 60, -0.09), ("6 fs", 155, 0.12), ("7 fs", 30, 0.75)):
        b.text(x, y, text, color=INK, fontsize=10)
    b.set_ylim(-0.15, 1)
    b.set_xlim(0, 200)
    b.set_xlabel("Time (ps)")
    b.set_ylabel("Energy change (kJ/mol per molecule)")
    b.set_title("(b)", fontsize=11, color=INK)
    plain(a)
    plain(b)
    fig.tight_layout()
    fig.savefig(OUT / "md_timestep.png", dpi=130)


def md_transport():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.9))
    d = md_columns("diffusion.txt")
    x = 1 / d[:, 1]
    w = 1 / d[:, 3]
    k, c = np.polyfit(x, d[:, 2], 1, w=w)
    a.errorbar(x, d[:, 2], yerr=d[:, 3], fmt="o", color=BLUE, capsize=3, ms=5)
    line = np.array([0, 0.55])
    a.plot(line, c + k * line, color=ORANGE, lw=1.4, zorder=0)
    for n, xi, yi in zip(d[:, 0], x, d[:, 2]):
        a.text(xi + 0.012, yi + 0.03, "%d" % n, color=INK, fontsize=9)
    a.set_xlim(0, 0.55)
    a.set_xlabel("1/L (1/nm)")
    a.set_ylabel(r"$D$ (10$^{-9}$ m$^2$/s)")
    a.set_title("(a)", fontsize=11, color=INK)
    v = md_columns("viscosity.txt")
    for i in range(1, v.shape[1]):
        b.plot(v[:, 0], v[:, i], color="#9db9d8", lw=1)
    b.plot(v[:, 0], v[:, 1:].mean(1), color=BLUE, lw=2.2)
    b.set_xlim(0, 20)
    b.set_ylim(0, 1.2)
    b.set_xlabel("Upper limit of the integral (ps)")
    b.set_ylabel("Viscosity (mPa s)")
    b.set_title("(b)", fontsize=11, color=INK)
    plain(a)
    plain(b)
    fig.tight_layout()
    fig.savefig(OUT / "md_transport.png", dpi=130)


def md_blocks():
    d = md_columns("blocks.txt")
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.7))
    for ax, column, title, unit in ((axes[0], 1, "(a) Density", "kg/m$^3$"), (axes[1], 3, "(b) Temperature", "K")):
        ax.errorbar(d[:, 0], d[:, column], yerr=d[:, column + 1], fmt="o-", color=BLUE, capsize=3, ms=5, lw=1.2)
        ax.set_xscale("log")
        ax.set_xticks([1, 10, 100], ["1", "10", "100"])
        ax.set_ylim(0, 1.25 * d[:, column].max())
        ax.set_xlabel("Length of a block (ps)")
        ax.set_ylabel("Estimated error (%s)" % unit)
        ax.set_title(title, fontsize=11, color=INK)
        plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "md_blocks.png", dpi=130)


def md_methane():
    d = md_columns("methane.txt")[2:]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.9))
    a.errorbar(d[:, 2], d[:, 5], yerr=d[:, 6], fmt="o-", color=BLUE, ms=5, lw=1.4, capsize=2)
    a.fill_between(d[:, 2], d[:, 5], color=BLUE, alpha=0.12, lw=0)
    a.set_ylabel(r"$\langle\partial U/\partial\lambda\rangle$ (kJ/mol)")
    a.set_title("(a)", fontsize=11, color=INK)
    b.plot(d[:, 2], d[:, 7] - d[0, 7], "o-", color=BLUE, ms=5, lw=1.4)
    b.set_ylabel("Free energy (kJ/mol)")
    b.set_title("(b)", fontsize=11, color=INK)
    for ax in (a, b):
        ax.axhline(0, color="#8d939c", lw=0.8, zorder=0)
        ax.set_xlabel(r"$\lambda$ of the Lennard-Jones interaction")
        plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "md_methane.png", dpi=130)


def wavelength_errors():
    states = json.loads((EXAMPLES / "orca_wavelengths" / "values.json").read_text())["states"]
    methods = ["PBE", "B3LYP", "PBE0", "M062X", "CAM-B3LYP", "wB97X-D3", "CASSCF", "NEVPT2", "ADC(2)", "EOM-CCSD"]
    fig, ax = plt.subplots(figsize=(8.8, 4.2))
    for k, (kind, c, mark, label) in enumerate((("n-pi*", BLUE, "o", "n→π*"), ("pi-pi*", ORANGE, "s", "π→π*"), ("Rydberg 3s", GREEN, "^", "Rydberg 3s"))):
        for i, m in enumerate(methods):
            e = [s["calculated_eV"][m] - s["reference_eV"] for s in states if s["type"] == kind and m in s["calculated_eV"]]
            ax.plot([i + (k - 1) * 0.23] * len(e), e, mark, color=c, ms=5.5, mec="white", mew=0.6, label=label if i == 0 else None)
    ax.axhline(0, color=INK, lw=0.9)
    ax.set_xticks(range(len(methods)), [m.replace("M062X", "M06-2X").replace("wB97X", "ωB97X") for m in methods], fontsize=8.5)
    ax.set_ylabel("Error (eV)")
    plain(ax)
    ax.legend(frameon=False, ncol=3, loc="upper left", fontsize=9.5)
    ax.set_ylim(-1.7, 1.9)
    fig.tight_layout()
    fig.savefig(OUT / "wavelength_errors.png", dpi=130)


def esca():
    """C 1s ionization energies of ethyl trifluoroacetate: picture of draw_structures.esca(), calculated lines and experiment."""
    here = EXAMPLES / "orca_xps"
    energy = lambda name: float(re.findall(r"FINAL SINGLE POINT ENERGY +(\S+)", (here / f"{name}.out").read_text(encoding="utf-8", errors="replace"))[-1])
    labels = ("CF$_3$", "C=O", "OCH$_2$", "CH$_3$")
    calc = [(energy(f"cation_{n}") - energy("neutral")) * 27.211386 for n in ("cf3", "co", "ch2", "ch3")]
    fig, (top, ax) = plt.subplots(2, 1, figsize=(6.8, 5.6), height_ratios=(1.25, 1), layout="constrained")
    top.imshow(plt.imread(OUT / "esca_molecule.png"))
    top.axis("off")
    x = np.linspace(289.5, 300.5, 1200)
    ax.plot(x, sum(np.exp(-4 * np.log(2) * ((x - e) / 0.7) ** 2) for e in calc), color=BLUE, lw=2, label="ΔSCF, PBE0")
    ax.vlines(calc, 0, 1, color=BLUE, lw=1)
    for k, (e, v) in enumerate(zip((298.93, 295.80, 293.19, 291.47), calc)):
        ax.plot([e, e], [0, 1], color=ORANGE, lw=2, ls=(0, (4, 2)), label="experiment" if k == 0 else None)
        ax.text((e + v) / 2, 1.06, labels[k], ha="center", va="bottom")
    ax.set(xlim=(300.5, 289.5), ylim=(0, 1.5), yticks=[], xlabel="C 1s ionization energy / eV")
    ax.legend(frameon=False, loc="upper center", ncols=2, fontsize=9)
    plain(ax)
    ax.spines["left"].set_visible(False)
    fig.savefig(OUT / "esca.png", dpi=150)


def marcus():
    """Free energy parabolas and the rate of Marcus theory for a reorganization energy of 1 eV."""
    fig = plt.figure(figsize=(10.2, 3.5), layout="constrained")
    grid = fig.add_gridspec(1, 4, width_ratios=(1, 1, 1, 1.5))
    x = np.linspace(-1.1, 2.1, 300)
    for k, (dg, title) in enumerate(((-0.4, "normal"), (-1.0, "no barrier"), (-1.6, "inverted"))):
        ax = fig.add_subplot(grid[k])
        ax.plot(x, x**2, color=BLUE, lw=2)
        ax.plot(x, (x - 1) ** 2 + dg, color=ORANGE, lw=2)
        cross = (1 + dg) / 2
        ax.plot(cross, cross**2, "o", color=INK, ms=6)
        ax.set(xlim=(-1.1, 2.1), ylim=(-1.75, 1.3), title=f"{title}\nΔG° = −{-dg:.1f} eV", xticks=[], xlabel="reaction coordinate")
        ax.title.set_fontsize(10.5)
        if k:
            ax.set_yticks([])
        else:
            ax.set_ylabel("free energy / eV")
        plain(ax)
    ax = fig.add_subplot(grid[3])
    drive = np.linspace(0, 2, 300)
    ax.plot(drive, -((1 - drive) ** 2) / (4 * 0.0256926 * np.log(10)), color=INK, lw=2)
    for v in (0.4, 1.0, 1.6):
        ax.plot(v, -((1 - v) ** 2) / (4 * 0.0256926 * np.log(10)), "o", color=ORANGE, ms=6)
    ax.set(xlabel="−ΔG° / eV", ylabel="log₁₀ (k / k$_{max}$)", xlim=(0, 2), ylim=(-4.5, 0.3))
    plain(ax)
    fig.savefig(OUT / "marcus.png", dpi=145)


def ring_current():
    d = np.load(EXAMPLES / "ring_current" / "current_2bohr.npz")
    bohr = 0.529177
    x = d["axis"] * bohr
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.3), sharey=True)
    for ax, name, text in zip(axes, ("benzene", "cyclobutadiene"), ("+12 nA/T", "−21 nA/T")):
        v = d[name] * 28.1794 / bohr**2
        size = np.hypot(v[..., 0], v[..., 1])
        im = ax.pcolormesh(x, x, size, cmap="Blues", vmin=0, vmax=5, shading="gouraud")
        ax.streamplot(x, x, v[..., 0], v[..., 1], color=INK, density=1.3, linewidth=np.minimum(0.25 + size / 5, 1.6), arrowsize=0.9)
        lines = (EXAMPLES / "ring_current" / f"{name}_gimic.com").read_text().splitlines()
        atoms = [(s.split()[0], *map(float, s.split()[1:3])) for s in lines if re.match("[CH] ", s)]
        for i, (e, *p) in enumerate(atoms):
            for f, *q in atoms[:i]:
                if np.hypot(p[0] - q[0], p[1] - q[1]) < (1.65 if e == f == "C" else 1.25 if e != f else 0):
                    ax.plot((p[0], q[0]), (p[1], q[1]), color=ORANGE, lw=3, zorder=5, solid_capstyle="round")
        middle = (np.array(atoms[0][1:]) + atoms[1][1:]) / 2
        end = middle / np.hypot(*middle) * 3.4
        ax.plot((0, end[0]), (0, end[1]), color=GREEN, lw=2, ls="--", zorder=6)
        ax.set_title(f"{name}, {text}", fontsize=11, color=INK)
        ax.set_aspect("equal")
        ax.set_xlim(-3.6, 3.6)
        ax.set_ylim(-3.6, 3.6)
        ax.plot(-3.25, 3.25, "o", ms=13, mfc="white", mec=BLUE, mew=1.5, zorder=7)
        ax.plot(-3.25, 3.25, "o", ms=4, color=BLUE, zorder=8)
        ax.text(-2.95, 3.25, "$B_0$", color=BLUE, fontsize=11, va="center", zorder=8, bbox={"fc": "white", "ec": "none", "pad": 1})
        ax.set_xlabel("$x$ (Å)")
    axes[0].set_ylabel("$y$ (Å)")
    fig.tight_layout()
    fig.colorbar(im, ax=axes, label="Current density (nA/T/Å$^2$)", fraction=0.025, pad=0.02)
    fig.savefig(OUT / "gimic_rings.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def isotope_ir():
    """Infrared lines of methane isotopologues from one Hessian (examples/orca_ch4_oh/ir_isotopes.txt)."""
    table = [l.split(maxsplit=1) for l in open(EXAMPLES / "orca_ch4_oh/ir_isotopes.txt", encoding="utf-8")]
    label = {"CH4": "CH$_4$", "CH3D": "CH$_3$D", "CH2D2": "CH$_2$D$_2$", "CHD3": "CHD$_3$", "CD4": "CD$_4$"}
    x = np.linspace(850, 3400, 5101)
    fig, axes = plt.subplots(5, 1, figsize=(6.4, 5.6), sharex=True, sharey=True)
    for ax, (name, text) in zip(axes, table):
        lines = np.array(re.findall(r"(\d+) \(([\d.]+)\)", text), float)
        ax.fill_between(x, sum(i / (1 + ((x - f) / 12) ** 2) for f, i in lines), color=BLUE, alpha=0.18, lw=0)
        ax.plot(x, sum(i / (1 + ((x - f) / 12) ** 2) for f, i in lines), color=BLUE, lw=1.3)
        ax.text(0.5, 0.62, label[name], transform=ax.transAxes, color=INK, fontsize=11, ha="center")
        ax.set_yticks([])
        ax.spines[["top", "right", "left"]].set_visible(False)
    axes[0].text(3176, 72, "C\u2013H stretch", ha="center", color=INK, fontsize=9.5)
    axes[0].text(2352, 72, "C\u2013D stretch", ha="center", color=INK, fontsize=9.5)
    axes[0].set_ylim(0, 70)
    axes[0].set_xlim(3400, 850)
    axes[-1].set_xlabel("Harmonic wavenumber (cm$^{-1}$)")
    fig.supylabel("Infrared absorption", fontsize=10, color=INK)
    fig.tight_layout()
    fig.savefig(OUT / "methane_isotopes_ir.png", dpi=130)


def optimization_steps():
    """Energy at each optimization step of aspirin (examples/orca_optimization/energies.txt)."""
    data = {l.split()[0]: np.array(l.split()[1:], float) for l in open(EXAMPLES / "orca_optimization/energies.txt") if l[0] != "#"}
    fig, ax = plt.subplots(figsize=(6.4, 3.7))
    for key, label, color, style in (("cart", "Cartesian coordinates", ORANGE, "-"), ("unit", "Internal, unit Hessian", GREEN, "--"), ("normal", "Internal, model Hessian", BLUE, "-")):
        e = data[key]
        e = e[:np.argmax(e < 2e-3) + 1] if (e < 2e-3).any() else e
        ax.plot(range(len(e)), e, color=color, ls=style, lw=1.8, marker="o", ms=3.5, label=label)
    ax.set_yscale("log")
    ax.set_xlim(0, 63)
    ax.set_xlabel("Optimization step")
    ax.set_ylabel("Energy above the minimum (kcal/mol)")
    ax.legend(frameon=False, fontsize=9.5)
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "optimization_steps.png", dpi=150)


def benzene_formation():
    """Enthalpy of formation of benzene by two routes (examples/orca_thermochemistry/results.txt)."""
    text = (EXAMPLES / "orca_thermochemistry/results.txt").read_text(encoding="utf-8")
    atoms, iso = ([float(v) for v in re.search(rf"^{k} +(.*)$", text, re.M)[1].split()[:7]] for k in ("atomization", "isodesmic"))
    names = ["PBE", "TPSSh", "B3LYP", "PBE0", "M06-2X", "$\\omega$B97X-D3", "CCSD(T)"]
    fig, ax = plt.subplots(figsize=(6.4, 3.5))
    y = np.arange(7)[::-1]
    ax.axvline(19.8, color=INK, lw=1, ls="--")
    ax.text(19.0, 6.55, "Experiment", color=INK, fontsize=9.5, ha="right", va="center")
    ax.hlines(y, atoms, iso, color="#c9d2de", lw=1.5, zorder=1)
    ax.scatter(atoms, y, color=ORANGE, marker="s", s=42, label="From the atoms", zorder=3)
    ax.scatter(iso, y, color=BLUE, s=48, label="Isodesmic reaction", zorder=4, edgecolor="white", lw=0.8)
    ax.set_yticks(y, names)
    ax.set_ylim(-0.6, 6.9)
    ax.set_xlabel("Enthalpy of formation of benzene (kcal/mol)")
    ax.legend(frameon=False, fontsize=9.5, loc="lower left")
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "benzene_formation.png", dpi=150)


def camphor_ecd():
    """ECD spectrum of camphor from the rotatory strengths (examples/orca_ecd_camphor/ecd.out)."""
    text = (EXAMPLES / "orca_ecd_camphor/ecd.out").read_text(encoding="utf-8", errors="replace").split("CD SPECTRUM VIA TRANSITION ELECTRIC")[1]
    ev, rot = np.array(re.findall(r"->\s+\d+-1A\s+([\d.]+)\s+[\d.]+\s+[\d.]+\s+(-?[\d.]+)", text)[:15], float).T
    nm = np.linspace(175, 340, 1651)
    sigma = 0.2  # eV, standard deviation of the Gaussians
    curve = sum(r * e * np.exp(-((1239.842 / nm - e) ** 2) / (2 * sigma**2)) for e, r in zip(ev, rot)) / (22.97 * np.sqrt(2 * np.pi) * sigma)
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.axhline(0, color="#9aa7b8", lw=0.8)
    ax.plot(nm, curve, color=BLUE, lw=2, label="(1R,4R)")
    ax.plot(nm, -curve, color=ORANGE, lw=1.6, ls="--", label="(1S,4S)")
    ax.vlines(1239.842 / ev[:2], 0, rot[:2] / 3, color=BLUE, lw=1.2)
    ax.text(284, 1.45, "n\u2192\u03c0*", color=INK, ha="center", fontsize=10.5)
    ax.set_xlim(175, 340)
    ax.set_xlabel("Wavelength (nm)")
    ax.set_ylabel("\u0394\u03b5 (M$^{-1}$ cm$^{-1}$)")
    ax.legend(frameon=False, fontsize=10, loc="upper right")
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "camphor_ecd.png", dpi=150)
    return ev, rot, nm[np.argmax(curve * (nm > 250))], max(curve[nm > 250])


def aimd_water():
    here = EXAMPLES / "orca_aimd_water"
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.9))
    d = np.loadtxt(here / "energy.txt")
    for i, c, text, xy in ((4, ORANGE, "0.5 fs, loose SCF", (0.55, 4.3)), (3, GREEN, "2 fs", (1.7, -1.3)), (2, INK, "1 fs", (1.0, -1.3)), (1, BLUE, "0.5 fs", (0.3, -1.3))):
        a.plot(d[:, 0], d[:, i], color=c, lw=1.2)
        a.text(*xy, text, color=c, fontsize=10, ha="center")
    a.set_xlim(0, 2)
    a.set_ylim(-1.7, 7)
    a.set_xlabel("Time (ps)")
    a.set_ylabel("Change of total energy (kJ/mol)")
    a.set_title("(a)", fontsize=11, color=INK)
    d = np.loadtxt(here / "spectrum.txt")
    for i, (c, text) in enumerate(((BLUE, "0.5 fs"), (INK, "1 fs"), (GREEN, "2 fs")), 1):
        k = d[:, 0] > 3500
        b.plot(d[k, 0], d[k, i] / d[k, i].max() + (3 - i) * 1.15, color=c, lw=1.3)
        b.text(3520, (3 - i) * 1.15 + 0.12, text, color=c, fontsize=10)
    for x in (3689.8, 3789.0):
        b.axvline(x, color="#999999", lw=1, ls="--", zorder=0)
    b.set_xlim(3500, 4280)
    b.set_yticks([])
    b.set_xlabel("Wavenumber (cm$^{-1}$)")
    b.set_ylabel("Intensity")
    b.set_title("(b)", fontsize=11, color=INK)
    plain(a)
    plain(b)
    fig.tight_layout()
    fig.savefig(OUT / "aimd_water.png", dpi=130)


def aimd_silicon():
    here = EXAMPLES / "qe_aimd_silicon"
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.7))
    d = np.loadtxt(here / "rdf.txt")
    a.plot(d[:, 0], d[:, 1], color=BLUE, lw=1.4)
    a.plot(d[:, 0], d[:, 2], color=ORANGE, lw=1.8)
    a.axhline(1, color="#999999", lw=0.8, ls="--", zorder=0)
    a.text(2.5, 7.4, "Crystal, 300 K", color=BLUE, fontsize=10)
    a.text(2.62, 1.75, "Liquid, 1800 K", color=ORANGE, fontsize=10)
    a.set_xlim(1.5, 5.2)
    a.set_ylim(0, 9)
    a.set_xlabel("Distance (\u00c5)")
    a.set_ylabel("g(r)")
    d = np.loadtxt(here / "msd.txt")
    b.plot(d[:, 0], d[:, 1], color=BLUE, lw=1.8)
    b.plot(d[:, 0], d[:, 2], color=ORANGE, lw=1.8)
    b.text(0.34, 0.45, "Crystal", color=BLUE, fontsize=10, va="bottom")
    b.text(0.55, 10.2, "Liquid", color=ORANGE, fontsize=10, ha="right")
    b.set_xlim(0, 1)
    b.set_ylim(0, 16)
    b.set_xlabel("Time (ps)")
    b.set_ylabel("Mean square displacement (\u00c5$^2$)")
    for ax, t in ((a, "(a)"), (b, "(b)")):
        ax.set_title(t, fontsize=11, color=INK)
        plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "aimd_silicon.png", dpi=130)


def nmr_errors():
    text = (EXAMPLES / "orca_spectra" / "values.txt").read_text().split("linear_fit")[0]
    rows = [line.split() for line in text.splitlines()[2:] if line.strip()]
    measured = np.array([float(r[1]) for r in rows])
    calculated = np.array([float(r[6]) for r in rows])
    chlorine = np.array(["chloro" in r[0] for r in rows])
    line = np.polyfit(calculated[~chlorine], measured[~chlorine], 1)
    fig, ax = plt.subplots(figsize=(6.6, 3.9))
    ax.axhline(0, color=INK, lw=0.9)
    ax.plot(measured, calculated - measured, "o", color=ORANGE, ms=6.5, mec="white", label="Referenced to TMS")
    ax.plot(measured, np.polyval(line, calculated) - measured, "s", color=BLUE, ms=6, mec="white", label="Corrected with a straight line")
    for x, y, s in ((53.52, 14.96, "CH$_2$Cl$_2$"), (77.36, 26.21, "CHCl$_3$")):
        ax.text(x + 4, y, s, color=INK, fontsize=9.5, va="center")
    ax.set_xlabel("Measured chemical shift (ppm)")
    ax.set_ylabel("Error (ppm)")
    ax.set_ylim(-5, 31)
    plain(ax)
    ax.legend(frameon=False, fontsize=9.5, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / "nmr_errors.png", dpi=130)


def karplus():
    text = (EXAMPLES / "orca_spectra" / "values.txt").read_text()
    points = [(int(a), float(j)) for a, j in re.findall(r"(?m)^J +(\d+) +(\S+)", text)]
    a, b, c = map(float, re.search(r"karplus_fit (\S+) (\S+) (\S+)", text).groups())
    x = np.linspace(0, 180, 181)
    cos = np.cos(np.radians(x))
    fig, ax = plt.subplots(figsize=(6, 3.8))
    ax.plot(x, a * cos**2 + b * cos + c, color=BLUE, lw=1.8)
    ax.plot(*zip(*points), "o", color=ORANGE, ms=6.5, mec="white")
    ax.set_xticks(range(0, 181, 30))
    ax.set_ylim(0, 20)
    ax.set_xlabel("Dihedral angle H–C–C–H (degrees)")
    ax.set_ylabel(r"$^3J_{\mathrm{HH}}$ (Hz)")
    plain(ax)
    fig.tight_layout()
    fig.savefig(OUT / "karplus.png", dpi=130)


DYES = {
    "stilbene": ("trans-Stilbene", "c1ccccc1/C=C/c1ccccc1"),
    "azobenzene": ("Azobenzene", "c1ccccc1/N=N/c1ccccc1"),
    "anthracene": ("Anthracene", "c1ccc2cc3ccccc3cc2c1"),
    "perylene": ("Perylene", "c1cc2cccc3c4cccc5cccc(c(c1)c23)c45"),
    "coumarin1": ("Coumarin 1", "CCN(CC)c1ccc2c(C)cc(=O)oc2c1"),
    "dans": ("DANS", "CN(C)c1ccc(/C=C/c2ccc([N+](=O)[O-])cc2)cc1"),
    "nilered": ("Nile red", "CCN(CC)c1ccc2nc3c4ccccc4c(=O)cc-3oc2c1"),
    "crystalviolet": ("Crystal violet", "CN(C)c1ccc(cc1)C(=C1C=CC(=[N+](C)C)C=C1)c1ccc(cc1)N(C)C"),
    "carotene": ("β-Carotene", r"CC1=C(C(CCC1)(C)C)/C=C/C(=C/C=C/C(=C/C=C/C=C(/C=C/C=C(/C=C/C2=C(CCCC2(C)C)C)\C)\C)/C)/C"),
}


def dye_structures():
    import io

    from PIL import Image
    from rdkit import Chem
    from rdkit.Chem import rdDepictor
    from rdkit.Chem.Draw import rdMolDraw2D

    rdDepictor.SetPreferCoordGen(True)
    rows = (("stilbene", "azobenzene", "anthracene", "perylene"), ("coumarin1", "dans", "nilered"), ("crystalviolet", "carotene"))
    width, label = 1480, 46
    images = {}
    for n, (_, smiles) in DYES.items():
        mol = Chem.MolFromSmiles(smiles)
        rdDepictor.Compute2DCoords(mol)
        rdDepictor.StraightenDepiction(mol)
        d = rdMolDraw2D.MolDraw2DCairo(-1, -1)
        o = d.drawOptions()
        o.useBWAtomPalette()
        o.scalingFactor, o.bondLineWidth, o.fixedFontSize, o.padding, o.rotate = 29, 2.4, 25, 0.02, -30 if n == "dans" else 0
        d.DrawMolecule(rdMolDraw2D.PrepareMolForDrawing(mol))
        d.FinishDrawing()
        images[n] = Image.open(io.BytesIO(d.GetDrawingText())).convert("RGB")
    heights = [max(images[n].height for n in r) for r in rows]
    total = sum(heights) + len(rows) * label + (len(rows) - 1) * 24
    fig = plt.figure(figsize=(width / 200, total / 200), dpi=200)
    y = 0
    for r, h in zip(rows, heights):
        gap = (width - sum(images[n].width for n in r)) / (len(r) + 1)
        x = gap
        for n in r:
            im = images[n]
            fig.figimage(np.asarray(im), x, total - y - (h + im.height) / 2)
            fig.text((x + im.width / 2) / width, 1 - (y + h + label / 2) / total, DYES[n][0], ha="center", va="center", fontsize=8.5, color=INK)
            x += im.width + gap
        y += h + label + 24
    fig.savefig(OUT / "dye_structures.png", dpi=200, facecolor="white")


def dye_wavelengths():
    dyes = json.loads((EXAMPLES / "orca_wavelengths" / "values.json").read_text())["dyes"]
    names = {n: v[0] for n, v in DYES.items()}
    style = (("PBE", ORANGE, "o"), ("B3LYP", "#e0a030", "s"), ("PBE0", GREEN, "D"), ("M062X", "#8a5fb0", "v"), ("CAM-B3LYP", "#5fa3dd", "^"), ("wB97X-D3", BLUE, "h"))
    order = sorted(names, key=lambda n: dyes[n]["measured_nm"])
    fig, ax = plt.subplots(figsize=(7.2, 5.9))
    for y, n in enumerate(order):
        ax.axhline(y, color="#d5dbe3", lw=0.8, zorder=0)
        ax.plot([dyes[n]["measured_nm"]] * 2, [y - 0.32, y + 0.32], color=INK, lw=2.6, solid_capstyle="butt", label="Measured" if y == 0 else None)
        for m, c, mark in style:
            ax.plot(dyes[n]["calculated_nm"][m], y, mark, color=c, ms=8, mec="white", mew=0.8, label=m.replace("M062X", "M06-2X").replace("wB97X", "ωB97X") if y == 0 else None)
    ax.set_yticks(range(len(order)), [names[n] for n in order])
    ax.set_ylim(len(order) - 0.5, -0.5)
    ax.set_xlabel("Wavelength (nm)")
    plain(ax)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.legend(*ax.get_legend_handles_labels(), frameon=False, ncol=4, loc="upper center", fontsize=9.5)
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    fig.savefig(OUT / "dye_wavelengths.png", dpi=130)


def ubiquitin():
    folder = EXAMPLES / "gromacs_ubiquitin"
    rmsd, rmsf = np.loadtxt(folder / "rmsd.txt"), np.loadtxt(folder / "rmsf.txt")
    fig, (left, right) = plt.subplots(1, 2, figsize=(9.6, 3.7), width_ratios=(1, 1.15))
    for i in range(3):
        left.plot(rmsd[:, 0], rmsd[:, 1 + i], color=ORANGE, lw=0.8, alpha=0.75, label="Residues 1–76" if i == 0 else None)
        left.plot(rmsd[:, 0], rmsd[:, 4 + i], color=BLUE, lw=0.8, alpha=0.75, label="Residues 1–70" if i == 0 else None)
    left.set_xlabel("Time (ns)")
    left.set_ylabel("RMSD (Å)")
    left.set_xlim(0, 50)
    left.set_ylim(0, 4)
    core = rmsf[:70]
    right.fill_between(core[:, 0], core[:, 5:].min(axis=1), core[:, 5:].max(axis=1), color=BLUE, alpha=0.25, lw=0)
    right.plot(core[:, 0], core[:, 5:].mean(axis=1), color=BLUE, lw=1.6, label="MD")
    right.plot(core[:, 0], np.sqrt(3 * core[:, 1] / (8 * np.pi**2)), color=INK, lw=1.4, ls="--", label="From B factors")
    right.set_xlabel("Residue")
    right.set_ylabel("Fluctuation (Å)")
    right.set_xlim(1, 70)
    right.set_ylim(0, 2)
    for ax, name in ((left, "(a)"), (right, "(b)")):
        ax.set_title(name, loc="left", fontsize=10.5, color=INK)
        plain(ax)
        for line in ax.legend(frameon=False, fontsize=9.5, loc="upper right", ncol=2).get_lines():
            line.set(lw=2, alpha=1)
    fig.tight_layout()
    fig.savefig(OUT / "ubiquitin.png", dpi=130)


def d_orbitals():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.5), sharey=True)
    for ax, name, gap, t2g, eg in ((axes[0], "High spin, S = 2", 1.0, (2, 1, 1), (1, 1)), (axes[1], "Low spin, S = 0", 2.1, (2, 2, 2), (0, 0))):
        low, high = -0.4 * gap, 0.6 * gap
        for level, xs, filling in ((low, (0, 1, 2), t2g), (high, (0.5, 1.5), eg)):
            for x, n in zip(xs, filling):
                ax.plot([x - 0.36, x + 0.36], [level] * 2, color=INK, lw=2.2, solid_capstyle="butt")
                for k in range(n):
                    dx = (-0.11, 0.11)[k] if n == 2 else 0
                    tip, tail = (level + 0.25, level - 0.25) if k == 0 else (level - 0.25, level + 0.25)
                    ax.annotate("", (x + dx, tip), (x + dx, tail), arrowprops={"arrowstyle": "->", "color": BLUE if k == 0 else ORANGE, "lw": 1.7, "shrinkA": 0, "shrinkB": 0})
        ax.text(2.55, low, "$t_{2g}$", va="center", fontsize=12, color=INK)
        ax.text(2.55, high, "$e_g$", va="center", fontsize=12, color=INK)
        ax.annotate("", (-0.68, high), (-0.68, low), arrowprops={"arrowstyle": "<->", "color": INK, "lw": 1, "shrinkA": 0, "shrinkB": 0})
        ax.text(-0.8, (low + high) / 2, "$\\Delta_o$", ha="right", va="center", fontsize=12, color=INK)
        ax.set_title(name, fontsize=11, color=INK)
        ax.set_xlim(-1.35, 3.1)
        ax.set_ylim(-1.3, 1.75)
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(OUT / "d_orbitals.png", dpi=130)


METAL_NAMES = {"M06L": "M06-L", "M062X": "M06-2X", "r2SCAN": "r²SCAN", "wB97X-V": "ωB97X-V"}


def metal_spin():
    gaps = json.loads((EXAMPLES / "orca_metal" / "values.json").read_text())["spin_gap_kcal"]
    order = ["TPSS", "PBE", "BP86", "r2SCAN", "M06L", "TPSSh", "B3LYP", "PBE0", "wB97X-V", "M062X", "HF"]
    share = {"TPSSh": "10%", "B3LYP": "20%", "PBE0": "25%", "wB97X-V": "17–100%", "M062X": "54%", "HF": "100%"}
    fig, ax = plt.subplots(figsize=(7.2, 4.9))
    ax.axvspan(0, 100, color=BLUE, alpha=0.05, lw=0)
    ax.axvline(0, color=INK, lw=1)
    for key, name, color, mark in (("coam", "[Co(NH$_3$)$_6$]$^{3+}$", GREEN, "s"), ("feam", "[Fe(NH$_3$)$_6$]$^{2+}$", ORANGE, "o"), ("feaq", "[Fe(H$_2$O)$_6$]$^{2+}$", BLUE, "D")):
        ax.plot([gaps[key][m] for m in order], range(len(order)), mark, color=color, ms=8, mec="white", mew=0.8, label=name)
    for y, m in enumerate(order):
        ax.axhline(y, color="#d5dbe3", lw=0.8, zorder=0)
    ax.set_yticks(range(len(order)), [METAL_NAMES.get(m, m) + "  " + share.get(m, "0%") for m in order])
    ax.set_ylim(len(order) - 0.5, -1.1)
    ax.set_xlim(-60, 100)
    ax.text(-3, -0.75, "low spin is stable", ha="right", va="center", fontsize=9.5, color=INK)
    ax.text(3, -0.75, "high spin is stable", ha="left", va="center", fontsize=9.5, color=INK)
    ax.set_xlabel("E(low spin) − E(high spin) (kcal/mol)")
    plain(ax)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.legend(*ax.get_legend_handles_labels(), frameon=False, ncol=3, loc="upper center", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(OUT / "metal_spin.png", dpi=130)


if __name__ == "__main__":
    scales()
    ladder()
    jacob()
    sto_gto()
    bond()
    method_basis()
    rotation()
    irc()
    bands()
    rdf()
    chain()
    convergence()
    copper()
    phonon()
    enhancement()
    fractional()
    dissociation()
    franck_condon()
    charge_transfer()
    triplet_energies()
    triplet_h2()
    surface()
    sn2_path()
    entropy()
    mp_series()
    n2_dissociation()
    methane_dimer()
    counterpoise()
    permittivity()
    ml_water_dimer()
    ml_ethane()
    ml_learning_curve()
    md_timestep()
    md_transport()
    md_blocks()
    md_methane()
    wavelength_errors()
    ring_current()
    isotope_ir()
    optimization_steps()
    benzene_formation()
    camphor_ecd()
    range_separation()
    nbo_formamide()
    aimd_water()
    aimd_silicon()
    nmr_errors()
    karplus()
    dye_structures()
    dye_wavelengths()
    d_orbitals()
    metal_spin()
    esca()
    marcus()
    ubiquitin()
