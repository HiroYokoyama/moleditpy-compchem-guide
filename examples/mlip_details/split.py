"""Structures from the MD runs of xtb, and ORCA inputs for their energies and forces."""
from pathlib import Path

from ase.io import read, write

# dense: 200 structures 5 fs apart; pool: 400 structures 50 fs apart; test: 150 from two other runs
sets = {
    "dense": read("md_dense/xtb.trj", ":", format="xyz")[-200:],
    "pool": read("md_pool/xtb.trj", ":", format="xyz")[-400:],
    "test": read("md_test1/xtb.trj", ":", format="xyz")[-75:] + read("md_test2/xtb.trj", ":", format="xyz")[-75:],
}
for name, frames in sets.items():
    print(name, len(frames), "O-H %.3f %.3f" % (frames[0].get_distance(1, 2) if len(frames[0]) else 0, frames[-1].positions[0][0]))
    write(name + ".xyz", frames, format="extxyz")
    for i, a in enumerate(frames):
        Path(f"lab/{name}_{i:03d}.inp").write_text("! PBE def2-SVP TightSCF EnGrad\n* xyz 0 1\n" + "".join("%s %.8f %.8f %.8f\n" % (s, *p) for s, p in zip(a.symbols, a.positions)) + "*\n")
