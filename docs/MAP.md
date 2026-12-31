# A Map of Computational Chemistry

[日本語](MAP_JP.md) · [Home](../index.html)

DFT, MD, AIMD and MLIP are not items of one list. DFT and MLIP give the energy, MD moves the atoms, and AIMD is a combination of both. This page divides a calculation into three choices:

1. What to look at: atoms, molecules, aggregates, solutions, biomolecules, crystals, surfaces
2. How to get the energy: wavefunction methods, DFT, semiempirical methods, machine-learning potentials, force fields
3. How to treat the structure: a single structure, optimization, molecular dynamics, Monte Carlo

It is written for readers who have run one kind of calculation and want to see how the other fields relate to it.

## Contents

- [1. What to look at](#1-what-to-look-at)
- [2. How to get the energy](#2-how-to-get-the-energy)
- [3. How to treat the structure](#3-how-to-treat-the-structure)
- [4. Combining 2 and 3](#4-combining-2-and-3)
- [5. How to include the surroundings](#5-how-to-include-the-surroundings)
- [6. Starting from the question](#6-starting-from-the-question)
- [7. Where errors come from](#7-where-errors-come-from)
- [8. Scales above the atoms](#8-scales-above-the-atoms)
- [9. Plugins for MoleditPy](#9-plugins-for-moleditpy)
- [References](#references)

## 1. What to look at

A larger system does not only have more atoms. Each step adds a problem that could be left out before.

| System | Typical questions | What is new | Usual methods |
| :--- | :--- | :--- | :--- |
| Atoms | Ionization energies, spin states | Electron correlation, relativistic effects | Wavefunction methods |
| [Molecules](MOLECULE.md) | Structure, reactions, spectra | Bond rearrangement, conformers | DFT, CCSD(T) |
| [Aggregates (complexes, clusters)](INTERMOLECULAR.md) | Binding strength, arrangement | Dispersion, many arrangements | DFT with dispersion correction, xTB |
| [Solutions, liquids](INTERMOLECULAR.md) | Solubility, p*K*<sub>a</sub>, solvent structure | Thermal motion, statistical averages | Continuum models, MD |
| [Polymers, biomolecules](MOLECULAR_DYNAMICS.md) | Folding, binding affinity | Long time scales | Classical MD, QM/MM |
| [Crystals](PERIODIC_SYSTEMS.md) | Bands, lattice constants, elasticity | Periodicity, *k* points | Plane-wave DFT |
| [Surfaces, interfaces](PERIODIC_SYSTEMS.md) | Adsorption, catalysis, electrodes | Periodicity together with disorder | DFT of slab models, MLIP |

## 2. How to get the energy

All methods take the positions of the atoms and return an energy and forces. They differ in how far they solve for the electrons.

| Method | Treatment of the electrons | Cost | Watch out for |
| :--- | :--- | :--- | :--- |
| [Wavefunction methods](ELECTRONIC_STRUCTURE.md) (MP2, CCSD(T)) | Approximate wavefunction | *N*⁵ for MP2, *N*⁷ for CCSD(T) | Small systems only; strong dependence on the basis set |
| [DFT](DFT.md) [1, 2] | From the electron density | *N*³ to *N*⁴ | Results depend on the functional; dispersion needs a correction [3] |
| Semiempirical methods (GFN2-xTB [4], PM7) | Fewer integrals, made up for by parameters | *N*³ with a small prefactor | Large errors for barriers and unusual bonds |
| [Machine-learning potentials](ML_POTENTIALS.md) (MLIP) [5, 6] | Not solved; learned from DFT or similar data | *N* | Unreliable for structures far from the training data |
| [Classical force fields](MOLECULAR_DYNAMICS.md) | Not solved; formulas for bonds, charges and van der Waals terms | *N* to *N* log *N* | Bonds usually cannot rearrange |
| Coarse-grained models | Not solved; several atoms become one particle | *N* | Atomic detail is lost |

*N* is the size of the system. With CCSD(T), a system twice as large takes about 2⁷ = 128 times the work. DLPNO-CCSD(T) [7], which uses local correlation, slows this growth greatly and reaches hundreds of atoms.

## 3. How to treat the structure

| Treatment | What it gives |
| :--- | :--- |
| Single point | Energy and properties of that structure |
| Optimization | Stable structures, transition states |
| Frequencies | Infrared and Raman spectra, thermodynamic quantities |
| Molecular dynamics (MD) | Averages at a temperature, and the change with time |
| Monte Carlo (MC) | Averages only, without time |
| Enhanced sampling (metadynamics [8] and others) | Free energies of rare events |

## 4. Combining 2 and 3

MD has different names, depending on where the forces come from.

| Source of the forces | Single structure, optimization | Together with MD |
| :--- | :--- | :--- |
| Wavefunction methods | Accurate reaction energies | Hardly ever done |
| DFT | The standard of quantum chemistry | Ab initio MD (AIMD) [9] |
| Semiempirical methods | Conformer search, preparation | xTB MD and others |
| Machine-learning potentials | Optimization in place of DFT | MLIP MD |
| Classical force fields | Molecular mechanics (MM) | Classical MD |

AIMD solves for the electrons at every step, so bonds can rearrange. In return, a few hundred atoms for tens of ps are usual. Classical MD reaches µs but usually cannot describe reactions. MLIP MD fills the gap.

![Typical numbers of atoms and simulated times](../img/scales.png)

Figure 1. The range of common calculations: dynamics above, single structures below. The borders are a guide and move with the computer and the settings.

It is also possible to treat only a part of the system accurately. In QM/MM [10] the reacting part is described by DFT, for example, and its surroundings by a force field.

## 5. How to include the surroundings

| Method | What it does | Suited to |
| :--- | :--- | :--- |
| Gas phase | Leaves them out | Gas-phase experiments, comparison of methods |
| Continuum models (CPCM, SMD [11]) | Replace the solvent by a dielectric | Molecules without specific interactions with the solvent |
| Explicit solvent | Places solvent molecules and averages over MD | Hydrogen bonds, solvent structure, diffusion |
| Periodic boundary conditions | Repeat the box without end | Liquids, crystals, surfaces |

## 6. Starting from the question

| Question | First calculation | If that is not enough |
| :--- | :--- | :--- |
| Structure and reactivity of a molecule | DFT optimization and frequencies | Single point with DLPNO-CCSD(T) |
| Shape of a flexible molecule | Conformer search with xTB, then DFT | MD with solvent |
| Solvent structure, diffusion coefficient | Classical MD | MLIP MD, AIMD |
| Reaction in solution | DFT with a continuum model | AIMD with enhanced sampling, QM/MM |
| Binding of a drug to a protein | Classical MD, free-energy calculation | QM/MM |
| Band structure | Plane-wave DFT (GGA) | Hybrid functional, *GW* |
| Stability of crystals | Comparison of total energies with DFT | Free energy including phonons |
| Adsorption on a surface | DFT of a slab model | MLIP for many arrangements |

## 7. Where errors come from

If a result does not agree with experiment, look at these causes one by one. Improving one of them leaves the others as they are.

- Model: too small a piece of the system, no solvent or counterion, wrong protonation state
- Energy: limits of the functional, force field or training data
- Numerics: basis set, cutoff, *k* points, integration grid
- Sampling: another conformer exists, or the MD is too short
- Comparison: an electronic energy is compared with an experimental free energy

Checking the model and the sampling often helps more than a more accurate method.

## 8. Scales above the atoms

At sizes where atoms can no longer be counted, the variables are quantities that combine many of them. This site is about the chemistry of molecules and only names the methods.

| Method | Variables | Used for |
| :--- | :--- | :--- |
| Kinetic Monte Carlo | States and the rate constants between them | Catalysis, crystal growth |
| Dissipative particle dynamics (DPD) | Lumps of molecules | Phase separation, micelles |
| Phase-field method | Fields of phase and composition | Growth of microstructures |
| Finite elements, fluid dynamics | Fields of stress, temperature and flow | Parts, reactors |

Calculations at a lower scale pass values upward. Barriers from DFT give the rate constants of kinetic models, and viscosities or elastic moduli from MD enter continuum calculations. The errors of these values are passed on as well.

## 9. Plugins for MoleditPy

[MoleditPy](https://hiroyokoyama.github.io/python_molecular_editor/) is an editor for building structures and for handling the input and results of calculations. These plugins belong to the topics of this page.

| Purpose | Plugins |
| :--- | :--- |
| Quantum chemistry of molecules | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator), [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro), [Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro), [GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro) |
| Semiempirical methods | [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer), [Tblite Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Tblite%20Calculator), [MOPAC Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MOPAC%20Input%20Generator) |
| Machine-learning potentials | [AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator), [OrbMol Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OrbMol%20Calculator) |
| Classical MD | [Force Field Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Force%20Field%20Builder), [MD System Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20System%20Builder), [GROMACS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GROMACS%20Input%20Generator), [LAMMPS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=LAMMPS%20Input%20Generator), [OpenMM Script Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMM%20Script%20Generator) |
| Analysis of trajectories | [MD Trajectory Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20Trajectory%20Viewer), [Trajectory Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Trajectory%20Analysis) |
| Lipid bilayers | [Bilayer Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Bilayer%20Builder%20%28Packmol-GUI%20for%20MoleditPy%29), [Membrane Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Membrane%20Analysis) |
| Crystals and surfaces | [CIF Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CIF%20Viewer), [Cell Editor](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Cell%20Editor), [Slab Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Slab%20Builder), [VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator), [Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator), [CP2K Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CP2K%20Input%20Generator) |
| Running calculations | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager), [ORCA Batch Runner](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Batch%20Runner) |

The [Plugin Explorer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/) lists all of them.

## References

1. P. Hohenberg, W. Kohn, *Phys. Rev.* **1964**, *136*, B864–B871. [doi:10.1103/PhysRev.136.B864](https://doi.org/10.1103/PhysRev.136.B864)
2. W. Kohn, L. J. Sham, *Phys. Rev.* **1965**, *140*, A1133–A1138. [doi:10.1103/PhysRev.140.A1133](https://doi.org/10.1103/PhysRev.140.A1133)
3. S. Grimme, J. Antony, S. Ehrlich, H. Krieg, *J. Chem. Phys.* **2010**, *132*, 154104. [doi:10.1063/1.3382344](https://doi.org/10.1063/1.3382344)
4. C. Bannwarth, S. Ehlert, S. Grimme, *J. Chem. Theory Comput.* **2019**, *15*, 1652–1671. [doi:10.1021/acs.jctc.8b01176](https://doi.org/10.1021/acs.jctc.8b01176)
5. J. Behler, M. Parrinello, *Phys. Rev. Lett.* **2007**, *98*, 146401. [doi:10.1103/PhysRevLett.98.146401](https://doi.org/10.1103/PhysRevLett.98.146401)
6. O. T. Unke, S. Chmiela, H. E. Sauceda, M. Gastegger, I. Poltavsky, K. T. Schütt, A. Tkatchenko, K.-R. Müller, *Chem. Rev.* **2021**, *121*, 10142–10186. [doi:10.1021/acs.chemrev.0c01111](https://doi.org/10.1021/acs.chemrev.0c01111)
7. C. Riplinger, B. Sandhoefer, A. Hansen, F. Neese, *J. Chem. Phys.* **2013**, *139*, 134101. [doi:10.1063/1.4821834](https://doi.org/10.1063/1.4821834)
8. A. Laio, M. Parrinello, *Proc. Natl. Acad. Sci. USA* **2002**, *99*, 12562–12566. [doi:10.1073/pnas.202427399](https://doi.org/10.1073/pnas.202427399)
9. R. Car, M. Parrinello, *Phys. Rev. Lett.* **1985**, *55*, 2471–2474. [doi:10.1103/PhysRevLett.55.2471](https://doi.org/10.1103/PhysRevLett.55.2471)
10. A. Warshel, M. Levitt, *J. Mol. Biol.* **1976**, *103*, 227–249. [doi:10.1016/0022-2836(76)90311-9](https://doi.org/10.1016/0022-2836%2876%2990311-9)
11. A. V. Marenich, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2009**, *113*, 6378–6396. [doi:10.1021/jp810292n](https://doi.org/10.1021/jp810292n)
