# Using MoleditPy

[日本語](INPUT_MOLEDITPY_JP.md) ・ [Top](../index.html)

[MoleditPy](https://hiroyokoyama.github.io/python_molecular_editor/) is free software for drawing molecules, building their 3D structures and preparing calculations. Plugins add the functions that write input files and show results. This page takes ethyl acetate from the drawing to a calculation with ORCA and its results.

## Contents

- [1. Installation](#1-installation)
- [2. Drawing a molecule](#2-drawing-a-molecule)
- [3. Making the 3D structure](#3-making-the-3d-structure)
- [4. Measuring and saving](#4-measuring-and-saving)
- [5. Installing plugins](#5-installing-plugins)
- [6. Writing an ORCA input](#6-writing-an-orca-input)
- [7. Looking at the results](#7-looking-at-the-results)
- [8. Other plugins](#8-other-plugins)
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
- "Export 3D" writes the structure as an XYZ or MOL file, or the view as an image

## 5. Installing plugins

1. Download a plugin from the [list of plugins](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/)
2. Open "Plugin > Plugin Manager..." and drop the downloaded file (`.py` or `.zip`) on the window
3. Check the name and author shown, then close the window. The plugin is loaded when it closes

The [Plugin Installer](https://github.com/HiroYokoyama/moleditpy-plugins/wiki/Plugin-Plugin-Installer) is convenient for installing several plugins and keeping them up to date. Plugins are programs that run with the same rights as MoleditPy, so install only those from authors you trust.

## 6. Writing an ORCA input

[ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro) adds "File > Export > ORCA Input...". Make the 3D structure first, then open it.

![Window for writing an ORCA input](../img/moleditpy_orca_input.png)

Figure 2. Input for the optimization and frequencies of ethyl acetate.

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

Figure 3. The optimized structure and ORCA Result Analyzer.

The buttons for the results found in the file become active. First check that "Status" says "Terminated normally". "Frequencies" lists the vibrations and shows the motion of the atoms; a stable structure has no imaginary frequency. "Open Spectrum" draws the IR spectrum.

![Calculated IR spectrum of ethyl acetate](../img/ethyl_acetate_ir.png)

Figure 4. IR spectrum of ethyl acetate calculated with r²SCAN-3c. The band at 1788 cm⁻¹ is the C=O stretch; those at 1251 cm⁻¹ and 1055 cm⁻¹ are C–O stretches.

The inputs and outputs of this page are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_ethyl_acetate). The outputs can be opened without ORCA to try this step. An NMR calculation is included.

## 8. Other plugins

Table 1. Tasks and plugins.

| Task | Plugin |
| :--- | :--- |
| Quantum chemistry inside MoleditPy | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator) |
| Optimization with a semiempirical method | [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer) |
| Search for conformers | [Conformational Search](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Conformational%20Search) |
| Send jobs to a computer and fetch the results | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager) |
| Gaussian | See [Using ORCA, Gaussian and xTB](INPUT_MOLECULE.md) |
| Crystals and surfaces | See [Using Quantum ESPRESSO and VASP](INPUT_PERIODIC.md) |
| Molecular dynamics | See [Using GROMACS, LAMMPS and OpenMM](INPUT_MD.md) |
| Machine-learning potentials | See [Using Machine-Learning Potentials](INPUT_MLIP.md) |

Without a program such as ORCA, the [PySCF Calculator tutorial](https://hiroyokoyama.github.io/moleditpy_pyscf-calculator/tutorial/index.html) takes you through a complete calculation.

## Further reading

- [Your First Molecule](https://github.com/HiroYokoyama/python_molecular_editor/wiki/Your-First-Molecule)
- [User Manual](https://github.com/HiroYokoyama/python_molecular_editor/wiki/User-Manual)
- [Using Plugins](https://github.com/HiroYokoyama/python_molecular_editor/wiki/Using-Plugins)
