# Comparing DFT Functionals

[日本語](DFT_COMPARISON_JP.md) · [Home](../index.html)

How far common functionals differ in accuracy, how to read benchmark numbers, and how to compare functionals on your own system. The kinds of functionals are explained in [How DFT Came About, and Its Functionals](DFT.md).

## Contents

- [1. What a benchmark measures](#1-what-a-benchmark-measures)
- [2. Seven functionals side by side](#2-seven-functionals-side-by-side)
- [3. What the numbers show](#3-what-the-numbers-show)
- [4. Metal complexes](#4-metal-complexes)
- [5. Choosing by purpose](#5-choosing-by-purpose)
- [6. Comparing on your own system](#6-comparing-on-your-own-system)
- [References](#references)

## 1. What a benchmark measures

A benchmark calculates many relative energies with a functional and compares them with more accurate values, mostly from coupled cluster theory. GMTKN55 [1] is the most widely used collection for molecules of main-group elements. It joins 55 sets covering reactions, barriers and noncovalent interactions.

The sets differ greatly in the size of their energies: a reaction may release 100 kcal/mol, a hydrogen bond 5. WTMAD-2 is an average that gives sets with small energies more weight, so that they count too. It is written in kcal/mol, but it is not the error to expect for a single reaction. Use it to rank functionals.

## 2. Seven functionals side by side

Table 1. Weighted errors (WTMAD-2, kcal/mol) in GMTKN55, with a dispersion correction; smaller is better. A selection, rounded, from the [values published by the authors](https://chemie.uni-bonn.de/grimme/de/software/gmtkn/gmtkn55) of the set [1].

| Functional | Kind | Barriers | Noncovalent | All |
| :--- | :--- | ---: | ---: | ---: |
| PBE | GGA | 18.4 | 9.9 | 10.3 |
| TPSS | meta-GGA | 16.5 | 8.0 | 9.1 |
| PBE0 | Hybrid | 9.9 | 6.5 | 6.6 |
| B3LYP | Hybrid | 9.0 | 5.6 | 6.4 |
| M06-2X | Hybrid, 54 % HF exchange | 5.0 | 6.3 | 4.9 |
| *ω*B97X-V | Range-separated hybrid | 4.2 | 3.3 | 4.0 |
| B2PLYP | Double hybrid | 4.9 | 3.8 | 3.9 |

The tables of the authors list many more functionals and all categories.

## 3. What the numbers show

- The largest step is from no HF exchange to some. It nearly halves the error for barriers, because the self-interaction error makes stretched bonds too stable
- Functionals of the same kind differ as much as functionals of different kinds can. The label "hybrid" alone says little
- *ω*B97X-V matches the double hybrid B2PLYP without the MP2 part, so it depends less on the basis set
- The dispersion correction matters as much as the functional. Without it, the overall error of B3LYP is 16.4, worse than PBE with the correction
- For M06-2X the correction changes almost nothing (4.9 in both cases), since its parameters already cover attraction at short distances. At long distances the attraction is still missing

Newer functionals of the same kind can be more accurate. The meta-GGA r²SCAN with D4 reaches 7.5 [2], not far from the hybrids, at the cost of a meta-GGA.

## 4. Metal complexes

The ranking for organic molecules does not carry over to transition metals. For 41 reactions of closed-shell metal complexes, the mean absolute errors are 2.3 kcal/mol for PBE0-D4, 3.3 for r²SCAN-D4 and 3.5 for PBE-D4 [2]. The step from GGA to hybrid is much smaller here than for barriers of organic reactions.

Much HF exchange does harm. M06-2X, strong in Table 1, is a poor choice for metals; about half the share that suits organic molecules works better [3]. Open-shell complexes are harder still, and these numbers do not cover them.

## 5. Choosing by purpose

Bursch and coworkers give detailed recommendations by task, including basis sets [3]. The reasoning behind them:

| Purpose | What decides the error | Starting point |
| :--- | :--- | :--- |
| Structures, vibrations | Little: errors mostly cancel | meta-GGA or a composite method |
| Conformers | Dispersion; differences are often below 1 kcal/mol | r²SCAN with D4, triple zeta, fine grid |
| Reaction energies | Self-interaction error, basis set | Hybrid or range-separated hybrid |
| Barriers | Self-interaction error | Range-separated hybrid; avoid GGA |
| Noncovalent interactions | Dispersion, BSSE | Range-separated hybrid with dispersion |
| Reactions of metal complexes | Share of HF exchange, static correlation | r²SCAN or PBE0, and compare the two |

Composite methods bundle a functional, a basis set made for it, and corrections. r²SCAN-3c [4] combines r²SCAN with the small triple-zeta basis set mTZVPP, the dispersion correction D4 and the BSSE correction gCP. gCP is a simple correction that estimates the BSSE from the structure alone. Since the corrections are already included, do not add D4 or a counterpoise correction on top.

The cheap and the expensive functional can share the work: optimize the structure with the first and calculate the energy at that structure with the second. All species of a reaction must be treated the same way.

## 6. Comparing on your own system

1. Choose a few small reactions that resemble yours and have reliable reference values, from experiment or CCSD(T)
2. Use the same structures and the same basis set for all functionals, so that only the functional changes
3. Compare energy differences. Total energies of different functionals cannot be compared, and a lower one is not better
4. Look at the sign of the errors as well as their size. An error in the same direction every time partly cancels when similar reactions are compared
5. Look at the largest error too. A good average can hide one failure

If two functionals differ by 3 kcal/mol for your reaction, the result is uncertain by at least about that much. Agreement between functionals does not prove the result right: functionals of the same kind often share the same error.

## References

1. L. Goerigk, A. Hansen, C. Bauer, S. Ehrlich, A. Najibi, S. Grimme, *Phys. Chem. Chem. Phys.* **2017**, *19*, 32184–32215. [doi:10.1039/C7CP04913G](https://doi.org/10.1039/C7CP04913G)
2. S. Ehlert, U. Huniar, J. Ning, J. W. Furness, J. Sun, A. D. Kaplan, J. P. Perdew, J. G. Brandenburg, *J. Chem. Phys.* **2021**, *154*, 061101. [doi:10.1063/5.0041008](https://doi.org/10.1063/5.0041008)
3. M. Bursch, J.-M. Mewes, A. Hansen, S. Grimme, *Angew. Chem. Int. Ed.* **2022**, *61*, e202205735. [doi:10.1002/anie.202205735](https://doi.org/10.1002/anie.202205735)
4. S. Grimme, A. Hansen, S. Ehlert, J.-M. Mewes, *J. Chem. Phys.* **2021**, *154*, 064103. [doi:10.1063/5.0040021](https://doi.org/10.1063/5.0040021)
