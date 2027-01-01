# Common Formulas and Constants

[日本語](FORMULAS_JP.md) · [Home](../index.html)

This page collects the formulas that turn the output of a calculation into quantities to compare with experiment. Numerical examples are at 298.15 K and in kcal/mol unless stated otherwise. The linked sections explain the formulas and their limits. The [calculators](CALCULATOR.md) evaluate the main ones.

## Contents

- [1. Constants and units](#1-constants-and-units)
- [2. Free energy](#2-free-energy)
- [3. Averages over conformers](#3-averages-over-conformers)
- [4. Rates and selectivity](#4-rates-and-selectivity)
- [5. Properties in solution](#5-properties-in-solution)
- [6. Energy differences](#6-energy-differences)
- [7. Spectra](#7-spectra)
- [8. Crystals, surfaces and MD](#8-crystals-surfaces-and-md)
- [References](#references)

## 1. Constants and units

### Constants

These are the CODATA 2022 recommended values [1]. The digits in parentheses are the standard uncertainty of the last digits. Values with … are exact numbers, calculated from the defined constants and cut off.

| Symbol | Name | Value |
| :--- | :--- | :--- |
| *c* | Speed of light | 2.99792458 × 10⁸ m/s (exact) |
| *h* | Planck constant | 6.62607015 × 10⁻³⁴ J s (exact) |
| *ħ* | *h*/2π | 1.054571817… × 10⁻³⁴ J s |
| *e* | Elementary charge | 1.602176634 × 10⁻¹⁹ C (exact) |
| *k*<sub>B</sub> | Boltzmann constant | 1.380649 × 10⁻²³ J/K (exact), 8.617333262… × 10⁻⁵ eV/K |
| *N*<sub>A</sub> | Avogadro constant | 6.02214076 × 10²³ mol⁻¹ (exact) |
| *R* = *N*<sub>A</sub>*k*<sub>B</sub> | Gas constant | 8.314462618… J/(mol K), 1.987204258… cal/(mol K) |
| *F* = *N*<sub>A</sub>*e* | Faraday constant | 96485.33212… C/mol, 23.06054783… kcal/(mol V) |
| *m*<sub>e</sub> | Electron mass | 9.1093837139(28) × 10⁻³¹ kg |
| u | Atomic mass unit | 1.66053906892(52) × 10⁻²⁷ kg = 1822.888486 *m*<sub>e</sub> |
| *ε*₀ | Vacuum permittivity | 8.8541878188(14) × 10⁻¹² F/m |
| *a*₀ | Bohr radius | 0.529177210544(82) Å |
| Eh | Hartree energy | 4.3597447222060(48) × 10⁻¹⁸ J = 27.211386245981(30) eV |

A program uses the values recommended when it was written. Older values differ by about 10⁻⁷ in relative terms, which normally does not matter. It can show when large total energies are converted with different factors and then subtracted. Take the difference in Eh first, and convert afterwards.

Combinations that are often needed at 298.15 K:

| Quantity | Value |
| :--- | :--- |
| *RT* | 0.5925 kcal/mol = 2.479 kJ/mol |
| *k*<sub>B</sub>*T* | 25.69 meV = 207.2 cm⁻¹ |
| *RT* ln 10 | 1.364 kcal/mol = 5.708 kJ/mol |
| *k*<sub>B</sub>*T*/*h* | 6.212 × 10¹² s⁻¹ |

### Atomic units (a.u.)

In outputs and papers, a.u. stands for atomic units. The electron mass *m*<sub>e</sub>, the charge *e*, *ħ* and 4π*ε*₀ are all set to 1, which removes the constants from the Schrödinger equation. The same label a.u. is used for every quantity, so its size depends on the quantity.

| Quantity | 1 a.u. | In other units |
| :--- | :--- | :--- |
| Energy | 1 Eh (hartree) | 27.2114 eV = 627.509 kcal/mol = 2625.50 kJ/mol |
| Length | 1 bohr (*a*₀) | 0.529177 Å |
| Force | 1 Eh/bohr | 51.4221 eV/Å |
| Dipole moment | 1 *e* bohr | 2.54175 D |
| Polarizability | 1 bohr³ | 0.148185 Å³ |
| Electron density | 1 *e*/bohr³ | 6.74833 *e*/Å³ |
| Electric field | 1 Eh/(*e* bohr) | 51.4221 V/Å |
| Time | 1 *ħ*/Eh | 0.0241888 fs |
| Mass | 1 *m*<sub>e</sub> | 1/1822.89 u |

The energy of the hydrogen atom is −0.5 Eh, and the most probable distance between its electron and nucleus is 1 bohr.

- Some programs, such as Quantum ESPRESSO, print energies in Ry. 1 Ry = 0.5 Eh, so check which one a value in a.u. means
- On the vertical axis of a spectrum, a.u. means arbitrary units

### Conversion of units

To convert a number, use the [calculators](CALCULATOR.md).

| 1 unit | kcal/mol | kJ/mol | eV | cm⁻¹ |
| :--- | ---: | ---: | ---: | ---: |
| 1 Eh (hartree) | 627.509474 | 2625.49964 | 27.2113862 | 219474.631 |
| 1 eV | 23.0605478 | 96.4853321 | 1 | 8065.54394 |
| 1 kcal/mol | 1 | 4.184 | 0.0433641042 | 349.755088 |
| 1 kJ/mol | 0.239005736 | 1 | 0.0103642697 | 83.5934723 |

- Length: 1 bohr = 0.529177 Å
- Energy: 1 Ry = 0.5 Eh = 13.6057 eV
- Force: 1 Eh/bohr = 51.4221 eV/Å, 1 Ry/bohr = 25.7110 eV/Å
- Pressure: 1 GPa = 10 kbar, 1 atm = 101325 Pa, 1 eV/Å³ = 160.218 GPa
- Dipole moment: 1 *e* bohr = 2.54175 D

## 2. Free energy

### Putting it together

The geometry and the frequencies come from a lower level, and only the energy is recalculated at a higher level.

$$
G = E_{\mathrm{high}} + (G - E)_{\mathrm{low}} + \Delta G_{\mathrm{solv}} + \Delta G_{\mathrm{1\,atm \to 1\,mol/L}}
$$

If the calculation at the higher level already includes the solvent model, and *E* contains the solvation energy, do not add Δ*G*<sub>solv</sub> again. The last term is used in solution. Per molecule it is

$$
\Delta G_{\mathrm{1\,atm \to 1\,mol/L}} = RT \ln 24.47 = 1.89\ \mathrm{kcal/mol}
$$

Some programs give the solvation free energy for the transfer from 1 atm in the gas to 1 mol/L in solution. That value already contains this term.

Details: [Reactions in detail](REACTION_DETAILS.md#standard-state). Monatomic ions and the proton need only the [translational terms](REACTION_DETAILS.md#the-proton-and-monatomic-ions).

### Equilibrium constant

$$
\Delta G^\circ = -RT\ln K, \qquad K = e^{-\Delta G^\circ/RT}
$$

| Δ*G*° | *K* |
| ---: | ---: |
| +1 | 0.18 |
| 0 | 1 |
| −1.364 | 10 |
| −3 | 158 |
| −5 | 4.6 × 10³ |

*K* refers to the same standard state as Δ*G*°. For a reaction in solution that changes the number of molecules, use 1 mol/L.

## 3. Averages over conformers

The population *p*<sub>*i*</sub> of conformer *i* follows from its free energy *G*<sub>*i*</sub>. *g*<sub>*i*</sub> is the number of conformers with the same energy: 2 if only one of a pair of mirror images was calculated.

$$
p_i = \frac{g_i\,e^{-G_i/RT}}{\sum_j g_j\,e^{-G_j/RT}}
$$

The free energy of the whole set of conformers is lower than that of the most stable one.

$$
G = -RT\ln\sum_i g_i\,e^{-G_i/RT}
$$

A quantity *A* that is averaged by fast exchange, such as an NMR chemical shift, is weighted by the populations.

$$
\langle A\rangle = \sum_i p_i A_i
$$

For 3 conformers with *G*<sub>*i*</sub> of 0, 0.5 and 1.0 kcal/mol (*g* = 1), the populations are 62 %, 27 % and 11 %. The total *G* is 0.28 kcal/mol below the most stable conformer. With 2 conformers of equal stability it is 0.41 kcal/mol lower, and with 3 it is 0.65 kcal/mol lower.

Apply this average to both the reactants and the transition state. Using it for only one of them shifts the barrier.

Details: [Calculations on molecules](MOLECULE.md#2-conformers).

## 4. Rates and selectivity

### Rate constant and half-life

For a first-order reaction:

$$
k = \frac{k_{\mathrm{B}}T}{h}\,e^{-\Delta G^\ddagger/RT}, \qquad t_{1/2} = \frac{\ln 2}{k}
$$

To turn a measured rate constant into a barrier, solve for Δ*G*<sup>‡</sup>.

$$
\Delta G^\ddagger = RT\ln\frac{k_{\mathrm{B}}T}{h\,k}
$$

| Δ*G*<sup>‡</sup> | *k* (s⁻¹) | Half-life |
| ---: | ---: | :--- |
| 15 | 63 | 0.011 s |
| 20 | 1.4 × 10⁻² | 51 s |
| 22.5 | 2.0 × 10⁻⁴ | About 1 h |
| 25 | 2.9 × 10⁻⁶ | 2.7 days |

For a reaction of 2 molecules, a Δ*G*<sup>‡</sup> that refers to 1 mol/L gives *k* in L/(mol s).

Details: [Reactions in detail](REACTION_DETAILS.md#4-from-free-energy-to-the-rate).

### Selectivity

The ratio of the products A and B and the enantiomeric excess (ee) depend only on the difference of the barriers, ΔΔ*G*<sup>‡</sup> = Δ*G*<sup>‡</sup><sub>B</sub> − Δ*G*<sup>‡</sup><sub>A</sub>.

$$
\frac{[\mathrm{A}]}{[\mathrm{B}]} = e^{\Delta\Delta G^\ddagger/RT}, \qquad \mathrm{ee} = \tanh\frac{\Delta\Delta G^\ddagger}{2RT}
$$

A difference of 1 kcal/mol gives 5.4 : 1 (69 % ee), and 2 kcal/mol gives 29 : 1 (93 % ee). Details: [Reactions in detail](REACTION_DETAILS.md#selectivity-and-errors). The same page has the formulas for [catalytic cycles](REACTION_DETAILS.md#catalytic-cycles) and for [tunneling and isotope effects](REACTION_DETAILS.md#5-tunneling-and-isotope-effects).

## 5. Properties in solution

### p*K*<sub>a</sub>

Use the exchange of the proton with a similar acid HRef of known p*K*<sub>a</sub>, HA + Ref⁻ → A⁻ + HRef.

$$
\mathrm{p}K_{\mathrm{a}}(\mathrm{HA}) = \mathrm{p}K_{\mathrm{a}}(\mathrm{HRef}) + \frac{\Delta G_{\mathrm{exchange}}}{RT\ln 10}
$$

### Redox potential

The potential follows from the free energy Δ*G* of a reduction by *n* electrons. *E*<sub>abs</sub>(SHE) is the absolute potential of the standard hydrogen electrode.

$$
E^\circ = -\frac{\Delta G}{nF} - E_{\mathrm{abs}}(\mathrm{SHE})
$$

For 1 electron, 23.06 kcal/mol corresponds to 1 V.

Details: [Intermolecular forces in detail](INTERMOLECULAR_DETAILS.md#acidity-and-redox-potentials).

### Partition coefficient

The partition coefficient *P* between octanol and water follows from the solvation free energies in the 2 solvents.

$$
\log_{10}P = \frac{\Delta G_{\mathrm{solv}}(\mathrm{water}) - \Delta G_{\mathrm{solv}}(\mathrm{octanol})}{RT\ln 10}
$$

A molecule that is 2.73 kcal/mol more stable in octanol has log *P* = 2. The formula is for molecules that are neutral in both solvents. If the conformation changes with the solvent, optimize in each solvent and use the difference of *G* in solution.

### Dissociation constant and concentration

$$
\Delta G^\circ_{\mathrm{bind}} = RT\ln\frac{K_{\mathrm{d}}}{1\ \mathrm{mol/L}}, \qquad c = \frac{N}{N_{\mathrm{A}}V}
$$

*K*<sub>d</sub> = 1 µmol/L corresponds to −8.2 kcal/mol. The second formula gives the concentration of *N* molecules in a box of volume *V*: 1 molecule in 1 nm³ is 1.66 mol/L. Details: [Calculations of biomolecules](BIOMOLECULES.md#7-binding-strength).

## 6. Energy differences

### Interaction energy

In the counterpoise correction, every term uses the geometry and the basis set of the complex AB (superscript AB).

$$
\Delta E_{\mathrm{int}}^{\mathrm{CP}} = E_{\mathrm{AB}}^{\mathrm{AB}} - E_{\mathrm{A}}^{\mathrm{AB}} - E_{\mathrm{B}}^{\mathrm{AB}}
$$

For the binding energy, add the energy needed to deform A and B to their shapes in the complex. Details: [Intermolecular forces](INTERMOLECULAR.md#3-interaction-energies-and-binding-energies).

### Basis set limit

The correlation energy is extrapolated from 2 calculations with the cardinal numbers *X* and *Y*, such as 3 and 4.

$$
E_{\mathrm{corr}}^{\mathrm{CBS}} = \frac{X^3E_{\mathrm{corr}}(X) - Y^3E_{\mathrm{corr}}(Y)}{X^3-Y^3}
$$

Details: [Intermolecular forces in detail](INTERMOLECULAR_DETAILS.md#extrapolation).

### Ionization energy and electron affinity

Take the difference between calculations with different numbers of electrons *N*.

$$
\mathrm{IE} = E(N-1) - E(N), \qquad \mathrm{EA} = E(N) - E(N+1)
$$

With the geometry of the neutral molecule these are the vertical values. If the ion is optimized as well, they are the adiabatic values.

## 7. Spectra

### Wavelength and energy

$$
\lambda\,(\mathrm{nm}) = \frac{1239.84}{E\,(\mathrm{eV})} = \frac{10^7}{\tilde{\nu}\,(\mathrm{cm}^{-1})}
$$

4.0 eV is 310 nm, and 0.3 eV less gives 335 nm.

### Oscillator strength and molar absorption coefficient

For a band with the shape of a Gaussian function of full width Δ*ν̃* (cm⁻¹) at half maximum, the molar absorption coefficient at the maximum is

$$
\varepsilon_{\max} = 2.175\times 10^{8}\,\frac{f}{\Delta\tilde{\nu}}\quad (\mathrm{L\,mol^{-1}\,cm^{-1}})
$$

*f* = 0.1 and a width of 0.4 eV (3226 cm⁻¹) give 6700. The width is chosen, not calculated, and the height *ε* changes with it. Details: [Excited states in detail](EXCITED_DETAILS.md#drawing-a-spectrum).

### Chemical shifts and vibrational frequencies

$$
\delta = a\,(\sigma_{\mathrm{ref}} - \sigma) + b, \qquad \tilde{\nu}_{\mathrm{corrected}} = s\,\tilde{\nu}_{\mathrm{harmonic}}
$$

Without a correction, *a* = 1 and *b* = 0. Use values of *a*, *b* and *s* determined for the same method and basis set. Details: [correction of chemical shifts](SPECTRA_DETAILS.md#correction-with-a-straight-line) and [scaling factors](SPECTRA_DETAILS.md#scaling-factors).

## 8. Crystals, surfaces and MD

The formation energy of a compound per atom, the surface energy and the adsorption energy are

$$
\Delta E_{\mathrm{f}} = \frac{E_{\mathrm{compound}} - \sum_i n_i E_i}{\sum_i n_i}
$$

$$
\gamma = \frac{E_{\mathrm{slab}} - N E_{\mathrm{bulk}}}{2A}, \qquad E_{\mathrm{ads}} = E_{\mathrm{slab+mol}} - E_{\mathrm{slab}} - E_{\mathrm{mol}}
$$

For *γ*, 1 eV/Å² = 16.022 J/m². Details: [formation energy and stability](PERIODIC_DETAILS.md#formation-energy-and-stability) and [surfaces](PERIODIC_SYSTEMS.md#7-surfaces).

In MD, the diffusion coefficient *D* comes from the slope of the mean square displacement, in the range where it grows linearly with time.

$$
D = \frac{1}{6}\,\frac{d}{dt}\left\langle |\mathbf{r}(t)-\mathbf{r}(0)|^2\right\rangle
$$

1 Å²/ps = 10⁻⁸ m²/s. The correction for the size of the box is in [Molecular dynamics in detail](MD_DETAILS.md#diffusion-and-the-size-of-the-box).

## References

1. P. J. Mohr, D. B. Newell, B. N. Taylor, E. Tiesinga, *Rev. Mod. Phys.* **2025**, *97*, 025002. [doi:10.1103/RevModPhys.97.025002](https://doi.org/10.1103/RevModPhys.97.025002)
