# Software for Computational Chemistry

[日本語](SOFTWARE_JP.md) · [Home](../index.html)

Common programs, sorted by the kind of calculation. The lists are not complete.

## Contents

- [1. How to choose](#1-how-to-choose)
- [2. Quantum chemistry of molecules](#2-quantum-chemistry-of-molecules)
- [3. Semiempirical methods](#3-semiempirical-methods)
- [4. Crystals and surfaces](#4-crystals-and-surfaces)
- [5. Molecular dynamics](#5-molecular-dynamics)
- [6. Machine-learning potentials](#6-machine-learning-potentials)
- [7. Building, viewing, analyzing](#7-building-viewing-analyzing)
- [8. Plugins for MoleditPy](#8-plugins-for-moleditpy)

## 1. How to choose

Decide on the method first, then pick a program that offers it. [The map of the field](MAP.md) helps with the method. If several programs offer it, these points decide:

- Is it already installed in your group or computing center?
- Is there someone nearby you can ask?
- What do the papers you want to compare with use?
- Do the terms of use allow your case?
- Can it use GPUs or many nodes?

Even with the same method and basis set, programs differ in their default integration grids, auxiliary basis sets and convergence thresholds, so total energies differ slightly. Take energy differences only between calculations from one program with one set of settings.

The terms are a guide as of December 2026. Check the official site for use in a company and for the current conditions.

## 2. Quantum chemistry of molecules

| Program | Terms | Known for |
| :--- | :--- | :--- |
| [ORCA](https://www.faccts.de/orca/) | Free for academic use | DFT, TD-DFT, DLPNO-CCSD(T), multireference methods; strong at accurate energies of larger molecules |
| [Gaussian](https://gaussian.com/) | Paid | DFT, TD-DFT, spectroscopy; used in a great many papers |
| [GAMESS (US)](https://www.ameslab.gov/gamess-open-source-quantum-chemistry-software) | Free, license agreement | HF to CC, multireference methods, fragment molecular orbital method |
| [Q-Chem](https://www.q-chem.com/) | Paid | Many functionals, excited states |
| [TURBOMOLE](https://www.turbomole.org/) | Paid | Fast DFT and CC2 with the RI approximation |
| [AMS (ADF)](https://www.scm.com/) | Paid | Slater-type basis functions, relativistic effects |
| [Molpro](https://www.molpro.net/) | Paid | Accurate electron correlation, multireference methods |
| [CFOUR](https://cfour.uni-mainz.de/cfour/) | Free for non-commercial use | Structures and properties with coupled cluster methods |
| [OpenMolcas](https://gitlab.com/Molcas/OpenMolcas) | Open source | CASSCF, CASPT2 |
| [Psi4](https://psicode.org/) | Open source | DFT, CC, SAPT; usable from Python |
| [PySCF](https://pyscf.org/) | Open source | Python library for molecules and periodic systems |
| [NWChem](https://nwchemgit.github.io/) | Open source | Large parallel calculations, also plane-wave DFT |
| [Dalton](https://daltonprogram.org/) | Open source | Molecular properties from response theory |

## 3. Semiempirical methods

| Program | Terms | Known for |
| :--- | :--- | :--- |
| [xtb](https://xtb-docs.readthedocs.io/) | Open source | GFN methods such as GFN2-xTB; optimization, frequencies, MD |
| [CREST](https://crest-lab.github.io/crest-docs/) | Open source | Conformer search with the GFN methods |
| [MOPAC](https://openmopac.net/) | Open source | PM6, PM7 |
| [DFTB+](https://dftbplus.org/) | Open source | DFTB for molecules and periodic systems |

## 4. Crystals and surfaces

| Program | Terms | Known for |
| :--- | :--- | :--- |
| [VASP](https://www.vasp.at/) | Paid | Plane-wave DFT with PAW; used in a great many papers |
| [Quantum ESPRESSO](https://www.quantum-espresso.org/) | Open source | Plane-wave DFT with tools for phonons and bands |
| [CP2K](https://www.cp2k.org/) | Open source | Gaussians combined with plane waves; AIMD of large systems |
| [ABINIT](https://www.abinit.org/) | Open source | Plane-wave DFT, response functions, *GW* |
| [GPAW](https://gpaw.readthedocs.io/) | Open source | PAW; used from Python through ASE |
| [SIESTA](https://siesta-project.org/siesta/) | Open source | Localized atomic orbitals; suits large systems |
| [Phonopy](https://phonopy.github.io/phonopy/) | Open source | Phonons from the forces of other DFT programs |

## 5. Molecular dynamics

| Program | Terms | Known for |
| :--- | :--- | :--- |
| [GROMACS](https://www.gromacs.org/) | Open source | Biomolecules and solutions; fast on CPU and GPU |
| [LAMMPS](https://www.lammps.org/) | Open source | Materials; supports many kinds of potentials |
| [OpenMM](https://openmm.org/) | Open source | MD for GPUs, used from Python |
| [AmberTools](https://ambermd.org/) | Open source | Preparation and analysis for the Amber force fields |
| [Amber](https://ambermd.org/) | Free for non-commercial use | The fast MD engine for GPUs (pmemd) |
| [NAMD](https://www.tcbg.illinois.edu/Research/namd/) | Free for non-commercial use | Parallel MD of large biomolecules |
| [CHARMM](https://academiccharmm.org/) | Free for academic use | CHARMM force fields, many kinds of analysis |
| [PLUMED](https://www.plumed.org/) | Open source | Enhanced sampling, added to other MD programs |
| [Packmol](https://m3g.github.io/packmol/) | Open source | Starting structures packed with molecules |

In MD the force field is a separate choice from the program. Some force fields can be used in several programs.

## 6. Machine-learning potentials

| Program | Terms | Known for |
| :--- | :--- | :--- |
| [AIMNet2](https://github.com/isayevlab/aimnetcentral) | Open source | Organic molecules, including charged ones |
| [Orb](https://github.com/orbital-materials/orb-models) | Open source | OrbMol for molecules, others for materials |
| [MACE](https://github.com/ACEsuit/mace) | Open source | Code for training, and general-purpose models |
| [CHGNet](https://github.com/CederGroupHub/chgnet) | Open source | Inorganic crystals |
| [fairchem](https://github.com/facebookresearch/fairchem) | Open source | Models for molecules, catalysts and materials |
| [NequIP](https://github.com/mir-group/nequip) | Open source | Training on your own system |
| [DeePMD-kit](https://github.com/deepmodeling/deepmd-kit) | Open source | Training on your own system, large-scale MD |

The code may be open source while the trained models have terms of their own. Also check what the training data cover ([systems the model has not seen](ML_POTENTIALS.md#systems-the-model-has-not-seen)).

## 7. Building, viewing, analyzing

| Program | Terms | Known for |
| :--- | :--- | :--- |
| [MoleditPy](https://hiroyokoyama.github.io/python_molecular_editor/) | Open source | Building molecules, writing input, showing results |
| [Avogadro](https://avogadro.cc/) | Open source | Building molecules and writing input |
| [VMD](https://www.tcbg.illinois.edu/Research/vmd/) | Free for non-commercial use | Showing and analyzing MD trajectories |
| [PyMOL](https://pymol.org/) | Open-source and paid versions | Drawing proteins |
| [VESTA](https://jp-minerals.org/vesta/en/) | Free for non-commercial use | Showing crystal structures and volumetric data |
| [Multiwfn](http://sobereva.com/multiwfn/) | Open source | Wavefunction analysis |
| [ASE](https://ase-lib.org/) | Open source | Runs many programs from Python |
| [RDKit](https://www.rdkit.org/) | Open source | Handling SMILES, generating conformers |
| [Open Babel](https://openbabel.org/) | Open source | Converting file formats |
| [MDAnalysis](https://www.mdanalysis.org/) | Open source | Analysis of MD in Python |

## 8. Plugins for MoleditPy

These plugins write input for the programs above or show their results. Most of the programs themselves must be installed separately.

| Program | Plugins |
| :--- | :--- |
| ORCA | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro), [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer), [ORCA Batch Runner](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Batch%20Runner) |
| Gaussian | [Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro), [Gaussian Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Result%20Analyzer) |
| GAMESS (US) | [GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro), [GAMESS Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Result%20Analyzer) |
| Q-Chem | [Q-Chem Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Q-Chem%20Input%20Generator) |
| TURBOMOLE | [TURBOMOLE Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=TURBOMOLE%20Input%20Generator) |
| AMS (ADF) | [ADF Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ADF%20Input%20Generator) |
| Molpro | [Molpro Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molpro%20Input%20Generator) |
| CFOUR | [CFOUR Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CFOUR%20Input%20Generator) |
| OpenMolcas | [OpenMolcas Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMolcas%20Input%20Generator) |
| Psi4 | [Psi4 Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Psi4%20Input%20Generator) |
| PySCF | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator), [PySCF Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Input%20Generator) |
| NWChem | [NWChem Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NWChem%20Input%20Generator) |
| Dalton | [Dalton Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Dalton%20Input%20Generator) |
| xtb | [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer), [Tblite Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Tblite%20Calculator) |
| MOPAC | [MOPAC Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MOPAC%20Input%20Generator) |
| VASP | [VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator), [VASP Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Result%20Analyzer) |
| Quantum ESPRESSO | [Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator), [Quantum ESPRESSO Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Result%20Analyzer) |
| CP2K | [CP2K Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CP2K%20Input%20Generator) |
| GROMACS | [GROMACS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GROMACS%20Input%20Generator) |
| LAMMPS | [LAMMPS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=LAMMPS%20Input%20Generator) |
| OpenMM | [OpenMM Script Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMM%20Script%20Generator) |
| Packmol | [Bilayer Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Bilayer%20Builder%20%28Packmol-GUI%20for%20MoleditPy%29) |
| AIMNet2 | [AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator) |
| Orb | [OrbMol Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OrbMol%20Calculator) |
| VMD | [VMD-Tachyon Export](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VMD-Tachyon%20Export) |
| Multiwfn | [Multiwfn Console](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Multiwfn%20Console) |
| Open Babel | [OpenBabel Conversion Tool](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenBabel%20Conversion%20Tool), [Open Babel Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Open%20Babel%20Optimizer) |
