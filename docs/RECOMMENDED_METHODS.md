# Recommended Methods by Purpose

[日本語](RECOMMENDED_METHODS_JP.md) · [Home](../index.html)

This page lists the method to try first for each purpose. For molecular DFT it follows the review of Bursch et al. [1]. For spectra and excited states it also uses calculations made for this site and compared with experiment or accurate theoretical values.

## Contents

- [1. Reading the tables](#1-reading-the-tables)
- [2. Molecules: structures and energies](#2-molecules-structures-and-energies)
- [3. Molecules: spectra and excited states](#3-molecules-spectra-and-excited-states)
- [4. Metal complexes](#4-metal-complexes)
- [5. Crystals and surfaces](#5-crystals-and-surfaces)
- [6. Molecular dynamics](#6-molecular-dynamics)
- [7. Combinations to avoid](#7-combinations-to-avoid)
- [8. ORCA input](#8-orca-input)
- [References](#references)

## 1. Reading the tables

- Standard: a good balance of accuracy and cost, to be tried first
- Lighter: for large systems or many candidates
- More accurate: when the conclusion rests on a small energy difference, or to check the standard result

"A//B" means an energy with method A at a structure optimized with method B. Calculate all molecules to be compared with the same method.

The methods in the tables are starting points. If experimental or accurate theoretical values exist for a similar system, first check that the method reproduces them.

## 2. Molecules: structures and energies

The table assumes closed-shell organic molecules described well by one electron configuration.

| Purpose | Standard | Lighter | More accurate |
| :--- | :--- | :--- | :--- |
| Structure, frequencies | r²SCAN-3c [2] | B97-3c [3], GFN2-xTB [4] | PBE0-D4/def2-TZVP |
| [Conformers](MOLECULE.md#2-conformers) | Search with CREST [5], then optimize and rank with r²SCAN-3c | CREST with GFN2-xTB only | *ω*B97X-D4/def2-TZVPP//r²SCAN-3c |
| Reaction energy | *ω*B97X-D4/def2-TZVPP//r²SCAN-3c | r²SCAN-3c | *ω*B97M-V/def2-QZVPP, DLPNO-CCSD(T)/CBS |
| [Reaction barrier](REACTION_DETAILS.md) | *ω*B97X-D4/def2-TZVPP//r²SCAN-3c (or //PBEh-3c) | PBEh-3c (only to find candidate transition states) | *ω*B97M-V/def2-QZVPP, DLPNO-CCSD(T)/CBS |
| [Interaction energy between molecules](INTERMOLECULAR.md#3-interaction-energies-and-binding-energies) | *ω*B97X-D4/def2-TZVPP//r²SCAN-3c | r²SCAN-3c | *ω*B97M-V/def2-QZVPP, DLPNO-CCSD(T)/CBS |
| Free energy in solution | Energy as above, plus vibrational corrections (quasi-RRHO) and SMD [6] | r²SCAN-3c and SMD | Add a few solvent molecules, AIMD |
| p*K*<sub>a</sub>, redox potential | Free energies in solution, relative to a measured value of a similar compound | | Add a few solvent molecules |
| Bond breaking, diradicals | [CASSCF and NEVPT2](WAVEFUNCTION.md#7-multireference-methods) | Unrestricted DFT for a first estimate | Larger active space |

- Use at least a triple-zeta basis set for energies. For anions and noncovalent interactions add diffuse functions, as in ma-def2-TZVPP or def2-TZVPPD
- Always include a dispersion correction (D3, D4 or VV10). *ω*B97X-D4 and r²SCAN-3c already contain D4, and *ω*B97M-V contains VV10, so do not add another one
- Where *ω*B97X-D4 is not available, use *ω*B97X-D3 in ORCA and *ω*B97X-D (`wB97XD`) in Gaussian 16; PW6B95-D4 (PW6B95-D3 in Gaussian 16) is also an option for reaction energies. Use *ω*B97M-V and *ω*B97X-V for single points only, because VV10 is expensive in optimizations and frequencies
- For DLPNO-CCSD(T), NormalPNO with a triple-zeta basis set is practical for large molecules; use TightPNO with CBS extrapolation (or F12) when tight accuracy is needed, especially for noncovalent interactions, conformers and metal complexes
- Solvation energies of ions have large errors. Rewriting the reaction so that the number of charges stays the same cancels part of them

## 3. Molecules: spectra and excited states

| Purpose | Standard | More accurate | Watch out for |
| :--- | :--- | :--- | :--- |
| [Infrared, Raman](SPECTRA_DETAILS.md#2-infrared-spectra) | r²SCAN-3c, B97-3c, B3LYP-D3(BJ)/def2-TZVP | VPT2 (small molecules) | Multiply by a scaling factor. Add diffuse functions for Raman intensities |
| [¹H and ¹³C NMR](SPECTRA_DETAILS.md#4-nmr-chemical-shifts) | PBE0/pcSseg-2, CPCM | Average over conformers | Correct with a straight line. Carbons bonded to Cl, Br or I are far off |
| [Spin–spin coupling](SPECTRA_DETAILS.md#5-spinspin-coupling) | PBE0/pcJ-2 | Average over conformers | |
| [EPR](SPECTRA_DETAILS.md#6-epr) | B3LYP/EPR-III (H, B–F); pcH-2 or decontracted def2-TZVP for heavier elements | Average over vibrations | def2-SVP gives ¹³C values far from the others |
| [XPS](SPECTRA_DETAILS.md#8-xps) | ΔSCF with PBE0/def2-TZVP (decontracted) | Include relativistic effects | Compare differences within one sample |
| [Absorption wavelength](EXCITED_DETAILS.md#11-differences-between-methods) | TD-DFT with *ω*B97X-D3 or CAM-B3LYP/def2-TZVP, CPCM | ADC(2), EOM-CCSD | Choose the functional with measured values of similar dyes |
| [Charge-transfer excitation](EXCITED_DETAILS.md#4-valence-rydberg-and-charge-transfer-states) | TD-DFT with *ω*B97X-D3 or CAM-B3LYP | ADC(2), EOM-CCSD | GGA values are much too low |
| Crossings, two-electron excitations | CASSCF and NEVPT2 | Larger active space | TD-DFT cannot describe them |

Add diffuse functions (such as ma-def2-TZVP or def2-TZVPD) for small to medium molecules, oscillator strengths and charge-transfer states (def2-TZVP is practical for the visible absorption of large dyes). For Rydberg states and anions use def2-TZVPD or aug-cc-pVTZ. In Gaussian 16, where *ω*B97X-D3 is not available, use *ω*B97X-D (`wB97XD`) or CAM-B3LYP.

## 4. Metal complexes

Calculated examples of spin states and redox potentials are in [Calculations on Metal Complexes](METAL_COMPLEXES.md).

| Purpose | Standard | Check |
| :--- | :--- | :--- |
| Structure | r²SCAN-3c | Compare with PBE0-D4/def2-TZVP |
| Reaction energy (closed shell) | PBE0-D4/def2-TZVPP | Compare with r²SCAN-D4; use def2-QZVPP for tight checks |
| Order of spin states | Two or more functionals with different fractions of HF exchange | DLPNO-CCSD(T), CASSCF and NEVPT2 |

For 41 reactions of closed-shell metal complexes, the mean absolute error is 2.3 kcal/mol with PBE0-D4 and 3.3 kcal/mol with r²SCAN-D4 [7]. The fraction of HF exchange that suits transition metals is about half of that for organic molecules [1]. Do not use functionals with a large fraction, such as M06-2X, and use range-separated functionals with care.

Calculate every possible spin multiplicity, and check that ⟨*S*²⟩ does not deviate from the expected value. For elements of the fifth period and below, use the def2 basis sets with effective core potentials.

## 5. Crystals and surfaces

| Purpose | Standard | More accurate | Watch out for |
| :--- | :--- | :--- | :--- |
| Lattice constant | PBEsol [8] | Compare with other functionals and experiment | PBE is often slightly too large |
| Layered materials, molecular crystals | PBE-D3(BJ) | vdW-DF, many-body dispersion | Without dispersion the layers drift apart |
| [Band structure](INPUT_PERIODIC.md#6-band-structure) | PBE | HSE06, *GW* | The shape is right even with PBE, but the gap is too small |
| Band gap | HSE06, mBJ | *GW* | Include spin–orbit coupling for heavy elements |
| Transition-metal oxides, magnetism | PBE+*U*, spin-polarized | HSE06 | Try several magnetic orders. State the source of *U* |
| [Surfaces, adsorption](PERIODIC_SYSTEMS.md#7-surfaces) | Slab model with PBE-D3(BJ) | Compare with RPBE-D3(BJ), BEEF-vdW or other functionals | Number of layers, vacuum, dipole correction; PBE-D3(BJ) tends to overbind chemisorption on metals |
| [Phonons](PERIODIC_DETAILS.md#7-phonons) | PBEsol or PBE, linear response | | Converge the forces tightly first |

For the band gaps of 472 solids, the mean absolute error is 1.1 eV with PBE and 0.5 eV with mBJ and HSE06 [9]. mBJ approximates only the potential, so it cannot be used for energies or optimizations.

Choose pseudopotentials from a library with recommended cutoffs, such as SSSP [10]. Increase the cutoff and the *k* points until the quantity you want stops changing.

## 6. Molecular dynamics

| System | Standard | Watch out for |
| :--- | :--- | :--- |
| [Protein](BIOMOLECULES.md) in water | ff19SB with OPC [11] | Use TIP3P with ff14SB |
| Organic molecules, drugs | GAFF2 or OpenFF | Determine the charges as the force field prescribes |
| Nucleic acids, lipids | OL21 or OL15 (DNA), OL3 (RNA) and Lipid21 of AMBER | Follow the [recommendations of AMBER](https://ambermd.org/AmberModels.php) for combinations |
| Liquid water | TIP4P/2005 | Diffusion is too fast with TIP3P |
| [Binding free energy](MOLECULAR_DYNAMICS.md#7-free-energies-and-rare-events) | Alchemical free-energy calculation (FEP) with MBAR | Run at least 3 independent simulations and look at the spread |
| Reactions, charge transfer | [AIMD](AIMD.md) (GGA with D3) | Limited to tens of ps; combine with enhanced sampling for barriers. GGA underestimates barriers |
| Enzyme reactions | [QM/MM](QMMM.md) | Enlarge the QM region and check that the result holds |
| Long simulations close to DFT accuracy | [Machine-learning potentials](ML_POTENTIALS.md) | Compare with DFT values of your own system first |

Use a force field, water model and ion parameters that were developed together. Do not mix them with those of another force field. The entries for proteins, nucleic acids and lipids are AMBER combinations. Those for CHARMM are on the [page on biomolecules](BIOMOLECULES.md#4-force-fields-and-water).

## 7. Combinations to avoid

| Avoid | Reason | Instead |
| :--- | :--- | :--- |
| B3LYP/6-31G\* without dispersion | Widely used historically, but slower than modern composite methods and poor in accuracy (no dispersion, small basis set); partial error cancellation can make it look right, and modern guidelines advise against it [1] | r²SCAN-3c |
| Energies with a double-zeta basis set | Large basis set error | Triple zeta or larger, or a composite method |
| Barriers with GGA or meta-GGA | Too low because of the self-interaction error | *ω*B97X-D4, *ω*B97X-D3 |
| M06-2X for transition metals | Too much HF exchange | PBE0-D4, r²SCAN-D4 |
| CCSD(T) with a double-zeta basis set | Can be worse than DFT | DLPNO-CCSD(T)/CBS |
| TD-DFT with GGA for charge-transfer and Rydberg states | Excitation energies much too low | *ω*B97X-D3, CAM-B3LYP |
| Changing the basis set of a composite method, or adding D3 or D4 | Upsets the balance of its corrections | Give only the name of the method |
| One conformer of a flexible molecule | It may not be the most stable one | Conformer search |
| Differences between total energies of different methods | The result has no meaning | Calculate everything with the same method |

## 8. ORCA input

Examples of the keywords on the first line. The solvent is water (chloroform for NMR).

| Purpose | Keywords |
| :--- | :--- |
| Structure, frequencies | `! r2SCAN-3c TightOpt Freq SMD(water)` |
| Reaction energies, barriers | `! wB97X-D4 def2-TZVPP TightSCF SMD(water)` |
| Transition state | `! PBEh-3c OptTS Freq` |
| Accurate energy | `! DLPNO-CCSD(T) Extrapolate(3/4,cc) AutoAux TightPNO TightSCF` |
| Absorption wavelength | `! wB97X-D3 def2-TZVP TightSCF CPCM(water)` |
| NMR shifts | `! PBE0 pcSseg-2 AutoAux TightSCF NMR CPCM(chloroform)` |
| Reactions of metal complexes | `! PBE0 D4 def2-TZVPP TightSCF` |

`Extrapolate(3/4,cc)` extrapolates to the basis set limit from cc-pVTZ and cc-pVQZ. For `OptTS`, also add `%geom Calc_Hess true end` to compute the initial Hessian; for TD-DFT, add `%tddft nroots 10 tda false end`.

Complete inputs and how to read the results are in [Using ORCA, Gaussian and xTB](INPUT_MOLECULE.md). For crystals see [Using Quantum ESPRESSO and VASP](INPUT_PERIODIC.md), and for molecular dynamics [Using GROMACS, LAMMPS and OpenMM](INPUT_MD.md).

## References

1. M. Bursch, J.-M. Mewes, A. Hansen, S. Grimme, *Angew. Chem. Int. Ed.* **2022**, *61*, e202205735. [doi:10.1002/anie.202205735](https://doi.org/10.1002/anie.202205735)
2. S. Grimme, A. Hansen, S. Ehlert, J.-M. Mewes, *J. Chem. Phys.* **2021**, *154*, 064103. [doi:10.1063/5.0040021](https://doi.org/10.1063/5.0040021)
3. J. G. Brandenburg, C. Bannwarth, A. Hansen, S. Grimme, *J. Chem. Phys.* **2018**, *148*, 064104. [doi:10.1063/1.5012601](https://doi.org/10.1063/1.5012601)
4. C. Bannwarth, S. Ehlert, S. Grimme, *J. Chem. Theory Comput.* **2019**, *15*, 1652–1671. [doi:10.1021/acs.jctc.8b01176](https://doi.org/10.1021/acs.jctc.8b01176)
5. P. Pracht, F. Bohle, S. Grimme, *Phys. Chem. Chem. Phys.* **2020**, *22*, 7169–7192. [doi:10.1039/C9CP06869D](https://doi.org/10.1039/C9CP06869D)
6. A. V. Marenich, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2009**, *113*, 6378–6396. [doi:10.1021/jp810292n](https://doi.org/10.1021/jp810292n)
7. S. Ehlert, U. Huniar, J. Ning, J. W. Furness, J. Sun, A. D. Kaplan, J. P. Perdew, J. G. Brandenburg, *J. Chem. Phys.* **2021**, *154*, 061101. [doi:10.1063/5.0041008](https://doi.org/10.1063/5.0041008)
8. J. P. Perdew, A. Ruzsinszky, G. I. Csonka, O. A. Vydrov, G. E. Scuseria, L. A. Constantin, X. Zhou, K. Burke, *Phys. Rev. Lett.* **2008**, *100*, 136406. [doi:10.1103/PhysRevLett.100.136406](https://doi.org/10.1103/PhysRevLett.100.136406)
9. P. Borlido, T. Aull, A. W. Huran, F. Tran, M. A. L. Marques, S. Botti, *J. Chem. Theory Comput.* **2019**, *15*, 5069–5079. [doi:10.1021/acs.jctc.9b00322](https://doi.org/10.1021/acs.jctc.9b00322)
10. G. Prandini, A. Marrazzo, I. E. Castelli, N. Mounet, N. Marzari, *npj Comput. Mater.* **2018**, *4*, 72. [doi:10.1038/s41524-018-0127-2](https://doi.org/10.1038/s41524-018-0127-2)
11. C. Tian, K. Kasavajhala, K. A. A. Belfon, L. Raguette, H. Huang, A. N. Migues, J. Bickel, Y. Wang, J. Pincay, Q. Wu, C. Simmerling, *J. Chem. Theory Comput.* **2020**, *16*, 528–552. [doi:10.1021/acs.jctc.9b00591](https://doi.org/10.1021/acs.jctc.9b00591)
