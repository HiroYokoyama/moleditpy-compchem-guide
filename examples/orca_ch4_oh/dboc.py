"""Diagonal Born-Oppenheimer correction from the overlap of SCF wave functions at displaced nuclei.
E = sum_A 1/(2 M_A) sum_x <d Psi/dx | d Psi/dx>,  <Psi(-d)|Psi(+d)> = 1 - (2d)^2/2 <d Psi/dx | d Psi/dx>"""
import sys
import numpy as np
from pyscf import gto, scf
ME = 1822.888486
MASS = {"H": 1.007825, "D": 2.014102, "C": 12.0, "O": 15.994915}
Z = {"H": 1, "D": 1, "C": 6, "O": 8}
BASIS = sys.argv[1] if len(sys.argv) > 1 else "cc-pvtz"
def hess_atoms(f):
    b = open(f).read().split("$atoms\n")[1].split("\n"); n = int(b[0])
    return [l.split()[0] for l in b[1:n+1]], np.array([[float(v) for v in l.split()[2:5]] for l in b[1:n+1]])
def terms(el, X, spin, d):
    def run(Y, dm=None):
        m = gto.M(atom=list(zip(el, Y)), unit="Bohr", basis=BASIS, spin=spin, verbose=0)
        mf = scf.UHF(m); mf.conv_tol = 1e-12; mf.conv_tol_grad = 1e-8; mf.max_cycle = 200; mf.kernel(dm0=dm)
        if not mf.converged: mf = mf.newton(); mf.kernel(mf.mo_coeff, mf.mo_occ)
        assert mf.converged
        return m, mf, [mf.mo_coeff[s][:, mf.mo_occ[s] > 0] for s in (0, 1)]
    _, ref, _ = run(X); dm = ref.make_rdm1(); out = np.zeros(len(el))
    for a in range(len(el)):
        for x in range(3):
            P, M = X.copy(), X.copy(); P[a, x] += d; M[a, x] -= d
            (mp, _, cp), (mm, _, cm) = run(P, dm), run(M, dm); S = gto.intor_cross("int1e_ovlp", mp, mm); o = 1.0
            for s in (0, 1):
                if cp[s].shape[1]: o *= np.linalg.det(cp[s].T @ S @ cm[s])
            out[a] += (1 - abs(o)) * 2 / (2 * d) ** 2
    return out
def corr(t, labels): return sum(v / (2 * (MASS[l] * ME - Z[l])) for v, l in zip(t, labels)) * 627.5095
sysm = {"H": (["H"], np.zeros((1, 3)), 1), "H2": (["H", "H"], np.array([[0, 0, 0], [0, 0, 1.4]]), 0),
        "OH": (["O", "H"], np.array([[0, 0, 0], [0, 0, 1.834]]), 1), "CH4": (*hess_atoms("ch4.hess"), 0), "TS": (*hess_atoms("oh_ts.hess"), 1)}
for d in (0.005,):
    r = {}
    for k, (el, X, sp) in sysm.items():
        t = terms(el, X, sp, d); r[k] = t; print(d, k, [round(v, 4) for v in t], "%.4f kcal/mol = %.1f cm-1" % (corr(t, el), corr(t, el) * 349.755), flush=True)
    el = sysm["TS"][0]; X = sysm["TS"][1]; lab = ["D" if e == "H" and np.linalg.norm(X[i] - X[0]) * .529177 < 1.5 else e for i, e in enumerate(el)]
    bh = corr(r["TS"], el) - corr(r["CH4"], sysm["CH4"][0]) - corr(r["OH"], ["O", "H"])
    bd = corr(r["TS"], lab) - corr(r["CH4"], ["C"] + ["D"] * 4) - corr(r["OH"], ["O", "H"])
    print(d, lab, "CD4 %.4f" % corr(r["CH4"], ["C"] + ["D"] * 4), "barrier H %.4f D %.4f difference %.4f kcal/mol" % (bh, bd, bh - bd), flush=True)
