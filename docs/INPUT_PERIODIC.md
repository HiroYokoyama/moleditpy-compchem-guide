# Using Quantum ESPRESSO and VASP

[日本語](INPUT_PERIODIC_JP.md) · [Home](../index.html)

This page shows the input for two programs side by side, and how to read the results. The example is the optimization of crystalline silicon. The syntax is that of Quantum ESPRESSO (QE) 7 and VASP 6. For the meaning of *k* points and cutoffs, see [DFT of Periodic Systems](PERIODIC_SYSTEMS.md). Functionals for each purpose are in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#5-crystals-and-surfaces).

Only the basic steps are covered; the [links](#further-information) at the end lead to the details.

## Contents

- [1. Differences](#1-differences)
- [2. Quantum ESPRESSO](#2-quantum-espresso)
- [3. VASP](#3-vasp)
- [4. Matching settings](#4-matching-settings)
- [5. Checking the results](#5-checking-the-results)
- [6. Band structure](#6-band-structure)
- [7. Density of states and phonons](#7-density-of-states-and-phonons)
- [8. Before comparing values](#8-before-comparing-values)
- [9. In MoleditPy](#9-in-moleditpy)
- [Further information](#further-information)

## 1. Differences

Table 1. Differences between the programs.

| | Quantum ESPRESSO | VASP |
| :--- | :--- | :--- |
| Terms | Open source | Paid |
| Input | 1 file and pseudopotentials | 4 files |
| Pseudopotentials | You choose and download them (UPF) | PAW data supplied with it (POTCAR) |
| Unit of energy | Ry (1 Ry = 13.606 eV) | eV |
| Functional | Set by the UPF file, changed in the input | Set by POTCAR, changed in INCAR |

QE is free, which makes it a good first choice. VASP requires a license.

## 2. Quantum ESPRESSO

The structure, the *k* points and the settings go into one file, `si.in`. The pseudopotentials go into the folder given as `pseudo_dir`.

```text
&CONTROL
  calculation = 'vc-relax'
  prefix = 'si'
  pseudo_dir = './pseudo'
  outdir = './tmp'
/
&SYSTEM
  ibrav = 0
  nat = 2
  ntyp = 1
  ecutwfc = 50
  ecutrho = 400
/
&ELECTRONS
  conv_thr = 1.0d-8
/
&IONS
/
&CELL
/
ATOMIC_SPECIES
Si 28.085 Si.pbe-n-rrkjus_psl.1.0.0.UPF
CELL_PARAMETERS angstrom
0.0000 2.7155 2.7155
2.7155 0.0000 2.7155
2.7155 2.7155 0.0000
ATOMIC_POSITIONS crystal
Si 0.00 0.00 0.00
Si 0.25 0.25 0.25
K_POINTS automatic
8 8 8 0 0 0
```

- `ecutwfc`: cutoff for the wavefunctions (Ry). 50 Ry is 680 eV
- `ecutrho`: cutoff for the density (Ry). The default is 4 times `ecutwfc`. Ultrasoft pseudopotentials need 8 to 12 times
- `conv_thr`: convergence of the electronic state (Ry). It is for the whole system, so it is stricter the more atoms there are
- `ATOMIC_SPECIES`: element, atomic mass, file name of the pseudopotential
- `K_POINTS`: size of the mesh, and whether to shift it (0 or 1)

For metals, add for example `occupations = 'smearing'`, `smearing = 'cold'` and `degauss = 0.02` to `&SYSTEM`.

A safe way to choose pseudopotentials is a list with recommended cutoffs, such as [SSSP](https://sssp.materialscloud.org/).

```text
mpirun -np 16 pw.x -in si.in > si.out
```

The input and output files, including the bands of section 6, are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/qe_silicon).

## 3. VASP

Put 4 files with fixed names in one folder.

`INCAR`: the settings.

```text
SYSTEM = Si, cell and positions
ENCUT  = 400
EDIFF  = 1E-6
ISMEAR = 0
SIGMA  = 0.05
IBRION = 2
ISIF   = 3
NSW    = 50
EDIFFG = -0.01
```

- `ENCUT`: cutoff (eV). Without it, the value in POTCAR is used. Always write it, so that calculations to be compared share the same value
- `EDIFF`: convergence of the electronic state (eV)
- `ISMEAR` and `SIGMA`: type and width (eV) of the smearing. 0 is Gaussian, which works for metals and insulators. The default, 1, is for metals and must not be used for insulators
- `ISIF`: 3 moves the cell and the atoms, 2 moves only the atoms
- `EDIFFG`: a negative value is the convergence limit for the forces (eV/Å)

`POSCAR`: the structure. The second line is a scale factor for the whole cell (Å).

```text
Si, diamond structure
5.431
0.0 0.5 0.5
0.5 0.0 0.5
0.5 0.5 0.0
Si
2
Direct
0.00 0.00 0.00
0.25 0.25 0.25
```

`KPOINTS`: the *k*-point mesh.

```text
Regular mesh
0
Gamma
8 8 8
0 0 0
```

`POTCAR`: the PAW data of each element. Join the files supplied with VASP in the order of the elements in POSCAR. In a wrong order, the atoms are calculated as other elements. The files are licensed and must not be published or passed on.

```text
mpirun -np 16 vasp_std > vasp.out
```

The optimized structure is in `CONTCAR`. To continue, copy `CONTCAR` to `POSCAR`.

## 4. Matching settings

Table 2. How to ask for the same thing.

| Setting | Quantum ESPRESSO | VASP |
| :--- | :--- | :--- |
| Energy only | `calculation = 'scf'` | `NSW = 0` |
| Optimize the atoms | `calculation = 'relax'` | `IBRION = 2`, `ISIF = 2` |
| Optimize the cell and the atoms | `calculation = 'vc-relax'` | `IBRION = 2`, `ISIF = 3` |
| Convergence of the forces | `forc_conv_thr` (Ry/bohr) | `EDIFFG` (eV/Å) |
| D3(BJ) | `vdw_corr = 'dft-d3'`, `dftd3_version = 4` | `IVDW = 12` |
| Spin polarization | `nspin = 2`, `starting_magnetization` | `ISPIN = 2`, `MAGMOM` |
| DFT+*U* | `HUBBARD` card | `LDAU` and others |
| Dipole correction | `tefield`, `dipfield`, `edir` | `LDIPOL`, `IDIPOL` |
| Smearing | `occupations = 'smearing'`, `smearing`, `degauss` (Ry) | `ISMEAR`, `SIGMA` (eV) |
| Tetrahedron method | `occupations = 'tetrahedra_opt'` | `ISMEAR = -5` |
| Fixed atoms | `0 0 0` after the coordinates | `Selective dynamics` and `F` |

For forces, 1 Ry/bohr = 25.7 eV/Å. The default of QE, 10<sup>−3</sup>, is about 0.026 eV/Å.

The result of a spin-polarized calculation depends on the starting magnetic moments. The default in QE is 0, so always set them.

## 5. Checking the results

Table 3. What to look for in the output.

| Question | Quantum ESPRESSO | VASP |
| :--- | :--- | :--- |
| Did it reach the end? | `JOB DONE` | List of timings at the end of `OUTCAR` |
| Did the optimization converge? | `Begin final coordinates` | `reached required accuracy` |
| Energy | `total energy` in the line starting with `!` | `energy(sigma->0)` in `OUTCAR` |
| Optimized structure | After `Begin final coordinates` | `CONTCAR` |
| Stress | `P=` | `external pressure` |

- Did the electronic state converge at every step? In VASP, a step that stopped at `NELM` iterations did not
- Did the optimization stop at the maximum number of steps (`nstep` in QE, `NSW` in VASP)?
- Are the cutoff and the *k* points [converged](PERIODIC_SYSTEMS.md#4-checking-convergence)?

When the cell moves, the set of plane waves stays that of the first cell, which causes an [error in the stress](PERIODIC_SYSTEMS.md#3-plane-waves-and-the-cutoff). Use a higher cutoff, and in VASP optimize once more from `CONTCAR`. At the end, calculate the energy again with the structure fixed.

## 6. Band structure

Both programs need 2 calculations.

1. Converge the density with a normal *k*-point mesh
2. Fix the density and calculate the bands along lines between points of high symmetry

For the second one, QE uses `calculation = 'bands'` and `K_POINTS crystal_b` or `tpiba_b`, and VASP uses `ICHARG = 11` and a `KPOINTS` file in line mode. In QE, `bands.x` then sorts the data. Choose a path that fits the unit cell you use.

## 7. Density of states and phonons

### Density of states

1. Converge the density as usual
2. Calculate the orbital energies on a finer grid with the tetrahedron method: `calculation = 'nscf'` and `occupations = 'tetrahedra_opt'` in QE, `ICHARG = 11` and `ISMEAR = -5` in VASP
3. In QE, run `dos.x`, or `projwfc.x` for the contribution of each orbital. VASP writes `DOSCAR`; `LORBIT = 11` adds the contributions

```text
&DOS
  prefix = 'cu'
  outdir = './tmp'
  fildos = 'cu.dos'
  DeltaE = 0.05
/
```

### Phonons with Quantum ESPRESSO

After an SCF calculation with a strict limit such as `conv_thr = 1.0d-12`, run three programs. The meaning of each step is explained in [Phonons](PERIODIC_DETAILS.md#7-phonons).

<details markdown="1">
<summary>Input (ph.x, q2r.x, matdyn.x)</summary>

`ph.in`, linear response on a grid of *q* points. The first line is a title.

```text
Phonons of silicon
&INPUTPH
  prefix = 'si'
  outdir = './tmp'
  fildyn = 'si.dyn'
  ldisp = .true.
  nq1 = 4, nq2 = 4, nq3 = 4
  tr2_ph = 1.0d-15
/
```

`q2r.in`, conversion to force constants.

```text
&INPUT
  fildyn = 'si.dyn'
  zasr = 'crystal'
  flfrc = 'si.fc'
/
```

`matdyn.in`, frequencies along lines. The number after each point is the number of steps to the next one.

```text
&INPUT
  asr = 'crystal'
  flfrc = 'si.fc'
  flfrq = 'si.freq'
  q_in_band_form = .true.
  q_in_cryst_coord = .true.
/
3
0.5 0.5 0.5 40
0.0 0.0 0.0 46
0.5 0.0 0.5 1
```

```text
mpirun -np 16 ph.x -in ph.in > ph.out
q2r.x < q2r.in > q2r.out
matdyn.x < matdyn.in > matdyn.out
```

</details>

- The *q* grid must divide the *k* grid: 4 × 4 × 4 goes with 8 × 8 × 8
- For the density of states, use `dos = .true.` and `nk1`, `nk2`, `nk3` in `matdyn.in`
- For insulators, `ph.x` with `ldisp` also gives the Born effective charges and the permittivity at Γ. For Γ alone, set `epsil = .true.`. In polar crystals they are needed for the LO–TO splitting
- `asr` and `zasr` set the acoustic modes at Γ to 0

### Phonons with VASP

`IBRION = 6` uses finite displacements and `IBRION = 8` linear response. Both give the frequencies at Γ of the cell in `POSCAR`; to obtain the force constants for other *q* points, use a supercell. `LEPSILON = .TRUE.` gives the Born effective charges and the permittivity. For the dispersion, [phonopy](https://phonopy.github.io/phonopy/) is the usual tool; it also works with QE.

The files for the density of states of copper, the phonons of silicon and the convergence tests are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples).

## 8. Before comparing values

- The total energy depends on the pseudopotentials. Values from QE and VASP cannot be compared directly, and calculations with different pseudopotentials cannot be subtracted
- What can be compared: lattice constants, reaction and adsorption energies, band gaps and the like
- For one element, there are pseudopotentials with different numbers of electrons. In VASP, they are marked `_pv` or `_sv`
- A cutoff value cannot be carried over from one program to the other. Check the convergence for each pseudopotential

## 9. In MoleditPy

How to use MoleditPy and install plugins is explained in [Using MoleditPy](INPUT_MOLEDITPY.md).

Table 4. Plugins for these programs.

| Task | Plugin |
| :--- | :--- |
| Build crystals and surfaces | [Cell Editor](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Cell%20Editor), [Slab Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Slab%20Builder) |
| Write the input | [Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator), [VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator) |
| View the results | [Quantum ESPRESSO Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Result%20Analyzer), [VASP Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Result%20Analyzer) |
| Send jobs to a computer | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager) |

## Further information

For the meaning of the settings and the current syntax, see the official manuals.

- [Input description of pw.x](https://www.quantum-espresso.org/Doc/INPUT_PW.html)
- [Input description of ph.x](https://www.quantum-espresso.org/Doc/INPUT_PH.html)
- [Quantum ESPRESSO Tutorials](https://pranabdas.github.io/espresso/): an unofficial site with step-by-step examples of bands, density of states, phonons and more
- [VASP Wiki](https://www.vasp.at/wiki/)
