"""Learning curves of a kernel model for ethanol. Descriptor: inverse distances; kernel: Gaussian.
The model is fitted to energies alone, or to energies and forces, with or without exchange symmetry of H."""
from itertools import permutations

import numpy as np
import torch

torch.set_default_dtype(torch.float64)
dev = "cuda" if torch.cuda.is_available() else "cpu"
D = np.load("ethanol_pbe.npz")
Z = D["Z"].astype(int)
I, J = np.triu_indices(9, 1)
KCAL = 23.0605


def descriptor(R):
    R = torch.tensor(R, device=dev)
    d = R[:, I] - R[:, J]
    x = 1 / d.norm(dim=2)
    g = torch.zeros(len(R), len(I), 27, device=dev)
    for a in range(3):
        g[:, range(len(I)), 3 * I + a] = -d[:, :, a] * x**3
        g[:, range(len(I)), 3 * J + a] = d[:, :, a] * x**3
    return x, g


# groups of equivalent H: found from the bonds of the first structure
R0 = D["pool_R"][0]
dist = np.linalg.norm(R0[:, None] - R0[None], axis=2)
heavy = [i for i in range(9) if Z[i] != 1]
groups = {}
for h in range(9):
    if Z[h] == 1:
        groups.setdefault(min(heavy, key=lambda k: dist[h, k]), []).append(h)
print("groups of H", groups)
pair = {(i, j): n for n, (i, j) in enumerate(zip(I, J))}
PERM = []
lists = [list(permutations(g)) for g in groups.values()]
def build(k, m):
    if k == len(lists):
        PERM.append([pair[tuple(sorted((m[i], m[j])))] for i, j in zip(I, J)])
        return
    base = list(groups.values())[k]
    for p in lists[k]:
        q = list(m)
        for a, b in zip(base, p):
            q[a] = b
        build(k + 1, q)
build(0, list(range(9)))
print("permutations", len(PERM))


def kernel(A, B, l, forces_a, forces_b, sym):
    """Covariance of (E, F) of the structures A with those of B."""
    (x, g), (y, h) = A, B
    n, m = len(x), len(y)
    na, nb = 1 + 27 * forces_a, 1 + 27 * forces_b
    K = torch.zeros(n, na, m, nb, device=dev)
    for p in PERM if sym else [list(range(len(I)))]:
        yp, hp = y[:, p], h[:, p]
        for s in range(0, n, 20):
            t = slice(s, min(s + 20, n))
            d = x[t, None] - yp[None]
            k = torch.exp(-(d**2).sum(2) / (2 * l * l))
            K[t, 0, :, 0] += k
            if forces_a:
                u = torch.einsum("abi,aiq->abq", d, g[t]) / l**2
                K[t, 1:, :, 0] += (u * k[:, :, None]).permute(0, 2, 1)
            if forces_b:
                v = torch.einsum("abi,biq->abq", d, hp) / l**2
                K[t, 0, :, 1:] += -v * k[:, :, None]
            if forces_a and forces_b:
                gg = torch.einsum("aiq,bir->aqbr", g[t], hp) / l**2
                K[t, 1:, :, 1:] += (gg - torch.einsum("abq,abr->aqbr", u, v)) * k[:, None, :, None]
    return K.reshape(n * na, m * nb)


def data(name, idx):
    return descriptor(D[name + "_R"][idx]), torch.tensor(D[name + "_E"][idx], device=dev), torch.tensor(D[name + "_F"][idx].reshape(len(idx), 27), device=dev)


def rmse(a, b):
    return float(((a - b) ** 2).mean().sqrt()) * KCAL


def fit(train, checks, forces, sym):
    """Length scale and noise from the first set of checks; errors of the others."""
    X, E, F = train
    mean = E.mean()
    y = torch.cat([(E - mean)[:, None], F], 1).reshape(-1) if forces else E - mean
    best = None
    for l in (0.15, 0.3, 0.6, 1.2, 2.4):
        K = kernel(X, X, l, forces, forces, sym)
        scale = K.diagonal().mean()
        for noise in (1e-10, 1e-8, 1e-6):
            L, bad = torch.linalg.cholesky_ex(K + noise * scale * torch.eye(len(K), device=dev))
            if bad:
                continue
            a = torch.cholesky_solve(y[:, None], L)[:, 0]
            out = []
            for Xt, Et, Ft in checks:
                q = (kernel(Xt, X, l, True, forces, sym) @ a).reshape(len(Et), 28)
                out.append((rmse(q[:, 0] + mean, Et), rmse(q[:, 1:], Ft)))
            if best is None or out[0][0] < best[0][0][0]:
                best = (out, l, noise)
    return best


rng = np.random.default_rng(0)
order = rng.permutation(400)
val, test = data("test", np.arange(0, 150, 3)), data("test", np.array([i for i in range(150) if i % 3]))
print("spread of the test energies %.2f kcal/mol, of the forces %.2f kcal/mol/A" % (float(test[1].std()) * KCAL, float(test[2].std()) * KCAL))
for forces, sym, tag in ((False, False, "E"), (True, False, "EF"), (True, True, "EF_sym"), (False, True, "E_sym")):
    for n in (10, 25, 50, 100, 200, 400):
        out, l, noise = fit(data("pool", order[:n]), [val, test], forces, sym)
        print("curve %s %d energy %.3f force %.3f l %.2f noise %.0e" % (tag, n, *out[1], l, noise), flush=True)
o = rng.permutation(200)
inside = data("dense", o[150:])
out, l, noise = fit(data("dense", o[:150]), [data("dense", o[150:175]), data("dense", o[175:]), test], True, True)
print("split: 150 structures of one run of 1 ps, random test from the same run %.3f, separate runs %.3f kcal/mol" % (out[1][0], out[2][0]))
print("split forces %.3f %.3f kcal/mol/A" % (out[1][1], out[2][1]))
