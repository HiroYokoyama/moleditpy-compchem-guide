"""Infrared lines of CH4, CH3D, CH2D2, CHD3 and CD4 from one Hessian and its dipole derivatives (ch4.hess). Run in this folder."""
import numpy as np
import thermo as t

el, m, X, H = t.read("ch4.hess")
block = open("ch4.hess").read().split("$dipole_derivatives\n")[1].split("\n")
D = np.array([[float(v) for v in l.split()] for l in block[1 : int(block[0]) + 1]])  # a.u.

def lines(mass):
    """Frequencies (cm-1) and intensities (km/mol); the intensity of a mode is the square of its dipole derivative."""
    mass = np.array(mass); n = len(mass); s = np.sqrt(np.repeat(mass, 3)); Y = X - (mass[:, None] * X).sum(0) / mass.sum()
    T = []
    for a in range(3):
        v = np.zeros((n, 3)); v[:, a] = 1; T.append(v.ravel() * s)
        e = np.zeros(3); e[a] = 1; T.append(np.cross(e, Y).ravel() * s)
    u = np.linalg.svd(np.array(T).T, full_matrices=False)[0]; P = np.eye(3 * n) - u @ u.T
    w, L = np.linalg.eigh(P @ (H / np.outer(s, s)) @ P)
    keep = np.sort(np.argsort(abs(w))[6:])
    f = np.sqrt(w[keep] * t.Eh / t.bohr**2 / t.amu) / (2 * np.pi * t.c)
    dmu = D.T @ (L[:, keep] / s[:, None])  # e / sqrt(u)
    return f, 974.88 * (dmu**2).sum(0)  # 1 e2/u = 974.88 km/mol

MASS = {"CH4": 0, "CH3D": 1, "CH2D2": 2, "CHD3": 3, "CD4": 4}
if __name__ == "__main__":
    for name, k in MASS.items():
        f, i = lines([12.0] + [2.01410] * k + [1.00783] * (4 - k))
        print(f"{name:6s}", "  ".join(f"{a:.0f} ({b:.1f})" for a, b in zip(f, i)))
