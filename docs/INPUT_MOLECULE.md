# Using ORCA, Gaussian and xTB

[日本語](INPUT_MOLECULE_JP.md) · [Home](../index.html)

This page shows the input for three programs side by side, and how to read the results. The example is an optimization and frequency calculation of water. The syntax is that of ORCA 6, Gaussian 16 and xtb 6.7. For the choice of method, see [Calculations on Molecules](MOLECULE.md).

Only the basic steps are covered; the [links](#further-information) at the end lead to the details.

## Contents

- [1. Which one to use](#1-which-one-to-use)
- [2. ORCA](#2-orca)
- [3. Gaussian](#3-gaussian)
- [4. xTB and CREST](#4-xtb-and-crest)
- [5. Matching keywords](#5-matching-keywords)
- [6. Checking the results](#6-checking-the-results)
- [7. Before comparing values](#7-before-comparing-values)
- [8. In MoleditPy](#8-in-moleditpy)
- [Further information](#further-information)

## 1. Which one to use

Table 1. What each program is good for.

| Program | Good for |
| :--- | :--- |
| xTB | Conformer search and the first optimization. Much faster than DFT, but the energies are rough |
| ORCA | DFT in general, r²SCAN-3c, accurate energies with DLPNO-CCSD(T) |
| Gaussian | DFT in general, transition states and reaction paths, spectroscopy. Many papers to compare with |

For a flexible molecule, searching conformers with CREST, refining them with xTB and optimizing with ORCA or Gaussian saves computer time.

## 2. ORCA

Save this as `water.inp`.

```text
! PBE0 D3BJ def2-TZVP TightSCF Opt Freq SMD(water)
%pal nprocs 8 end
%maxcore 2000

* xyz 0 1
O   0.000000   0.000000   0.117300
H   0.000000   0.757200  -0.469200
H   0.000000  -0.757200  -0.469200
*
```

- The `!` line: functional, dispersion correction, basis set, type of calculation, solvent
- `%pal`: number of cores
- `%maxcore`: memory per core in MB. Here 8 × 2000 MB, about 16 GB. ORCA can exceed it, so stay within about 75 % of the memory of the computer
- `* xyz 0 1`: charge and spin multiplicity. The coordinates (Å) follow, and `*` closes the block

```text
/full/path/to/orca water.inp > water.out
```

For parallel runs, call `orca` with its full path. ORCA calls `mpirun` itself, so do not add it.

## 3. Gaussian

The same calculation, as `water.gjf`:

```text
%NProcShared=8
%Mem=16GB
%Chk=water.chk
#P PBE1PBE/Def2TZVP EmpiricalDispersion=GD3BJ Opt Freq SCRF=(SMD,Solvent=Water)

Water, optimization and frequencies

0 1
O   0.000000   0.000000   0.117300
H   0.000000   0.757200  -0.469200
H   0.000000  -0.757200  -0.469200

```

- `%Mem`: total memory, not memory per core as in ORCA
- `%Chk`: file that keeps the orbitals and more, for follow-up calculations and for plotting orbitals
- The `#P` line: method, basis set, type of calculation. PBE0 is written `PBE1PBE`
- Blank lines: one is needed after the `#P` line, after the title and after the coordinates. The one at the end of the file is easy to forget
- Coordinates: write them with a decimal point, as in `0.0`. With integers such as `0`, the job stops with an error

```text
g16 < water.gjf > water.log
```

## 4. xTB and CREST

xTB has no input file. Prepare the coordinates as `water.xyz` and give the settings on the command line.

```text
3
water
O   0.000000   0.000000   0.117300
H   0.000000   0.757200  -0.469200
H   0.000000  -0.757200  -0.469200
```

```text
xtb water.xyz --ohess tight --alpb water --chrg 0 --uhf 0 -P 8 > water.out
```

- `--ohess tight`: optimize with tight convergence, then calculate the vibrations. For the optimization alone, use `--opt`
- `--alpb water`: continuum solvent model
- `--chrg`: charge
- `--uhf`: number of unpaired electrons, not the multiplicity. 0 for a singlet, 1 for a doublet, 2 for a triplet
- `-P`: number of cores

The default method is GFN2-xTB. `--gfn 1` selects GFN1-xTB and `--gfnff` selects GFN-FF; for the differences, see [Choosing a GFN method](ELECTRONIC_STRUCTURE.md#choosing-a-gfn-method). The optimized structure is written to `xtbopt.xyz`.

CREST does the conformer search.

```text
crest molecule.xyz --gfn2 --alpb water -T 8 > crest.out
```

The most stable conformer is in `crest_best.xyz`, and all conformers found are in `crest_conformers.xyz`. The order given by xTB is not always reliable, so recalculate the first several with DFT.

## 5. Matching keywords

Table 2. How to ask for the same thing.

| Calculation | ORCA | Gaussian | xTB |
| :--- | :--- | :--- | :--- |
| Energy | `SP` (optional) | `SP` (optional) | `--sp` (optional) |
| Optimization | `Opt` | `Opt` | `--opt` |
| Vibrations | `Freq` | `Freq` | `--hess` |
| Transition state | `OptTS` with `%geom Calc_Hess true end` | `Opt=(TS,CalcFC,NoEigenTest)` | |
| Reaction path (IRC) | `IRC` | `IRC=CalcFC` | |
| Excited states | `%tddft nroots 10 end` | `TD=(NStates=10)` | |
| PBE0 | `PBE0` | `PBE1PBE` | |
| D3(BJ) | `D3BJ` | `EmpiricalDispersion=GD3BJ` | Built in |
| def2-TZVP | `def2-TZVP` | `Def2TZVP` | Built in |
| Solvent (water) | `SMD(water)` | `SCRF=(SMD,Solvent=Water)` | `--alpb water` |

DLPNO-CCSD(T) in ORCA also needs the auxiliary basis set for correlation (`/C`), as in `! DLPNO-CCSD(T) cc-pVTZ cc-pVTZ/C TightSCF`.

## 6. Checking the results

A normal end does not mean that the optimization converged. Check from the top.

Table 3. Text to look for in the output.

| Question | ORCA | Gaussian | xTB |
| :--- | :--- | :--- | :--- |
| Did it end normally? | `ORCA TERMINATED NORMALLY` | `Normal termination` | `normal termination` |
| Did the optimization converge? | `THE OPTIMIZATION HAS CONVERGED` | `Stationary point found` | `GEOMETRY OPTIMIZATION CONVERGED` |
| Electronic energy | `FINAL SINGLE POINT ENERGY` | `SCF Done` | `TOTAL ENERGY` |
| Free energy | `Final Gibbs free energy` | `Sum of electronic and thermal Free Energies` | `TOTAL FREE ENERGY` |

An optimization prints the energy many times. Use the last one. A stable structure has 0 imaginary frequencies, and a transition state has 1. Imaginary frequencies are printed as negative values.

### When it goes wrong

- The optimization does not converge: continue from the last structure. If the starting structure was poor, refine it with xTB and start again
- A small imaginary frequency remains: move the atoms a little along that vibration and optimize again
- Out of memory: use fewer cores, or give more memory per core
- The SCF does not converge: first suspect a wrong charge, multiplicity or structure

[Sample outputs](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples) of ORCA and xTB are on GitHub.

## 7. Before comparing values

The same keyword can mean different things.

- B3LYP: ORCA and Gaussian use different formulas for the local correlation. To match Gaussian, write `B3LYP/G` in ORCA
- TD-DFT: the default in ORCA is an approximation called TDA, while `TD` in Gaussian is without it. `tda false` in the `%tddft` block of ORCA makes them match
- RI approximation: ORCA uses RIJCOSX automatically for hybrid functionals. The total energy changes slightly
- Number of d functions: Gaussian uses 6 for 6-31G and 5 for the def2 sets. ORCA always uses 5

Calculate all molecules of a reaction with the same program and the same settings.

## 8. In MoleditPy

How to use MoleditPy and install plugins is explained in [Using MoleditPy](INPUT_MOLEDITPY.md).

With the plugins, input like the examples above is easy to prepare on screen, and the results can be checked at once as plots and 3D views.

Table 4. Plugins for these programs.

| Task | Plugin |
| :--- | :--- |
| Write the input | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro), [Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro) |
| View the results | [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer), [Gaussian Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Result%20Analyzer) |
| Optimize with xTB | [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer) |
| Send jobs to a computer | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager) |

To try a calculation right away, see the [PySCF Calculator tutorials](https://hiroyokoyama.github.io/moleditpy_pyscf-calculator/tutorial/index.html). They run calculations on molecules from start to finish inside MoleditPy, with PySCF.

## Further information

For the meaning of the settings and the current syntax, see the official manuals.

- [ORCA manual](https://www.faccts.de/docs/orca/6.1/manual/)
- [ORCA tutorials](https://www.faccts.de/docs/orca/6.1/tutorials/): official step-by-step examples of reactions, spectra, excited states and more
- [ORCA Input Library](https://sites.google.com/site/orcainputlibrary/): sample input for many tasks, with advice on the settings. It has not been updated for ORCA 6, so check the keywords in the manual
- [Gaussian 16 keywords](https://gaussian.com/keywords/)
- [xtb documentation](https://xtb-docs.readthedocs.io/)
- [CREST documentation](https://crest-lab.github.io/crest-docs/)
