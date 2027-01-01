"""Bond dissociation enthalpies and the enthalpy of formation of benzene from the ORCA outputs in this folder."""
import re
from pathlib import Path

HARTREE, RT = 627.509474, 0.5924847  # kcal/mol; RT at 298.15 K
METHODS = "PBE TPSSh B3LYP PBE0 M062X wB97X-D3 CCSDT".split()
# experimental enthalpies of formation at 298.15 K (kJ/mol), NIST Chemistry WebBook; butadiene from ATcT 1.220
EXP = dict(H=218.00, C=716.68, O=249.18, ch3=147.0, c2h5=119.0, oh=38.99, h2=0.0, ch4=-74.6, c2h6=-84.0, c2h4=52.4, c6h6=82.9, c4h6=111.15, h2o=-241.83, ch3oh=-201.49)
BONDS = {"CH3-H": ("ch4", ("ch3", "H")), "C2H5-H": ("c2h6", ("c2h5", "H")), "CH3-CH3": ("c2h6", ("ch3", "ch3")), "HO-H": ("h2o", ("oh", "H")), "CH3-OH": ("ch3oh", ("ch3", "oh")), "H-H": ("h2", ("H", "H"))}


def energy(name):
    path = Path(__file__).with_name(name + ".out")
    found = re.findall(r"FINAL SINGLE POINT ENERGY\s+(-?[\d.]+)", path.read_text(encoding="utf-8", errors="replace")) if path.exists() else []
    return float(found[-1]) * HARTREE if found else float("nan")


def correction(mol):
    """H(298.15 K) - E from the frequency calculation"""
    if len(mol) == 1:
        return 2.5 * RT
    text = Path(__file__).with_name(mol + "_freq.out").read_text(encoding="utf-8", errors="replace")
    return float(re.findall(r"Total Enthalpy\s+\.\.\.\s+(-?[\d.]+)", text)[-1]) * HARTREE - energy(mol + "_freq")


def enthalpy(mol, method):
    return energy(f"{mol}_{method}") + correction(mol)


def row(name, values, last=None):
    print(f"{name:12s}" + "".join(f"{v:10.1f}" if v == v else " " * 9 + "-" for v in values) + (f"{last:10.1f}" if last is not None else ""))


if __name__ == "__main__":
    print("Bond dissociation enthalpy, 298.15 K (kcal/mol)\n" + " " * 12 + "".join(f"{m:>10s}" for m in [*METHODS, "exp"]))
    error = {m: [] for m in METHODS}
    for name, (mol, parts) in BONDS.items():
        exp = (sum(EXP[p] for p in parts) - EXP[mol]) / 4.184
        values = [sum(enthalpy(p, m) for p in parts) - enthalpy(mol, m) for m in METHODS]
        for m, v in zip(METHODS, values):
            error[m].append(abs(v - exp))
        row(name, values, exp)
    row("mean |error|", [sum(e) / len(e) for e in error.values()])
    print("\nEnthalpy of formation of benzene, 298.15 K (kcal/mol)")
    atoms = [(6 * EXP["C"] + 6 * EXP["H"]) / 4.184 - (6 * enthalpy("C", m) + 6 * enthalpy("H", m) - enthalpy("c6h6", m)) for m in METHODS]
    iso = [(3 * EXP["c2h6"] + 3 * EXP["c2h4"] - 6 * EXP["ch4"]) / 4.184 - (3 * enthalpy("c2h6", m) + 3 * enthalpy("c2h4", m) - 6 * enthalpy("ch4", m) - enthalpy("c6h6", m)) for m in METHODS]
    row("atomization", atoms, EXP["c6h6"] / 4.184)
    row("isodesmic", iso, EXP["c6h6"] / 4.184)
    homo = [(3 * EXP["c4h6"] - 3 * EXP["c2h4"]) / 4.184 + enthalpy("c6h6", m) + 3 * enthalpy("c2h4", m) - 3 * enthalpy("c4h6", m) for m in METHODS]
    row("homodesmotic", homo, EXP["c6h6"] / 4.184)
    print("\n3 C4H6 -> C6H6 + 3 C2H4, enthalpy (kcal/mol)")
    row("", [enthalpy("c6h6", m) + 3 * enthalpy("c2h4", m) - 3 * enthalpy("c4h6", m) for m in METHODS], (EXP["c6h6"] + 3 * EXP["c2h4"] - 3 * EXP["c4h6"]) / 4.184)
    print("\nCH4 -> CH3 + H with CCSD(T) (kcal/mol)")
    e = energy("ch3_CCSDT") + energy("H_CCSDT") - energy("ch4_CCSDT")
    zpe = [float(re.findall(r"Zero point energy\s+\.\.\.\s+([\d.]+)", Path(__file__).with_name(m + "_freq.out").read_text(encoding="utf-8", errors="replace"))[-1]) * HARTREE for m in ("ch4", "ch3")]
    total = enthalpy("ch3", "CCSDT") + enthalpy("H", "CCSDT") - enthalpy("ch4", "CCSDT")
    print(f"electronic {e:.2f}  zero-point {zpe[1] - zpe[0]:.2f}  thermal {total - e - zpe[1] + zpe[0]:.2f}  enthalpy {total:.2f}")
