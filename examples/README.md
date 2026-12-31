# Sample inputs and outputs

| Folder | Program | Contents |
| :--- | :--- | :--- |
| `orca_water/` | ORCA 6.1.1 | Optimization and frequencies of water, PBE0-D3(BJ)/def2-TZVP with SMD |
| `xtb_water/` | xtb 6.7.1 | `xtb water.xyz --ohess tight --alpb water --chrg 0 --uhf 0 -P 4` |
| `gromacs_water/` | GROMACS 2025.3 | Liquid water, SPC/E: minimization, NVT, NPT and 2 ns of production. `run.txt` lists the main results |
| `mace_ethanol/` | MACE-OFF23 (mace 0.3.17, ASE 3.30.0) | Optimization, frequencies and MD of ethanol, and the comparison with DFT |
| `wavefunction/` | ORCA 6.1.1 | Hydrogen fluoride at 0.917 and 3.0 angstrom with each method, the 2 x 2 FCI of hydrogen, and helium |

The pages [Using ORCA, Gaussian and xTB](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/INPUT_MOLECULE.html), [Using GROMACS, LAMMPS and OpenMM](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/INPUT_MD.html), [Using Machine-Learning Potentials](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/INPUT_MLIP.html) and [Comparing Wavefunction Methods](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/WAVEFUNCTION.html) explain them.
