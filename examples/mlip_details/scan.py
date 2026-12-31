"""Dimer of water and stretched ethane: energies of the models, and ORCA inputs for the DFT they were trained on."""
import sys
from pathlib import Path

import numpy as np
from ase.build import molecule
from ase.io import write
from ase.optimize import BFGS
from ase.units import kcal, mol
from mace.calculators import MACECalculator

MODELS = sys.argv[1]
OO = [2.5, 2.7, 2.9, 3.1, 3.3, 3.6, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 8.0]
CC = [1.30, 1.40, 1.52, 1.60, 1.70, 1.80, 1.90, 2.00, 2.10, 2.20]


def load(name):
    c = MACECalculator(model_paths=f"{MODELS}/{name}.model", device="cuda", default_dtype="float64")
    m = c.models[0]
    print("model", name, "r_max", float(m.r_max), "layers", int(m.num_interactions), "parameters", sum(p.numel() for p in m.parameters()))
    return c


calcs = {k: load(f"MACE-OFF23_{k}") for k in ("small", "medium", "large")}
try:
    calcs["polar"] = load("MACE-POLAR-1-M")
except Exception as e:
    print("polar not loaded:", repr(e)[:300])


def energy(atoms, calc):
    a = atoms.copy()
    a.info.update(charge=0, spin=1)
    a.calc = calc
    return a.get_potential_energy() / (kcal / mol)


def orca(name, atoms):
    write(name + ".xyz", atoms, format="xyz")
    Path(name + ".inp").write_text(f"! wB97M-D3BJ def2-TZVPPD TightSCF\n* xyzfile 0 1 {name}.xyz\n")


dimer = molecule("H2O")
other = molecule("H2O")
other.rotate(120, "x")
other.translate((0, 2.9, 0))
dimer += other
dimer.calc = calcs["medium"]
BFGS(dimer, logfile=None).run(fmax=0.005, steps=500)
r = dimer.positions[3] - dimer.positions[0]
d0 = np.linalg.norm(r)
print("O-O distance of the optimized dimer %.3f" % d0)
frag = {"water_a": dimer[:3], "water_b": dimer[3:]}
for n, a in frag.items():
    orca(n, a)
rows = []
for d in OO:
    a = dimer.copy()
    a.positions[3:] += r / d0 * (d - d0)
    orca(f"dimer_{d:.1f}", a)
    near = a.get_all_distances()[:3, 3:].min()
    rows.append((d, near, {k: energy(a, c) - sum(energy(f, c) for f in frag.values()) for k, c in calcs.items()}))
for d, near, e in rows:
    print("dimer %.1f nearest %.2f " % (d, near) + " ".join("%s %.4f" % x for x in e.items()))

ethane = molecule("C2H6")
ethane.calc = calcs["medium"]
BFGS(ethane, logfile=None).run(fmax=0.005)
z = ethane.positions[:, 2]
side = np.sign(z - z.mean())
c0 = ethane.get_distance(0, 1)
print("C-C distance %.3f" % c0)
for d in CC:
    a = ethane.copy()
    a.positions[:, 2] += side * (d - c0) / 2
    orca(f"ethane_{d:.2f}", a)
    print("ethane %.2f " % d + " ".join("%s %.4f" % (k, energy(a, c)) for k, c in calcs.items()))
