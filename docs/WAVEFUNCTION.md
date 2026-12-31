# Comparing Wavefunction Methods

[日本語](WAVEFUNCTION_JP.md) · [Home](../index.html)

How the wavefunction methods for electron correlation work, how accurate they are, and when to use which. For the Hartree–Fock (HF) method and basis sets, see [Theory of Electronic Structure](ELECTRONIC_STRUCTURE.md).

## Contents

- [1. Overview](#1-overview)
- [2. Configuration interaction and FCI](#2-configuration-interaction-and-fci)
- [3. Perturbation theory: MP2](#3-perturbation-theory-mp2)
- [4. Coupled cluster](#4-coupled-cluster)
- [5. Breaking a bond](#5-breaking-a-bond)
- [6. Raising both method and basis set](#6-raising-both-method-and-basis-set)
- [7. Multireference methods](#7-multireference-methods)
- [8. Larger molecules](#8-larger-molecules)
- [9. Choosing a method](#9-choosing-a-method)
- [References](#references)

## 1. Overview

HF uses a single arrangement of the electrons, a configuration. More accurate methods add excited configurations, in which electrons are moved from occupied to empty orbitals. They differ in which configurations they add, and how.

Table 1. The main methods. *N* is the size of the system.

| Method | How excited configurations are added | Cost | Starting configurations |
| :--- | :--- | :--- | :--- |
| MP2 | Double excitations as a perturbation | *N*⁵ | One |
| CISD | Weights of single and double excitations found variationally | *N*⁶ | One |
| CCSD | Single and double excitations in an exponential | *N*⁶ | One |
| CCSD(T) | CCSD with triple excitations as a perturbation | *N*⁷ | One |
| FCI | Weights of all excitations found variationally | Factorial | Makes no difference |
| CASSCF | FCI within the important orbitals only | Factorial in these orbitals | Several |
| CASPT2, NEVPT2 | CASSCF with the remaining correlation as a perturbation | As above | Several |

## 2. Configuration interaction and FCI

Configuration interaction (CI) writes the wavefunction as a sum of the HF configuration Φ₀ and excited configurations [1]:

$$
|\Psi\rangle = c_0 |\Phi_0\rangle + \sum_{ia} c_i^a |\Phi_i^a\rangle + \sum_{i<j,\,a<b} c_{ij}^{ab} |\Phi_{ij}^{ab}\rangle + \cdots
$$

*i* and *j* are occupied orbitals, *a* and *b* empty ones. The indices of Φ tell which electron went where. With all excitations included, this is full configuration interaction (FCI), the exact solution of the Schrödinger equation within the chosen basis set.

### How FCI is built

1. Prepare *M* orbitals, for example from an HF calculation
2. Calculate the one- and two-electron integrals over these orbitals
3. List every way to place the electrons. The placements of the α electrons and of the β electrons are made separately and combined
4. Work out the matrix elements *H*<sub>*IJ*</sub> of the Hamiltonian between the configurations from the integrals
5. Find the lowest eigenvalue of the matrix, which is the energy of the ground state

With *N*<sub>α</sub> α electrons and *N*<sub>β</sub> β electrons, the number of configurations in step 3 is

$$
N_{\mathrm{det}} = \binom{M}{N_\alpha} \binom{M}{N_\beta}
$$

For water in cc-pVDZ, *M* = 24 and *N*<sub>α</sub> = *N*<sub>β</sub> = 5, which gives 42504², about 2 × 10⁹. Steps 4 and 5 solve the eigenvalue problem

$$
\sum_J H_{IJ}\, c_J = E\, c_I, \qquad H_{IJ} = \langle \Phi_I | \hat{H} | \Phi_J \rangle
$$

The matrix is huge, but most of its elements are 0. The Hamiltonian contains interactions between at most 2 electrons, so the element between configurations that differ in 3 or more orbitals is 0 (Slater–Condon rules). The element between the HF configuration and a single excitation is 0 as well (Brillouin's theorem).

The matrix is not even stored. Only its product with the vector of coefficients ***c*** is calculated, directly from the integrals, and repeating this leads to the lowest eigenvalue. The Davidson method [2] is the usual way to do so.

### The hydrogen molecule as an example

In the minimal basis set STO-3G, the hydrogen molecule has only 2 orbitals, the bonding σ and the antibonding σ*. Only the configurations with 2 electrons in σ and with 2 electrons in σ* contribute to the ground state, so FCI is a matrix of 2 rows and 2 columns:

$$
\mathbf{H} = \begin{pmatrix} E_{\mathrm{HF}} & K \\ K & E_2 \end{pmatrix}, \qquad E = \frac{E_{\mathrm{HF}} + E_2}{2} - \sqrt{\left(\frac{E_2 - E_{\mathrm{HF}}}{2}\right)^2 + K^2}
$$

*K* is the exchange integral between σ and σ*, and *E*<sub>2</sub> the energy of the configuration with 2 electrons in σ*.

Table 2. FCI of the hydrogen molecule (STO-3G). Energies in hartree.

| Distance | *E*<sub>HF</sub> | *E*<sub>2</sub> | *K* | FCI energy | Weight of σ² | Weight of σ*² |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.7414 Å | −1.1167 | 0.4593 | 0.1813 | −1.1373 | 98.7 % | 1.3 % |
| 3.0 Å | −0.6560 | −0.6111 | 0.2992 | −0.9336 | 53.7 % | 46.3 % |

At the equilibrium distance the HF configuration dominates. Adding the second one lowers the energy by only 0.021 hartree (13 kcal/mol). This is dynamic correlation.

At 3.0 Å both have nearly the same weight, and the HF energy is too high by 0.278 hartree (174 kcal/mol). Half of the configuration with 2 electrons in σ is ionic, with both electrons on the same atom. Mixing the two configurations cancels this part. This is static correlation.

### Truncating the expansion

CISD stops at double excitations. It is variational, so its energy never falls below the exact one. But it fails for separated molecules: when each of 2 molecules has a double excitation, the whole has a quadruple one, which CISD leaves out.

Table 3. Energy of 2 neon atoms 100 Å apart, minus twice the energy of one atom (cc-pVDZ).

| Method | Difference / kcal/mol |
| :--- | ---: |
| MP2 | 0.00 |
| CCSD | 0.00 |
| CISD | 5.62 |

The atoms do not interact, so the difference must be 0. This property is called size consistency. The error of CISD grows with the molecule, and the method is little used today.

### Approaching FCI

Most configurations have a weight of almost 0. Selected CI picks the important ones, FCIQMC samples them at random, and DMRG writes the wavefunction as a product of small matrices. They come close to FCI at a lower cost. The energy of benzene (cc-pVDZ, without the core) was estimated by comparing several such methods [3].

The Slater–Condon rules are written out in [Wavefunction Methods in Detail](WAVEFUNCTION_DETAILS.md#1-operators-and-matrix-elements).

## 3. Perturbation theory: MP2

The electrons' avoidance of each other is added to HF as a small correction. [MP2](ELECTRONIC_STRUCTURE.md#perturbation-theory-mp2) keeps only the second-order term.

- Strengths: fast, and includes dispersion
- Weaknesses: the correction becomes too large when orbital energies are close. MP2 is unsuitable for metals, long conjugated systems and bonds that are about to break

It makes the stacking of aromatic rings too strong. The interaction energy of 2 parallel, displaced benzene molecules is −2.7 kcal/mol with CCSD(T) and −5.0 kcal/mol with MP2 (basis set limit) [4].

Going to third or fourth order does not always bring the value closer to the exact one, and the series can even diverge [5]. For higher accuracy, move to coupled cluster rather than to higher orders.

SCS-MP2 scales the electron pairs of equal and of opposite spin by different factors. At the cost of MP2, it reduces the errors of reaction energies [6]. Double-hybrid functionals also mix an MP2 term into DFT.

An example of a series that diverges is in [Wavefunction Methods in Detail](WAVEFUNCTION_DETAILS.md#3-the-møllerplesset-series).

## 4. Coupled cluster

Excitations are added in an exponential [7]. CCSD [8] uses only single excitations *T*₁ and double excitations *T*₂, but the expansion contains more:

$$
e^{\hat{T}_1 + \hat{T}_2} = 1 + \hat{T}_1 + \hat{T}_2 + \frac{1}{2}\hat{T}_1^2 + \hat{T}_1\hat{T}_2 + \frac{1}{2}\hat{T}_2^2 + \cdots
$$

The *T*₂² term stands for 2 pairs of electrons excited independently. It brings in the larger part of the quadruple excitations that CISD lacks. The energy of separated molecules therefore equals the sum of separate calculations.

CCSD leaves out effects in which 3 electrons take part at once. CCSD(T) [9] adds them as a perturbation. For many molecules its error is about 1 kcal/mol, and it serves as the reference for other methods. This accuracy needs a large basis set or [extrapolation](ELECTRONIC_STRUCTURE.md#convergence-of-the-correlation-energy) to the basis set limit.

### Is it safe to use? The *T*₁ diagnostic

Coupled cluster assumes that the HF configuration dominates. The *T*₁ diagnostic in the output shows whether this holds. It is the size of the single excitations divided by the square root of the number of electrons.

Table 4. Examples of the *T*₁ diagnostic (CCSD/cc-pVTZ).

| Molecule | *T*₁ |
| :--- | ---: |
| Water | 0.007 |
| Ethylene | 0.011 |
| Carbon monoxide | 0.018 |
| Ozone | 0.028 |
| C₂ | 0.038 |

Above 0.02, doubt the result [10]. For compounds of 3d metals the guide value is 0.05 [11]. A smaller value does not guarantee safety, so check with another method too.

The equations, the origin of (T) and further diagnostics are in [Wavefunction Methods in Detail](WAVEFUNCTION_DETAILS.md#4-the-coupled-cluster-equations).

## 5. Breaking a bond

Stretching the bond of hydrogen fluoride brings out the differences between the methods.

![Energy of hydrogen fluoride as the bond is stretched](../img/bond_methods.png)

Figure 1. Energy of hydrogen fluoride as the bond is stretched (cc-pVDZ, 1s of fluorine frozen). The value of each method at the equilibrium distance, 0.917 Å, is set to 0. RHF is the HF method that puts 2 electrons into each orbital. The dashed line is NEVPT2, which starts from several configurations.

Table 5. Numbers from the calculations of Figure 1. The share of the correlation energy is that at 0.917 Å.

| Method | Correlation energy recovered | Energy to stretch to 3.0 Å / kcal/mol |
| :--- | ---: | ---: |
| RHF | 0 % | 237 |
| MP2 | 96.4 % | 149 |
| CISD | 95.8 % | 163 |
| CCSD | 98.8 % | 139 |
| CCSD(T) | 99.8 % | 110 |
| CASSCF | 11.7 % | 108 |
| NEVPT2 | 89.5 % | 130 |
| FCI | 100 % | 126 |

FCI includes all 9363600 determinants of 8 electrons in 18 orbitals. CASSCF places 8 electrons in the 5 orbitals that come from 2s and 2p of fluorine and 1s of hydrogen.

- Near the equilibrium distance, CCSD(T) is the most accurate
- Beyond 2 Å, the CCSD(T) curve passes a maximum and falls. The energy falls although the bond is broken, because the triple excitations added by perturbation become too large
- CASSCF has the right shape but lacks dynamic correlation, so the bond energy comes out too small
- NEVPT2 recovers a smaller share at the equilibrium distance, yet its whole curve is close to FCI. Its error is nearly the same at every distance and cancels in differences

Where a bond is nearly broken, several states lie close in energy, and even FCI can converge to the wrong one. Calculate several states and choose the one you want.

Chemistry needs energy differences. Errors that stay the same between the structures compared matter more than accuracy at one point.

[Inputs and outputs](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/wavefunction) of the main calculations are on GitHub.

A triple bond is treated in the same way in [Wavefunction Methods in Detail](WAVEFUNCTION_DETAILS.md#5-example-the-triple-bond-of-nitrogen).

## 6. Raising both method and basis set

The error of a calculation comes from the method and from the basis set. Improving only one leaves the error of the other.

![Error by method and basis set](../img/method_basis.png)

Figure 2. Error in the energy of the helium atom (kcal/mol), by method (vertical) and basis set cc-pV*X*Z (horizontal). The right-hand column is the limit of an infinitely large basis set.

- However large the basis set, HF does not get better than 26.4 kcal/mol, as it lacks correlation
- Even FCI has an error of 10.1 kcal/mol with the D basis set
- The top right corner is the exact solution. The limit of FCI agrees with the exact value to 0.02 kcal/mol

The exact solution here is that of the Schrödinger equation with the nucleus at rest and without relativistic effects.

### Approaching a complete basis

A basis that can describe an orbital of any shape is called complete. It needs infinitely many functions. In practice one builds a series of basis sets that grows by a fixed rule and estimates its limit (CBS).

In cc-pV*X*Z, functions that lower the correlation energy by similar amounts form one step. Each step adds one more set of functions to every angular momentum, and a first set of the next higher one.

Table 6. Sets of functions in cc-pV*X*Z.

| *X* | H, He | Number | C, N, O | Number |
| :--- | :--- | ---: | :--- | ---: |
| D | 2s1p | 5 | 3s2p1d | 14 |
| T | 3s2p1d | 14 | 4s3p2d1f | 30 |
| Q | 4s3p2d1f | 30 | 5s4p3d2f1g | 55 |
| 5 | 5s4p3d2f1g | 55 | 6s5p4d3f2g1h | 91 |
| 6 | 6s5p4d3f2g1h | 91 | 7s6p5d4f3g2h1i | 140 |

The limit is found as follows.

1. Separate the HF energy from the correlation energy
2. The HF energy converges fast, so take the value of the largest basis set
3. Extrapolate the correlation energy from the two largest basis sets with the [*X*⁻³ formula](ELECTRONIC_STRUCTURE.md#convergence-of-the-correlation-energy)
4. Add the two

Extrapolating the correlation energy of helium gives an error of 0.11 kcal/mol from T and Q, and 0.02 kcal/mol from 5 and 6. Without extrapolation, sextuple zeta is off by 0.18 kcal/mol.

- For anions and weak interactions, use the series aug-cc-pV*X*Z, which has diffuse functions
- To include the correlation of the core, use the series cc-pCV*X*Z
- D deviates too much from the rule. Extrapolate from T or larger

For molecules, FCI and a large basis set cannot be used together. MP2 in a large basis set and a higher method in a small one are combined to estimate the top right of Figure 2 ([section 8](#8-larger-molecules)).

The reason for the slow convergence, and F12 methods, are explained in [Wavefunction Methods in Detail](WAVEFUNCTION_DETAILS.md#6-the-limit-of-the-basis-set).

## 7. Multireference methods

Where several configurations are equally important, the calculation starts from several. Examples are breaking bonds, diradicals, crossings of excited states and complexes with several open-shell metals.

### CASSCF

One selects the important orbitals and electrons and performs FCI among them [12]. The selection is the active space, written CAS(*n*,*m*) for *n* electrons in *m* orbitals. The shapes of the orbitals are optimized together with the weights of the configurations.

Table 7. Examples of active spaces.

| System | Orbitals in the active space | Example |
| :--- | :--- | :--- |
| Breaking bond | Bonding and antibonding orbital | CAS(2,2) for a single bond |
| Conjugated system | All π and π* | CAS(6,6) for benzene |
| Transition metal complex | d orbitals and the ligand orbitals that mix strongly with them | 5 orbitals for 3d alone |
| n→π* excitation | Lone pair, π and π* | CAS(4,3) for formaldehyde |

- Along a reaction, keep the same orbitals in the active space from start to end
- Plot the orbitals afterwards and check that the ones you selected are still there
- Orbitals with an occupation above 1.98 or below 0.02 can often be left out
- To compare several states, optimize the orbitals for their average energy (state averaging)
- For normal CASSCF, about 16 electrons in 16 orbitals is the limit

### Adding dynamic correlation

CASSCF contains mainly static correlation. To compare energies, the dynamic correlation has to be added.

Table 8. Ways to add dynamic correlation to CASSCF.

| Method | Character |
| :--- | :--- |
| CASPT2 [13] | Widely used. Denominators can come close to 0, which needs an adjustment called a shift |
| NEVPT2 [14] | Denominators rarely come close to 0, and no adjustment is needed |
| MRCI [15] | Variational and accurate. Expensive, and not size consistent |

How the orbitals are optimized, and intruder states, are explained in [Wavefunction Methods in Detail](WAVEFUNCTION_DETAILS.md#8-density-matrices-and-casscf).

## 8. Larger molecules

Table 9. Ways to reduce the cost or the basis set problem.

| Technique | What it does | Caution |
| :--- | :--- | :--- |
| Frozen core | Leaves out the correlation of the core electrons | Default in many programs. Keep it the same in calculations to be compared |
| RI approximation | Expresses integrals over 4 orbitals through integrals over 3 | Needs an auxiliary basis set |
| DLPNO [16] | Drops distant electron pairs and treats only close ones in detail | The value depends on the thresholds |
| F12 | Puts the distance between electrons into the wavefunction | Uses its own basis sets |

DLPNO-CCSD(T) offers the thresholds LoosePNO, NormalPNO and TightPNO. Use TightPNO for weak interactions and conformer energies [17]. For systems with a small energy difference between the HOMO and the LUMO, (T1), which approximates the triple excitations less, is more accurate [18].

A lower method in a large basis set and a higher one in a small basis set can also be combined. For example, take MP2 at the basis set limit and add the difference between CCSD(T) and MP2 in a small basis set.

The thresholds of DLPNO are compared in [Wavefunction Methods in Detail](WAVEFUNCTION_DETAILS.md#7-local-correlation).

## 9. Choosing a method

Combinations for each purpose, including DFT, are in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#2-molecules-structures-and-energies).

Table 10. Methods by purpose.

| Purpose | Method |
| :--- | :--- |
| Reference values up to about 10 atoms | CCSD(T) with extrapolation to the basis set limit, or F12 |
| Energies of some tens to about 100 atoms | DLPNO-CCSD(T) on DFT structures |
| Checking DFT where CCSD(T) is too expensive | SCS-MP2, double-hybrid functionals |
| Breaking bonds, diradicals | CASSCF with NEVPT2 or CASPT2 |
| Checking multireference results on small systems | Selected CI, DMRG |

- Structures rarely need a wavefunction method. The usual way is to take the DFT structure and recalculate only the energy
- Use at least a triple-zeta basis set. CCSD(T) with double zeta can be less accurate than DFT
- Methods for excited states are listed in [Theory of Electronic Structure](ELECTRONIC_STRUCTURE.md#8-excited-states)

A dissociation energy with an error below 1 kcal/mol is put together in [Wavefunction Methods in Detail](WAVEFUNCTION_DETAILS.md#10-reaching-chemical-accuracy).

## References

1. C. D. Sherrill, H. F. Schaefer III, *Adv. Quantum Chem.* **1999**, *34*, 143–269. [doi:10.1016/S0065-3276(08)60532-8](https://doi.org/10.1016/S0065-3276%2808%2960532-8)
2. E. R. Davidson, *J. Comput. Phys.* **1975**, *17*, 87–94. [doi:10.1016/0021-9991(75)90065-0](https://doi.org/10.1016/0021-9991%2875%2990065-0)
3. J. J. Eriksen *et al.*, *J. Phys. Chem. Lett.* **2020**, *11*, 8922–8929. [doi:10.1021/acs.jpclett.0c02621](https://doi.org/10.1021/acs.jpclett.0c02621)
4. P. Jurečka, J. Šponer, J. Černý, P. Hobza, *Phys. Chem. Chem. Phys.* **2006**, *8*, 1985–1993. [doi:10.1039/B600027D](https://doi.org/10.1039/B600027D)
5. D. Cremer, *WIREs Comput. Mol. Sci.* **2011**, *1*, 509–530. [doi:10.1002/wcms.58](https://doi.org/10.1002/wcms.58)
6. S. Grimme, *J. Chem. Phys.* **2003**, *118*, 9095–9102. [doi:10.1063/1.1569242](https://doi.org/10.1063/1.1569242)
7. R. J. Bartlett, M. Musiał, *Rev. Mod. Phys.* **2007**, *79*, 291–352. [doi:10.1103/RevModPhys.79.291](https://doi.org/10.1103/RevModPhys.79.291)
8. G. D. Purvis III, R. J. Bartlett, *J. Chem. Phys.* **1982**, *76*, 1910–1918. [doi:10.1063/1.443164](https://doi.org/10.1063/1.443164)
9. K. Raghavachari, G. W. Trucks, J. A. Pople, M. Head-Gordon, *Chem. Phys. Lett.* **1989**, *157*, 479–483. [doi:10.1016/S0009-2614(89)87395-6](https://doi.org/10.1016/S0009-2614%2889%2987395-6)
10. T. J. Lee, P. R. Taylor, *Int. J. Quantum Chem.* **1989**, *36* (S23), 199–207. [doi:10.1002/qua.560360824](https://doi.org/10.1002/qua.560360824)
11. W. Jiang, N. J. DeYonker, A. K. Wilson, *J. Chem. Theory Comput.* **2012**, *8*, 460–468. [doi:10.1021/ct2006852](https://doi.org/10.1021/ct2006852)
12. B. O. Roos, P. R. Taylor, P. E. M. Siegbahn, *Chem. Phys.* **1980**, *48*, 157–173. [doi:10.1016/0301-0104(80)80045-0](https://doi.org/10.1016/0301-0104%2880%2980045-0)
13. K. Andersson, P.-Å. Malmqvist, B. O. Roos, *J. Chem. Phys.* **1992**, *96*, 1218–1226. [doi:10.1063/1.462209](https://doi.org/10.1063/1.462209)
14. C. Angeli, R. Cimiraglia, J.-P. Malrieu, *Chem. Phys. Lett.* **2001**, *350*, 297–305. [doi:10.1016/S0009-2614(01)01303-3](https://doi.org/10.1016/S0009-2614%2801%2901303-3)
15. P. G. Szalay, T. Müller, G. Gidofalvi, H. Lischka, R. Shepard, *Chem. Rev.* **2012**, *112*, 108–181. [doi:10.1021/cr200137a](https://doi.org/10.1021/cr200137a)
16. C. Riplinger, B. Sandhoefer, A. Hansen, F. Neese, *J. Chem. Phys.* **2013**, *139*, 134101. [doi:10.1063/1.4821834](https://doi.org/10.1063/1.4821834)
17. D. G. Liakos, M. Sparta, M. K. Kesharwani, J. M. L. Martin, F. Neese, *J. Chem. Theory Comput.* **2015**, *11*, 1525–1539. [doi:10.1021/ct501129s](https://doi.org/10.1021/ct501129s)
18. Y. Guo, C. Riplinger, U. Becker, D. G. Liakos, Y. Minenkov, L. Cavallo, F. Neese, *J. Chem. Phys.* **2018**, *148*, 011101. [doi:10.1063/1.5011798](https://doi.org/10.1063/1.5011798)
