# Sample inputs and outputs

| Folder | Program | Contents |
| :--- | :--- | :--- |
| `orca_water/` | ORCA 6.1.1 | Optimization and frequencies of water, PBE0-D3(BJ)/def2-TZVP with SMD |
| `orca_ethyl_acetate/` | ORCA 6.1.1 | Ethyl acetate: optimization and frequencies with r2SCAN-3c, then NMR shieldings and H-H couplings with PBE0/pcJ-2 at that geometry |
| `xtb_water/` | xtb 6.7.1 | `xtb water.xyz --ohess tight --alpb water --chrg 0 --uhf 0 -P 4` |
| `xtb_hcn/` | xtb 6.7.1 | HCN (`--opt`) and the transition state to HNC at the PBE0 structure (single point), with `--gfn 1` and `--gfn 2` |
| `gromacs_water/` | GROMACS 2025.3 | Liquid water, SPC/E: minimization, NVT, NPT and 2 ns of production. `run.txt` lists the main results |
| `orca_hcn_irc/` | ORCA 6.1.1 | Transition state and IRC of HCN to HNC, PBE0/def2-TZVP |
| `orca_dft_errors/` | ORCA 6.1.1 | Dissociation of H2+ and H2, ionization of water and the grid dependence of benzene. `energies.txt` lists all energies; some of the outputs are included |
| `qe_silicon/` | Quantum ESPRESSO 7.6 | Silicon with PBE: relaxation of the cell (`si`), then the density (`scf`) and the bands (`bands`) at the relaxed cell. Pseudopotential: `Si_PBE_USPP.UPF` |
| `qe_convergence/` | Quantum ESPRESSO 7.6 | Total energies with PBE: silicon against the cutoff (`ecut`), the grid (`ksi`) and the lattice constant (`eos`), copper against the grid (`kcu`) |
| `qe_dos/` | Quantum ESPRESSO 7.6 | Bands and density of states of copper with PBE |
| `qe_phonon/` | Quantum ESPRESSO 7.6 | Phonons of silicon with PBE on a 4 x 4 x 4 grid: `ph`, `q2r`, then `matdyn` for the dispersion and `phdos` for the density of states |
| `qe_sic/` | Quantum ESPRESSO 7.6 | Cubic SiC with PBE: relaxation of the cell, then phonons at the zone center, Born effective charges and permittivity |
| `lammps_water/` | LAMMPS (22 Jul 2025) | Liquid water, SPC/E: 60 ps of equilibration and 100 ps of production at 298.15 K and 1 bar |
| `mace_ethanol/` | MACE-OFF23 (mace 0.3.17, ASE 3.30.0) | Optimization, frequencies and MD of ethanol, and the comparison with DFT |
| `wavefunction/` | ORCA 6.1.1 | Hydrogen fluoride at 0.917 and 3.0 angstrom with each method, the 2 x 2 FCI of hydrogen, and helium |
| `gromacs_details/` | GROMACS 2025.3 | Liquid water, SPC/E: energy conservation, thermostats, diffusion in boxes of 250 to 4000 molecules, viscosity and a run of 20 ns; hydration free energy of methane. Input files and tables of the results |
| `mlip_details/` | MACE (mace 0.3.17, ASE 3.30.0), ORCA 6.1.1 | Water dimer and stretched ethane with MACE-OFF23, MACE-POLAR-1 and DFT, and learning curves of a kernel model for ethanol (structures from GFN2-xTB MD). `energies.txt` and `learn.out` list the results; the 750 reference energies and forces are in `ethanol_pbe.npz` |
| `orca_intermolecular/` | ORCA 6.1.1 | Methane dimer curve, water dimer and trimer, benzene dimers, ions against the permittivity, and SMD in water. `results.txt` lists the results; some of the outputs are included |
| `orca_wavefunction_details/` | ORCA 6.1.1 | Dissociation of N2 (`n2.txt`), basis set convergence of water with and without F12, DLPNO against canonical CCSD(T) for benzene and acetylene, and the terms of the dissociation energy of N2. `energies.txt` lists all energies; some of the outputs are included |
| `orca_ch4_oh/` | ORCA 6.1.1 | Methane and the transition state of its reaction with OH, wB97X-D3/def2-TZVPD. `isotope_effect.py` gives the isotope effect from the Hessians |
| `orca_sn2/` | ORCA 6.1.1 | Chloride and chloromethane in the gas phase, wB97X-D3/def2-TZVPD: reactants, complex, transition state and one half of the IRC |
| `orca_h3/` | ORCA 6.1.1 | Energies of three hydrogen atoms on a line, CCSD(T)/def2-QZVPP. `energies.txt` lists the grid; two of the outputs are included |
| `orca_excited/` | ORCA 6.1.1 | Excited states of formaldehyde, charge transfer between ethylene and tetrafluoroethylene, and the triplet state of hydrogen. `energies.txt` lists all energies; some of the outputs are included |
| `orca_wavelengths/` | ORCA 6.1.1 | Excitation energies of 10 small molecules with TD-DFT (`tddft`), and CASSCF and NEVPT2 (`nevpt2`, with the structures in `tddft`), and TD-DFT of 5 dyes (`dyes`). For NEVPT2, run `*_hf`, `*_cas`, then the main input. `values.json` lists the assigned states, reference values and results |

The pages [Using ORCA, Gaussian and xTB](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/INPUT_MOLECULE.html), [Using Quantum ESPRESSO and VASP](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/INPUT_PERIODIC.html), [Using GROMACS, LAMMPS and OpenMM](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/INPUT_MD.html), [Using Machine-Learning Potentials](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/INPUT_MLIP.html), [DFT in Detail](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/DFT_DETAILS.html), [Excited States in Detail](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/EXCITED_DETAILS.html), [Reactions and Transition States in Detail](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/REACTION_DETAILS.html), [Wavefunction Methods in Detail](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/WAVEFUNCTION_DETAILS.html), [Intermolecular Forces and Solvents in Detail](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/INTERMOLECULAR_DETAILS.html), [Machine-Learning Potentials in Detail](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/ML_DETAILS.html), [Molecular Dynamics in Detail](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/MD_DETAILS.html) and [Comparing Wavefunction Methods](https://hiroyokoyama.github.io/moleditpy-compchem-guide/docs/WAVEFUNCTION.html) explain them.
