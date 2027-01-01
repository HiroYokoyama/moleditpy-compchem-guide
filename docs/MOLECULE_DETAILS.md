# Geometry Optimization and Thermochemistry in Detail

[日本語](MOLECULE_DETAILS_JP.md) · [Home](../index.html)

This page explains the geometry optimization of [Calculations on Molecules](MOLECULE.md) more deeply, and how to obtain reaction enthalpies and bond energies. Examples show what makes an optimization fast, how convergence is judged, and how the choice of reaction reduces the error.

## Contents

- [1. How an optimization proceeds](#1-how-an-optimization-proceeds)
- [2. Coordinates and the first Hessian](#2-coordinates-and-the-first-hessian)
- [3. Convergence criteria](#3-convergence-criteria)
- [4. From electronic energy to reaction enthalpy](#4-from-electronic-energy-to-reaction-enthalpy)
- [5. Bond dissociation enthalpies](#5-bond-dissociation-enthalpies)
- [6. Enthalpies of formation](#6-enthalpies-of-formation)
- [7. Procedure](#7-procedure)
- [References](#references)

## 1. How an optimization proceeds

An optimization looks for a structure where the gradient of the energy is zero. Near the current structure, the energy is approximated by a quadratic function.

$$
E(\mathbf{q}+\Delta\mathbf{q}) \approx E(\mathbf{q}) + \mathbf{g}^{\mathsf{T}}\Delta\mathbf{q} + \frac{1}{2}\,\Delta\mathbf{q}^{\mathsf{T}}\mathbf{H}\,\Delta\mathbf{q}
$$

***q*** is the coordinates, ***g*** the gradient and ***H*** the Hessian (the matrix of second derivatives). This step minimizes the function.

$$
\Delta\mathbf{q} = -\mathbf{H}^{-1}\mathbf{g}
$$

An exact Hessian at every step takes too long. Quasi-Newton methods start from a simple approximation and improve it with the change of the gradient in each step [1]. BFGS is the usual update for minima.

The quadratic function holds only near the current structure, so the length of a step is limited (trust radius). The limit grows when the energy drops as predicted and shrinks when it does not.

The result is a minimum close to the first structure. Other conformers need a [conformational search](MOLECULE.md#2-conformers).

## 2. Coordinates and the first Hessian

The choice of coordinates and the first Hessian set the speed. Aspirin was optimized from the same force-field structure in several ways (r²SCAN-3c, standard criteria).

![Energy against the optimization step](../img/optimization_steps.png)

Figure 1. Energy during the optimization of aspirin. Values below 0.002 kcal/mol are left out.

| Coordinates | First Hessian | Steps to convergence |
| :--- | :--- | ---: |
| Cartesian | Model | 61 |
| Internal | Unit matrix | 21 |
| Internal | Model (Almlöf, the default of ORCA) | 18 |
| Internal | Model (Lindh [2]) | 16 |
| Internal | Model (Schlegel) | 14 |
| Internal | Calculated exactly | 17 |

- **Internal coordinates are fast**: bond lengths, angles and dihedral angles separate stiff bonds from soft rotations. In Cartesian coordinates, a mere rotation of the benzene ring changes many coordinates at once. Programs now use redundant internal coordinates [3], with more coordinates than necessary, by default
- **A model is often enough**: models estimate the force constants from the elements and distances in almost no time. Here the exact Hessian did not reduce the number of steps
- **When an exact Hessian is needed**: a [search for a transition state](REACTION_DETAILS.md#2-finding-a-transition-state) has to tell the uphill direction from the others. It also helps when the optimization of a minimum does not progress

## 3. Convergence criteria

The optimization ends when the gradient and the step are smaller than set values. The same aspirin was optimized with different criteria of ORCA.

| Criteria | Largest gradient (Eh/bohr) | Steps | Energy difference (kcal/mol) | Lowest wavenumber (cm⁻¹) | Difference in *G* (kcal/mol) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `LooseOpt` | 2 × 10⁻³ | 13 | 0.004 | 23.4 | 0.02 |
| `Opt` | 3 × 10⁻⁴ | 18 | 0.000 | 21.9 | 0.00 |
| `TightOpt` | 1 × 10⁻⁴ | 18 | 0.000 | 22.1 | 0.00 |
| `VeryTightOpt` | 3 × 10⁻⁵ | 20 | reference | 21.9 | reference |

The energy is almost the same with all criteria. The standard ones are often enough. Tighter ones are for these cases.

- Weakly bound complexes and molecules with groups that rotate easily. The force constants are small, so the structure still moves when the gradient is small
- Conclusions that depend on vibrations below 100 cm⁻¹
- Small imaginary frequencies that remain. Use a finer integration grid as well

A converged structure is not always a minimum. Check with a [frequency calculation](MOLECULE.md#4-stationary-points-and-reactions) that no imaginary frequency is left.

<details markdown="1">
<summary>Input (ORCA)</summary>

```text
! r2SCAN-3c TightOpt Freq
%geom
 InHess Schlegel
 MaxIter 200
end
* xyzfile 0 1 start.xyz
```

`InHess` is the model of the first Hessian. For an exact one, write `Calc_Hess true` instead.

</details>

## 4. From electronic energy to reaction enthalpy

A difference in electronic energy is not the heat of a reaction. The enthalpy also contains the zero-point vibration and the thermal part.

$$
\Delta H(T) = \Delta E + \Delta E_{\mathrm{ZPE}} + \Delta\left[H(T) - H(0)\right]
$$

These are the values for CH₄ → CH₃ + H at 298.15 K (CCSD(T), vibrations with PBE0-D3(BJ)/def2-TZVP).

| Term | Value (kcal/mol) |
| :--- | ---: |
| Difference in electronic energy Δ*E* | 112.7 |
| Zero-point vibration | −9.4 |
| Thermal part | +1.6 |
| Δ*H* | 105.0 |

Breaking a bond removes vibrations, so the zero-point term is large. Comparing the electronic energy directly with a measured bond energy gives an error of almost 8 kcal/mol.

The structure and vibrations can come from a cheaper method, with only Δ*E* recalculated at a high level. Free energies are explained in [Reactions in Detail](REACTION_DETAILS.md#3-from-vibrations-to-free-energy).

## 5. Bond dissociation enthalpies

These are the enthalpies of breaking a bond into two radicals (298.15 K, kcal/mol).

| Bond | PBE | TPSSh | B3LYP | PBE0 | M06-2X | *ω*B97X-D3 | CCSD(T) | Experiment |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| CH₃–H | 102.5 | 103.4 | 103.4 | 101.7 | 104.0 | 104.2 | 105.0 | 105.1 |
| C₂H₅–H | 97.2 | 99.0 | 98.8 | 97.1 | 99.9 | 99.6 | 101.4 | 100.6 |
| CH₃–CH₃ | 90.5 | 84.3 | 85.6 | 88.8 | 90.4 | 90.4 | 90.2 | 90.3 |
| HO–H | 117.4 | 114.3 | 115.7 | 114.5 | 117.3 | 116.4 | 118.9 | 119.2 |
| CH₃–OH | 94.3 | 86.7 | 87.6 | 90.0 | 93.3 | 91.5 | 92.2 | 92.6 |
| H–H | 99.4 | 107.4 | 105.1 | 99.1 | 102.6 | 101.9 | 104.2 | 104.2 |
| Mean absolute error | 2.4 | 3.9 | 3.0 | 3.5 | 1.0 | 1.4 | 0.3 | |

DFT uses def2-QZVPP, with D3(BJ) for PBE, TPSSh, B3LYP and PBE0. CCSD(T) is extrapolated from cc-pVTZ and cc-pVQZ (DLPNO with TightPNO for the molecules). Structures and vibrations are PBE0-D3(BJ)/def2-TZVP. The experimental values come from the enthalpies of formation in the [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/).

- CCSD(T) agrees with experiment within 1 kcal/mol for every bond
- The error of DFT depends on the kind of bond. B3LYP is 2 kcal/mol too low for C–H, and 5 kcal/mol too low for C–C and C–O
- Part of the error cancels in the order of similar bonds and the differences between them

Points to check for radicals:

- **Spin multiplicity**: 2 for these radicals, 3 for the oxygen and carbon atoms. Check ⟨*S*²⟩ of each as well
- **Calculate the fragments separately**: stretching the bond within one calculation brings in [static correlation](DFT_DETAILS.md#6-static-correlation-and-broken-symmetry)
- **Optimize the radicals too**: CH₃ becomes planar

## 6. Enthalpies of formation

To calculate an enthalpy of formation, use a reaction with substances whose values are known. Two kinds of reaction are common.

**From the atoms**: calculate Δ*H* for taking the molecule apart into atoms, and subtract it from the measured enthalpies of formation of the atoms.

$$
\Delta_{\mathrm{f}}H(\mathrm{M}) = \sum_{\mathrm{X}} n_{\mathrm{X}}\,\Delta_{\mathrm{f}}H(\mathrm{X}) - \left[\sum_{\mathrm{X}} n_{\mathrm{X}}\,H(\mathrm{X}) - H(\mathrm{M})\right]
$$

**With matching bonds**: a reaction with the same number of bonds of each kind on both sides is called isodesmic [4]. For benzene it is the following. Both sides have three C–C, three C=C and thirty C–H bonds.

> C₆H₆ + 6 CH₄ → 3 C₂H₆ + 3 C₂H₄

![Enthalpy of formation of benzene by two routes](../img/benzene_formation.png)

Figure 2. Enthalpy of formation of benzene. Squares are from the atoms, circles from the isodesmic reaction.

| 298.15 K, kcal/mol | PBE | TPSSh | B3LYP | PBE0 | M06-2X | *ω*B97X-D3 | CCSD(T) | Experiment |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| From the atoms | −27.3 | 12.6 | 19.1 | −2.4 | 21.2 | 22.2 | 27.0 | 19.8 |
| Isodesmic reaction | 15.1 | 16.2 | 17.1 | 16.2 | 19.8 | 20.2 | 20.9 | 19.8 |

- **Errors add up from the atoms**: all 12 bonds are broken, and the error of each is added. PBE is off by 47 kcal/mol
- **Errors cancel with matching bonds**: the spread between functionals falls from 50 to 5 kcal/mol
- **CCSD(T) with ordinary settings is not enough either**: from the atoms it is 7.2 kcal/mol too high. As usual, this calculation leaves out the [correlation of the core electrons](WAVEFUNCTION_DETAILS.md#core-electrons). In a more complete calculation, its contribution for benzene is 7.1 kcal/mol [5]. In the isodesmic reaction it almost cancels between the two sides, and the difference is 1.1 kcal/mol
- **Agreement can be luck**: B3LYP is closer to experiment from the atoms. Its error for C–C bonds shows that this cannot be expected for other molecules

### Classes of reactions

Reactions fall into five classes, according to what is matched on both sides [6]. Each class has stricter conditions than the one above it and also meets all of its conditions.

| Class | Matched in number on both sides | Example for benzene |
| :--- | :--- | :--- |
| Isogyric | Electron pairs | C₆H₆ + 9 H₂ → 6 CH₄ |
| Isodesmic | C–C, C=C and C≡C bonds | C₆H₆ + 6 CH₄ → 3 C₂H₆ + 3 C₂H₄ |
| Hypohomodesmotic | Carbon atoms of each hybridization (*sp*³, *sp*², *sp*), and carbon atoms with 0, 1, 2 and 3 H | C₆H₆ + 3 C₂H₆ + 3 C₂H₄ → 6 CH₃CH=CH₂ |
| Homodesmotic | C–C bonds sorted by the hybridization of both ends (*sp*³–*sp*³, *sp*²–*sp*³ and so on), and carbon atoms sorted by hybridization and number of H | C₆H₆ + 3 C₂H₄ → 3 CH₂=CH–CH=CH₂ |
| Hyperhomodesmotic | C–C bonds sorted also by the number of H at both ends (H₃C–CH₂, HC=CH and so on), and carbon atoms sorted by hybridization and number of H | C₆H₆ + 3 CH₂=CH–CH=CH₂ → 3 CH₂=CH–CH=CH–CH=CH₂ |

The C–C single bonds of benzene join two *sp*² carbon atoms. What becomes of them changes from class to class.

- **Isodesmic**: they become the *sp*³–*sp*³ bond of ethane. The number of single bonds matches, but bonds of a different nature are compared
- **Hypohomodesmotic**: the kinds of carbon match, but the bonds become the *sp*²–*sp*³ bond of propene
- **Homodesmotic**: they become the *sp*²–*sp*² bond of butadiene, and the kinds of bonds match. The main difference left between the two sides is the cyclic conjugation. The energy of such a reaction is therefore used as a measure of aromatic stabilization or ring strain
- **Hyperhomodesmotic**: the HC=CH bonds of benzene are also matched, by the central bond of hexatriene

In a study of 38 hydrocarbons with five or six carbon atoms, the errors of homodesmotic and hyperhomodesmotic reactions were below 0.4 kcal/mol with every method tested [6].

Stricter conditions need larger reference molecules. The error does not fall unless their measured values are reliable. For an enthalpy of formation, choose the strictest class for which reliable measured values exist.

These definitions do not apply directly to molecules with O or N. Follow the same idea, and write a reaction in which the functional groups and the atoms next to them match on both sides.

The error of a reference value enters the result multiplied by its coefficient. Choose small molecules with reliable measured values.

## 7. Procedure

1. Search the conformers and choose the most stable one
2. Optimize the structure and check that there is no imaginary frequency
3. Recalculate the electronic energy with a high-level method
4. Choose a reaction with matching bonds
5. Add the zero-point and thermal parts, and compare at the temperature of the experiment
6. Check the error of the same procedure on similar molecules with known values

The inputs, outputs and the script for the tables are on GitHub in [`orca_optimization`](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_optimization) and [`orca_thermochemistry`](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_thermochemistry).

## References

1. H. B. Schlegel, *WIREs Comput. Mol. Sci.* **2011**, *1*, 790–809. [doi:10.1002/wcms.34](https://doi.org/10.1002/wcms.34)
2. R. Lindh, A. Bernhardsson, G. Karlström, P.-Å. Malmqvist, *Chem. Phys. Lett.* **1995**, *241*, 423–428. [doi:10.1016/0009-2614(95)00646-L](https://doi.org/10.1016/0009-2614(95)00646-L)
3. V. Bakken, T. Helgaker, *J. Chem. Phys.* **2002**, *117*, 9160–9174. [doi:10.1063/1.1515483](https://doi.org/10.1063/1.1515483)
4. W. J. Hehre, R. Ditchfield, L. Radom, J. A. Pople, *J. Am. Chem. Soc.* **1970**, *92*, 4796–4801. [doi:10.1021/ja00719a006](https://doi.org/10.1021/ja00719a006)
5. S. Parthiban, J. M. L. Martin, *J. Chem. Phys.* **2001**, *115*, 2051–2054. [doi:10.1063/1.1385363](https://doi.org/10.1063/1.1385363)
6. S. E. Wheeler, K. N. Houk, P. v. R. Schleyer, W. D. Allen, *J. Am. Chem. Soc.* **2009**, *131*, 2547–2560. [doi:10.1021/ja805843n](https://doi.org/10.1021/ja805843n)
