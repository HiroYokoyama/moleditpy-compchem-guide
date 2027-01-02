# Intermolecular Forces, Aggregates and Solutions

[日本語](INTERMOLECULAR_JP.md) · [Home](../index.html)

The forces between molecules, and how to calculate them and the effect of a solvent. The standard methods for interaction energies and solvation are in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#2-molecules-structures-and-energies).

![HIV-1 protease with an inhibitor](../img/hiv_protease.png)

Figure 1. An example of an aggregate. HIV-1 protease is an enzyme made of 2 chains (orange, blue), with a drug molecule (spheres) between them (PDB 1HPV). Intermolecular forces, not covalent bonds, hold the chains together and the drug in place. Drawn with [Large System Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Large%20System%20Viewer).

## Contents

- [1. Components of the interaction](#1-components-of-the-interaction)
- [2. Dispersion corrections](#2-dispersion-corrections)
- [3. Interaction energies and binding energies](#3-interaction-energies-and-binding-energies)
- [4. Searching arrangements](#4-searching-arrangements)
- [5. Effects of the solvent](#5-effects-of-the-solvent)
- [6. Seeing the interactions](#6-seeing-the-interactions)
- [References](#references)

## 1. Components of the interaction

The interaction between molecules is divided into 4 components of different origin. Symmetry-adapted perturbation theory (SAPT) [1] calculates them directly.

| Component | Origin | Sign | Dependence on distance |
| :--- | :--- | :--- | :--- |
| Electrostatics | Permanent charges, dipoles and so on | Either | *r*⁻¹ between ions, *r*⁻³ between dipoles |
| Exchange repulsion | Overlap of the electron clouds | Repulsive | Decays exponentially |
| Induction | Polarization by the field of the partner | Attractive | *r*⁻⁴ between an ion and a neutral molecule |
| Dispersion | Correlated fluctuations of the electrons | Attractive | *r*⁻⁶ |

Hydrogen bonds are mainly electrostatic, with contributions of induction and dispersion. Dispersion dominates in the stacking of aromatic rings and between alkanes. It is weak for one pair of atoms but grows with their number, so it becomes decisive in large molecules.

The formula for each force and energy decomposition are explained in [Intermolecular Forces and Solvents in Detail](INTERMOLECULAR_DETAILS.md#1-electrostatics).

## 2. Dispersion corrections

Ordinary functionals contain no correlation between distant electrons. D3 [2] adds an attraction for each pair of atoms:

$$
E_{\mathrm{disp}} = -\sum_{A<B} \sum_{n=6,8} s_n \frac{C_n^{AB}}{R_{AB}^n + f(R_0^{AB})^n}
$$

The coefficients *C*<sub>*n*</sub> depend on the elements and their coordination numbers, and *f* prevents the sum from diverging at short distance (Becke–Johnson form [3]). The correction takes almost no time.

The origin of the coefficients and many-body effects are explained in [Intermolecular Forces and Solvents in Detail](INTERMOLECULAR_DETAILS.md#3-dispersion).

## 3. Interaction energies and binding energies

The binding energy of two molecules A and B is the difference between the complex and the molecules, each optimized alone:

$$
\Delta E_{\mathrm{bind}} = E_{\mathrm{AB}} - E_{\mathrm{A}} - E_{\mathrm{B}}
$$

The interaction energy subtracts A and B in the shapes they have in the complex. The two differ by the energy needed to deform the molecules, which is large for flexible ones. Check which definition a paper uses before you compare values.

### Basis set superposition error (BSSE)

With a small basis set, a molecule in the complex borrows functions of its partner and becomes too stable. The counterpoise method [4] recalculates the single molecules with ghost atoms, which carry only basis functions, in place of the partner. For DFT, the error becomes much smaller with triple-zeta or larger basis sets.

Calculated examples of the counterpoise correction and extrapolation are in [Intermolecular Forces and Solvents in Detail](INTERMOLECULAR_DETAILS.md#6-basis-sets-and-interaction-energies).

### Free energy

When 2 molecules become one, some freedom of translation and rotation is lost, and the entropy decreases. New low-frequency vibrations return part of it, but at 298 K and 1 atm a penalty remains of about 5 kcal/mol for small molecules and more than 10 kcal/mol for large ones, so molecules may not associate although Δ*E* is negative. Use Δ*G* to compare binding with experiment.

The terms of the binding free energy, hydrogen bonds and stacking are explained in [Intermolecular Forces and Solvents in Detail](INTERMOLECULAR_DETAILS.md#7-from-the-interaction-to-the-binding-free-energy).

## 4. Searching arrangements

The number of arrangements grows quickly when molecules come together.

1. Generate many starting arrangements (docking, CREST and others)
2. Optimize them with a method such as GFN2-xTB and remove duplicates
3. Recalculate the low ones with DFT and a dispersion correction
4. Average over MD if temperature matters

For large, flexible aggregates the distribution over many structures means more than a single best one.

## 5. Effects of the solvent

The relative permittivity of water is about 78 at 25 °C. Charges of +1 and −1 at a distance of 3 Å attract each other by about 111 kcal/mol in vacuum, but by only about 1.4 kcal/mol in water in a simple estimate. A gas-phase calculation on a reaction with ions cannot be compared with results in solution.

### Continuum models

The solvent is replaced by a dielectric with a cavity in the shape of the molecule [5]. The charges of the molecule polarize the dielectric, which acts back on the molecule.

$$
\Delta G_{\mathrm{solv}} = \Delta G_{\mathrm{elec}} + \Delta G_{\mathrm{cav}} + \Delta G_{\mathrm{disp\text{-}rep}}
$$

Besides the electrostatic term, there are terms for making the cavity and for dispersion and repulsion. The electrostatic term of CPCM alone is not a solvation free energy. For solubilities and p*K*<sub>a</sub>, use a model with the other terms, such as SMD [6].

The formulas of the models are in [Intermolecular Forces and Solvents in Detail](INTERMOLECULAR_DETAILS.md#8-continuum-models).

### Adding solvent molecules

| Case | Method |
| :--- | :--- |
| The solvent takes part in the reaction, as in proton transfer | A few solvent molecules together with a continuum model |
| Solvation of ions | Include the first solvation shell; mind the average over arrangements |
| Solvent structure, diffusion | MD with periodic boundary conditions |
| Free energies in solution | MD with free-energy calculations |

Results with a few added solvent molecules depend on where they are placed. Vary their number and arrangement. The [page on molecular dynamics](MOLECULAR_DYNAMICS.md) explains the theory of MD.

Ions, mixed models, acidity and redox potentials are covered in [Intermolecular Forces and Solvents in Detail](INTERMOLECULAR_DETAILS.md#9-solvation-free-energies).

## 6. Seeing the interactions

Isosurfaces of NCI and IGMH show where the interactions are. [Reading a Wavefunction](https://hiroyokoyama.github.io/moleditpy_qtaim_analyzer/docs/WAVEFUNCTION_ANALYSIS.html) explains how to read them. The pictures show places and do not replace energies.

![IGMH of stacked base pairs](../img/igmh_base_pairs.png)

Figure 2. Interactions in two stacked adenine–thymine base pairs, drawn with [IGMH Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=IGMH%20Analyzer) (for NCI: [NCI Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NCI%20Analyzer)). The color of the surfaces is sign(*λ*₂)*ρ*. The discs between the two bases of a pair, blue in the middle, are hydrogen bonds, and the green surfaces between the upper and lower bases show stacking.

## References

1. B. Jeziorski, R. Moszynski, K. Szalewicz, *Chem. Rev.* **1994**, *94*, 1887–1930. [doi:10.1021/cr00031a008](https://doi.org/10.1021/cr00031a008)
2. S. Grimme, J. Antony, S. Ehrlich, H. Krieg, *J. Chem. Phys.* **2010**, *132*, 154104. [doi:10.1063/1.3382344](https://doi.org/10.1063/1.3382344)
3. S. Grimme, S. Ehrlich, L. Goerigk, *J. Comput. Chem.* **2011**, *32*, 1456–1465. [doi:10.1002/jcc.21759](https://doi.org/10.1002/jcc.21759)
4. S. F. Boys, F. Bernardi, *Mol. Phys.* **1970**, *19*, 553–566. [doi:10.1080/00268977000101561](https://doi.org/10.1080/00268977000101561)
5. J. Tomasi, B. Mennucci, R. Cammi, *Chem. Rev.* **2005**, *105*, 2999–3094. [doi:10.1021/cr9904009](https://doi.org/10.1021/cr9904009)
6. A. V. Marenich, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2009**, *113*, 6378–6396. [doi:10.1021/jp810292n](https://doi.org/10.1021/jp810292n)
