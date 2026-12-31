# Using GROMACS, LAMMPS and OpenMM

[日本語](INPUT_MD_JP.md) · [Home](../index.html)

The input files and steps of an MD simulation in GROMACS, with water as the example, and how to write the same settings in LAMMPS and OpenMM. For the theory, see [Molecular Dynamics and Statistical Mechanics](MOLECULAR_DYNAMICS.md). Force fields for each system are in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#6-molecular-dynamics).

## Contents

- [1. Differences](#1-differences)
- [2. GROMACS input](#2-gromacs-input)
- [3. Running it](#3-running-it)
- [4. Checking the results](#4-checking-the-results)
- [5. Adding other molecules](#5-adding-other-molecules)
- [6. Matching settings](#6-matching-settings)
- [7. When it stops](#7-when-it-stops)
- [8. In MoleditPy](#8-in-moleditpy)
- [Official manuals](#official-manuals)
- [References](#references)

## 1. Differences

Table 1. Differences between the programs.

| | GROMACS | LAMMPS | OpenMM |
| :--- | :--- | :--- | :--- |
| Good at | Biomolecules, solutions, liquids | Materials, polymers, special force fields | Adding your own forces and procedures |
| Used through | Commands and settings files | One input script | Python |
| Units of length and energy | nm, kJ/mol | Set by `units` (`real`: Å, kcal/mol) | nm, kJ/mol |

## 2. GROMACS input

There are 3 kinds of file.

Table 2. Input files of GROMACS.

| File | Contents |
| :--- | :--- |
| `.gro` | Coordinates of the atoms and size of the box |
| `.top` | Force field, and kinds and numbers of molecules |
| `.mdp` | Settings of the calculation |

`topol.top`: an example with SPC/E water [1].

```text
#include "oplsaa.ff/forcefield.itp"
#include "oplsaa.ff/spce.itp"

[ system ]
Water

[ molecules ]
```

`em.mdp`: energy minimization. `-DFLEXIBLE` lets the bonds of water move instead of fixing them.

```text
define      = -DFLEXIBLE
integrator  = steep
nsteps      = 5000
emtol       = 500
coulombtype = PME
rcoulomb    = 1.0
rvdw        = 1.0
```

`nvt.mdp`: 100 ps to bring the system to temperature.

```text
integrator  = md
dt          = 0.002
nsteps      = 50000
constraints = h-bonds
coulombtype = PME
rcoulomb    = 1.0
rvdw        = 1.0
DispCorr    = EnerPres
tcoupl      = V-rescale
tc-grps     = System
tau-t       = 1.0
ref-t       = 298.15
gen-vel     = yes
gen-temp    = 298.15
nstxout-compressed = 500
nstenergy   = 500
```

- `dt` and `nsteps`: time step (ps) and number of steps. Their product is the length of the simulation
- `constraints`: fixes the length of bonds to hydrogen, which a step of 2 fs requires
- `rcoulomb` and `rvdw`: cutoffs (nm). Use the values the force field assumes
- `tcoupl`: how the temperature is kept
- `gen-vel`: random starting velocities. Set it to `yes` in the first run only
- `nstxout-compressed`: how often coordinates are saved. Every 500 steps is every 1 ps

`npt.mdp`: 200 ps to adjust the pressure as well. In `nvt.mdp`, change `nsteps` to `100000` and `gen-vel` to `no`, remove `gen-temp`, and add these lines:

```text
continuation = yes
pcoupl      = C-rescale
tau-p       = 5.0
ref-p       = 1.0
compressibility = 4.5e-5
```

`md.mdp`: the production run of 2 ns. In `npt.mdp`, change `nsteps` to `1000000`.

## 3. Running it

The first line fills a box of 3 nm with water and adds the number of molecules to `topol.top`. After that, `grompp` puts the settings together and `mdrun` runs them, again and again. `-t` carries over the velocities of the previous run.

```text
gmx solvate -cs spc216.gro -box 3 3 3 -p topol.top -o water.gro

gmx grompp -f em.mdp -c water.gro -p topol.top -o em.tpr
gmx mdrun -deffnm em

gmx grompp -f nvt.mdp -c em.gro -p topol.top -o nvt.tpr
gmx mdrun -deffnm nvt

gmx grompp -f npt.mdp -c nvt.gro -t nvt.cpt -p topol.top -o npt.tpr
gmx mdrun -deffnm npt

gmx grompp -f md.mdp -c npt.gro -t npt.cpt -p topol.top -o md.tpr
gmx mdrun -deffnm md
```

The input files and the output are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/gromacs_water).

## 4. Checking the results

```text
gmx energy -f md.edr -o energy.xvg
gmx rdf -f md.xtc -s md.tpr -ref "name OW" -sel "name OW" -o rdf.xvg
gmx msd -f md.xtc -s md.tpr -sel "name OW" -beginfit 100 -endfit 1000 -o msd.xvg
```

In `gmx energy`, choose what to look at, such as `Density`, `Temperature` and `Potential`.

Table 3. Results for 884 water molecules at 298 K and 1 bar over 2 ns.

| Quantity | Calculation | Experiment |
| :--- | ---: | ---: |
| Density / g cm⁻³ | 0.999 | 0.997 |
| Diffusion coefficient / 10⁻⁵ cm² s⁻¹ | 2.44 | 2.30 [2] |

Before taking averages, check:

- Do temperature, density and potential energy drift in one direction over time?
- Do the first and second half give the same average?
- Does the structure show overlapping molecules or an empty space in the box?
- Is the simulation many times longer than the motion of interest?

The instantaneous pressure fluctuates by hundreds of bar. This is no problem if the average is close to the set value.

The diffusion coefficient varies between runs: with other starting velocities, the same simulation gave 2.56. Average several runs instead of relying on one. The value also depends on the size of the box. [Correct for it](MOLECULAR_DYNAMICS.md#6-what-can-be-obtained) when comparing with experiment.

## 5. Adding other molecules

A molecule that the force field does not contain needs charges and parameters.

1. Build the structure, and decide the total charge and protonation state
2. Assign parameters for bonds, angles and van der Waals interactions with OpenFF or GAFF
3. Determine partial charges by the method the force field prescribes (AM1-BCC or RESP for GAFF)
4. Include the resulting `.itp` in `topol.top` and write the number under `[ molecules ]`
5. Minimize a single molecule and run a short MD to see whether it keeps its shape

- List the molecules under `[ molecules ]` in the same order as in the `.gro` file
- Bring the total charge of the system to 0 by adding ions (`gmx genion`)
- Dihedral parameters are prone to errors. Compare important rotations with DFT energies

For proteins, `gmx pdb2gmx` makes the `.top` file from the structure. Fill in missing residues first.

## 6. Matching settings

Table 4. How to write the same thing. LAMMPS with `units real`.

| Setting | GROMACS | LAMMPS | OpenMM |
| :--- | :--- | :--- | :--- |
| Step of 2 fs | `dt = 0.002` | `timestep 2.0` | `2*femtoseconds` |
| Number of steps | `nsteps = 1000000` | `run 1000000` | `simulation.step(1000000)` |
| Cutoff of 10 Å | `rvdw = 1.0`, `rcoulomb = 1.0` | `pair_style lj/cut/coul/long 10.0` | `nonbondedCutoff=1*nanometer` |
| Long-range electrostatics | `coulombtype = PME` | `kspace_style pppm 1.0e-4` | `nonbondedMethod=PME` |
| Fixed bonds to hydrogen | `constraints = h-bonds` | `fix shake` | `constraints=HBonds` |
| Temperature | `tcoupl = V-rescale` | `fix nvt temp` | `LangevinMiddleIntegrator` |
| Pressure | `pcoupl = C-rescale` | `fix npt iso` | `MonteCarloBarostat` |
| Saving coordinates | `nstxout-compressed` | `dump` | `DCDReporter` |

In LAMMPS, the coefficients of the force field also go into the input script or data file. `fix npt` keeps both temperature and pressure, so do not combine it with `fix nvt` or `fix nve`. A complete LAMMPS input for water and its output are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/lammps_water).

## 7. When it stops

Table 5. Common problems.

| Symptom | Main cause | What to do |
| :--- | :--- | :--- |
| `LINCS warning`, `SETTLE` failing for water | Overlapping atoms, step too long | Repeat the minimization, start with a short step |
| Box shrinks or grows suddenly | Starting density far off | Run NVT first, increase `tau-p` |
| `atomtype not found` | Order in which the force field is read | Include atom types before the molecule definitions |
| `System has non-zero total charge` | Missing ions, rounded charges | Add ions, check the sum of the charges of each molecule |
| Molecules look cut at the edge of the box | Display across the periodic boundary | Repair with `gmx trjconv -pbc mol` |

Read the warnings of `grompp` before silencing them with `-maxwarn`.

## 8. In MoleditPy

How to use MoleditPy and install plugins is explained in [Using MoleditPy](INPUT_MOLEDITPY.md).

Table 6. Plugins for these programs.

| Task | Plugin |
| :--- | :--- |
| Fill a box with molecules and water | [MD System Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20System%20Builder) |
| Make force field parameters | [Force Field Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Force%20Field%20Builder) |
| Write the input | [GROMACS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GROMACS%20Input%20Generator), [LAMMPS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=LAMMPS%20Input%20Generator), [OpenMM Script Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMM%20Script%20Generator) |
| View and analyze trajectories | [MD Trajectory Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20Trajectory%20Viewer), [Trajectory Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Trajectory%20Analysis) |
| Send jobs to a computer | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager) |

## Official manuals

For details and the current syntax, see the official manuals.

- [mdp options of GROMACS](https://manual.gromacs.org/current/user-guide/mdp-options.html)
- [LAMMPS documentation](https://docs.lammps.org/Manual.html)
- [OpenMM](https://openmm.org)
- [OpenFF Toolkit](https://github.com/openforcefield/openff-toolkit)

## References

1. H. J. C. Berendsen, J. R. Grigera, T. P. Straatsma, *J. Phys. Chem.* **1987**, *91*, 6269–6271. [doi:10.1021/j100308a038](https://doi.org/10.1021/j100308a038)
2. M. Holz, S. R. Heil, A. Sacco, *Phys. Chem. Chem. Phys.* **2000**, *2*, 4740–4742. [doi:10.1039/b005319h](https://doi.org/10.1039/b005319h)
