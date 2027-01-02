# Wavefunction Methods in Detail

[日本語](WAVEFUNCTION_DETAILS_JP.md) · [Home](../index.html)

A closer look at the topics of [Comparing Wavefunction Methods](WAVEFUNCTION.md): the equations behind the methods, how their errors arise, and how far each can be trusted. The files of the calculated examples are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_wavefunction_details).

## Contents

- [1. Operators and matrix elements](#1-operators-and-matrix-elements)
- [2. The Hartree–Fock equations](#2-the-hartreefock-equations)
- [3. The Møller–Plesset series](#3-the-møllerplesset-series)
- [4. The coupled cluster equations](#4-the-coupled-cluster-equations)
- [5. Example: the triple bond of nitrogen](#5-example-the-triple-bond-of-nitrogen)
- [6. The limit of the basis set](#6-the-limit-of-the-basis-set)
- [7. Local correlation](#7-local-correlation)
- [8. Density matrices and CASSCF](#8-density-matrices-and-casscf)
- [9. Beyond the active space](#9-beyond-the-active-space)
- [10. Reaching chemical accuracy](#10-reaching-chemical-accuracy)
- [References](#references)

## 1. Operators and matrix elements

In second quantization, determinants are described by operators. The operator *a*<sub>*p*</sub><sup>†</sup> puts an electron into spin orbital *p*, and *a*<sub>*p*</sub> removes one. The Hamiltonian becomes

$$
\hat{H} = \sum_{pq} h_{pq}\,a_p^\dagger a_q + \frac{1}{2}\sum_{pqrs}\langle pq\vert rs\rangle\,a_p^\dagger a_q^\dagger a_s a_r
$$

*h*<sub>*pq*</sub> are the integrals of the kinetic energy and the nuclear attraction, ⟨*pq*&#124;*rs*⟩ those of the repulsion between electrons. Antisymmetry is contained in the rule that exchanging two operators changes the sign. A double excitation is written *a*<sub>*a*</sub><sup>†</sup>*a*<sub>*b*</sub><sup>†</sup>*a*<sub>*j*</sub>*a*<sub>*i*</sub>Φ₀, with *i*, *j* occupied and *a*, *b* empty.

The Hamiltonian moves at most 2 electrons, so most matrix elements are 0. The rest follow the Slater–Condon rules [1, 2]:

| Difference between the determinants | Matrix element |
| :--- | :--- |
| None | Σ<sub>*i*</sub> *h*<sub>*ii*</sub> + ½ Σ<sub>*ij*</sub> ⟨*ij*‖*ij*⟩ |
| 1 orbital (*i* → *a*) | *h*<sub>*ia*</sub> + Σ<sub>*j*</sub> ⟨*ij*‖*aj*⟩ |
| 2 orbitals (*ij* → *ab*) | ⟨*ij*‖*ab*⟩ |
| 3 or more orbitals | 0 |

The double bar stands for the integral minus its exchange counterpart.

The element for 1 orbital is the Fock matrix element *F*<sub>*ia*</sub>, and it is 0 for the converged Hartree–Fock (HF) orbitals. This is Brillouin's theorem: single excitations do not mix with the HF determinant directly. They still contribute, through the double excitations.

## 2. The Hartree–Fock equations

With orbitals built from basis functions, HF becomes a matrix equation, the Roothaan–Hall equation [3]:

$$
\mathbf{F}\mathbf{C} = \mathbf{S}\mathbf{C}\boldsymbol{\varepsilon}, \qquad F_{\mu\nu} = h_{\mu\nu} + \sum_{\lambda\sigma} P_{\lambda\sigma}\left[(\mu\nu\vert\lambda\sigma) - \frac{1}{2}(\mu\lambda\vert\nu\sigma)\right]
$$

***C*** holds the orbital coefficients, ***S*** the overlap of the basis functions and ***P*** the density matrix. ***F*** depends on ***P***, so the equation is solved by iteration. The ***F*** given here is the one for closed shells.

| Form | Orbitals | Property |
| :--- | :--- | :--- |
| RHF | The same for both spins, all doubly occupied | For closed shells. Bonds do not dissociate correctly |
| UHF | Different for each spin | Lower energy for open shells. Not a pure spin state |
| ROHF | The same for both spins, some singly occupied | A pure spin state. The orbital energies are not uniquely defined |

For a stretched bond, UHF gives a lower energy than RHF beyond a certain distance. The energy is then reasonable, but the state is a mixture of spins (see [broken symmetry](DFT_DETAILS.md#6-static-correlation-and-broken-symmetry)), and corrections such as MP2 that start from it converge poorly.

## 3. The Møller–Plesset series

The Hamiltonian is split into the sum of the Fock operators and the rest, and the rest is multiplied by *λ*:

$$
\hat{H}(\lambda) = \hat{F} + \lambda\,(\hat{H}-\hat{F}), \qquad E(\lambda) = E^{(0)} + \lambda E^{(1)} + \lambda^2 E^{(2)} + \cdots
$$

*λ* = 1 is the real system. *E*<sup>(0)</sup> + *E*<sup>(1)</sup> is the HF energy, and MP2 stops at the next term. The series converges only if *E*(*λ*) has no singularity, even at complex or negative *λ*, within the circle of radius 1. With diffuse functions it can diverge even for simple closed-shell systems such as the neon atom [4].

The hydrogen molecule in a minimal basis set has only 2 configurations ([the example of FCI](WAVEFUNCTION.md#the-hydrogen-molecule-as-an-example)), so the series can be calculated to any order.

![Møller–Plesset series for the hydrogen molecule](../img/mp_series.png)

Figure 1. Error of the Møller–Plesset series for H₂ (STO-3G), against FCI in the same basis set.

- At 0.7414 Å, each order reduces the error to about a third: 12.9 kcal/mol for HF, 4.7 for MP2 and 0.5 for MP4
- At 3.0 Å, the error of MP2, 33 kcal/mol, is smaller than the 174 kcal/mol of HF, but higher orders oscillate with growing size. MP7 is off by 270 kcal/mol
- The nearest singularity lies at a distance of 2.5 at 0.7414 Å and 0.57 at 3.0 Å. Below 1, the series diverges

MP2 is therefore safe only when the gap between occupied and empty orbitals is large. If it is small, higher orders do not help.

## 4. The coupled cluster equations

The wavefunction is the exponential of an excitation operator acting on the HF determinant. Multiplying the Schrödinger equation from the left by the inverse exponential gives a transformed Hamiltonian:

$$
\bar{H} = e^{-\hat{T}}\hat{H}e^{\hat{T}}, \qquad E = \langle\Phi_0\vert\bar{H}\vert\Phi_0\rangle, \qquad \langle\Phi_i^a\vert\bar{H}\vert\Phi_0\rangle = 0, \qquad \langle\Phi_{ij}^{ab}\vert\bar{H}\vert\Phi_0\rangle = 0
$$

The last two conditions determine the amplitudes of CCSD. There is one equation for each amplitude, and they contain products of up to 4 amplitudes. The expansion of the transformed Hamiltonian ends exactly there, because the Hamiltonian contains only 2-electron interactions. The energy itself needs only the single and double amplitudes:

$$
E = E_{\mathrm{HF}} + \frac{1}{4}\sum_{ijab}\langle ij\Vert ab\rangle\left(t_{ij}^{ab} + 2\,t_i^a t_j^b\right)
$$

The energy is not found variationally, so it can lie below the exact one.

### Size consistency and size extensivity

For two separated systems A and B, the operators add, and the exponential becomes a product:

$$
e^{\hat{T}_A+\hat{T}_B}\Phi_0 = \left(e^{\hat{T}_A}\Phi_A\right)\left(e^{\hat{T}_B}\Phi_B\right) \quad\Rightarrow\quad E_{AB} = E_A + E_B
$$

- Size consistency: the energy of separated fragments is the sum of their energies. The HF reference must also separate correctly
- Size extensivity: the energy grows in proportion to the number of units, also when they interact

MP*n* and coupled cluster are size extensive at every truncation. In CISD, the share of the correlation energy that is recovered falls toward 0 as the system grows.

### Why (T) works, and when it fails

CCSD(T) [5] calculates the triple excitations once, from the converged CCSD amplitudes. The denominator is a difference of orbital energies:

$$
t_{ijk}^{abc} \approx \frac{\langle\Phi_{ijk}^{abc}\vert(\hat{H}-\hat{F})\,\hat{T}_2\vert\Phi_0\rangle}{\varepsilon_i+\varepsilon_j+\varepsilon_k-\varepsilon_a-\varepsilon_b-\varepsilon_c}
$$

The energy contains the fourth-order term of the triples and a fifth-order term that couples them to the single excitations. The second usually has the opposite sign and keeps the triples from being overestimated. Both terms arise together when the starting point is the CCSD solution instead of the HF determinant [6]. What is still missing, the rest of the triples and the quadruples, often cancels in part.

If the gap is small, the denominator is small and the correction becomes far too large. The CCSD amplitudes are poor in the same cases.

### Diagnostics

| Quantity | What it measures | Sign of trouble |
| :--- | :--- | :--- |
| *T*₁ [7] | Average size of the single amplitudes | Above 0.02 |
| *D*₁ [8] | Largest effect of the single amplitudes on one orbital | Above 0.05 |
| Largest double amplitude | Weight of one double excitation | Above about 0.1 |
| Natural occupation numbers | How far orbitals are from 2 or 0 | Between about 0.1 and 1.9 |

*T*₁ mainly shows that the orbitals are not suitable. It is an average, so a problem in one part of a large molecule can be hidden. Compare several of them.

## 5. Example: the triple bond of nitrogen

![Dissociation of the nitrogen molecule](../img/n2_dissociation.png)

Figure 2. N₂ with cc-pVDZ. (a) Energy relative to 2 separated atoms, calculated with the same method (UHF atoms for RHF). (b) Occupation numbers of the σ, π, π* and σ* natural orbitals in CASSCF with 6 electrons in 6 orbitals.

| Distance | CCSD(T) (kcal/mol) | NEVPT2 (kcal/mol) | *T*₁ | Largest double amplitude | Occupation of π* |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1.0977 Å | −199.7 | −199.3 | 0.012 | 0.08 | 0.06 |
| 1.4 Å | −133.7 | −135.9 | 0.021 | 0.18 | 0.14 |
| 1.8 Å | −33.7 | −36.2 | 0.033 | 0.32 | 0.49 |
| 2.2 Å | −99.7 | −5.8 | 0.045 | 0.62 | 0.84 |
| 3.0 Å | −321.5 | −0.6 | 0.055 | 0.86 | 0.98 |

- CCSD(T) based on RHF breaks down from about 2 Å. At 1.4 Å, *T*₁ and the double amplitude are already above their limits, while the difference from NEVPT2 is still only about 2 kcal/mol. The limits call for a check; they do not prove an error
- The occupation numbers show the triple bond opening into 6 unpaired electrons. The π bonds break before the σ bond
- UHF dissociates correctly but has a hump of 9 kcal/mol near 1.8 Å. ⟨*S*²⟩ is 3.00 at 3.0 Å, while a singlet has 0

## 6. The limit of the basis set

### The cusp

When 2 electrons of opposite spin meet, the repulsion becomes infinite, and the wavefunction must have a kink to compensate for it. Kato's condition [9] gives its slope, with *r*₁₂ the distance between the electrons and the bar an average over directions:

$$
\left.\frac{\partial\bar{\Psi}}{\partial r_{12}}\right\vert_{r_{12}=0} = \frac{1}{2}\,\Psi(r_{12}=0)
$$

Products of orbitals are smooth there. Functions of higher and higher angular momentum approach the kink slowly, which is the origin of the *X*⁻³ behavior of the correlation energy [10]. HF has no such kink and converges much faster.

### Explicitly correlated methods

F12 methods add functions that contain the distance *r*₁₂ itself, usually with the factor [11]

$$
f(r_{12}) = -\frac{1}{\gamma}\,e^{-\gamma r_{12}}
$$

*γ* is a constant near 1 in atomic units. The factor describes the short range, and the orbitals only the rest. The many-electron integrals that appear are broken into 2-electron integrals with a further auxiliary basis (CABS). Special basis sets such as cc-pV*X*Z-F12 are optimized for this purpose [12].

The table compares errors in the correlation energy of water, without the core. The reference is extrapolated from cc-pVQZ and cc-pV5Z.

| Basis set | Error of CCSD (kcal/mol) | Error of (T) (kcal/mol) |
| :--- | ---: | ---: |
| cc-pVDZ | 55.2 | 4.4 |
| cc-pVTZ | 20.0 | 1.5 |
| cc-pVQZ | 8.3 | 0.7 |
| cc-pV5Z | 4.3 | 0.3 |
| Extrapolated from cc-pVTZ and cc-pVQZ | −0.2 | 0.1 |
| cc-pVDZ-F12 with F12 | 8.5 | 1.9 |
| cc-pVTZ-F12 with F12 | 3.3 | 0.7 |
| cc-pVQZ-F12 with F12 | 1.4 | 0.4 |

With F12, the CCSD part is about as accurate as with an ordinary basis set whose *X* is 2 larger. (T) does not benefit and needs a large basis set or extrapolation. It is also common to multiply (T) by the ratio by which CCSD improves [13]. The reference itself is uncertain by nearly 1 kcal/mol.

### Core electrons

Core electrons are left out of the correlation treatment by default. The usual cc-pV*X*Z sets have no functions to describe them, so correlating the core with these sets gives an unreliable result. Use cc-pCV*X*Z or cc-pwCV*X*Z, and take the difference between calculations with and without the core in the same basis set.

## 7. Local correlation

The correlation of 2 electrons falls off as *R*⁻⁶ with their distance *R*. With localized occupied orbitals, most pairs in a large molecule can therefore be neglected or treated approximately. For the remaining pairs, a small set of empty orbitals suitable for each pair is made. The approximate MP2 amplitudes ***T*** of the pair *ij* give a density, whose eigenvectors are the pair natural orbitals (PNOs):

$$
\mathbf{D}^{ij} = \frac{1}{1+\delta_{ij}}\left(\tilde{\mathbf{T}}^{ij\dagger}\mathbf{T}^{ij} + \tilde{\mathbf{T}}^{ij}\mathbf{T}^{ij\dagger}\right), \qquad \tilde{\mathbf{T}}^{ij} = 2\mathbf{T}^{ij} - \mathbf{T}^{ij\top}, \qquad \mathbf{D}^{ij}\mathbf{d}_a = n_a\,\mathbf{d}_a
$$

Only PNOs whose occupation number *n*<sub>*a*</sub> is above a threshold are kept. In DLPNO [14], each pair is also restricted to atoms near it (its domain), so the cost grows almost linearly with size. The main thresholds are [15]:

| Setting | Occupation number of PNOs | Pair energy (hartree) |
| :--- | ---: | ---: |
| LoosePNO | 10⁻⁶ | 10⁻³ |
| NormalPNO | 3.33 × 10⁻⁷ | 10⁻⁴ |
| TightPNO | 10⁻⁷ | 10⁻⁵ |

The table compares DLPNO-CCSD(T) with CCSD(T) without these approximations, both with cc-pVTZ. The first 2 columns are errors for benzene, the third for the reaction 3 C₂H₂ → C₆H₆, whose energy is −152.5 kcal/mol.

| Setting | CCSD (kcal/mol) | Triples (kcal/mol) | Reaction energy (kcal/mol) |
| :--- | ---: | ---: | ---: |
| LoosePNO, (T0) | −2.5 | 3.0 | −0.4 |
| NormalPNO, (T0) | 0.0 | 2.2 | 0.9 |
| TightPNO, (T0) | −0.3 | 1.8 | 0.5 |
| NormalPNO, (T1) | 0.0 | 0.6 | 0.8 |

- NormalPNO gives 99.7% of the correlation energy. The missing 0.3% is still 2.2 kcal/mol, of which part cancels in the reaction energy
- The small error of LoosePNO is an accident: the errors of CCSD and of the triples have opposite signs
- With TightPNO, most of the error comes from the triples

The triples have 2 forms. (T0) ignores the coupling between occupied orbitals in the Fock matrix, and (T1) [16] includes it by iteration.

### Settings in practice

**Auxiliary basis sets**

| Auxiliary basis | Used for | Examples |
| :--- | :--- | :--- |
| /C | Correlation in MP2 and coupled cluster | cc-pVTZ/C for cc-pVTZ, def2-TZVPP/C for def2-TZVPP |
| /J, /JK | Integrals of HF and DFT | def2/J, cc-pVTZ/JK |
| Generated automatically (AutoAux in ORCA) | Elements or basis sets without a dedicated one | |

Use a /C of the same family as the orbital basis, of the same size or one step larger. For aug-cc-pVTZ, which has diffuse functions, use aug-cc-pVTZ/C. Errors of the auxiliary basis mostly cancel in energy differences. If in doubt, enlarge /C by one step and confirm that the difference does not change.

**Errors of the PNOs and domains**

Truncation errors grow with the system and become visible in interactions between large molecules.

- Look at the difference between NormalPNO and TightPNO. If it is larger than the accuracy needed, TightPNO is not sufficient either
- The limit in the number of PNOs can be estimated from 2 calculations [17]. *E*<sub>6</sub> and *E*<sub>7</sub> are the correlation energies with occupation thresholds of 10⁻⁶ and 10⁻⁷ for the PNOs, with all other settings at TightPNO

$$
E_{\mathrm{CPS}} = E_6 + 1.5\,(E_7 - E_6)
$$

- This removes only the error in the number of PNOs. The error of the domains, the range of atoms used for each electron pair, remains. If in doubt, compare with CCSD(T) on a small model
- Use the same settings for all structures compared. When the domains change along a reaction coordinate, the energy can show small steps
- Differences between extended and folded structures are affected by both dispersion and BSSE. Tighten both the basis set and the PNO threshold to check

<details markdown="1">
<summary>Input (ORCA)</summary>

An ORCA input. For the calculation with 10⁻⁷, leave out the `%mdci` line.

```text
! DLPNO-CCSD(T1) cc-pVTZ cc-pVTZ/C TightPNO TightSCF
%mdci TCutPNO 1e-6 end
```

</details>

**Open-shell molecules**

Open-shell DLPNO-CCSD [18] and its triples [19] can be used when a single determinant describes the high-spin state.

- ORCA makes quasi-restricted orbitals (QROs) from UHF, so the spin contamination of UHF does not enter directly. Whether the UHF converged to the intended state has to be checked separately
- Transition metals often have several SCF solutions. Change the initial orbitals, and check for the lowest solution and the occupation of the *d* orbitals. Starting from DFT orbitals is another comparison
- Calculations that start from a broken-symmetry solution do not necessarily give meaningful values. For antiferromagnetic coupling and singlet diradicals, use CASSCF and NEVPT2
- For differences between spin states, use (T1) for the triples, and look at the [diagnostics](#diagnostics) in both states
- In reactions that compare radicals with closed-shell molecules, fewer errors cancel. Use TightPNO and extrapolate to the basis-set limit

**Procedure**

1. Calculate the structure and vibrations with DFT
2. Check the HF solution
3. Calculate with TightPNO, (T1) and a triple-zeta basis set, and look at the *T*₁ diagnostic
4. Calculate up to quadruple zeta and extrapolate to the [limit of the basis set](#6-the-limit-of-the-basis-set)
5. Report the difference between PNO thresholds as an estimate of the error
6. Add the thermal corrections of DFT and solvation. Their errors are often larger than that of the electronic energy

## 8. Density matrices and CASSCF

The one-electron density matrix summarizes a wavefunction of any form:

$$
D_{pq} = \langle\Psi\vert a_p^\dagger a_q\vert\Psi\rangle, \qquad \mathbf{D}\,\mathbf{u}_i = n_i\,\mathbf{u}_i
$$

Its eigenvectors are the natural orbitals [20], and the eigenvalues *n*<sub>*i*</sub> their occupation numbers. Summed over spin, these lie between 0 and 2. A single closed-shell determinant gives only 2 and 0. Natural orbitals make the CI expansion compact and show which orbitals belong in the active space.

CASSCF [21] minimizes the energy with respect to both the CI coefficients and the orbitals:

$$
E = \sum_{pq} h_{pq}D_{pq} + \frac{1}{2}\sum_{pqrs}(pq\vert rs)\,\Gamma_{pqrs}
$$

*Γ* is the two-electron density matrix. The energy does not change when orbitals are mixed within the doubly occupied, the active or the empty group. Only rotations between the groups count. There are often several minima, so the result depends on the starting orbitals.

- Start from natural orbitals of a cheaper method, such as UHF or MP2, and take those with occupation numbers clearly different from 2 and 0
- Occupation numbers very close to 2 or 0 make convergence difficult, because the energy hardly depends on that rotation
- Add bonding and antibonding orbitals in pairs
- When comparing structures, check that the orbitals change continuously

If several states are close in energy, optimizing one of them can switch to another. In a state average, the weighted sum of the energies is minimized:

$$
E_{\mathrm{SA}} = \sum_I w_I E_I, \qquad \sum_I w_I = 1
$$

One set of orbitals then serves all states, and none of them is optimal for a single state.

## 9. Beyond the active space

### Perturbation theory and intruder states

Second-order perturbation theory on a CASSCF wavefunction Ψ₀ adds configurations Ψ<sub>*k*</sub> outside the active space:

$$
E^{(2)} = -\sum_k \frac{\lvert\langle\Psi_k\vert\hat{H}\vert\Psi_0\rangle\rvert^2}{E_k^{(0)}-E_0^{(0)}}
$$

CASPT2 uses a Fock-like operator for the energies in the denominator. Some *E*<sub>*k*</sub><sup>(0)</sup> can then come close to *E*<sub>0</sub><sup>(0)</sup> by accident. The term becomes very large, and the potential energy curve shows a spike. Such an intruder state is treated in 2 ways:

- A level shift adds a constant to the denominator and corrects for it afterwards [22]
- The IPEA shift changes the energies of the active orbitals. It corrects a tendency to favor open-shell states [23]

Both change the result, so state the values used. NEVPT2 [24] uses the Dyall Hamiltonian [25], which contains the repulsion between the active electrons. The denominators then stay away from 0, and no shift is needed.

### Larger active spaces

| Method | Idea | Suited for |
| :--- | :--- | :--- |
| MRCI | Variational singles and doubles on top of several configurations | Small molecules. A correction for size consistency (+Q) is added |
| DMRG [26] | The orbitals are put in a row, and the wavefunction is written as a product of matrices of limited size *m* | Long, chain-like active spaces, some tens of orbitals |
| Selected CI [27] | Determinants are added in order of their estimated importance | A few large weights and many small ones |

DMRG and selected CI replace the FCI step, and approach it as *m* or the number of determinants grows. The value is extrapolated from several sizes. Dynamic correlation outside the active space must still be added.

## 10. Reaching chemical accuracy

CCSD(T) alone is not enough to bring the error of a dissociation energy down to 1 kcal/mol. High-accuracy schemes such as HEAT [28] and W4 [29] calculate each contribution separately, with the basis set it needs, and add them up.

The dissociation energy of N₂ → 2N, put together in this way:

| Contribution | Basis set | kcal/mol |
| :--- | :--- | ---: |
| HF | cc-pV5Z | 115.4 |
| Correlation of CCSD | Extrapolated from cc-pVQZ and cc-pV5Z | 102.2 |
| (T) | Extrapolated from cc-pVQZ and cc-pV5Z | 9.5 |
| Core correlation | Extrapolated from cc-pCVTZ and cc-pCVQZ | 1.0 |
| Relativity (DKH2) | cc-pVQZ, cc-pVQZ-DK | −0.1 |
| Zero-point energy (experiment [30]) | | −3.4 |
| Sum (0 K) | | 224.6 |
| Experiment [31] | | 224.9 |

HF, without correlation, gives only about half of the dissociation energy. CCSD(T)/cc-pVTZ with no extrapolation gives 216.1 instead of 227.0 kcal/mol for the terms up to (T), an error of 11 kcal/mol.

- The contributions of the core, relativity and the zero-point energy largely cancel in many reactions. They matter most when bonds are broken into atoms
- With heavier elements, relativity becomes one of the largest terms ([Relativistic effects](ELECTRONIC_STRUCTURE.md#9-relativistic-effects)). Atoms with an open p or d shell often need spin–orbit coupling as well
- Beyond this level, higher excitations (full triples, quadruples) and the coupling between electrons and nuclei are included

## References

1. J. C. Slater, *Phys. Rev.* **1929**, *34*, 1293–1322. [doi:10.1103/PhysRev.34.1293](https://doi.org/10.1103/PhysRev.34.1293)
2. E. U. Condon, *Phys. Rev.* **1930**, *36*, 1121–1133. [doi:10.1103/PhysRev.36.1121](https://doi.org/10.1103/PhysRev.36.1121)
3. C. C. J. Roothaan, *Rev. Mod. Phys.* **1951**, *23*, 69–89. [doi:10.1103/RevModPhys.23.69](https://doi.org/10.1103/RevModPhys.23.69)
4. J. Olsen, O. Christiansen, H. Koch, P. Jørgensen, *J. Chem. Phys.* **1996**, *105*, 5082–5090. [doi:10.1063/1.472352](https://doi.org/10.1063/1.472352)
5. K. Raghavachari, G. W. Trucks, J. A. Pople, M. Head-Gordon, *Chem. Phys. Lett.* **1989**, *157*, 479–483. [doi:10.1016/S0009-2614(89)87395-6](https://doi.org/10.1016/S0009-2614(89)87395-6)
6. J. F. Stanton, *Chem. Phys. Lett.* **1997**, *281*, 130–134. [doi:10.1016/S0009-2614(97)01144-5](https://doi.org/10.1016/S0009-2614(97)01144-5)
7. T. J. Lee, P. R. Taylor, *Int. J. Quantum Chem.* **1989**, *36 (S23)*, 199–207. [doi:10.1002/qua.560360824](https://doi.org/10.1002/qua.560360824)
8. C. L. Janssen, I. M. B. Nielsen, *Chem. Phys. Lett.* **1998**, *290*, 423–430. [doi:10.1016/S0009-2614(98)00504-1](https://doi.org/10.1016/S0009-2614(98)00504-1)
9. T. Kato, *Commun. Pure Appl. Math.* **1957**, *10*, 151–177. [doi:10.1002/cpa.3160100201](https://doi.org/10.1002/cpa.3160100201)
10. T. Helgaker, W. Klopper, H. Koch, J. Noga, *J. Chem. Phys.* **1997**, *106*, 9639–9646. [doi:10.1063/1.473863](https://doi.org/10.1063/1.473863)
11. W. Klopper, F. R. Manby, S. Ten-no, E. F. Valeev, *Int. Rev. Phys. Chem.* **2006**, *25*, 427–468. [doi:10.1080/01442350600799921](https://doi.org/10.1080/01442350600799921)
12. K. A. Peterson, T. B. Adler, H.-J. Werner, *J. Chem. Phys.* **2008**, *128*, 084102. [doi:10.1063/1.2831537](https://doi.org/10.1063/1.2831537)
13. K. A. Peterson, M. K. Kesharwani, J. M. L. Martin, *Mol. Phys.* **2015**, *113*, 1551–1558. [doi:10.1080/00268976.2014.985755](https://doi.org/10.1080/00268976.2014.985755)
14. C. Riplinger, P. Pinski, U. Becker, E. F. Valeev, F. Neese, *J. Chem. Phys.* **2016**, *144*, 024109. [doi:10.1063/1.4939030](https://doi.org/10.1063/1.4939030)
15. D. G. Liakos, M. Sparta, M. K. Kesharwani, J. M. L. Martin, F. Neese, *J. Chem. Theory Comput.* **2015**, *11*, 1525–1539. [doi:10.1021/ct501129s](https://doi.org/10.1021/ct501129s)
16. Y. Guo, C. Riplinger, U. Becker, D. G. Liakos, Y. Minenkov, L. Cavallo, F. Neese, *J. Chem. Phys.* **2018**, *148*, 011101. [doi:10.1063/1.5011798](https://doi.org/10.1063/1.5011798)
17. A. Altun, F. Neese, G. Bistoni, *J. Chem. Theory Comput.* **2020**, *16*, 6142–6149. [doi:10.1021/acs.jctc.0c00344](https://doi.org/10.1021/acs.jctc.0c00344)
18. M. Saitow, U. Becker, C. Riplinger, E. F. Valeev, F. Neese, *J. Chem. Phys.* **2017**, *146*, 164105. [doi:10.1063/1.4981521](https://doi.org/10.1063/1.4981521)
19. Y. Guo, C. Riplinger, D. G. Liakos, U. Becker, M. Saitow, F. Neese, *J. Chem. Phys.* **2020**, *152*, 024116. [doi:10.1063/1.5127550](https://doi.org/10.1063/1.5127550)
20. P.-O. Löwdin, *Phys. Rev.* **1955**, *97*, 1474–1489. [doi:10.1103/PhysRev.97.1474](https://doi.org/10.1103/PhysRev.97.1474)
21. B. O. Roos, P. R. Taylor, P. E. M. Siegbahn, *Chem. Phys.* **1980**, *48*, 157–173. [doi:10.1016/0301-0104(80)80045-0](https://doi.org/10.1016/0301-0104(80)80045-0)
22. B. O. Roos, K. Andersson, *Chem. Phys. Lett.* **1995**, *245*, 215–223. [doi:10.1016/0009-2614(95)01010-7](https://doi.org/10.1016/0009-2614(95)01010-7)
23. G. Ghigo, B. O. Roos, P.-Å. Malmqvist, *Chem. Phys. Lett.* **2004**, *396*, 142–149. [doi:10.1016/j.cplett.2004.08.032](https://doi.org/10.1016/j.cplett.2004.08.032)
24. C. Angeli, R. Cimiraglia, S. Evangelisti, T. Leininger, J.-P. Malrieu, *J. Chem. Phys.* **2001**, *114*, 10252–10264. [doi:10.1063/1.1361246](https://doi.org/10.1063/1.1361246)
25. K. G. Dyall, *J. Chem. Phys.* **1995**, *102*, 4909–4918. [doi:10.1063/1.469539](https://doi.org/10.1063/1.469539)
26. S. R. White, *Phys. Rev. Lett.* **1992**, *69*, 2863–2866. [doi:10.1103/PhysRevLett.69.2863](https://doi.org/10.1103/PhysRevLett.69.2863)
27. B. Huron, J.-P. Malrieu, P. Rancurel, *J. Chem. Phys.* **1973**, *58*, 5745–5759. [doi:10.1063/1.1679199](https://doi.org/10.1063/1.1679199)
28. A. Tajti, P. G. Szalay, A. G. Császár, M. Kállay, J. Gauss, E. F. Valeev, B. A. Flowers, J. Vázquez, J. F. Stanton, *J. Chem. Phys.* **2004**, *121*, 11599–11613. [doi:10.1063/1.1811608](https://doi.org/10.1063/1.1811608)
29. A. Karton, E. Rabinovich, J. M. L. Martin, B. Ruscic, *J. Chem. Phys.* **2006**, *125*, 144108. [doi:10.1063/1.2348881](https://doi.org/10.1063/1.2348881)
30. K. K. Irikura, *J. Phys. Chem. Ref. Data* **2007**, *36*, 389–397. [doi:10.1063/1.2436891](https://doi.org/10.1063/1.2436891)
31. X. Tang, Y. Hou, C. Y. Ng, B. Ruscic, *J. Chem. Phys.* **2005**, *123*, 074330. [doi:10.1063/1.1995699](https://doi.org/10.1063/1.1995699)
