import re
import numpy as np
from ase.io import read
out = {}
for name in ("dense", "pool", "test"):
    fr = read(name + ".xyz", ":")
    E, F = [], []
    for i in range(len(fr)):
        v = [float(x) for x in re.findall(r"^\s*(-?\d+\.\d{6,})\s*$", open(f"lab/{name}_{i:03d}.engrad").read(), re.M)]
        E.append(v[0] * 27.211386); F.append(-np.array(v[1:28]).reshape(9, 3) * 27.211386 / 0.52917721)
    out.update({name + "_R": np.array([a.positions for a in fr]), name + "_E": np.array(E), name + "_F": np.array(F)})
out["Z"] = fr[0].numbers
np.savez_compressed("ethanol_pbe.npz", **{k: v.astype(np.float64) for k, v in out.items()})
print({k: v.shape for k, v in out.items()})
