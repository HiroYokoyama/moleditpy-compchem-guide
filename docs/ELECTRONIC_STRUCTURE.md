# Theory of Electronic Structure

[日本語](ELECTRONIC_STRUCTURE_JP.md) · [Home](../index.html)

What wavefunction methods and DFT solve, and where they approximate. Equations are in atomic units.

## Contents

- [1. Starting point: the Schrödinger equation](#1-starting-point-the-schrödinger-equation)
- [2. Hartree–Fock](#2-hartreefock)
- [3. The LCAO approximation and basis sets](#3-the-lcao-approximation-and-basis-sets)
- [4. Methods for electron correlation](#4-methods-for-electron-correlation)
- [5. Density functional theory (DFT)](#5-density-functional-theory-dft)
- [6. Semiempirical methods](#6-semiempirical-methods)
- [7. Forces](#7-forces)
- [8. Excited states](#8-excited-states)
- [9. Relativistic effects](#9-relativistic-effects)
- [10. Choosing a method](#10-choosing-a-method)
- [References](#references)

## 1. Starting point: the Schrödinger equation

Nuclei are much heavier than electrons, so the electrons are solved for with the nuclei at rest (Born–Oppenheimer approximation). The Hamiltonian of the electrons is

$$
\hat{H} = -\frac{1}{2}\sum_i \nabla_i^2 - \sum_i \sum_A \frac{Z_A}{|\mathbf{r}_i - \mathbf{R}_A|} + \sum_{i<j} \frac{1}{|\mathbf{r}_i - \mathbf{r}_j|}
$$

Its terms are the kinetic energy of the electrons, the attraction by the nuclei and the repulsion between electrons. With the repulsion between the nuclei added, the energy becomes a function of their positions. This is the potential energy surface, on which optimizations and MD take place.

The third term is the difficult one. It ties the motion of all electrons together, so with 2 or more electrons there is no solution in closed form. The methods below differ in how they treat it.

### The equation is known but cannot be solved

In 1929 Dirac wrote [1]:

> “The underlying physical laws necessary for the mathematical theory of a large part of physics and the whole of chemistry are thus completely known, and the difficulty is only that the exact application of these laws leads to equations much too complicated to be soluble. It therefore becomes desirable that approximate practical methods of applying quantum mechanics should be developed, which can lead to an explanation of the main features of complex atomic systems without too much computation.”

Computational chemistry still works in this situation.

A numerically exact method exists: full configuration interaction (FCI) mixes all ways of placing the electrons in the orbitals of a basis set. But their number explodes. With all electrons and the cc-pVDZ basis set (*z* component of the spin 0):

| Molecule | Electrons | Orbitals | Configurations |
| :--- | ---: | ---: | ---: |
| Water | 10 | 24 | 2 × 10⁹ |
| Ethylene | 16 | 48 | 1 × 10¹⁷ |
| Benzene | 42 | 114 | 2 × 10⁴⁵ |

Not even benzene can be treated with all configurations. The aim is not the most rigorous method, but one that suits the question: the accuracy it needs and the size of the system.

## 2. Hartree–Fock

Each electron is placed in an orbital and moves in the average field of the others. The wavefunction is a single Slater determinant, which changes sign when two electrons are exchanged, as the Pauli principle requires. In terms of spin orbitals (atomic units), the orbitals follow from

$$
\hat{f}\,\phi_i = \varepsilon_i \phi_i, \qquad \hat{f} = -\frac{1}{2}\nabla^2 - \sum_A \frac{Z_A}{|\mathbf{r} - \mathbf{R}_A|} + \hat{J} - \hat{K}
$$

*J* is the electrostatic repulsion between the electron clouds and *K* the exchange interaction. Both depend on the orbitals, so the equations are solved again and again until the orbitals no longer change. This is the SCF calculation.

HF recovers about 99 % of the total energy, but the remaining 1 % or so is as large as the energies that matter in chemistry. It is called the correlation energy:

$$
E_{\mathrm{corr}} = E_{\mathrm{exact}} - E_{\mathrm{HF}}
$$

Correlation is divided into two kinds:

- Dynamic correlation: electrons avoid each other. It exists in every molecule and is also the origin of dispersion.
- Static correlation: several electron configurations have similar energies. It appears when bonds break and in diradicals.

## 3. The LCAO approximation and basis sets

Each molecular orbital *φ*<sub>*i*</sub> is written as a linear combination of functions *χ*<sub>*μ*</sub> centered on the atoms. This is the LCAO approximation (linear combination of atomic orbitals). Finding the coefficients *C* becomes a matrix eigenvalue problem, the Roothaan–Hall equations:

$$
\phi_i = \sum_\mu C_{\mu i}\,\chi_\mu, \qquad \mathbf{F}\mathbf{C} = \mathbf{S}\mathbf{C}\boldsymbol{\varepsilon}
$$

***F*** is the Fock matrix and ***S*** the overlap of the functions. The simplest example has 2 equal atoms with 1 function each. They form a bonding (+) and an antibonding (−) orbital with the energies

$$
\varepsilon_{\pm} = \frac{\alpha \pm \beta}{1 \pm S}
$$

*α* is the energy of the original function, *β* the matrix element between the 2 functions and *S* their overlap. Because of the overlap, the antibonding orbital rises more than the bonding orbital falls. This is why He₂, where both are filled, has no covalent bond. Between different atoms, orbitals of similar energy mix most.

The functions *χ* used today are not the orbitals of real atoms but functions that are easy to compute. The more of them there are, the more freely the orbitals can change shape, and the smaller the error of the LCAO approximation. The set of functions is the basis set.

Molecules are usually calculated with Gaussian functions, crystals with plane waves. Plane waves are not centered on atoms, so they are not LCAO.

### STO and GTO

Two kinds of functions resemble the orbitals of atoms:

$$
\chi^{\mathrm{STO}} \propto r^{n-1} e^{-\zeta r}\, Y_{lm}(\theta,\varphi), \qquad \chi^{\mathrm{GTO}} \propto x^i y^j z^k e^{-\alpha r^2}
$$

*n* is the principal quantum number, and *Y*<sub>*lm*</sub> gives the angular shape: s, p, d and so on. In a GTO the powers of *x*, *y* and *z* do this. The larger the exponents *ζ* and *α*, the closer the function stays to the nucleus.

Slater proposed the Slater-type orbital (STO) in 1930 as an approximation to the orbitals of atoms [2]. It decays like the exact solution of the hydrogen atom, with a cusp at the nucleus and a slow decay far away. The shape is good, but molecules need repulsion integrals that span 4 atoms, and these are laborious with STOs.

In 1950 Boys showed that Gaussian-type orbitals (GTOs) make these integrals simple [3]. The product of two Gaussians on different atoms ***A*** and ***B*** is a single Gaussian centered at a point ***P*** between them:

$$
e^{-\alpha |\mathbf{r}-\mathbf{A}|^2}\, e^{-\beta |\mathbf{r}-\mathbf{B}|^2} = e^{-\frac{\alpha\beta}{\alpha+\beta}|\mathbf{A}-\mathbf{B}|^2}\, e^{-(\alpha+\beta)|\mathbf{r}-\mathbf{P}|^2}, \qquad \mathbf{P} = \frac{\alpha\mathbf{A}+\beta\mathbf{B}}{\alpha+\beta}
$$

*α* and *β* are the exponents of the two Gaussians. An integral over 4 atoms is thus reduced to a problem with 2 centers. In return, a GTO is flat at the nucleus and decays too quickly far away.

![Shapes of STO and GTO](../img/sto_gto.png)

Figure 1. The 1s orbital of hydrogen along a line through the nucleus. The STO is the exact solution. A single GTO fits neither near the nucleus nor far away. STO-3G, a sum of 3 GTOs, fits well except very close to the nucleus.

### Contracting GTOs

The poor shape is made up for by adding several GTOs. A sum with fixed coefficients *d* is called a contracted GTO, and its members are primitive GTOs:

$$
\chi = \sum_p d_p\, g_p(\alpha_p)
$$

For the hydrogen atom, with optimized exponents *α* and coefficients, the energies are

| Functions | Energy (hartree) |
| :--- | ---: |
| 1 GTO | −0.4244 |
| 2 GTOs | −0.4858 |
| 3 GTOs | −0.4970 |
| 6 GTOs | −0.4999 |
| 1 STO (exact) | −0.5000 |

The main families of basis sets grew out of this idea:

| Year | Basis set | Idea |
| :--- | :--- | :--- |
| 1969 | STO-3G [4] | 3 GTOs imitate 1 STO; a minimal basis set |
| 1972 | 6-31G [5] | The valence functions are split in 2 |
| 1989 | cc-pV*X*Z [6] | Built so that the correlation energy converges systematically |
| 2005 | def2 family [7] | Similar accuracy from hydrogen to radon |

The name 6-31G describes the contraction: 1 function of 6 GTOs for the core, and for the valence electrons 2 functions, one of 3 GTOs and one of 1 GTO. STOs are still used, for example in AMS (ADF), which handles the integrals numerically.

### Making the basis set larger

Gaussian basis sets grow by these additions:

| Addition | Purpose | Example |
| :--- | :--- | :--- |
| Split valence | Adjusts the extent of the orbitals | Double zeta, triple zeta |
| Polarization functions | Distortion toward bonds, correlation | The d in 6-31G(d) |
| Diffuse functions | Electrons far from the nuclei: anions, weak interactions | The aug in aug-cc-pVTZ |

The number of functions grows quickly. For water:

| *X* | cc-pV*X*Z | aug-cc-pV*X*Z |
| :--- | ---: | ---: |
| D | 24 | 41 |
| T | 58 | 92 |
| Q | 115 | 172 |

#### Split valence

The valence orbitals of an atom shrink when it carries a positive charge and swell when it carries a negative one. A single function has a fixed size and cannot follow. With a compact and a loose function for each valence orbital, the calculation finds the right size from their ratio. Double zeta has 2 functions per valence orbital, triple zeta 3. The core changes little on bonding, so one function is often enough there.

#### Polarization functions

These have a higher angular momentum than the occupied orbitals: p on hydrogen, d on carbon. They have two roles.

- Shape: an s orbital mixed with some p shifts to one side, and a p orbital mixed with some d bends. Electrons can then move into the bond. Angles, strained rings and sulfur or phosphorus with many bonds need them most.
- Correlation: two electrons avoid each other by staying on different sides of the nucleus. Describing this takes functions of higher angular momentum, which is why cc-pVTZ also has f functions on carbon.

6-31G(d) has d functions on the heavy atoms only, and 6-31G(d,p) adds p on hydrogen. The latter matters for hydrogen bonds and for hydrogen atoms that are transferred.

#### Diffuse functions

These have small exponents and reach far from the nucleus. The need for them depends on the charge and the property:

| Case | Diffuse functions |
| :--- | :--- |
| Anions, electron affinities, acidities | Needed: the extra electron is weakly bound and far out |
| Hydrogen bonds, dispersion, polarizabilities | Recommended |
| Rydberg states | Needed |
| Cations | Rarely needed: the electrons are pulled in |
| Structures of neutral molecules | Rarely needed |

The hydride ion H⁻ shows this clearly. The table gives the electron affinity of hydrogen, calculated with full configuration interaction:

| *X* | cc-pV*X*Z / eV | aug-cc-pV*X*Z / eV |
| :--- | ---: | ---: |
| D | −0.80 | 0.67 |
| T | −0.10 | 0.73 |
| Q | 0.18 | 0.74 |
| 5 | 0.42 | 0.75 |

The exact value is 0.755 eV. Without diffuse functions the sign is wrong up to triple zeta: the extra electron appears to be unbound. Even quintuple zeta does not make up for them. The aug- sets were made for this purpose [8].

In the names, diffuse functions appear as + in 6-31+G(d), as aug- in aug-cc-pVTZ and as D at the end of def2-TZVPD. In large molecules they overlap strongly with each other, which can hinder the convergence of the SCF. Smaller additions such as ma-def2-TZVP help there.

#### Convergence of the correlation energy

The exact wavefunction has a cusp where two electrons meet. Products of orbitals are smooth there and imitate it only with many functions of high angular momentum, so the correlation energy converges slowly. The HF energy has no such difficulty. For the helium atom, calculated in the same way:

| *X* | Error of HF / kcal/mol | Missing correlation / kcal/mol | Correlation recovered |
| :--- | ---: | ---: | ---: |
| D | 4.09 | 6.03 | 77.1 % |
| T | 0.33 | 1.86 | 92.9 % |
| Q | 0.10 | 0.72 | 97.3 % |
| 5 | 0.03 | 0.32 | 98.8 % |

In systematic series such as cc-pV*X*Z the error of the correlation energy is inversely proportional to the third power of *X*, which allows extrapolation to the limit [9]:

$$
E_X^{\mathrm{corr}} = E_{\mathrm{CBS}}^{\mathrm{corr}} + A X^{-3}
$$

For helium, extrapolation from T and Q leaves an error of only 0.11 kcal/mol, less than quintuple zeta. The HF energy is treated separately. F12 methods take another way: they put the distance between the electrons into the wavefunction and need much smaller basis sets [10].

A figure in [Comparing Wavefunction Methods](WAVEFUNCTION.md#6-raising-both-method-and-basis-set) shows why both method and basis set have to be raised.

How large the basis set has to be depends on the method:

- DFT converges about as fast as HF, so triple zeta is usually enough
- MP2 and CCSD(T) need at least triple zeta, with extrapolation or F12
- Double hybrids contain MP2 correlation and lie in between
- The usual sets are made for the valence electrons, and the core is left uncorrelated (frozen core). To correlate it, use sets such as cc-pCV*X*Z

#### Basis set superposition error

With a small basis set, two molecules that approach each other borrow functions, and their binding looks too strong. The page on [intermolecular forces](INTERMOLECULAR.md) treats this basis set superposition error (BSSE).

## 4. Methods for electron correlation

For a detailed comparison of the methods and how FCI is built, see [Comparing Wavefunction Methods](WAVEFUNCTION.md).

### Perturbation theory (MP2)

Correlation is treated as a small correction [11]. For closed shells the MP2 energy is

$$
E^{(2)} = \sum_{ij}^{\mathrm{occ}} \sum_{ab}^{\mathrm{vir}} \frac{\langle ij|ab\rangle \left( 2\langle ij|ab\rangle - \langle ij|ba\rangle \right)}{\varepsilon_i + \varepsilon_j - \varepsilon_a - \varepsilon_b}
$$

The denominator is the energy difference between occupied and empty orbitals. Where it is small, as in metals and long conjugated molecules, the correction becomes too large.

### Coupled cluster (CCSD(T))

Excitations of one, two and more electrons enter through an exponential:

$$
|\Psi\rangle = e^{\hat{T}} |\Phi_{\mathrm{HF}}\rangle, \qquad \hat{T} = \hat{T}_1 + \hat{T}_2 + \cdots
$$

Thanks to the exponential, two distant molecules calculated together have the same energy as the sum of both calculated alone (size consistency). CCSD(T) solves for excitations of 1 and 2 electrons and adds those of 3 electrons by perturbation theory [12]. It is the usual reference for molecules that one configuration describes well.

### Cost

| Method | Dependence on the size *N* | Twice the system |
| :--- | :--- | ---: |
| HF | *N*⁴ (formally) | 16 times |
| MP2 | *N*⁵ | 32 times |
| CCSD | *N*⁶ | 64 times |
| CCSD(T) | *N*⁷ | 128 times |
| Full configuration interaction (FCI) | Factorial | Small molecules only |

Correlation between distant pairs of electrons is small. DLPNO methods [13] make use of this, and their cost grows almost linearly with *N* for large systems.

### Multireference methods

If static correlation is large, CASSCF considers all configurations within a set of important orbitals, the active space. CASPT2 or NEVPT2 adds dynamic correlation. The result depends on the active space, so its choice needs chemical judgment.

## 5. Density functional theory (DFT)

Hohenberg and Kohn showed that the electron density *ρ* alone determines the energy of the ground state [14]. However many electrons there are, the density is a function in 3 dimensions. Kohn and Sham replaced the system by electrons that do not interact but have the same density [15]:

$$
E[\rho] = T_{\mathrm{s}}[\rho] + \int v_{\mathrm{ext}}(\mathbf{r})\,\rho(\mathbf{r})\,d\mathbf{r} + \frac{1}{2}\iint \frac{\rho(\mathbf{r})\rho(\mathbf{r}')}{|\mathbf{r}-\mathbf{r}'|}\,d\mathbf{r}\,d\mathbf{r}' + E_{\mathrm{xc}}[\rho]
$$

Everything unknown is put into the exchange-correlation term *E*<sub>xc</sub>. The theory itself is exact; only the form of *E*<sub>xc</sub> is approximate.

### Jacob's ladder

Functionals are sorted into rungs by the information they use [16].

| Rung | Added information | Examples |
| :--- | :--- | :--- |
| LDA | Density at the point | SVWN |
| GGA | Gradient of the density | PBE [17], BP86 |
| Meta-GGA | Kinetic energy density | TPSS, r²SCAN |
| Hybrid | HF exchange | B3LYP [18], PBE0 |
| Double hybrid | Empty orbitals (correlation of MP2 type) | B2PLYP |

Higher rungs are more accurate on average, but not for every system. Unlike wavefunction methods, DFT has no systematic way toward the exact result. [How DFT Came About, and Its Functionals](DFT.md) explains each rung.

### Well-known errors

| Error | Cause | Effect | Remedy |
| :--- | :--- | :--- | :--- |
| Self-interaction | An electron repels its own density | Electrons spread too far; barriers and gaps are too small | Add HF exchange |
| Missing dispersion | No correlation between distant places | Stacking and adsorption are too weak | D3, D4, VV10 |
| Static correlation | One determinant as the starting point | Bond breaking, some metal complexes | Multireference methods |

A review [19] explains the background. Range-separated functionals use more HF exchange the farther apart the electrons are, which reduces the errors of charge transfer.

## 6. Semiempirical methods

Most integrals are left out or replaced by simple formulas, with parameters fitted to experiments or accurate calculations. Only the valence electrons are treated, with a basis set that is minimal or close to it. This makes these methods 2 to 3 orders of magnitude faster than DFT.

### Two families

The methods differ in the theory that they simplify.

| | Based on HF | Based on DFT |
| :--- | :--- | :--- |
| Examples | PM6, PM7 [20] | DFTB [21], GFN1-xTB [22], GFN2-xTB [23] |
| Starting point | The HF equations, with most of the electron repulsion integrals left out | The DFT energy, expanded around the density of the separate atoms |
| Parameters fitted to | Experiments and accurate calculations. The energy is a heat of formation | DFT calculations |
| Correlation | Included through the parameters. PM7 also has corrections for dispersion and hydrogen bonds | Included through the functional. Dispersion is added |

DFTB in its original form needs parameters for each pair of elements, so check that a set exists for your elements. The GFN methods mostly use parameters for each element and cover the elements up to radon.

### Choosing a GFN method

| Method | Features | Use |
| :--- | :--- | :--- |
| GFN2-xTB | Electrostatics up to atomic quadrupoles, D4 dispersion that depends on the charges | The first choice |
| GFN1-xTB | Electrostatics from charges only, D3 dispersion, a correction for halogen bonds | When GFN2-xTB does not converge, or to check its result |
| GFN-FF [24] | A force field built automatically from the structure. The electronic structure is not solved | Proteins and other systems with thousands of atoms, long MD |

All three were made for structures, vibrations and noncovalent interactions, and a review [25] compares them. GFN-FF decides from the first structure which atoms are bonded. It is not suited to reactions, and a poor first structure gives wrong bonds. For the commands, see [Using ORCA, Gaussian and xTB](INPUT_MOLECULE.md#4-xtb-and-crest).

### Strengths and weaknesses

| Calculation | Suitability | Reason or remedy |
| :--- | :--- | :--- |
| Conformer search, first optimization | Good | Recalculate the energies of the best structures with DFT |
| Structures of large complexes and aggregates | Good | The GFN methods were fitted to noncovalent interactions |
| MD with hundreds of atoms | Good | Much longer times than AIMD |
| Reaction energies | Rough estimate | Confirm with DFT |
| Reaction barriers | Poor | Errors can exceed 20 kcal/mol. Use the structure only as a starting point for a transition-state search with DFT |
| Unusual bonds or oxidation states | Poor | Far from the data used for the parameters |
| Spin states of metal complexes | Poor | GFN1-xTB and GFN2-xTB have no energy term that depends on spin. Versions with this term exist [26] |

For the barrier from HCN to HNC, GFN2-xTB gives 73 kcal/mol and GFN1-xTB gives 59, against 47 for PBE0/def2-TZVP (transition state at the PBE0 structure; [inputs and outputs](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/xtb_hcn)). For O₂, both GFN methods give the singlet and the triplet energies within 2 kcal/mol of each other, although the triplet is in fact 22.5 kcal/mol more stable.

## 7. Forces

Optimization and MD need the forces, the derivatives of the energy:

$$
\mathbf{F}_A = -\frac{\partial E}{\partial \mathbf{R}_A}
$$

HF and DFT give them analytically, in about the time needed for the energy. These forces include a correction for basis functions that move with the atoms, the Pulay forces.

## 8. Excited states

Absorption, emission and photochemistry need states above the ground state. TD-DFT, which solves for the response of the ground-state density to an oscillating field, is the usual starting point.

| Method | Cost | Suited to |
| :--- | :--- | :--- |
| TD-DFT | Close to DFT per state | Absorption spectra of large molecules |
| CC2, ADC(2) | *N*⁵ | Checking TD-DFT on medium-sized molecules |
| EOM-CCSD [27] | *N*⁶ | Accurate excitations of 1 electron in small molecules |
| CASPT2, NEVPT2 | Grows steeply with the active space | Excitations of 2 electrons, broken bonds, crossings of states |

For 284 excited states of 35 organic molecules, the mean absolute error was 0.11 eV with CASPT2 (with the IPEA shift) and 0.13 eV with NEVPT2 [28]. Both need a suitable active space.

How TD-DFT works is explained in [Excited States in Detail](EXCITED_DETAILS.md#2-linear-response-and-td-dft).

### Where TD-DFT fails

| Case | What happens | Remedy |
| :--- | :--- | :--- |
| Charge transfer between distant groups | GGA gives energies much too low [29] | Range-separated functional |
| Rydberg states | Energies too low with GGA; the state is missing without diffuse functions | Range-separated functional with diffuse functions |
| Excitations of 2 electrons | Absent in the usual approximation | Multireference methods |
| Ground and excited state close in energy, as at a conical intersection | The surfaces have the wrong shape near the crossing [30] | Multireference methods |

Calculated examples are in [Excited States in Detail](EXCITED_DETAILS.md#4-valence-rydberg-and-charge-transfer-states).

### Comparing with experiment

- Absorption: the excitation energy at the ground-state structure is compared with the maximum of the band. This is an approximation, because vibrations shift the maximum.
- Fluorescence: optimize the excited state first, and take the energy difference at that structure.
- Solvent: during absorption only the electrons of the solvent adjust, during emission from a relaxed state its molecules have also turned. Continuum models treat the two cases differently.

Check the character of a state by its orbitals or its difference density before you compare it. The order of states can change with the functional.

The kinds of excitation energy, the shape of bands and the solvent are explained in [Excited States in Detail](EXCITED_DETAILS.md#1-the-energies-of-absorption-and-emission).

## 9. Relativistic effects

Electrons near a heavy nucleus move at a considerable fraction of the speed of light. In a hydrogen-like atom the speed of a 1s electron is about *Z*/137 of it, where *Z* is the atomic number. The faster electron is effectively heavier, and its orbital shrinks.

| Element | *Z* | Speed of 1s / speed of light | Contraction of 1s |
| :--- | ---: | ---: | ---: |
| C | 6 | 0.04 | 0.1 % |
| Br | 35 | 0.26 | 3 % |
| I | 53 | 0.39 | 8 % |
| Au | 79 | 0.58 | 18 % |

The consequences are of two kinds:

- Scalar effects: s and p orbitals contract, while d and f orbitals, which are then better shielded, expand. This changes bond lengths and energies. The color of gold comes from the resulting small gap between 5d and 6s [31], and without relativity mercury would melt 105 K higher in a simulation [32].
- Spin–orbit coupling: the spin of an electron interacts with its orbital motion. Levels split, by 0.94 eV (22 kcal/mol) in the ground state of the iodine atom, and transitions between singlet and triplet states become weakly allowed, as in phosphorescence.

### How to include them

| Method | What it does | Watch out for |
| :--- | :--- | :--- |
| Effective core potential (ECP) [33] | Replaces the core by a potential that contains the scalar effects | Not for properties at the nucleus, such as the NMR shielding of that atom |
| ZORA [34], DKH [35], X2C | Keep all electrons, with a relativistic Hamiltonian | Need basis sets made for the Hamiltonian |
| Spin–orbit coupling | Added as a perturbation or solved together with the orbitals | Needed for phosphorescence, heavy open-shell atoms and NMR next to heavy atoms |

- Up to krypton, relativity can usually be left out for structures and reaction energies. Spectra of core electrons and the NMR of atoms bound to bromine, or in accurate work to chlorine, are exceptions.
- From rubidium on, the def2 basis sets are used with an ECP. Not every program adds it by itself, so check the number of electrons in the output.
- Do not combine an ECP with ZORA, DKH or X2C on the same atom, because the effect would be counted twice.

## 10. Choosing a method

Specific combinations for each purpose are in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md).

| Situation | Method |
| :--- | :--- |
| Organic molecules up to 100 atoms | Hybrid DFT with dispersion correction |
| Tens of atoms, accuracy of 1 kcal/mol | DLPNO-CCSD(T) with extrapolation |
| Structures with hundreds of atoms | GGA or meta-GGA, or GFN2-xTB |
| Spin states of transition metal complexes | Compare several functionals; multireference methods if needed |
| Charge-transfer excitations | TD-DFT with a range-separated functional |
| Photochemistry with crossings of states | CASSCF with CASPT2 or NEVPT2 |
| Elements from rubidium on | ECP, or an all-electron relativistic method |

The page on [molecules](MOLECULE.md) describes the practical steps, and that on [periodic systems](PERIODIC_SYSTEMS.md) the application to crystals.

## References

1. P. A. M. Dirac, *Proc. R. Soc. Lond. A* **1929**, *123*, 714–733. [doi:10.1098/rspa.1929.0094](https://doi.org/10.1098/rspa.1929.0094)
2. J. C. Slater, *Phys. Rev.* **1930**, *36*, 57–64. [doi:10.1103/PhysRev.36.57](https://doi.org/10.1103/PhysRev.36.57)
3. S. F. Boys, *Proc. R. Soc. Lond. A* **1950**, *200*, 542–554. [doi:10.1098/rspa.1950.0036](https://doi.org/10.1098/rspa.1950.0036)
4. W. J. Hehre, R. F. Stewart, J. A. Pople, *J. Chem. Phys.* **1969**, *51*, 2657–2664. [doi:10.1063/1.1672392](https://doi.org/10.1063/1.1672392)
5. W. J. Hehre, R. Ditchfield, J. A. Pople, *J. Chem. Phys.* **1972**, *56*, 2257–2261. [doi:10.1063/1.1677527](https://doi.org/10.1063/1.1677527)
6. T. H. Dunning Jr., *J. Chem. Phys.* **1989**, *90*, 1007–1023. [doi:10.1063/1.456153](https://doi.org/10.1063/1.456153)
7. F. Weigend, R. Ahlrichs, *Phys. Chem. Chem. Phys.* **2005**, *7*, 3297–3305. [doi:10.1039/B508541A](https://doi.org/10.1039/B508541A)
8. R. A. Kendall, T. H. Dunning Jr., R. J. Harrison, *J. Chem. Phys.* **1992**, *96*, 6796–6806. [doi:10.1063/1.462569](https://doi.org/10.1063/1.462569)
9. T. Helgaker, W. Klopper, H. Koch, J. Noga, *J. Chem. Phys.* **1997**, *106*, 9639–9646. [doi:10.1063/1.473863](https://doi.org/10.1063/1.473863)
10. L. Kong, F. A. Bischoff, E. F. Valeev, *Chem. Rev.* **2012**, *112*, 75–107. [doi:10.1021/cr200204r](https://doi.org/10.1021/cr200204r)
11. C. Møller, M. S. Plesset, *Phys. Rev.* **1934**, *46*, 618–622. [doi:10.1103/PhysRev.46.618](https://doi.org/10.1103/PhysRev.46.618)
12. K. Raghavachari, G. W. Trucks, J. A. Pople, M. Head-Gordon, *Chem. Phys. Lett.* **1989**, *157*, 479–483. [doi:10.1016/S0009-2614(89)87395-6](https://doi.org/10.1016/S0009-2614%2889%2987395-6)
13. C. Riplinger, B. Sandhoefer, A. Hansen, F. Neese, *J. Chem. Phys.* **2013**, *139*, 134101. [doi:10.1063/1.4821834](https://doi.org/10.1063/1.4821834)
14. P. Hohenberg, W. Kohn, *Phys. Rev.* **1964**, *136*, B864–B871. [doi:10.1103/PhysRev.136.B864](https://doi.org/10.1103/PhysRev.136.B864)
15. W. Kohn, L. J. Sham, *Phys. Rev.* **1965**, *140*, A1133–A1138. [doi:10.1103/PhysRev.140.A1133](https://doi.org/10.1103/PhysRev.140.A1133)
16. J. P. Perdew, K. Schmidt, *AIP Conf. Proc.* **2001**, *577*, 1–20. [doi:10.1063/1.1390175](https://doi.org/10.1063/1.1390175)
17. J. P. Perdew, K. Burke, M. Ernzerhof, *Phys. Rev. Lett.* **1996**, *77*, 3865–3868. [doi:10.1103/PhysRevLett.77.3865](https://doi.org/10.1103/PhysRevLett.77.3865)
18. A. D. Becke, *J. Chem. Phys.* **1993**, *98*, 5648–5652. [doi:10.1063/1.464913](https://doi.org/10.1063/1.464913)
19. A. J. Cohen, P. Mori-Sánchez, W. Yang, *Chem. Rev.* **2012**, *112*, 289–320. [doi:10.1021/cr200107z](https://doi.org/10.1021/cr200107z)
20. J. J. P. Stewart, *J. Mol. Model.* **2013**, *19*, 1–32. [doi:10.1007/s00894-012-1667-x](https://doi.org/10.1007/s00894-012-1667-x)
21. M. Elstner et al., *Phys. Rev. B* **1998**, *58*, 7260–7268. [doi:10.1103/PhysRevB.58.7260](https://doi.org/10.1103/PhysRevB.58.7260)
22. S. Grimme, C. Bannwarth, P. Shushkov, *J. Chem. Theory Comput.* **2017**, *13*, 1989–2009. [doi:10.1021/acs.jctc.7b00118](https://doi.org/10.1021/acs.jctc.7b00118)
23. C. Bannwarth, S. Ehlert, S. Grimme, *J. Chem. Theory Comput.* **2019**, *15*, 1652–1671. [doi:10.1021/acs.jctc.8b01176](https://doi.org/10.1021/acs.jctc.8b01176)
24. S. Spicher, S. Grimme, *Angew. Chem. Int. Ed.* **2020**, *59*, 15665–15673. [doi:10.1002/anie.202004239](https://doi.org/10.1002/anie.202004239)
25. C. Bannwarth et al., *WIREs Comput. Mol. Sci.* **2021**, *11*, e1493. [doi:10.1002/wcms.1493](https://doi.org/10.1002/wcms.1493)
26. H. Neugebauer, B. Bädorf, S. Ehlert, A. Hansen, S. Grimme, *J. Comput. Chem.* **2023**, *44*, 2120–2129. [doi:10.1002/jcc.27185](https://doi.org/10.1002/jcc.27185)
27. J. F. Stanton, R. J. Bartlett, *J. Chem. Phys.* **1993**, *98*, 7029–7039. [doi:10.1063/1.464746](https://doi.org/10.1063/1.464746)
28. R. Sarkar, P.-F. Loos, M. Boggio-Pasqua, D. Jacquemin, *J. Chem. Theory Comput.* **2022**, *18*, 2418–2436. [doi:10.1021/acs.jctc.1c01197](https://doi.org/10.1021/acs.jctc.1c01197)
29. A. Dreuw, M. Head-Gordon, *Chem. Rev.* **2005**, *105*, 4009–4037. [doi:10.1021/cr0505627](https://doi.org/10.1021/cr0505627)
30. B. G. Levine, C. Ko, J. Quenneville, T. J. Martínez, *Mol. Phys.* **2006**, *104*, 1039–1051. [doi:10.1080/00268970500417762](https://doi.org/10.1080/00268970500417762)
31. P. Pyykkö, *Annu. Rev. Phys. Chem.* **2012**, *63*, 45–64. [doi:10.1146/annurev-physchem-032511-143755](https://doi.org/10.1146/annurev-physchem-032511-143755)
32. F. Calvo, E. Pahl, M. Wormit, P. Schwerdtfeger, *Angew. Chem. Int. Ed.* **2013**, *52*, 7583–7585. [doi:10.1002/anie.201302742](https://doi.org/10.1002/anie.201302742)
33. M. Dolg, X. Cao, *Chem. Rev.* **2012**, *112*, 403–480. [doi:10.1021/cr2001383](https://doi.org/10.1021/cr2001383)
34. E. van Lenthe, E. J. Baerends, J. G. Snijders, *J. Chem. Phys.* **1993**, *99*, 4597–4610. [doi:10.1063/1.466059](https://doi.org/10.1063/1.466059)
35. M. Reiher, *WIREs Comput. Mol. Sci.* **2012**, *2*, 139–149. [doi:10.1002/wcms.67](https://doi.org/10.1002/wcms.67)
