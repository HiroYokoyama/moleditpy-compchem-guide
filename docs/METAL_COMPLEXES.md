# Calculations on Metal Complexes

[日本語](METAL_COMPLEXES_JP.md) · [Home](../index.html)

This page explains how to choose the spin state of a transition-metal complex in a DFT calculation, how much the functionals differ, and how to calculate redox potentials. The files of the calculated examples are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_metal). The standard method for each purpose is in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#4-metal-complexes).

## Contents

- [1. How they differ from organic molecules](#1-how-they-differ-from-organic-molecules)
- [2. Charge and spin multiplicity](#2-charge-and-spin-multiplicity)
- [3. Splitting of the d orbitals and spin states](#3-splitting-of-the-d-orbitals-and-spin-states)
- [4. Spin state and structure](#4-spin-state-and-structure)
- [5. Energies of spin states](#5-energies-of-spin-states)
- [6. Redox potentials](#6-redox-potentials)
- [7. When one electron configuration is not enough](#7-when-one-electron-configuration-is-not-enough)
- [8. d–d transitions](#8-dd-transitions)
- [9. Settings](#9-settings)
- [10. Procedure](#10-procedure)
- [References](#references)

## 1. How they differ from organic molecules

- The d orbitals are close in energy, so several states with different spins exist. Which one is stable has to be settled first
- The number of d electrons of a metal depends on its oxidation state
- The SCF is harder to converge, and a converged solution is not always the lowest one
- The functionals differ widely. One that is accurate for organic molecules is not necessarily good for metals

## 2. Charge and spin multiplicity

The input takes the charge of the whole complex and the spin multiplicity 2*S* + 1. The oxidation state is not specified.

1. Subtract the sum of the ligand charges from the charge of the complex to get the oxidation state of the metal
2. Subtract the oxidation state from the group number to get the number of d electrons
3. Work out the possible spin multiplicities from the ways of placing the d electrons

In [Fe(NH₃)₆]²⁺, for example, NH₃ has no charge, so the iron is +2. Iron is in group 8, which leaves 6 d electrons.

Table 1. Possible spin multiplicities of octahedral complexes.

| d electrons | Examples | High spin | Low spin |
| :--- | :--- | ---: | ---: |
| d¹ | Ti³⁺ | 2 | |
| d² | V³⁺ | 3 | |
| d³ | Cr³⁺ | 4 | |
| d⁴ | Mn³⁺, Cr²⁺ | 5 | 3 |
| d⁵ | Fe³⁺, Mn²⁺ | 6 | 2 |
| d⁶ | Fe²⁺, Co³⁺ | 5 | 1 |
| d⁷ | Co²⁺ | 4 | 2 |
| d⁸ | Ni²⁺ | 3 | |
| d⁹ | Cu²⁺ | 2 | |

Square-planar d⁸ complexes (Pd²⁺, Pt²⁺ and others) are usually singlets. A ligand can also be a radical, and the multiplicity then differs from the table.

## 3. Splitting of the d orbitals and spin states

Among octahedral ligands, the five d orbitals split into three *t*<sub>2g</sub> and two *e*<sub>g</sub> orbitals. The *e*<sub>g</sub> orbitals point at the ligands and are higher in energy.

![High spin and low spin of d⁶](../img/d_orbitals.png)

Figure 1. Placing six d electrons: high spin on the left, low spin on the right.

The stable state depends on which is larger, the splitting *Δ*<sub>o</sub> or the cost of placing two electrons in the same orbital (the pairing energy).

- Small *Δ*<sub>o</sub> (H₂O, halide ions): high spin
- Large *Δ*<sub>o</sub> (CN⁻, CO, metals in high oxidation states, metals from period 5 on): low spin

With an intermediate *Δ*<sub>o</sub>, the two states are close in energy. In some complexes the stable state changes with temperature, which is called spin crossover.

## 4. Spin state and structure

High spin puts electrons into the *e*<sub>g</sub> orbitals. These are antibonding toward the ligands, so the bonds become longer.

![Structures of the metal complexes](../img/metal_structures.png)

Figure 2. Examples of the complexes. Optimized structures of [Fe(H₂O)₆]²⁺ and [Fe(NH₃)₆]²⁺ (high spin), and of [Co(NH₃)₆]³⁺ and ferrocene Fe(C₅H₅)₂ (low spin), with r²SCAN-D4/def2-TZVP.

Table 2. Mean distance between the metal and the coordinating atoms (Å). r²SCAN-D4/def2-TZVP, CPCM (water).

| Complex | High spin | Low spin | Measured |
| :--- | ---: | ---: | ---: |
| [Fe(H₂O)₆]²⁺ | 2.12 | 1.99 | 2.12 (high spin) [1] |
| [Fe(NH₃)₆]²⁺ | 2.23 | 2.04 | |
| [Co(NH₃)₆]³⁺ | 2.11 | 1.97 | 1.96 (low spin) [2] |

The distance changes by 0.13 to 0.19 Å between the spin states. Two points follow.

- Optimize the structure for each spin state. Comparing both energies at the structure of one state favors that state
- If a crystal structure is available, the distances indicate the spin state

## 5. Energies of spin states

### Differences between functionals

![Energy difference between spin states for each functional](../img/metal_spin.png)

Figure 3. Energy difference between low spin and high spin. A positive value means that high spin is stable. The number next to each functional is its share of HF exchange. Electronic energies in the gas phase with def2-TZVPP, without a dispersion correction, at the structures of Table 2.

| | TPSS | PBE | r²SCAN | TPSSh | B3LYP | PBE0 | M06-2X | HF |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Fe(H₂O)₆]²⁺ | 22.9 | 27.8 | 34.5 | 29.9 | 36.5 | 43.8 | 53.7 | 89.7 |
| [Fe(NH₃)₆]²⁺ | −5.0 | −2.2 | 8.0 | 4.1 | 14.0 | 19.3 | 38.9 | 81.5 |
| [Co(NH₃)₆]³⁺ | −49.2 | −48.3 | −37.3 | −40.6 | −31.2 | −27.2 | −3.9 | 48.4 |

The values are in kcal/mol. In reality, the two iron complexes are high spin and the cobalt complex is low spin.

- More HF exchange favors high spin. HF keeps electrons of the same spin apart but has no correlation between electrons of opposite spin, so low spin, with its paired electrons, comes out too high
- HF gives the wrong stable state for [Co(NH₃)₆]³⁺
- With PBE, BP86 and TPSS, low spin has the lower electronic energy in [Fe(NH₃)₆]²⁺
- r²SCAN and M06-L also have 0% HF exchange, yet they favor high spin by 7 to 15 kcal/mol more than PBE. The share alone does not decide the result

The energy difference changes almost linearly with the share of HF exchange. Lowering the 20% of B3LYP to 15% has been reported to help [3], but the best share depends on the complex.

### Comparison with higher-level calculations

Extrapolated DLPNO-CCSD(T) gives 33.3 kcal/mol for [Fe(H₂O)₆]²⁺ and 11.3 for [Fe(NH₃)₆]²⁺ [4]. In Figure 3, r²SCAN, M06-L, B3LYP and *ω*B97X-V are within 4 kcal/mol of these values for both complexes. Note that the DLPNO-CCSD(T) values include relativistic effects and those in Figure 3 do not.

Higher-level methods do not agree with each other either. Reported diffusion Monte Carlo values are 41.0 and 60.0 kcal/mol for [Fe(H₂O)₆]²⁺, and 28.4 and 35.7 for [Fe(NH₃)₆]²⁺ (collected in [4]). No measured values exist for the gas phase, so which is right remains open.

### Contribution of entropy

Experiments determine the free energy. High spin has weaker bonds and lower frequencies, and therefore a larger entropy.

| Correction at 298 K | Low spin − high spin (kcal/mol) |
| :--- | ---: |
| [Fe(H₂O)₆]²⁺ | 6.9 |
| [Fe(NH₃)₆]²⁺ | 8.0 |
| [Co(NH₃)₆]³⁺ | 7.1 |

The correction, which includes the zero-point energy, favors high spin by 7 to 8 kcal/mol. For [Fe(NH₃)₆]²⁺, the −2.2 of PBE becomes +5.8 and the stable state changes. When two states are close, they cannot be ordered without a frequency calculation. This entropy is also why spin crossover leads to high spin on heating.

## 6. Redox potentials

The potential follows from the free energy difference between the oxidized and reduced forms. Taking the difference from a complex of known potential removes the need for the energy of the electron and for the value of a reference electrode.

$$
E^\circ(\mathrm{Co}) - E^\circ(\mathrm{Fc}) = -\frac{\Delta G(\mathrm{CoCp_2^+} + \mathrm{e^-} \rightarrow \mathrm{CoCp_2}) - \Delta G(\mathrm{Fc^+} + \mathrm{e^-} \rightarrow \mathrm{Fc})}{F}
$$

Fc is ferrocene. With a reference of similar charge and size, the errors of solvation cancel as well. The method with absolute potentials is in [Intermolecular Forces and Solvents in Detail](INTERMOLECULAR_DETAILS.md#acidity-and-redox-potentials).

Table 3. Potential of cobaltocene (V, against ferrocene, in dichloromethane). Measured: −1.33 V [5].

| Functional | HF exchange | Potential |
| :--- | ---: | ---: |
| BP86 | 0% | −1.36 |
| TPSS | 0% | −1.38 |
| r²SCAN | 0% | −1.12 |
| TPSSh | 10% | −1.10 |
| B3LYP | 20% | −0.62 |
| PBE0 | 25% | −0.70 |
| *ω*B97X-V | 17–100% | −0.84 |
| M06-2X | 54% | +0.31 |

Energies with SMD and def2-TZVPP (no dispersion correction); structures and thermal corrections with r²SCAN-D4/def2-TZVP and CPCM.

More HF exchange tends to shift the potential to the positive side. The electron that enters Fc⁺ (d⁵) pairs with an unpaired electron. The one that enters the cobaltocenium ion (d⁶) goes into an empty antibonding orbital and stays unpaired. Because the electrons are placed differently, the same kind of error as in the spin states remains in the difference. 0.1 V corresponds to 2.3 kcal/mol, so an accuracy of 0.1 V is not easy to reach.

The thermal correction matters too: here it changes the potential by 0.22 V. Cobaltocene has one electron in an antibonding orbital, which weakens the bonds between the metal and the rings and lowers the frequencies.

The agreement of BP86 and TPSS holds for these two pairs of complexes. For the spin states of [Fe(NH₃)₆]²⁺, the same two functionals did not do well. Check the functional against measured values of complexes close to your own.

## 7. When one electron configuration is not enough

When several electron configurations have similar energies, both DFT and CCSD(T) become less reliable. This happens in the following cases.

- The d orbitals are partly filled, and several states have nearly the same energy
- Metals interact weakly with each other (polynuclear complexes)
- It is unclear whether an electron is on the ligand or on the metal
- A bond is being broken

The following signs help to detect it.

- ⟨*S*²⟩ is far from *S*(*S* + 1) ([spin contamination](DFT_DETAILS.md#spin-contamination))
- *T*₁ and *D*₁ of CCSD are large ([diagnostics](WAVEFUNCTION_DETAILS.md#diagnostics))
- The conclusion depends on the functional

For CASSCF and NEVPT2, start with the five d orbitals in the active space. With strongly covalent bonds, add the ligand orbitals that mix with the metal ([wavefunction methods](WAVEFUNCTION.md#casscf)). With two or more metals, a [broken-symmetry solution](DFT_DETAILS.md#6-static-correlation-and-broken-symmetry) approximates the state in which the spins point in opposite directions.

### Example: magnetic coupling between two copper ions

In copper acetate, [Cu₂(CH₃COO)₄(H₂O)₂], each of the two Cu²⁺ ions (d⁹) has one unpaired electron. The exchange coupling constant *J* describes the energy difference between the triplet, with parallel spins, and the singlet, with opposite spins.

$$
\hat{H} = -2J\,\hat{\mathbf{S}}_{\mathrm{A}} \cdot \hat{\mathbf{S}}_{\mathrm{B}}, \qquad E_{\mathrm{T}} - E_{\mathrm{S}} = -2J
$$

With a negative *J*, opposite spins are more stable (antiferromagnetic). *J* follows from the energies of the triplet (HS) and the broken-symmetry solution (BS) [6, 7].

$$
J = -\frac{E_{\mathrm{HS}} - E_{\mathrm{BS}}}{\langle S^2 \rangle_{\mathrm{HS}} - \langle S^2 \rangle_{\mathrm{BS}}}
$$

Table 4. *J* of copper acetate (def2-TZVP, structure of the triplet with r²SCAN-3c).

| Functional | ⟨*S*²⟩<sub>BS</sub> | *J* (cm⁻¹) | −2*J* (cm⁻¹) |
| :--- | ---: | ---: | ---: |
| PBE | 0.87 | −522 | 1045 |
| B3LYP | 0.99 | −228 | 456 |
| PBE0 | 1.00 | −193 | 386 |
| Experiment [8] | | −149 | 298 |

- Every functional gives the same conclusion, antiferromagnetic coupling
- The size depends strongly on the functional. With a GGA, the unpaired electrons spread too far onto the ligands and *J* is much too large. More HF exchange makes it smaller
- *J* is a tiny difference compared with the total electronic energy. Use it for the order within similar complexes rather than for the number itself
- *J* is defined in three ways, with −2*J*, −*J* or *J* in the formula. Check the formula before comparing with the literature

<details markdown="1">
<summary>Input (ORCA)</summary>

```text
! UKS PBE0 def2-TZVP TightSCF SlowConv
%scf
 FlipSpin 0
 FinalMs 0
end
* xyzfile 0 3 opt.xyz
```

This calculates the triplet, then flips the spin on atom 0 (Cu) and finds the broken-symmetry solution. *J* is at the end of the output, and `J(3)` is the value of the formula above. The files are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_exchange).

</details>

## 8. d–d transitions

Excitations between d orbitals are called d–d transitions, and they give many complexes their color. Most of them appear at 400–1200 nm. In octahedral complexes they are forbidden by symmetry, so they are much weaker than charge-transfer bands.

The energies of d–d transitions give the splitting *Δ*<sub>o</sub>. In octahedral d³ and d⁸ complexes, the first transition without a change of spin multiplicity corresponds to *Δ*<sub>o</sub>.

Many of the excited states are mixtures of several electron configurations. TD-DFT starts from a single configuration and has difficulty with them, so CASSCF and NEVPT2 with the five d orbitals in the active space are used.

In ligand-field chemistry, *Δ*<sub>o</sub> and transition energies are customarily given as wavenumbers (cm⁻¹). A wavenumber is the inverse of a wavelength and is proportional to the energy. 10000 cm⁻¹ corresponds to a wavelength of 1000 nm and an energy of 1.24 eV.

Table 5. Energies of d–d transitions without a change of spin multiplicity (cm⁻¹). CASSCF and SC-NEVPT2/def2-TZVPP, CPCM (water). Structures: r²SCAN-D4/def2-TZVP, CPCM (water). The measured values are absorption maxima [9].

| Complex | Transition | CASSCF | NEVPT2 | Measured |
| :--- | :--- | ---: | ---: | ---: |
| [Ti(H₂O)₆]³⁺ | <sup>2</sup>*T*<sub>2g</sub> → <sup>2</sup>*E*<sub>g</sub> | 18900 | 20500 | 20000 [10] |
| [V(H₂O)₆]³⁺ | <sup>3</sup>*T*<sub>1g</sub> → <sup>3</sup>*T*<sub>2g</sub> | 16400 | 18600 | 17200 |
|  | <sup>3</sup>*T*<sub>1g</sub> → <sup>3</sup>*T*<sub>1g</sub>(P) | 29700 | 28800 | 25600 |
| [Cr(H₂O)₆]³⁺ | <sup>4</sup>*A*<sub>2g</sub> → <sup>4</sup>*T*<sub>2g</sub> | 16100 | 18600 | 17400 |
|  | <sup>4</sup>*A*<sub>2g</sub> → <sup>4</sup>*T*<sub>1g</sub>(F) | 25000 | 27000 | 24500 |
|  | <sup>4</sup>*A*<sub>2g</sub> → <sup>4</sup>*T*<sub>1g</sub>(P) | 39300 | 40900 | 37800 |
| [Ni(H₂O)₆]²⁺ | <sup>3</sup>*A*<sub>2g</sub> → <sup>3</sup>*T*<sub>2g</sub> | 7200 | 9600 | 8500 |
|  | <sup>3</sup>*A*<sub>2g</sub> → <sup>3</sup>*T*<sub>1g</sub>(F) | 12500 | 16100 | 13800 |
|  | <sup>3</sup>*A*<sub>2g</sub> → <sup>3</sup>*T*<sub>1g</sub>(P) | 28500 | 28000 | 25300 |

The calculated values are averages over the split components.

- CASSCF puts the first transition 800–1300 cm⁻¹ too low, because the splitting is too small
- CASSCF puts the transitions marked (P) 1500–4100 cm⁻¹ too high, because it overestimates the repulsion between electrons. Adding dynamic correlation with NEVPT2 reduces the difference for V and Ni
- NEVPT2 is 500–3200 cm⁻¹ (0.06–0.40 eV) too high for every transition. The order of the transitions is correct

These calculations include only the six water molecules bound to the metal. The water outside them is approximated by a continuum model. A study that also added outer water molecules reported solvent effects of up to 0.5 eV on the excitation energies [11]. With a sufficiently large active space and basis set as well, the mean absolute error of NEVPT2 in that study was 0.13 eV.

In [Ni(H₂O)₆]²⁺, a singlet state lies close to the second transition (16400 cm⁻¹ with NEVPT2). [Spin–orbit coupling](EXCITED_DETAILS.md#spinorbit-coupling) mixes the two, so include it when comparing with the shape of the measured band.

<details markdown="1">
<summary>Input (ORCA, [Cr(H₂O)₆]³⁺)</summary>

```text
! def2-TZVPP def2-TZVPP/C RIJCOSX def2/JK TightSCF CPCM(water)
%casscf
 nel 3
 norb 5
 mult 4,2
 nroots 10,40
 actorbs dorbs
 PTMethod SC_NEVPT2
end
* xyzfile 3 4 craq.xyz
```

`nel` is the number of d electrons and `norb` the number of d orbitals. `nroots` is the number of states that arise from this configuration, for each spin multiplicity. After convergence, make sure that the five active orbitals are the d orbitals of the metal.

</details>

## 9. Settings

| Item | Setting |
| :--- | :--- |
| Structure | r²SCAN-3c, or r²SCAN-D4/def2-TZVP |
| Energy | def2-TZVPP or larger. Use two or more functionals with different shares of HF exchange |
| Dispersion | Add a correction such as D4. It matters most with large ligands |
| Solvent | For charged complexes, use a continuum model in the optimization as well |
| Metals from period 5 on | def2 basis sets with an ECP, or ZORA or DKH ([relativistic effects](ELECTRONIC_STRUCTURE.md#9-relativistic-effects)) |
| Integration grid | Make it finer for functionals sensitive to the grid, such as M06-L |

<details markdown="1">
<summary>Input (ORCA, optimization of high-spin [Fe(NH₃)₆]²⁺)</summary>

```text
! UKS r2SCAN D4 def2-TZVP def2/J TightSCF SlowConv DefGrid3 Opt Freq CPCM(water)
* xyzfile 2 5 feam.xyz
```

`2 5` is the charge +2 and the spin multiplicity 5. For low spin, use `2 1`.

</details>

### If the SCF does not converge

1. Check the structure. Unreasonable distances between the metal and the ligands make convergence difficult
2. Increase the damping (`SlowConv` or `VerySlowConv` in ORCA)
3. Converge with a small basis set or a functional without HF exchange, and start from those orbitals
4. Converge a closed-shell oxidation state, and start from its orbitals

### Has it converged to the right state?

- Is the spin density on the metal close to the expected number of unpaired electrons?
- Is ⟨*S*²⟩ close to its expected value?
- Do other starting orbitals lead to the same energy?
- Does a stability analysis find a lower solution?

## 10. Procedure

1. List all possible spin multiplicities from the oxidation state and the number of d electrons
2. Optimize the structure for each multiplicity and make sure there are no imaginary frequencies
3. Use the spin density and ⟨*S*²⟩ to check that the calculation reached the intended state
4. Calculate the energies with two or more functionals with different shares of HF exchange
5. Add the thermal corrections and compare free energies
6. Compare with measured structures, magnetism and potentials
7. If the conclusion depends on the functional, check it with DLPNO-CCSD(T) or NEVPT2

## References

1. E. Becker, K. Kirchner, K. Mereiter, *Acta Crystallogr. Sect. E* **2009**, *65*, i71. [doi:10.1107/S1600536809036198](https://doi.org/10.1107/S1600536809036198)
2. E. F. Epstein, I. Bernal, *J. Chem. Soc. A* **1971**, 3628. [doi:10.1039/J19710003628](https://doi.org/10.1039/J19710003628)
3. M. Reiher, O. Salomon, B. A. Hess, *Theor. Chem. Acc.* **2001**, *107*, 48–55. [doi:10.1007/s00214-001-0300-3](https://doi.org/10.1007/s00214-001-0300-3)
4. B. M. Flöser, Y. Guo, C. Riplinger, F. Tuczek, F. Neese, *J. Chem. Theory Comput.* **2020**, *16*, 2224–2235. [doi:10.1021/acs.jctc.9b01109](https://doi.org/10.1021/acs.jctc.9b01109)
5. N. G. Connelly, W. E. Geiger, *Chem. Rev.* **1996**, *96*, 877–910. [doi:10.1021/cr940053x](https://doi.org/10.1021/cr940053x)
6. L. Noodleman, *J. Chem. Phys.* **1981**, *74*, 5737–5743. [doi:10.1063/1.440939](https://doi.org/10.1063/1.440939)
7. T. Soda, Y. Kitagawa, T. Onishi, Y. Takano, Y. Shigeta, H. Nagao, Y. Yoshioka, K. Yamaguchi, *Chem. Phys. Lett.* **2000**, *319*, 223–230. [doi:10.1016/S0009-2614(00)00166-4](https://doi.org/10.1016/S0009-2614(00)00166-4)
8. H. U. Güdel, A. Stebler, A. Furrer, *J. Phys. C: Solid State Phys.* **1980**, *13*, 3817–3822. [doi:10.1088/0022-3719/13/20/005](https://doi.org/10.1088/0022-3719/13/20/005)
9. Interpretation of Electronic Absorption Spectra: Tanabe-Sugano Diagrams, LibreTexts Chemistry. [chem.libretexts.org](https://chem.libretexts.org/Bookshelves/Inorganic_Chemistry/Map%3A_Inorganic_Chemistry_%28Housecroft%29/20%3A_d-Block_Metal_Chemistry_-_Coordination_Complexes/20.07%3A_Electronic_Spectra_-_Absorption/20.7F%3A_Interpretation_of_Electronic_Absorption_Spectra_-_Tanabe-Sugano_Diagrams)
10. Ti(H2O)6, LibreTexts Chemistry. [chem.libretexts.org](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Quantum_Tutorials_%28Rioux%29/06%3A_Group_Theory_with_Mathcad/6.07%3A_Ti%28H2O%296_3)
11. M. Radoń, G. Drabik, *J. Chem. Theory Comput.* **2018**, *14*, 4010–4027. [doi:10.1021/acs.jctc.8b00200](https://doi.org/10.1021/acs.jctc.8b00200)
