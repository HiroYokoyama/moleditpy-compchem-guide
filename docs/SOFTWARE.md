# Software for Computational Chemistry

[日本語](SOFTWARE_JP.md) · [Home](../index.html)

Common programs, sorted by the kind of calculation.

## Contents

- [1. How to choose](#1-how-to-choose)
- [2. Quantum chemistry of molecules](#2-quantum-chemistry-of-molecules)
- [3. Semiempirical methods](#3-semiempirical-methods)
- [4. Crystals and surfaces](#4-crystals-and-surfaces)
- [5. Molecular dynamics](#5-molecular-dynamics)
- [6. Machine-learning potentials](#6-machine-learning-potentials)
- [7. Building, viewing, analyzing](#7-building-viewing-analyzing)

## 1. How to choose

Decide on the method first, then pick a program that offers it. [The map of the field](MAP.md) helps with the method. If several programs offer it, these points decide:

- Is it already installed in your group or computing center?
- Is there someone nearby you can ask?
- What do the papers you want to compare with use?
- Do the terms of use allow your case?
- Can it use GPUs or many nodes?

Even with the same method and basis set, programs differ in their default integration grids, auxiliary basis sets and convergence thresholds, so total energies differ slightly. Take energy differences only between calculations from one program with one set of settings.

The terms are a guide as of December 2026. Check the official site for use in a company and for the current conditions.

The column “Watch out for” is based on features and common use. Speed and accuracy were not measured.

## 2. Quantum chemistry of molecules

| Program | Terms | Known for | Watch out for |
| :--- | :--- | :--- | :--- |
| [ORCA](https://www.faccts.de/orca/) | Free for academic use | DFT, TD-DFT, DLPNO-CCSD(T), multireference methods; strong at accurate energies of larger molecules | No periodic systems. The source code is not public |
| [Gaussian](https://gaussian.com/) | Paid | DFT, TD-DFT, spectroscopy; used in a great many papers | No coupled-cluster method for large molecules, such as DLPNO-CCSD(T) |
| [GAMESS (US)](https://www.ameslab.gov/gamess-open-source-quantum-chemistry-software) | Free, license agreement | HF to CC, multireference methods, fragment molecular orbital method | The old input format takes practice |
| [Q-Chem](https://www.q-chem.com/) | Paid | Many functionals, excited states | Fewer published examples and tutorials than Gaussian and ORCA |
| [TURBOMOLE](https://www.turbomole.org/) | Paid | Fast DFT and CC2 with the RI approximation | The interactive input tool takes practice |
| [AMS (ADF)](https://www.scm.com/) | Paid | Slater-type basis functions, relativistic effects | Wavefunction methods such as CCSD(T) are missing or limited |
| [Molpro](https://www.molpro.net/) | Paid | Accurate electron correlation, multireference methods | Centered on wavefunction methods. For DFT alone, other programs are enough |
| [CFOUR](https://cfour.uni-mainz.de/cfour/) | Free for non-commercial use | Structures and properties with coupled cluster methods | No DFT. Suited to small molecules |
| [OpenMolcas](https://gitlab.com/Molcas/OpenMolcas) | Open source | CASSCF, CASPT2 | Requires knowledge of how to choose an active space |
| [Psi4](https://psicode.org/) | Open source | DFT, CC, SAPT; usable from Python | Cannot run in parallel over several nodes |
| [PySCF](https://pyscf.org/) | Open source | Python library for molecules and periodic systems | Requires writing the calculation in Python |
| [NWChem](https://nwchemgit.github.io/) | Open source | Large parallel calculations, also plane-wave DFT | Many settings, which take practice |
| [Dalton](https://daltonprogram.org/) | Open source | Molecular properties from response theory | Better suited to properties than to routine optimizations |

For the input, see [Using ORCA, Gaussian and xTB](INPUT_MOLECULE.md).

## 3. Semiempirical methods

| Program | Terms | Known for | Watch out for |
| :--- | :--- | :--- | :--- |
| [xtb](https://xtb-docs.readthedocs.io/) | Open source | GFN methods such as GFN2-xTB; optimization, frequencies, MD | Barriers and reaction energies are less accurate than with DFT |
| [CREST](https://crest-lab.github.io/crest-docs/) | Open source | Conformer search with the GFN methods | The conformers found need to be ranked again with DFT |
| [MOPAC](https://openmopac.net/) | Open source | PM6, PM7 | Errors vary widely with the elements and types of bonds |
| [DFTB+](https://dftbplus.org/) | Open source | DFTB for molecules and periodic systems | Needs parameters for every pair of elements |

## 4. Crystals and surfaces

| Program | Terms | Known for | Watch out for |
| :--- | :--- | :--- | :--- |
| [Quantum ESPRESSO](https://www.quantum-espresso.org/) | Open source | Plane-wave DFT with tools for phonons and bands | You choose the pseudopotentials yourself. Hybrid functionals are slow |
| [VASP](https://www.vasp.at/) | Paid | Plane-wave DFT with PAW; used in a great many papers | The PAW potentials, too, are only for license holders |
| [CP2K](https://www.cp2k.org/) | Open source | Gaussians combined with plane waves; AIMD of large systems | Long input. Fewer features are available with *k* points |
| [ABINIT](https://www.abinit.org/) | Open source | Plane-wave DFT, response functions, *GW* | Fewer published examples and tutorials than VASP and Quantum ESPRESSO |
| [GPAW](https://gpaw.readthedocs.io/) | Open source | PAW; used from Python through ASE | Requires some Python |
| [SIESTA](https://siesta-project.org/siesta/) | Open source | Localized atomic orbitals; suits large systems | You need to check yourself that the basis set is sufficient |
| [Phonopy](https://phonopy.github.io/phonopy/) | Open source | Phonons from the forces of other DFT programs | Needs another DFT program to calculate the forces |

For the input, see [Using Quantum ESPRESSO and VASP](INPUT_PERIODIC.md).

## 5. Molecular dynamics

| Program | Terms | Known for | Watch out for |
| :--- | :--- | :--- | :--- |
| [GROMACS](https://www.gromacs.org/) | Open source | Biomolecules and solutions; fast on CPU and GPU | Not suited to unusual potentials or reactions |
| [LAMMPS](https://www.lammps.org/) | Open source | Materials; supports many kinds of potentials | Preparing biomolecules and their force fields needs other tools |
| [OpenMM](https://openmm.org/) | Open source | MD for GPUs, used from Python | Requires some Python. Slow without a GPU |
| [AmberTools](https://ambermd.org/) | Open source | Preparation and analysis for the Amber force fields | Does not include the fast GPU engine (pmemd) |
| [Amber](https://ambermd.org/) | Free for non-commercial use | The fast MD engine for GPUs (pmemd) | Centered on force fields for biomolecules and organic molecules. Not suited to materials |
| [NAMD](https://www.tcbg.illinois.edu/Research/namd/) | Free for non-commercial use | Parallel MD of large biomolecules | Preparation and analysis are done in other programs such as VMD |
| [CHARMM](https://academiccharmm.org/) | Free for academic use | CHARMM force fields, many kinds of analysis | Its own input language takes practice |
| [PLUMED](https://www.plumed.org/) | Open source | Enhanced sampling, added to other MD programs | You choose the reaction coordinate, and the result depends on it |
| [Packmol](https://m3g.github.io/packmol/) | Open source | Starting structures packed with molecules | The structure is not in equilibrium. Minimize and equilibrate it before MD |

In MD the force field is a separate choice from the program. Some force fields can be used in several programs.

For the input, see [Using GROMACS, LAMMPS and OpenMM](INPUT_MD.md).

## 6. Machine-learning potentials

| Program | Terms | Known for | Watch out for |
| :--- | :--- | :--- | :--- |
| [AIMNet2](https://github.com/isayevlab/aimnetcentral) | Open source | Organic molecules, including charged ones | Covers a limited number of elements |
| [Orb](https://github.com/orbital-materials/orb-models) | Open source | OrbMol for molecules, others for materials | With the models that predict forces directly, energy is not conserved in MD |
| [MACE](https://github.com/ACEsuit/mace) | Open source | Code for training, and general-purpose models | License and coverage differ from model to model |
| [CHGNet](https://github.com/CederGroupHub/chgnet) | Open source | Inorganic crystals | Not suited to molecules or solutions |
| [fairchem](https://github.com/facebookresearch/fairchem) | Open source | Models for molecules, catalysts and materials | The UMA models can be downloaded only after accepting their license |
| [NequIP](https://github.com/mir-group/nequip) | Open source | Training on your own system | You prepare the training data yourself |
| [DeePMD-kit](https://github.com/deepmodeling/deepmd-kit) | Open source | Training on your own system, large-scale MD | You prepare the training data yourself, with many structures |

The code may be open source while the trained models have terms of their own. Also check what the training data cover ([systems the model has not seen](ML_POTENTIALS.md#systems-the-model-has-not-seen)).

For how to run them, see [Using Machine-Learning Potentials](INPUT_MLIP.md).

## 7. Building, viewing, analyzing

| Program | Terms | Known for | Watch out for |
| :--- | :--- | :--- | :--- |
| [MoleditPy](https://hiroyokoyama.github.io/python_molecular_editor/) | Open source | Building molecules, writing input, showing results | New, so there are few published examples and tutorials |
| [Avogadro](https://avogadro.cc/) | Open source | Building molecules and writing input | Limited tools for analyzing results |
| [Chemcraft](https://www.chemcraftprog.com/) | Paid | Showing results of many quantum chemistry programs, writing input | The free version has fewer features and is for Windows only |
| [GaussView](https://gaussian.com/gaussview6/) | Paid | Writing input for Gaussian and showing its results | Not suited to other programs |
| [VMD](https://www.tcbg.illinois.edu/Research/vmd/) | Free for non-commercial use | Showing and analyzing MD trajectories | [See below](#viewing-proteins-and-md) |
| [PyMOL](https://pymol.org/) | Open-source and paid versions | Drawing proteins | [See below](#viewing-proteins-and-md) |
| [ChimeraX](https://www.cgl.ucsf.edu/chimerax/) | Free for non-commercial use | Showing proteins and density maps | [See below](#viewing-proteins-and-md) |
| [VESTA](https://jp-minerals.org/vesta/en/) | Free for non-commercial use | Showing crystal structures and volumetric data | Not suited to analyzing calculations on molecules |
| [Multiwfn](http://sobereva.com/multiwfn/) | Open source | Wavefunction analysis | Driven by numbered menus with many entries, which take practice |
| [ASE](https://ase-lib.org/) | Open source | Runs many programs from Python | Requires some Python, and the programs themselves |
| [RDKit](https://www.rdkit.org/) | Open source | Handling SMILES, generating conformers | Requires some Python. Weak with metal complexes |
| [Open Babel](https://openbabel.org/) | Open source | Converting file formats | The 3D structures it builds are rough. Optimize them first |
| [MDAnalysis](https://www.mdanalysis.org/) | Open source | Analysis of MD in Python | Requires some Python. It does not display structures |

### Viewing proteins and MD

| Program | Strengths | Weaknesses |
| :--- | :--- | :--- |
| PyMOL | Figures for papers. Ribbons, surfaces, shadows and the language for selecting atoms are well developed, and there are many tutorials | Analysis of long trajectories. Input and results of quantum chemistry |
| ChimeraX | Large complexes and density maps from cryo-electron microscopy. The image quality is high as well | Fewer tools for analyzing MD than VMD |
| VMD | Playing and analyzing trajectories. It reads many formats and has many plugins | The interface is old and takes practice. Good-looking figures need more settings |
| MoleditPy | Editing structures, and the input and results of quantum chemistry, in one window | Fewer representations, fewer ways to select atoms and fewer analyses than the three above. The only protein surface is the van der Waals surface. It is new, so there are few published examples and tutorials |

- Figures of proteins for a paper: PyMOL or ChimeraX
- Studying MD trajectories: VMD. For analyses that are repeated many times, MDAnalysis or cpptraj (AmberTools)
- Cutting out part of an MD structure for quantum chemistry: MoleditPy

To show proteins and trajectories in MoleditPy, use the plugin [Large System Viewer](https://hiroyokoyama.github.io/moleditpy_large_system_viewer/). To read XTC, TRR and DCD files, also install [MD Trajectory Viewer](https://github.com/HiroYokoyama/moleditpy_md_trajectory_viewer).

This site is made by the developer of MoleditPy. The comparison is based on features and use; speed and image quality were not measured.
