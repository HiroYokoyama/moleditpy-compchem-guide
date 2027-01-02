# Excited States in Detail

[日本語](EXCITED_DETAILS_JP.md) · [Home](../index.html)

This page explains the ideas behind [Excited states](ELECTRONIC_STRUCTURE.md#8-excited-states) more deeply: which energy a calculation gives, how TD-DFT works and where its errors come from, and what happens after the light is absorbed. The methods to try first are in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#3-molecules-spectra-and-excited-states).

## Contents

- [1. The energies of absorption and emission](#1-the-energies-of-absorption-and-emission)
- [2. Linear response and TD-DFT](#2-linear-response-and-td-dft)
- [3. The shape and strength of a band](#3-the-shape-and-strength-of-a-band)
- [4. Valence, Rydberg and charge-transfer states](#4-valence-rydberg-and-charge-transfer-states)
- [5. Singlets and triplets](#5-singlets-and-triplets)
- [6. The character of a state](#6-the-character-of-a-state)
- [7. Solvent](#7-solvent)
- [8. After absorption](#8-after-absorption)
- [9. Crossings of states](#9-crossings-of-states)
- [10. Other methods](#10-other-methods)
- [11. Differences between methods](#11-differences-between-methods)
- [References](#references)

## 1. The energies of absorption and emission

Nuclei hardly move while a molecule absorbs light. This is the Franck–Condon principle: electrons are much lighter than nuclei and move much faster. In Figure 1(a), absorption is an arrow straight up, with no change of the structure. The excitation energy at the structure of the ground state is therefore called vertical. Afterwards the structure relaxes on the surface of the excited state.

![Absorption and emission between two states](../img/franck_condon.png)

Figure 1. (a) Energies of two states against the structure, with the vibrational levels. (b) Bands of absorption and emission, for 2 harmonic states with the same frequency (0.16 eV) and *S* = 1.8 (section 3).

| Energy | Structures | What it is compared with |
| :--- | :--- | :--- |
| Vertical absorption | Both states at the ground-state minimum | Approximately the maximum of the absorption band |
| Adiabatic | Each state at its own minimum | |
| 0-0 | Adiabatic, plus the difference in zero-point energy | The 0-0 line of a resolved spectrum |
| Vertical emission | Both states at the excited-state minimum | Approximately the maximum of the fluorescence band |

Only the 0-0 energy is an exact counterpart of a measured line. For the first singlet state of formaldehyde (n→π\*), TD-DFT (PBE0/aug-cc-pVTZ) gives:

| Energy | Value (eV) |
| :--- | ---: |
| Vertical absorption | 4.00 |
| Adiabatic | 3.73 |
| 0-0 | 3.64 |
| Vertical emission | 3.14 |

The C=O bond grows from 1.197 to 1.283 Å and the molecule becomes pyramidal, so absorption and emission are far apart. The measured 0-0 line lies at 3.50 eV [1].

![The n and π* orbitals of formaldehyde](../img/ch2o_orbitals.png)

Figure 2. The n orbital (HOMO), which the electron leaves in this excitation, and the π\* orbital (LUMO), which it enters. PBE0/def2-TZVP, surfaces at ±0.06. Oxygen is red, carbon black and hydrogen white; the colors of the surfaces show the sign of the orbital. Drawn with [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer).

The n orbital lies in the plane of the molecule, and the π\* orbital above and below it. The π\* orbital has a node between C and O, so an electron in it weakens the C=O bond.

### Vertical and adiabatic energies

***R***<sub>g</sub> and ***R***<sub>e</sub> are the optimized structures of the ground and the excited state, and *E*<sub>g</sub> and *E*<sub>e</sub> the energies of these states.

$$
\begin{aligned}
E_{\mathrm{abs}} &= E_{\mathrm{e}}(\mathbf{R}_{\mathrm{g}}) - E_{\mathrm{g}}(\mathbf{R}_{\mathrm{g}}) \\
E_{\mathrm{ad}} &= E_{\mathrm{e}}(\mathbf{R}_{\mathrm{e}}) - E_{\mathrm{g}}(\mathbf{R}_{\mathrm{g}}) \\
E_{\mathrm{em}} &= E_{\mathrm{e}}(\mathbf{R}_{\mathrm{e}}) - E_{\mathrm{g}}(\mathbf{R}_{\mathrm{e}})
\end{aligned}
$$

A vertical energy is the difference between the two states at one structure. The adiabatic energy is the difference in height between the two minima. They differ by the relaxation energy, which is released when the structure changes.

| Difference | Meaning | Example above (eV) |
| :--- | :--- | ---: |
| *E*<sub>abs</sub> − *E*<sub>ad</sub> | Relaxation on the surface of the excited state | 0.27 |
| *E*<sub>ad</sub> − *E*<sub>em</sub> | Relaxation on the surface of the ground state, after emission | 0.59 |
| *E*<sub>abs</sub> − *E*<sub>em</sub> | The sum of both, an estimate of the Stokes shift | 0.86 |

Relaxation energies are not negative, so *E*<sub>abs</sub> ≥ *E*<sub>ad</sub> ≥ *E*<sub>em</sub> always holds. The three are close in a rigid molecule, and far apart if excitation changes the structure much.

The question decides which one to use.

| Question | Energy to use |
| :--- | :--- |
| Color or wavelength of the absorption | Vertical absorption |
| Color or wavelength of the emission | Vertical emission |
| Energy stored in the excited state. Whether energy or electron transfer can occur | 0-0 (adiabatic if it is not available) |
| Accuracy of a method against experiment | 0-0 |

- **The maximum of the absorption band tends to lie below the vertical energy**: in Figure 1(b), the vertical energy is 0.29 eV above the 0-0 line, and the maximum 0.16 eV above it
- **The difference in zero-point energy is usually negative**: excitation weakens bonds and lowers the frequencies. In the example above it is −0.09 eV
- **The adiabatic energy is not related to the adiabatic approximation**: the approximation in TD-DFT ([section 2](#2-linear-response-and-td-dft)) is about the functional, not about the relaxation of the structure

### The 0-0 energy

Even at its minimum, a molecule vibrates with the zero-point energy (ZPE). The 0-0 energy is the difference between the lowest vibrational levels of the two states.

$$
E_{0\text{-}0} = E_{\mathrm{ad}} + \left[\mathrm{ZPE}_{\mathrm{e}} - \mathrm{ZPE}_{\mathrm{g}}\right]
$$

It is the line of lowest energy in absorption and of highest energy in emission, where the two bands overlap (Figure 1(b)). Lines from thermally excited vibrational levels are left out here.

**From experiment**

- Gas or cold sample: read it directly from the resolved lines
- Solution: estimate it from the crossing point of the absorption and fluorescence spectra, scaled to the same height
- Phosphorescence: measure at low temperature and take the band of highest energy
- If the structure changes much, the 0-0 line can be too weak to see. Taking the edge of the band as the 0-0 line can then be wrong

**From a calculation**

- Optimize both states and calculate the frequencies with the same method. Frequencies of an excited state take long with numerical derivatives
- Check that neither state has an imaginary frequency
- For a large molecule without frequencies, use the adiabatic energy instead. It tends to be too high by the difference in zero-point energy

## 2. Linear response and TD-DFT

The Runge–Gross theorem extends DFT to potentials that change with time [2]. For a weak field, the first-order change of the density is enough. The density responds infinitely strongly at the excitation energies *ω*, and this condition leads to the Casida equations [3]:

$$
\begin{pmatrix}\mathbf{A} & \mathbf{B}\\ \mathbf{B} & \mathbf{A}\end{pmatrix}\begin{pmatrix}\mathbf{X}\\ \mathbf{Y}\end{pmatrix} = \omega\begin{pmatrix}\mathbf{1} & \mathbf{0}\\ \mathbf{0} & -\mathbf{1}\end{pmatrix}\begin{pmatrix}\mathbf{X}\\ \mathbf{Y}\end{pmatrix}
$$

***X*** contains excitations from occupied orbitals *i* to empty orbitals *a*, and ***Y*** the reverse, which are allowed because the ground state is correlated. In the spin-orbital basis, for a functional without HF exchange,

$$
A_{ia,jb} = \delta_{ij}\delta_{ab}(\varepsilon_a-\varepsilon_i) + (ia|f_{\mathrm{H}}+f_{\mathrm{xc}}|jb), \qquad B_{ia,jb} = (ia|f_{\mathrm{H}}+f_{\mathrm{xc}}|bj)
$$

*f*<sub>H</sub> is the repulsion 1/*r*<sub>12</sub>, and *f*<sub>xc</sub> the derivative of the exchange-correlation potential with respect to the density. The excitation energy is thus a difference of orbital energies, corrected by the interaction between the two orbitals.

- **Adiabatic approximation**: the exact *f*<sub>xc</sub> depends on the frequency. In practice that of the ground-state functional is used. This removes excitations of 2 electrons from the spectrum
- **Tamm–Dancoff approximation (TDA)** [4]: ***Y*** is neglected, which leaves ***AX*** = *ω* ***X***. Energies are often close to those of the full equations, but the intensities no longer obey the sum rule. With HF orbitals and the exchange of HF, TDA is the CIS method

## 3. The shape and strength of a band

The oscillator strength *f* measures how strongly a state absorbs. In atomic units,

$$
f = \frac{2}{3}\,\omega\,|\boldsymbol{\mu}_{0n}|^2, \qquad \boldsymbol{\mu}_{0n} = \langle\Psi_0|\hat{\boldsymbol{\mu}}|\Psi_n\rangle
$$

***μ***<sub>0*n*</sub> is the transition dipole moment. *f* is proportional to the area of the band on an energy scale, not to its height. Strong π→π\* bands have *f* of about 0.1 to 1. The n→π\* band of formaldehyde has *f* = 0 at the planar structure because of symmetry. It is seen in the experiment only because vibrations break the symmetry (vibronic coupling).

### Vibrational structure

The transition dipole changes little with the structure. The intensity of each vibrational line then follows the square of the overlap of the vibrational wavefunctions, the Franck–Condon factor. For a harmonic vibration of the same frequency in both states, starting from the lowest level,

$$
I_{0\to n} \propto \frac{e^{-S}S^n}{n!}
$$

The Huang–Rhys factor *S* grows with the square of the displacement of the minimum. If *S* is small, the 0-0 line is the strongest one. If it is large, the maximum lies several quanta higher, near the vertical energy.

### Drawing a spectrum

Calculated lines are usually replaced by Gaussian curves of a chosen width, about 0.3 to 0.4 eV at half height for solutions. The width is not a result of the calculation. Broaden on the energy scale and convert afterwards, *λ* (nm) = 1240/*ω* (eV). The same error in energy has a different size in wavelength:

| Energy (eV) | Wavelength (nm) | 0.3 eV lower (nm) |
| ---: | ---: | ---: |
| 4.0 | 310 | 335 |
| 2.0 | 620 | 729 |

## 4. Valence, Rydberg and charge-transfer states

- **Valence states**: the electron stays within the bonds of the molecule. The orbitals overlap well, and most functionals work
- **Rydberg states**: the electron goes to a large, diffuse orbital. It feels the attraction −1/*r* of the ion that is left, but the potential of GGA falls off much faster
- **Charge-transfer states**: the electron goes from a donor to an acceptor

The next table shows vertical energies of formaldehyde with aug-cc-pVTZ, at the PBE0 structure. The last column is an estimate of full CI [5], at a slightly different structure.

| State | PBE | PBE0 | *ω*B97X | EOM-CCSD | Reference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Singlet n→π\* (valence) | 3.86 | 4.00 | 4.02 | 4.09 | 3.98 |
| Singlet n→3s (Rydberg) | 5.82 | 6.71 | 7.29 | 7.21 | 7.23 |

### Charge transfer at long distance

If a donor and an acceptor are separated by *R*, the energy has a simple limit (atomic units):

$$
\omega_{\mathrm{CT}} \approx I_{\mathrm{D}} - A_{\mathrm{A}} - \frac{1}{R}
$$

*I*<sub>D</sub> is the ionization energy of the donor and *A*<sub>A</sub> the electron affinity of the acceptor. The last term is the attraction between the two ions.

In TD-DFT with a GGA, the occupied and the empty orbital do not overlap, so all the integrals in *A* and *B* vanish. Only *ε*<sub>*a*</sub> − *ε*<sub>*i*</sub> remains [6]. This has two faults: the attraction is missing, and the difference of the orbital energies is far below *I*<sub>D</sub> − *A*<sub>A</sub>. HF exchange adds the attraction in proportion to its share *a* at long distance, as −*a*/*R*.

![Energy of a charge-transfer state against the distance](../img/charge_transfer.png)

Figure 3. The lowest state in which an electron moves from tetrafluoroethylene to ethylene, in parallel planes at a distance *R* (TDA, def2-SVP). The dark line is the formula above, with *I*<sub>D</sub> and *A*<sub>A</sub> from CCSD energies of the separate molecules in the same basis set.

| Method | At 6 Å (eV) | At 12 Å (eV) | Difference (eV) |
| :--- | ---: | ---: | ---: |
| PBE | 5.08 | 5.14 | 0.05 |
| PBE0 | 7.21 | 7.57 | 0.36 |
| *ω*B97X | 10.16 | 11.41 | 1.25 |
| *I*<sub>D</sub> − *A*<sub>A</sub> − 1/*R* | 11.45 | 12.65 | 1.20 |

The differences were taken before rounding. The attraction alone changes by 1.20 eV between 6 and 12 Å. *ω*B97X has 100% HF exchange at long range and follows it, PBE0 follows about 25% of it, and PBE almost nothing. *ω*B97X still lies 1.2 to 1.3 eV below the formula, because its orbital energies are not exact either.

For a large molecule or a solution, GGA gives many false charge-transfer states below the real ones.

## 5. Singlets and triplets

Excitation of 1 electron from a closed shell gives a singlet and a triplet. The triplet is lower, because electrons of parallel spin avoid each other. The gap is about twice the exchange integral *K* of the two orbitals:

$$
E_{\mathrm{S}} - E_{\mathrm{T}} \approx 2K_{ia}
$$

It is small when the orbitals hardly overlap, as for n→π\* and charge-transfer states. Molecules for thermally activated delayed fluorescence (TADF) are designed in this way.

### Calculating triplet energies

The energy of the lowest triplet (T₁) has the same distinctions as in [Section 1](#1-the-energies-of-absorption-and-emission). ***R***<sub>S</sub> is the optimized structure of the ground state (S₀), and ***R***<sub>T</sub> that of T₁.

| Energy | Formula | Experiment to compare with |
| :--- | :--- | :--- |
| Vertical excitation | *E*<sub>T</sub>(***R***<sub>S</sub>) − *E*<sub>S</sub>(***R***<sub>S</sub>) | Maximum of the S₀ → T₁ absorption (very weak) |
| Adiabatic | *E*<sub>T</sub>(***R***<sub>T</sub>) − *E*<sub>S</sub>(***R***<sub>S</sub>) | |
| 0-0 | The adiabatic energy plus the difference of the zero-point energies | 0-0 line of the phosphorescence |
| Vertical emission | *E*<sub>T</sub>(***R***<sub>T</sub>) − *E*<sub>S</sub>(***R***<sub>T</sub>) | Maximum of the phosphorescence band (approximate) |

Calculated with one method, the values follow the order vertical excitation ≥ adiabatic ≥ vertical emission. A large difference means that the structure changes much in T₁. The "triplet energy" of a sensitizer is normally the 0-0 value. State which of them a calculated value is meant to be.

T₁ is the lowest of the triplets, so an ordinary SCF calculation can also find it.

| Method | Calculation | Suited to |
| :--- | :--- | :--- |
| ΔSCF | Difference between an unrestricted calculation with multiplicity 3 and one with multiplicity 1 | Optimization of T₁, adiabatic and 0-0 energies |
| TD-DFT (TDA) | Excitations to triplets from the orbitals of S₀ | Vertical excitation energies, T₂ and higher states, the gap to S₁ |
| ADC(2), EOM-CCSD | As above | Checking TD-DFT for small molecules |
| CCSD(T) | Difference as in ΔSCF, at DFT structures | Accurate adiabatic energy of T₁ |

- **Check which triplet it is**: the unrestricted calculation can converge to n→π\* or to π→π\*. Look at the spin density and take the lower one. It helps to find the order of the states with TDA first
- **Look at ⟨*S*²⟩**: the correct value for a triplet is 2. If it is far off, the ΔSCF value is not reliable
- **Use one method for the gap between S₁ and T₁**: S₁ from TD-DFT minus T₁ from ΔSCF contains the difference between the methods. For a gap of about 0.1 eV, as in TADF molecules, this changes the result
- **Decide on the structures**: the vertical gap is the difference between the two states at the structure of S₀. The adiabatic gap is the difference with S₁ and T₁ each optimized

<details markdown="1">
<summary>Input (ORCA)</summary>

The adiabatic and 0-0 energies need an optimization and a frequency calculation of both S₀ and T₁. The 3 in `0 3` is the multiplicity.

```text
! PBE0 D3BJ def2-TZVP TightSCF Opt Freq
* xyzfile 0 3 start.xyz
```

For S₀, use `0 1`. The vertical emission energy needs a single point of S₀ at the structure of T₁.

```text
! PBE0 D3BJ def2-TZVP TightSCF
* xyzfile 0 1 t1_opt.xyz
```

Vertical excitation energies with TDA. Singlets and triplets are both printed, so this also gives the gap between S₁ and T₁.

```text
! PBE0 def2-TZVP TightSCF
%tddft nroots 5 triplets true tda true end
* xyzfile 0 1 s0_opt.xyz
```

</details>

### Example: triplets of three molecules

The energy of T₁ was calculated with ΔSCF for three molecules whose structures change to a different extent (eV).

![Triplet energies of three molecules](../img/triplet_energies.png)

Figure 4. Triplet energies at the PBE0-D3(BJ)/def2-TZVP level. The dashed lines are measured 0-0 energies.

| Molecule | Method | Vertical excitation | Adiabatic | 0-0 | Vertical emission | Measured 0-0 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| Formaldehyde | PBE0-D3(BJ) | 3.28 | 2.86 | 2.77 | 1.90 | 3.12 [7] |
| Formaldehyde | CCSD(T) | 3.67 | 3.17 | 3.07 | 2.37 | 3.12 [7] |
| Ethylene | PBE0-D3(BJ) | 4.37 | 2.67 | 2.52 | 0.04 | — |
| Ethylene | CCSD(T) | 4.64 | 2.93 | 2.78 | — | — |
| Naphthalene | PBE0-D3(BJ) | 3.15 | 2.70 | 2.55 | 2.26 | 2.63 [8] |

CCSD(T) uses aug-cc-pVTZ, with structures and zero-point energies from PBE0-D3(BJ)/def2-TZVP. The measured value of naphthalene is for the phosphorescence of the crystal, and the calculation is for the gas phase.

- **Formaldehyde (n→π\*)**: the C=O bond grows from 1.20 to 1.30 Å and the molecule becomes pyramidal. Vertical excitation and emission differ by 1.4 eV
- **Ethylene (π→π\*)**: in T₁ the two CH₂ groups are twisted by 90° and the C=C bond grows to 1.44 Å. The adiabatic energy is 1.7 eV below the vertical excitation
- **Naphthalene (π→π\*)**: the molecule stays planar and no C–C bond changes by more than 0.07 Å. In this rigid molecule, vertical excitation and emission differ by 0.9 eV, the smallest of the three
- **Methods**: for the 0-0 energy of formaldehyde, PBE0 is 0.35 eV below experiment, and CCSD(T) is within 0.05 eV

In twisted ethylene, S₀ is a diradical with 1 electron in each of two orbitals, which a closed-shell calculation cannot describe. Closed-shell PBE0 puts S₀ 1.5 eV above T₁, so the emission energy is negative. The table uses the [broken-symmetry solution](DFT_DETAILS.md#6-static-correlation-and-broken-symmetry). At this structure S₀ and T₁ are almost equal in energy, so ethylene is expected to return to the ground state with hardly any phosphorescence.

<details markdown="1">
<summary>Reading the values from the output (ORCA)</summary>

The example is formaldehyde at the PBE0-D3(BJ)/def2-TZVP level. In the output of the optimization and frequencies of T₁, read these lines:

```text
FINAL SINGLE POINT ENERGY      -114.314527945426
Zero point energy                ...      0.02333101 Eh      14.64 kcal/mol
Expectation value of <S**2>     :     2.006948
```

`FINAL SINGLE POINT ENERGY` is printed for every step of the optimization. Use the last one. The four calculations give:

| | State | Structure | Energy (Eh) | Zero-point energy (Eh) |
| :--- | :--- | :--- | ---: | ---: |
| (1) | S₀ | S₀ minimum | −114.419646 | 0.026693 |
| (2) | T₁ | T₁ minimum | −114.314528 | 0.023331 |
| (3) | T₁ | S₀ minimum | −114.299213 | |
| (4) | S₀ | T₁ minimum | −114.384283 | |

Take the differences and convert them with 1 Eh = 27.2114 eV.

| Energy | Formula | Difference (Eh) | Value (eV) |
| :--- | :--- | ---: | ---: |
| Vertical excitation | (3) − (1) | 0.120434 | 3.28 |
| Adiabatic | (2) − (1) | 0.105118 | 2.86 |
| 0-0 | (2) − (1) + difference in zero-point energy | 0.101756 | 2.77 |
| Vertical emission | (2) − (4) | 0.069755 | 1.90 |

In a TDA calculation, the first line in the list of triplets is the vertical excitation energy of T₁. Here it is 3.33 eV, close to 3.28 eV from ΔSCF.

```text
TD-DFT/TDA EXCITED STATES (TRIPLETS)
STATE  6:  E=   0.122441 au      3.332 eV    26872.7 cm**-1 <S**2> =   2.000000 Mult 3
```

Before using the values, check that

- the output ends with `ORCA TERMINATED NORMALLY`
- the output of an optimization contains `THE OPTIMIZATION HAS CONVERGED`
- no frequency is negative (imaginary)
- `<S**2>` of T₁ is close to 2
- the functional, basis set and dispersion correction are the same in all four calculations

In the TDA output, `FINAL SINGLE POINT ENERGY` includes an excitation energy, so it is not the energy of the ground state.

</details>

### Triplet instability

If the ground state is close to breaking its symmetry ([Static correlation and broken symmetry](DFT_DETAILS.md#6-static-correlation-and-broken-symmetry)), the full equations give triplet energies that are too low, and finally imaginary ones [9].

![Lowest triplet excitation of hydrogen against the distance](../img/triplet_h2.png)

Figure 5. The lowest triplet excitation of H₂ at the PBE/def2-QZVPP level. The full equations (TD-DFT) have a real solution up to 1.6 Å, but not at 1.7 Å.

At 1.4 Å, the exact value is 3.45 eV, TDA gives 3.49 eV and the full equations 2.75 eV. Beyond about 2.2 Å, TDA also falls below 0, because the energy of the restricted ground state is too high there.

More HF exchange makes the instability stronger. For the triplet π→π\* state of formaldehyde (aug-cc-pVTZ, reference 6.06 eV [5]), the full equations give 5.39 eV with PBE0 and only 2.45 eV with HF. For triplet states, TDA is the safer choice.

### Spin–orbit coupling

Transitions between singlets and triplets are forbidden without spin–orbit coupling. The rate of intersystem crossing grows with the square of the coupling and is larger for a small energy gap [10]. El-Sayed's rule [11] says that the coupling is large if the kind of orbital changes with the spin, for example from n→π\* to π→π\*. The change of the orbital compensates the change of the spin. For planar formaldehyde (TDA, PBE0/def2-TZVP):

| Pair of states | Coupling (cm⁻¹) |
| :--- | ---: |
| Singlet n→π\* and triplet n→π\* | 0 |
| Singlet n→π\* and triplet π→π\* | 44 |
| Ground state and triplet n→π\* | 62 |

Heavy atoms increase the coupling strongly.

## 6. The character of a state

A state is often a mixture of many pairs of orbitals, and a list of them is hard to read. Natural transition orbitals (NTO) [12] transform the occupied and the empty orbitals separately, so that the excitation is written with as few pairs as possible:

$$
\mathbf{T} = \mathbf{U}\,\boldsymbol{\Lambda}\,\mathbf{V}^{\mathrm{T}}
$$

***T*** is the matrix of the excitation amplitudes. The columns of ***U*** are the orbitals the electron leaves (hole), and those of ***V*** the ones it enters (particle). The squares of the diagonal elements of ***Λ*** give the weight of each pair. One pair near 100% means a simple excitation. Several pairs of similar weight mean that the state cannot be described by a single pair, as for π→π\* states of benzene.

The difference density between the states also contains the relaxation of the other electrons. Use it to see how much charge is really moved.

## 7. Solvent

A polar solvent lowers the state with the larger dipole moment more. A state that is more polar than the ground state shifts to lower energy, as many π→π\* states do. The n→π\* states of carbonyls shift to higher energy, because the excitation takes away the lone pair that accepts hydrogen bonds.

A solvent responds in 2 parts: its electrons at once, described by the square of the refractive index (1.78 for water), and its molecules in picoseconds, described by the static permittivity (78).

| Process | Electrons of the solvent | Orientation of the solvent |
| :--- | :--- | :--- |
| Absorption (nonequilibrium) | Follow the excited state | Remain as for the ground state |
| Optimization of the excited state (equilibrium) | Follow the excited state | Follows the excited state |
| Emission (nonequilibrium) | Follow the ground state | Remains as for the excited state |

Linear response in a continuum [13] describes the response of the solvent through the transition density. For a charge-transfer state this density is small, and the effect of the changed dipole is missed. State-specific methods use the density of the excited state itself. Hydrogen bonds need explicit molecules of the solvent ([Adding solvent molecules](INTERMOLECULAR.md#adding-solvent-molecules)).

## 8. After absorption

Kasha's rule [14]: a molecule emits from the lowest excited state of a given spin, whichever state absorbed the light. Higher states are close to each other and relax in picoseconds or less. Exceptions such as azulene have a large gap between the first and the second excited state.

| Process | Change of spin | Typical time |
| :--- | :--- | :--- |
| Internal conversion between excited states | No | 10 fs to 10 ps |
| Fluorescence | No | 1 to 100 ns |
| Intersystem crossing | Yes | 1 ps to 1 μs |
| Phosphorescence | Yes | 1 μs to seconds |

The radiative rate follows from the emission energy and the oscillator strength at the structure of the excited state:

$$
k_{\mathrm{r}} \approx \frac{f\,\tilde{\nu}^2}{1.5\ \mathrm{s\,cm^{-2}}}
$$

*ν̃* is the wavenumber in cm⁻¹ (in a medium of refractive index *n*, the right-hand side is multiplied by *n*²). With 25000 cm⁻¹ (3.1 eV) and *f* = 0.5, the rate is 2 × 10⁸ s⁻¹ and the lifetime 5 ns. Competing processes without light shorten it.

## 9. Crossings of states

Two states of the same spin cross at a conical intersection. For *N* atoms, the energies are equal in 3*N* − 8 of the 3*N* − 6 dimensions. In the other 2, the surfaces separate like a double cone. Molecules return to the ground state through such points in well below 1 ps, so they decide the products of many photoreactions.

TD-DFT treats the ground state separately from the excited ones, and the coupling between them is missing. Near a crossing with the ground state, the surfaces have the wrong number of dimensions of contact [15]. The Kohn–Sham calculation itself also becomes unstable. Crossings between two excited states are described in the right form. For the ground state, use CASSCF with NEVPT2 or CASPT2, or spin-flip TD-DFT, which starts from a triplet and obtains both states as excitations.

States with 2 excited electrons, such as the 2¹A<sub>g</sub> state of long polyenes, are missing or much too high.

## 10. Other methods

| Method | Idea | Note |
| :--- | :--- | :--- |
| CIS | Single excitations from HF | No correlation; valence energies often 0.5 to 2 eV too high [16] |
| ADC(2) [17] | Perturbation theory for the response, second order | Charge transfer is correct; needs a good HF ground state |
| EOM-CCSD [18] | Excitations from the CCSD ground state | Good for 1-electron excitations; poor for 2-electron ones |
| CASSCF with NEVPT2 or CASPT2 | Several configurations, then correlation | Needs a suitable active space |
| GW with BSE [19] | Orbital energies from GW, then the attraction of the electron and the hole | Standard for the optical spectra of solids; charge transfer is correct |

To check a TD-DFT result, compare a GGA, a hybrid and a range-separated functional first. If a state moves by much more than the others, it probably has charge-transfer or Rydberg character. Then check a smaller model with ADC(2) or EOM-CCSD.

## 11. Differences between methods

### Small molecules

Vertical excitation energies of 10 small molecules were calculated and compared with theoretical values from high-level wavefunction methods [20]. The basis set is always aug-cc-pVTZ.

![The ten molecules](../img/small_molecules.png)

Figure 6. The ten molecules of this comparison.

| Method | n→π\* (6 states) | π→π\* (8 states) | Rydberg 3s (6 states) |
| :--- | ---: | ---: | ---: |
| PBE | 0.48 (−0.48) | 0.39 (−0.28) | 1.02 (−1.02) |
| B3LYP | 0.14 (−0.14) | 0.39 (−0.18) | 0.70 (−0.70) |
| PBE0 | 0.09 (−0.09) | 0.36 (−0.08) | 0.41 (−0.41) |
| M06-2X | 0.17 (−0.14) | 0.30 (+0.02) | 0.23 (−0.19) |
| CAM-B3LYP | 0.05 (+0.01) | 0.34 (−0.07) | 0.25 (−0.25) |
| *ω*B97X-D3 | 0.06 (+0.05) | 0.32 (−0.02) | 0.16 (+0.05) |
| CASSCF | 0.26 (+0.14) | 0.71 (+0.67) | — |
| FIC-NEVPT2 | 0.14 (+0.14) | 0.19 (+0.07) | — |
| ADC(2) | 0.09 (−0.08) | 0.11 (+0.07) | 0.25 (−0.24) |
| EOM-CCSD | 0.14 (+0.14) | 0.13 (+0.13) | 0.06 (+0.06) |

The values are mean absolute errors, with the mean signed errors in parentheses (eV).

![Errors of the excitation energies for each method](../img/wavelength_errors.png)

Figure 7. The errors, state by state. Each point is one state.

- Rydberg states come out 1 eV too low with the GGA functional PBE. The error shrinks with more HF exchange, and *ω*B97X-D3, which reaches 100% at long range, agrees best
- n→π\* states agree within 0.1 eV on average with the range-separated functionals
- π→π\* states are off by 0.3 to 0.4 eV on average with every functional. The lowest state of benzene is 0.2 to 0.5 eV too high, and the strong band of butadiene 0.4 to 0.8 eV too low. No choice of functional corrects both
- CASSCF alone lacks dynamic correlation and puts π→π\* states up to 1.4 eV too high. With NEVPT2 the mean error falls to 0.2 eV

The NEVPT2 result depends on the active space. The strong band of butadiene (theoretical value 6.22 eV) lies at 5.68 eV with only the 4 π orbitals in the active space, and at 6.63 eV with 8 π orbitals.

<details markdown="1">
<summary>Values of ADC(2) and EOM-CCSD for each state</summary>

The ADC(2) and EOM-CCSD values, for the same structures and basis set, are as follows (eV).

| Molecule | State | Theory [20] | *ω*B97X-D3 | NEVPT2 | ADC(2) | EOM-CCSD |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| Formaldehyde | n→π\* | 3.97 | 3.95 | 4.17 | 3.92 | 4.01 |
| Acetone | n→π\* | 4.47 | 4.49 | 4.71 | 4.37 | 4.54 |
| Acrolein | n→π\* | 3.72 | 3.81 | 3.82 | 3.68 | 3.91 |
| Formamide | n→π\* | 5.64 | 5.63 | 5.79 | 5.45 | 5.69 |
| Pyridine | n→π\* | 4.96 | 5.09 | 5.08 | 4.98 | 5.17 |
| Pyridine | n→π\* | 5.40 | 5.51 | 5.43 | 5.27 | 5.64 |
| Butadiene | π→π\* | 6.22 | 5.83 | 6.63 | 6.12 | 6.35 |
| Cyclopentadiene | π→π\* | 5.54 | 5.18 | 5.56 | 5.49 | 5.67 |
| Pyridine | π→π\* | 5.13 | 5.58 | 5.37 | 5.33 | 5.29 |
| Pyridine | π→π\* | 6.63 | 6.42 | 6.48 | 6.65 | 6.71 |
| Benzene | π→π\* | 5.04 | 5.50 | 5.19 | 5.27 | 5.20 |
| Benzene | π→π\* | 6.43 | 6.20 | 6.13 | 6.46 | 6.50 |
| Thiophene | π→π\* | 5.62 | 5.93 | 5.85 | 5.72 | 5.78 |
| Thiophene | π→π\* | 5.95 | 5.80 | 5.93 | 6.07 | 6.12 |
| Formaldehyde | Rydberg 3s | 7.22 | 7.10 | — | 6.50 | 7.23 |
| Acetone | Rydberg 3s | 6.48 | 6.72 | — | 5.87 | 6.59 |
| Ethylene | Rydberg 3s | 7.37 | 7.17 | — | 7.34 | 7.42 |
| Butadiene | Rydberg 3s | 6.35 | 6.33 | — | 6.31 | 6.40 |
| Cyclopentadiene | Rydberg 3s | 5.78 | 5.87 | — | 5.71 | 5.83 |
| Benzene | Rydberg 3s | 6.52 | 6.81 | — | 6.52 | 6.58 |

A dash marks a state that was not calculated.

</details>

- EOM-CCSD is 0.01–0.24 eV too high for every state, so its errors all have the same sign. The mean error is 0.11 eV. Even for the π→π\* states, which are difficult for TD-DFT, it is 0.07–0.18 eV. *ω*B97X-D3 puts the two π→π\* states of thiophene in the wrong order, and EOM-CCSD gives the order of the theoretical values
- ADC(2) is within −0.20 to +0.22 eV for the n→π\* and π→π\* states, with a mean error of about 0.1 eV. Most n→π\* states are too low. The π→π\* states of benzene, pyridine and thiophene are too high. The Rydberg states of the hydrocarbons are within 0.06 eV
- For the Rydberg states of formaldehyde and acetone, ADC(2) is 0.6–0.7 eV too low. These are excitations from the lone pair of oxygen to 3s, and EOM-CCSD agrees within about 0.1 eV

### Absorption wavelengths of dyes

The measured absorption maxima [21] are compared with the first strong band from TD-DFT. The structures are optimized with PBE0-D3(BJ)/def2-SVP, the excitations use def2-TZVP, and the solvent is included with CPCM.

<details markdown="1">
<summary>Table of the absorption wavelengths of the nine dyes</summary>

| Molecule | Solvent | Measured (nm) | PBE | B3LYP | PBE0 | M06-2X | CAM-B3LYP | *ω*B97X-D3 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| *trans*-Stilbene | hexane | 294 | 356 | 336 | 328 | 310 | 313 | 305 |
| Azobenzene | benzene | 319 | 380 | 355 | 345 | 320 | 327 | 318 |
| Anthracene | cyclohexane | 356 | 432 | 397 | 387 | 358 | 362 | 351 |
| Perylene | cyclohexane | 436 | 505 | 465 | 452 | 416 | 420 | 404 |
| Coumarin 1 | ethanol | 373 | 414 | 364 | 353 | 329 | 328 | 318 |
| DANS | benzene | 432 | 642 | 516 | 486 | 408 | 407 | 379 |
| Nile red | 1,4-dioxane | 519 | 544 | 496 | 484 | 451 | 452 | 439 |
| Crystal violet | water | 591 | 574 | 509 | 498 | 470 | 457 | 441 |
| β-Carotene | hexane | 451 | 708 | 614 | 595 | 521 | 520 | 493 |
| Mean absolute error (eV) | | | 0.53 | 0.35 | 0.32 | 0.25 | 0.28 | 0.31 |

</details>

![Structures of the nine dyes](../img/dye_structures.png)

Figure 8. Structures of the dyes in the table. Crystal violet is a cation, drawn as one of its resonance forms.

![Calculated and measured absorption wavelengths of dyes](../img/dye_wavelengths.png)

Figure 9. The values of the table on a wavelength axis. The vertical bars are the measured absorption maxima.

DANS is 4-dimethylamino-4′-nitrostilbene.

The more HF exchange, the shorter the wavelength. The best functional differs between molecules.

- *ω*B97X-D3 and M06-2X are close for stilbene and anthracene, B3LYP for coumarin 1 and Nile red
- The absorption of DANS involves charge transfer from the dimethylamino group to the nitro group ([Section 4](#4-valence-rydberg-and-charge-transfer-states)). PBE is 0.9 eV too low, while CAM-B3LYP and M06-2X agree within 0.2 eV
- For the cation crystal violet, every functional gives too short a wavelength. The energy is 0.3 eV too high with B3LYP and 0.7 eV with *ω*B97X-D3
- For β-carotene, with its long conjugation, every functional gives too long a wavelength instead. The energy is 1.0 eV too low with PBE and 0.2 eV too low with *ω*B97X-D3

To choose a functional, first calculate molecules of similar structure whose spectra are known.

The same error of 0.1 eV is 7 nm at 300 nm but 29 nm at 600 nm. Compare methods by energy, not by wavelength. The vertical excitation energy is also not exactly the absorption maximum ([Section 3](#3-the-shape-and-strength-of-a-band)).

The inputs, outputs and all values are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_wavelengths).

## References

1. D. J. Clouthier, D. A. Ramsay, *Annu. Rev. Phys. Chem.* **1983**, *34*, 31–58. [doi:10.1146/annurev.pc.34.100183.000335](https://doi.org/10.1146/annurev.pc.34.100183.000335)
2. E. Runge, E. K. U. Gross, *Phys. Rev. Lett.* **1984**, *52*, 997–1000. [doi:10.1103/PhysRevLett.52.997](https://doi.org/10.1103/PhysRevLett.52.997)
3. M. E. Casida, M. Huix-Rotllant, *Annu. Rev. Phys. Chem.* **2012**, *63*, 287–323. [doi:10.1146/annurev-physchem-032511-143803](https://doi.org/10.1146/annurev-physchem-032511-143803)
4. S. Hirata, M. Head-Gordon, *Chem. Phys. Lett.* **1999**, *314*, 291–299. [doi:10.1016/S0009-2614(99)01149-5](https://doi.org/10.1016/S0009-2614(99)01149-5)
5. P.-F. Loos, A. Scemama, A. Blondel, Y. Garniron, M. Caffarel, D. Jacquemin, *J. Chem. Theory Comput.* **2018**, *14*, 4360–4379. [doi:10.1021/acs.jctc.8b00406](https://doi.org/10.1021/acs.jctc.8b00406)
6. A. Dreuw, J. L. Weisman, M. Head-Gordon, *J. Chem. Phys.* **2003**, *119*, 2943–2946. [doi:10.1063/1.1590951](https://doi.org/10.1063/1.1590951)
7. C. P. Rodrigo, S. Sutradhar, H. Reisler, *J. Phys. Chem. A* **2014**, *118*, 11916–11925. [doi:10.1021/jp505108k](https://doi.org/10.1021/jp505108k)
8. E. B. Priestley, A. Haug, *J. Chem. Phys.* **1968**, *49*, 622–629. [doi:10.1063/1.1670118](https://doi.org/10.1063/1.1670118)
9. M. J. G. Peach, M. J. Williamson, D. J. Tozer, *J. Chem. Theory Comput.* **2011**, *7*, 3578–3585. [doi:10.1021/ct200651r](https://doi.org/10.1021/ct200651r)
10. C. M. Marian, *WIREs Comput. Mol. Sci.* **2012**, *2*, 187–203. [doi:10.1002/wcms.83](https://doi.org/10.1002/wcms.83)
11. M. A. El-Sayed, *J. Chem. Phys.* **1963**, *38*, 2834–2838. [doi:10.1063/1.1733610](https://doi.org/10.1063/1.1733610)
12. R. L. Martin, *J. Chem. Phys.* **2003**, *118*, 4775–4777. [doi:10.1063/1.1558471](https://doi.org/10.1063/1.1558471)
13. R. Cammi, B. Mennucci, *J. Chem. Phys.* **1999**, *110*, 9877–9886. [doi:10.1063/1.478861](https://doi.org/10.1063/1.478861)
14. M. Kasha, *Discuss. Faraday Soc.* **1950**, *9*, 14–19. [doi:10.1039/DF9500900014](https://doi.org/10.1039/DF9500900014)
15. B. G. Levine, C. Ko, J. Quenneville, T. J. Martínez, *Mol. Phys.* **2006**, *104*, 1039–1051. [doi:10.1080/00268970500417762](https://doi.org/10.1080/00268970500417762)
16. A. Dreuw, M. Head-Gordon, *Chem. Rev.* **2005**, *105*, 4009–4037. [doi:10.1021/cr0505627](https://doi.org/10.1021/cr0505627)
17. A. Dreuw, M. Wormit, *WIREs Comput. Mol. Sci.* **2015**, *5*, 82–95. [doi:10.1002/wcms.1206](https://doi.org/10.1002/wcms.1206)
18. J. F. Stanton, R. J. Bartlett, *J. Chem. Phys.* **1993**, *98*, 7029–7039. [doi:10.1063/1.464746](https://doi.org/10.1063/1.464746)
19. X. Blase, I. Duchemin, D. Jacquemin, P.-F. Loos, *J. Phys. Chem. Lett.* **2020**, *11*, 7371–7382. [doi:10.1021/acs.jpclett.0c01875](https://doi.org/10.1021/acs.jpclett.0c01875)
20. P.-F. Loos, M. Boggio-Pasqua, A. Blondel, F. Lipparini, D. Jacquemin, *arXiv* **2025**, 2506.11590. [doi:10.48550/arXiv.2506.11590](https://doi.org/10.48550/arXiv.2506.11590)
21. M. Taniguchi, J. S. Lindsey, *Photochem. Photobiol.* **2018**, *94*, 290–327. [doi:10.1111/php.12860](https://doi.org/10.1111/php.12860)
