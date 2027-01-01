"""CH4, 13CH4, CH3D and CD4 from the same Hessian (ch4.hess): only the masses change. Run in this folder."""
import numpy as np
import thermo as t

el, m, X, H = t.read("ch4.hess")
for name, carbon, hydrogens, sigma in (
    ("CH4", 12.0, [1.00783] * 4, 12), ("13CH4", 13.00335, [1.00783] * 4, 12),
    ("CH3D", 12.0, [2.01410] + [1.00783] * 3, 3), ("CD4", 12.0, [2.01410] * 4, 12),
):
    mass = np.array([carbon, *hydrogens])
    r = t.thermo(mass, X, H, sigma=sigma)
    B = t.h / (8 * np.pi**2 * t.c * t.moments(mass, X))
    print(f"{name:6s} ZPE {r['ZPE']:.2f} kcal/mol  S {r['S']:.1f} cal/mol/K  G {r['G']:.2f} kcal/mol  B {B.round(3)} cm-1  frequencies {r['f'].round(0)}")
