# Using MoleditPy

[日本語](INPUT_MOLEDITPY_JP.md) ・ [Top](../index.html)

[MoleditPy](https://hiroyokoyama.github.io/python_molecular_editor/) is free software for drawing molecules, building their 3D structures and preparing calculations. Plugins add the functions that write input files and show results. This page takes ethyl acetate from the drawing to a calculation with ORCA and its results. The same steps work for Gaussian, GAMESS, Quantum ESPRESSO and VASP.

## Contents

- [1. Installation](#1-installation)
- [2. Drawing a molecule](#2-drawing-a-molecule)
- [3. Making the 3D structure](#3-making-the-3d-structure)
- [4. Measuring and saving](#4-measuring-and-saving)
- [5. Installing plugins](#5-installing-plugins)
- [6. Writing an ORCA input](#6-writing-an-orca-input)
- [7. Looking at the results](#7-looking-at-the-results)
- [8. Other programs](#8-other-programs)
- [9. More plugins](#9-more-plugins)
- [Further reading](#further-reading)

## 1. Installation

Python 3.9 or later is needed. Run these two lines in order, in PowerShell on Windows or in a terminal on macOS and Linux:

```
python -m pip install moleditpy-installer
python -m moleditpy_installer
```

Then start the program with `moleditpy`. If something fails, see the [Quick Start](https://github.com/HiroYokoyama/python_molecular_editor/wiki/Quick-Start).

## 2. Drawing a molecule

The 2D drawing is on the left and the 3D structure on the right. There are two ways to make a molecule:

- Draw it: choose an element or bond in the toolbar, then click and drag on the left. Rings are under "Templates"
- Use SMILES: enter it in "File > Import > SMILES...", for ethyl acetate `CCOC(C)=O`

Hydrogen atoms are added automatically. Check the drawing with the formula at the bottom right (C4H8O2). `Ctrl+Z` undoes a mistake.

## 3. Making the 3D structure

"Convert 2D to 3D" builds the 3D structure with its hydrogen atoms.

![MoleditPy with the 2D drawing and the 3D structure side by side](../img/moleditpy_main.png)

Figure 1. Ethyl acetate: 2D drawing (left) and 3D structure (right).

Drag with the left button to rotate the structure and use the wheel to zoom. The structure is optimized with a force field and serves as the starting point of a calculation. A force field finds a stable shape nearby, so flexible molecules need a [conformer search](MOLECULE.md#2-conformers). "Convert 2D to 3D" starts again from the drawing, so using it a second time can discard changes made in 3D.

## 4. Measuring and saving

Press "3D Select" and click atoms of the 3D structure in order.

| Atoms selected | Value shown |
| ---: | :--- |
| 2 | Distance |
| 3 | Bond angle |
| 4 | Dihedral angle |

- "File > Save Project" saves 2D and 3D together, to continue editing later
- "Export 3D" at the bottom right writes the structure as an XYZ or MOL file, or the view as an image

## 5. Installing plugins

Install the Plugin Installer first. All other plugins can then be installed from inside MoleditPy.

1. Press "Download" on the [page of the Plugin Installer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Plugin%20Installer) and save `plugin_installer.py`
2. Open "Plugin > Plugin Manager..." and drop the saved file on the window
3. Check the name and author, install it and close the window. "Plugin Installer..." appears in the "Plugin" menu
4. Open "Plugin > Plugin Installer...", search for a plugin and press "Install"
5. Close the window. The new plugins are now ready to use

![Window of the Plugin Installer](../img/moleditpy_plugin_installer.png)

Figure 2. The Plugin Installer after a search for "result analyzer".

The example on this page needs ORCA Input Generator Pro and ORCA Result Analyzer. "Update All" in the same window installs all updates.

The [list of plugins](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/) can also be browsed online. Plugins are programs that run with the same rights as MoleditPy, so install only those from authors you trust.

## 6. Writing an ORCA input

[ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro) adds "ORCA Input..." to "Export 3D" at the bottom right of the window. Make the 3D structure first, then choose it.

![Menu of Export 3D](../img/moleditpy_export.png)

Figure 3. The "Export 3D" menu. Each plugin that writes inputs adds an entry.

![Window for writing an ORCA input](../img/moleditpy_orca_input.png)

Figure 4. Input for the optimization and frequencies of ethyl acetate.

1. Write the method in "Simple Input Line", here `! r2SCAN-3c TightOpt Freq` (optimization and frequencies). "Builder..." lets you choose it from lists
2. Check the charge and the spin multiplicity in "Charge" and "Mult": 0 and 1 for ethyl acetate
3. Set "Processors" and "MaxCore" to suit the computer. `MaxCore` is the memory per core
4. Look at "Input Preview" on the right and save with "Save ORCA Input File..."

Run the saved file with ORCA, which is installed separately. How to run it and how to choose a method are explained in [Using ORCA, Gaussian and xTB](INPUT_MOLECULE.md).

```
/path/to/orca ethyl-acetate-opt.inp > ethyl-acetate-opt.out
```

## 7. Looking at the results

Install [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer) and drop the output file (`.out`) on the MoleditPy window.

![MoleditPy with the output of ethyl acetate](../img/moleditpy_analyzer.png)

Figure 5. The optimized structure and ORCA Result Analyzer.

The buttons for the results found in the file become active. First check that "Status" says "Terminated normally". "Frequencies" lists the vibrations and shows the motion of the atoms; a stable structure has no imaginary frequency. "Open Spectrum" draws the IR spectrum.

![Calculated IR spectrum of ethyl acetate](../img/ethyl_acetate_ir.png)

Figure 6. IR spectrum of ethyl acetate calculated with r²SCAN-3c. The band at 1788 cm⁻¹ is the C=O stretch; those at 1251 cm⁻¹ and 1055 cm⁻¹ are C–O stretches.

The inputs and outputs of this page are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_ethyl_acetate). The outputs can be opened without ORCA to try this step. An NMR calculation is included.

## 8. Other programs

The steps are the same for Gaussian, GAMESS, Quantum ESPRESSO and VASP: write the input from "Export 3D", run it, and drop the output on the MoleditPy window.

Table 1. Plugins for each program.

| Program | Writing the input | Viewing the results | File to open |
| :--- | :--- | :--- | :--- |
| ORCA | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro) | [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer) | `.out` |
| Gaussian | [Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro) | [Gaussian Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Result%20Analyzer) | `.log`, `.fchk` |
| GAMESS | [GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro) | [GAMESS Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Result%20Analyzer) | `.log` |
| Quantum ESPRESSO | [Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator) | [Quantum ESPRESSO Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Result%20Analyzer) | `.out` |
| VASP | [VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator) | [VASP Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Result%20Analyzer) | `vasprun.xml` |

For crystals and surfaces, first build the periodic structure with [Cell Editor](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Cell%20Editor) or [Slab Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Slab%20Builder). For VASP, the pseudopotential file `POTCAR` is not included and must be added.

How to write the settings and check the results is explained on the page of each program:

- [Using ORCA, Gaussian and xTB](INPUT_MOLECULE.md)
- [Using Quantum ESPRESSO and VASP](INPUT_PERIODIC.md)
- [Using GROMACS, LAMMPS and OpenMM](INPUT_MD.md)
- [Using Machine-Learning Potentials](INPUT_MLIP.md)

There are also input generators for [ADF](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ADF%20Input%20Generator), [CFOUR](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CFOUR%20Input%20Generator), [CP2K](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CP2K%20Input%20Generator), [Dalton](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Dalton%20Input%20Generator), [MOPAC](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MOPAC%20Input%20Generator), [Molpro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molpro%20Input%20Generator), [NWChem](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NWChem%20Input%20Generator), [OpenMolcas](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMolcas%20Input%20Generator), [Psi4](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Psi4%20Input%20Generator), [Q-Chem](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Q-Chem%20Input%20Generator) and [TURBOMOLE](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=TURBOMOLE%20Input%20Generator).

## 9. More plugins

There are more than 120 plugins. Table 2 shows some of them; search the [list of plugins](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/) for the rest.

Table 2. Tasks and plugins.

| Task | Plugin |
| :--- | :--- |
| Quantum chemistry inside MoleditPy | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator) |
| Semiempirical methods and machine-learning potentials | [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer), [AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator) |
| Search for conformers | [Conformational Search](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Conformational%20Search) |
| Send jobs to a computer and fetch the results | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager) |
| View orbitals and densities | [Cube File Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Cube%20File%20Viewer), [Molden Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molden%20Analyzer) |
| Study bonds and interactions between molecules | [QTAIM Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=QTAIM%20Analyzer), [NCI Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NCI%20Analyzer), [IGMH Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=IGMH%20Analyzer) |
| Build MD systems and view trajectories | [MD System Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20System%20Builder), [MD Trajectory Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20Trajectory%20Viewer) |
| Make figures for presentations | [Advanced Rendering](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Advanced%20Rendering), [Blender Export](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Blender%20Export) |

Without a program such as ORCA, the [PySCF Calculator tutorial](https://hiroyokoyama.github.io/moleditpy_pyscf-calculator/tutorial/index.html) takes you through a complete calculation.

## Further reading

- [Your First Molecule](https://github.com/HiroYokoyama/python_molecular_editor/wiki/Your-First-Molecule)
- [User Manual](https://github.com/HiroYokoyama/python_molecular_editor/wiki/User-Manual)
- [Using Plugins](https://github.com/HiroYokoyama/python_molecular_editor/wiki/Using-Plugins)
