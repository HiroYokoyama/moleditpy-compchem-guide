"""Compare MACE-OFF23 with the DFT it was trained on: snapshots of ethanol, and ethane with a
stretched C-C bond.

    python compare_dft.py write    # one ORCA input per structure
    (run ORCA on every *.inp)
    python compare_dft.py read     # needs the .engrad files of ORCA
"""
import re
import sys
from pathlib import Path

import numpy as np
from ase.build import molecule
from ase.io import read, write
from ase.optimize import BFGS
from ase.units import Bohr, Hartree, kcal, mol
from mace.calculators import mace_off

DISTANCES = [1.7, 1.9, 2.1]
calc = mace_off(model="medium", device="cuda", default_dtype="float64")


def orca_input(name, atoms):
    write(f"{name}.xyz", atoms, format="xyz")
    Path(f"{name}.inp").write_text(
        f"! wB97M-D3BJ def2-TZVPPD TightSCF EnGrad\n* xyzfile 0 1 {name}.xyz\n"
    )


def write_inputs():
    for i, atoms in enumerate(read("snapshots.xyz", ":")):
        orca_input(f"snapshot_{i}", atoms)
    ethane = molecule("C2H6")
    ethane.calc = calc
    BFGS(ethane, logfile=None).run(fmax=0.005)
    z = ethane.positions[:, 2]
    side = np.sign(z - z.mean())
    d0 = ethane.get_distance(0, 1)
    for d in [d0] + DISTANCES:
        atoms = ethane.copy()
        atoms.positions[:, 2] += side * (d - d0) / 2
        orca_input(f"ethane_{d:.2f}", atoms)


def compare(names):
    rows = []
    for name in names:
        atoms = read(f"{name}.xyz")
        atoms.calc = calc
        text = Path(f"{name}.engrad").read_text()
        v = [float(x) for x in re.findall(r"^\s*(-?\d+\.\d{6,})\s*$", text, re.M)]
        forces = -np.array(v[1 : 1 + 3 * len(atoms)]).reshape(-1, 3) * Hartree / Bohr
        error = np.sqrt(np.mean((atoms.get_forces() - forces) ** 2))
        rows.append((atoms.get_potential_energy(), v[0] * Hartree, error))
    ml, dft, error = np.array(rows).T
    return ml / (kcal / mol), dft / (kcal / mol), error


def read_results():
    names = sorted(p.stem for p in Path(".").glob("snapshot_*.engrad"))
    ml, dft, error = compare(names)
    diff = (ml - ml.mean()) - (dft - dft.mean())
    print(f"snapshots: energy {np.sqrt(np.mean(diff**2)):.3f} kcal/mol, "
          f"force {np.sqrt(np.mean(error**2)):.4f} eV/A")
    names = sorted(p.stem for p in Path(".").glob("ethane_*.engrad"))
    ml, dft, error = compare(names)
    for name, a, b in zip(names, ml - ml[0], dft - dft[0]):
        print(f"{name}: MACE {a:.1f}, DFT {b:.1f} kcal/mol")


if __name__ == "__main__":
    write_inputs() if sys.argv[1] == "write" else read_results()
