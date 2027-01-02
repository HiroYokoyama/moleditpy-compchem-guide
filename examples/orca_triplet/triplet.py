"""Triplet energies (eV) from the ORCA outputs in this folder: python triplet.py > results.txt"""
import re
from pathlib import Path

HERE, EV = Path(__file__).parent, 27.211386


def read(name, pattern):
    return float(re.findall(pattern, (HERE / f"{name}.out").read_text(encoding="utf-8", errors="replace"))[-1]) * EV


def energy(name):
    return read(name, r"FINAL SINGLE POINT ENERGY\s+(\S+)")


def zpe(name):
    return read(name, r"Zero point energy\s+\.+\s+(\S+)")


print(f"{'':24s}{'vertical':>10s}{'adiabatic':>10s}{'0-0':>10s}{'emission':>10s}{'ZPE diff':>10s}")
for m in ("ch2o", "c2h4", "naphthalene"):
    dz = zpe(f"{m}_t1") - zpe(f"{m}_s0")
    s0, t1 = energy(f"{m}_s0"), energy(f"{m}_t1")
    # the twisted ethylene needs a broken-symmetry singlet
    low = energy("c2h4_bs_at_t1" if m == "c2h4" else f"{m}_s0_at_t1")
    print(f"{m + ' PBE0-D3(BJ)':24s}" + "".join(f"{v:10.2f}" for v in (energy(f"{m}_t1_at_s0") - s0, t1 - s0, t1 - s0 + dz, t1 - low, dz)))
    if m != "naphthalene":
        cc = {(a, b): energy(f"{m}_{a}_at_{b}_cc") for a in ("s0", "t1") for b in ("s0", "t1")}
        ad = cc["t1", "t1"] - cc["s0", "s0"]
        last = f"{cc['t1', 't1'] - cc['s0', 't1']:10.2f}" if m == "ch2o" else f"{'-':>10s}"
        print(f"{m + ' CCSD(T)':24s}{cc['t1', 's0'] - cc['s0', 's0']:10.2f}{ad:10.2f}{ad + dz:10.2f}{last}")
