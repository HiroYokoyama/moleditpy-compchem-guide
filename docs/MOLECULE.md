# Calculations on Molecules

[日本語](MOLECULE_JP.md) · [Home](../index.html)

How to study the structure, reactions and properties of a single molecule with quantum chemistry: how to choose the method, and how much the errors matter.

![Electrostatic potential of benzene](../img/esp_benzene.png)

Figure 1. An example of a calculated property: the electrostatic potential in color on a surface of the electron density of benzene. It is negative (red) above and below the ring and positive (blue) on the side of the hydrogens. Drawn with ESP Analyzer in MoleditPy.

## Contents

- [1. Steps of a study](#1-steps-of-a-study)
- [2. Conformers](#2-conformers)
- [3. Choosing the method](#3-choosing-the-method)
- [4. Stationary points and reactions](#4-stationary-points-and-reactions)
- [5. Kinds of energy](#5-kinds-of-energy)
- [6. Properties](#6-properties)
- [7. When one molecule is not enough](#7-when-one-molecule-is-not-enough)
- [8. Plugins for MoleditPy](#8-plugins-for-moleditpy)
- [References](#references)

## 1. Steps of a study

| Step | Usual methods | Result |
| :--- | :--- | :--- |
| 1. Search conformers | GFN2-xTB, force fields | Candidate structures |
| 2. Optimize | DFT with a medium basis set such as def2-SVP | Stable structures, transition states |
| 3. Calculate frequencies | Same method as step 2 | Type of stationary point, thermal corrections |
| 4. Recalculate the energy | DFT with a large basis set, DLPNO-CCSD(T) | Electronic energy |
| 5. Add the solvent | CPCM, SMD | Effect of solvation |
| 6. Calculate properties | Depends on the aim (section 6) | Spectra, charges and more |

Structures come out well even at a fairly low level, while energies depend strongly on the method. This is why steps 2 and 4 usually differ. Frequencies have no meaning unless they use the same method as the optimization.

## 2. Conformers

The number of conformers grows quickly with the number of rotatable bonds. Optimizing one structure only leads to the nearest minimum, which need not be the most stable one. An automatic search such as CREST [1] collects candidates, and those of low energy are recalculated with DFT.

The difference in free energy, Δ*G* = *G*₂ − *G*₁, sets the ratio of two conformers:

> *p*₁ / *p*₂ = exp(Δ*G* / *RT*)

| Δ*G* / kcal/mol | Ratio (298 K) | Share of the more stable one |
| ---: | ---: | ---: |
| 0.5 | 2.3 | 70 % |
| 1 | 5.4 | 84 % |
| 2 | 29 | 97 % |
| 3 | 158 | 99.4 % |

If several conformers lie within 2 kcal/mol, compare the average weighted by their populations with experiment, not the value of one structure.

## 3. Choosing the method

### Functional

| Type | Examples | Features |
| :--- | :--- | :--- |
| GGA | PBE, BP86 | Fast; good for optimizations; tends to give barriers that are too low |
| Meta-GGA | TPSS, r²SCAN | Nearly as fast as GGA and often more accurate |
| Hybrid | B3LYP, PBE0, M06-2X | Standard for reaction energies and barriers of organic molecules |
| Range-separated | ωB97X-D, CAM-B3LYP | Charge-transfer excitations, diffuse electrons |
| Double hybrid | B2PLYP, ωB97M(2) | Among the most accurate in DFT; cost similar to MP2 |

A dispersion correction (D3, D4 or VV10) is standard, also for small molecules. B3LYP/6-31G(d) without it can agree with experiment because errors happen to cancel, and is no longer recommended [2]. GMTKN55 [3] compares the functionals.

### Basis set

| Size | Examples | Use |
| :--- | :--- | :--- |
| Double zeta | def2-SVP, 6-31G(d) | Optimization, frequencies |
| Triple zeta | def2-TZVP, cc-pVTZ | DFT energies |
| Quadruple zeta and larger | def2-QZVPP, cc-pVQZ | Wavefunction methods, extrapolation to the basis set limit |

Double zeta, together with a dispersion correction, is the lower limit for structures; use triple zeta for them too if you can afford it [2]. Add diffuse functions for anions and weak interactions. Wavefunction methods depend on the basis set more than DFT does: CCSD(T) with a double-zeta basis set is not accurate.

### When one electron configuration is not enough

In structures with a bond about to break, in diradicals and in many transition metal complexes, several electron configurations can be equally important. Both DFT and CCSD(T) start from one configuration and become less reliable. Consider CASSCF or NEVPT2 if the T1 diagnostic is large, if the result changes much with the functional, or if ⟨*S*²⟩ is far from its expected value.

## 4. Stationary points and reactions

Frequencies show what kind of structure an optimization has found.

| Imaginary frequencies | Structure |
| ---: | :--- |
| 0 | Minimum (stable structure) |
| 1 | Transition state |
| 2 or more | Neither; optimize again without symmetry |

For a transition state, check that the imaginary mode moves along the reaction in question, and follow the intrinsic reaction coordinate (IRC) to see which reactants and products it connects. Imaginary frequencies smaller than 50 to 100 cm⁻¹ can come from a coarse integration grid or loose convergence.

The Eyring equation [4] gives the rate from the free energy of activation Δ*G*<sup>‡</sup>:

> *k* = (*k*<sub>B</sub>*T* / *h*) exp(−Δ*G*<sup>‡</sup> / *RT*)

| Δ*G*<sup>‡</sup> / kcal/mol | *k* / s⁻¹ (298 K) | Half-life |
| ---: | ---: | :--- |
| 15 | 63 | 11 ms |
| 20 | 1.4 × 10⁻² | 51 s |
| 25 | 2.9 × 10⁻⁶ | 2.7 days |
| 30 | 6.4 × 10⁻¹⁰ | 35 years |

An error of 1 kcal/mol changes the rate at room temperature by a factor of 5.4. Differences between similar reactions are more reliable than absolute rates, because errors cancel.

## 5. Kinds of energy

An output file lists several energies. Compare only those of the same kind.

| Symbol | Content | Compare with |
| :--- | :--- | :--- |
| *E* | Electronic energy, with the nuclei at rest | Other calculations |
| *E* + ZPE | With zero-point vibration | Bond energies at 0 K |
| *H* | With thermal energy and *pV* | Heats of reaction |
| *G* | *H* − *TS* | Equilibrium constants, rates |

If the energy is recalculated at a higher level, the free energy is put together like this:

> *G* = *E* (high level) + [*G* − *E*] (level of the optimization) + Δ*G*<sub>solv</sub>

Two points are easy to get wrong:

- Standard state: gas-phase calculations refer to 1 atm. To convert to 1 mol/L in solution, add +1.89 kcal/mol per molecule at 298 K. A reaction that joins two molecules into one becomes 1.89 kcal/mol more favorable.
- Low frequencies: vibrations below 100 cm⁻¹ are not harmonic, which leads to large errors in the entropy. The quasi-RRHO correction [5], which treats them more like free rotations, is often used.

## 6. Properties

| Property | Calculation | Watch out for |
| :--- | :--- | :--- |
| Infrared, Raman | Frequencies | Harmonic values are too high; multiply by the factor of the method |
| NMR | Shieldings (GIAO) | Calculate the reference compound with the same method; average over conformers |
| UV/Vis | TD-DFT | GGA puts charge-transfer excitations much too low |
| Redox potential, p*K*<sub>a</sub> | Free energy differences in solution | Large solvation errors; correct with experimental values of similar compounds |
| Charges, nature of bonds | Wavefunction analysis | Values depend on how the density is divided |

Wavefunction analysis is explained on another site: [Reading a Wavefunction](https://hiroyokoyama.github.io/moleditpy_qtaim_analyzer/docs/WAVEFUNCTION_ANALYSIS.html).

## 7. When one molecule is not enough

- The solvent takes part in the reaction: include a few solvent molecules, or use AIMD or QM/MM
- Properties change in an aggregate or crystal: use a cluster model or periodic boundary conditions
- There are too many conformers, or temperature matters: average over MD

Section 6 of the [map](MAP.md) shows which method to turn to.

## 8. Plugins for MoleditPy

| Step | Plugins |
| :--- | :--- |
| Conformers | [Conformational Search](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Conformational%20Search), [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer) |
| Input files | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro), [Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro), [GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro), [PySCF Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Input%20Generator), [Psi4 Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Psi4%20Input%20Generator) |
| Calculation inside MoleditPy | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator), [Tblite Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Tblite%20Calculator), [AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator) |
| Results: orbitals, vibrations, spectra | [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer), [Gaussian Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Result%20Analyzer), [GAMESS Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Result%20Analyzer), [Molden Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molden%20Analyzer) |
| Reaction energy diagrams | [Reaction Energy Diagram](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Reaction%20Energy%20Diagram) |
| NMR prediction | [NMR Predictor (nmrshiftdb2)](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NMR%20Predictor%20%28nmrshiftdb2%29), [NMR Predictor (CASCADE)](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NMR%20Predictor%20%28CASCADE%29), [NMR 2D Predictor (nmrshiftdb2)](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NMR%202D%20Predictor%20%28nmrshiftdb2%29) |
| Aromaticity | [NICS Placer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NICS%20Placer), [HOMA Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=HOMA%20Analyzer) |
| Wavefunction analysis | [QTAIM Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=QTAIM%20Analyzer), [NCI Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NCI%20Analyzer), [IGMH Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=IGMH%20Analyzer), [ESP Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ESP%20Analyzer), [ELF Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ELF%20Analyzer), [Fukui Function Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Fukui%20Function%20Analyzer) |

## References

1. P. Pracht, F. Bohle, S. Grimme, *Phys. Chem. Chem. Phys.* **2020**, *22*, 7169–7192. [doi:10.1039/C9CP06869D](https://doi.org/10.1039/C9CP06869D)
2. M. Bursch, J.-M. Mewes, A. Hansen, S. Grimme, *Angew. Chem. Int. Ed.* **2022**, *61*, e202205735. [doi:10.1002/anie.202205735](https://doi.org/10.1002/anie.202205735)
3. L. Goerigk, A. Hansen, C. Bauer, S. Ehrlich, A. Najibi, S. Grimme, *Phys. Chem. Chem. Phys.* **2017**, *19*, 32184–32215. [doi:10.1039/C7CP04913G](https://doi.org/10.1039/C7CP04913G)
4. H. Eyring, *J. Chem. Phys.* **1935**, *3*, 107–115. [doi:10.1063/1.1749604](https://doi.org/10.1063/1.1749604)
5. S. Grimme, *Chem. Eur. J.* **2012**, *18*, 9955–9964. [doi:10.1002/chem.201200497](https://doi.org/10.1002/chem.201200497)
