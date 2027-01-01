"""Free energies of the SN2 reaction from the ORCA outputs in this folder, part by part.

    python thermochemistry.py

Ideal gas, rigid rotor and harmonic oscillators at 298.15 K and 1 atm, in kcal/mol.
The entropy of the vibrations is calculated in three ways: quasi-RRHO, harmonic, and
with all frequencies below 100 cm-1 raised to 100 cm-1.
"""

import re
from math import exp, expm1, log, log1p, pi, sqrt
from pathlib import Path

H, K, C, N_A = 6.62607015e-34, 1.380649e-23, 2.99792458e10, 6.02214076e23  # c in cm/s
AMU, HARTREE, T = 1.66053906660e-27, 627.5094740631, 298.15
RT = K * N_A / 4184 * T
# file, symmetry number. ORCA finds 1 for the complex and 6 for the transition state.
SPECIES = {"Cl-": ("cl", 1), "CH3Cl": ("ch3cl", 3), "complex": ("sn2_complex", 3), "transition state": ("sn2_ts", 3)}


def harmonic(v):
    u = H * C * v / (K * T)
    return u / expm1(u) - log1p(-exp(-u))


def quasi_rrho(v):
    mu, b_av = H / (8 * pi**2 * C * v), 1e-44
    mu = mu * b_av / (mu + b_av)
    rotor = 0.5 + log(sqrt(8 * pi**3 * mu * K * T / H**2))
    w = 1 / (1 + (100 / v) ** 4)
    return w * harmonic(v) + (1 - w) * rotor


METHODS = {"quasi-RRHO": quasi_rrho, "harmonic": harmonic, "raised to 100 cm-1": lambda v: harmonic(max(v, 100))}


def parts(name, sigma, vibration):
    """The terms of G: energies as they are, entropies as -TS."""
    text = Path(__file__).with_name(name + ".out").read_text()
    energy = float(re.findall(r"FINAL SINGLE POINT ENERGY\s+(\S+)", text)[-1]) * HARTREE
    mass = re.findall(r"Total Mass\s+\.*\s*(\S+)", text)
    mass = float(mass[-1]) if mass else 35.453  # the output of the atom has no mass
    q = (2 * pi * mass * AMU * K * T / H**2) ** 1.5 * K * T / 101325
    g = {"E": energy, "ZPE": 0, "H vibration": 0, "H translation, pV": 2.5 * RT, "H rotation": 0, "-TS translation": -RT * (log(q) + 2.5), "-TS rotation": 0, "-TS vibration": 0}
    if "VIBRATIONAL FREQUENCIES" in text:
        b = [float(x) * C * H for x in re.findall(r"Rotational constants in cm-1:\s+(\S+)\s+(\S+)\s+(\S+)", text)[-1]]
        q = sqrt(pi) / sigma * sqrt((K * T) ** 3 / (b[0] * b[1] * b[2]))
        g["H rotation"], g["-TS rotation"] = 1.5 * RT, -RT * (log(q) + 1.5)
        block = text[text.rindex("VIBRATIONAL FREQUENCIES") :]
        for v in map(float, re.findall(r"^\s*\d+:\s+(-?\d+\.\d+) cm\*\*-1", block, re.M)):
            if v > 1:  # not translation, rotation or the imaginary frequency
                u = H * C * v / (K * T)
                g["ZPE"] += RT * u / 2
                g["H vibration"] += RT * u / expm1(u)
                g["-TS vibration"] -= RT * vibration(v)
    return g


for method, vibration in METHODS.items():
    g = {k: parts(*v, vibration) for k, v in SPECIES.items()}
    print(f"\n{method}, relative to Cl- + CH3Cl{'':10}complex   transition state")
    change = [{k: g[s][k] - g["Cl-"][k] - g["CH3Cl"][k] for k in g[s]} for s in ("complex", "transition state")]
    rows = {k: [d[k] for d in change] for k in change[0]}
    rows["G (1 atm)"] = [sum(d.values()) for d in change]
    rows["G (1 mol/L)"] = [x - RT * log(K * N_A * T / 101.325) for x in rows["G (1 atm)"]]
    for k, (x, y) in rows.items():
        print(f"  {k:20}{x:10.2f}{y:10.2f}")
