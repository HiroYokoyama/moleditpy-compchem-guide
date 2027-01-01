# Molecular Dynamics and Statistical Mechanics

[日本語](MOLECULAR_DYNAMICS_JP.md) · [Home](../index.html)

Molecular dynamics follows the motion of the atoms and gives the properties of a system at a temperature. This page covers the theory shared by classical MD, AIMD and MLIP MD, and the reasons behind the settings. Force fields and methods for each system are in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#6-molecular-dynamics).

## Contents

- [1. Solving the equations of motion](#1-solving-the-equations-of-motion)
- [2. Classical force fields](#2-classical-force-fields)
- [3. Periodic boundaries and long-range forces](#3-periodic-boundaries-and-long-range-forces)
- [4. Why averages are properties](#4-why-averages-are-properties)
- [5. Steps of a simulation](#5-steps-of-a-simulation)
- [6. What can be obtained](#6-what-can-be-obtained)
- [7. Free energies and rare events](#7-free-energies-and-rare-events)
- [8. AIMD](#8-aimd)
- [9. QM/MM](#9-qmmm)
- [References](#references)

## 1. Solving the equations of motion

The nuclei move as particles that obey Newton's equation:

$$
m_A \frac{d^2 \mathbf{R}_A}{dt^2} = \mathbf{F}_A = -\frac{\partial U}{\partial \mathbf{R}_A}
$$

With forces ***F*** from a force field this is classical MD, from DFT it is AIMD, and from a machine-learning potential it is MLIP MD. Time advances in short steps Δ*t*. The standard method is velocity Verlet, a form of the Verlet method [1]:

$$
\mathbf{R}(t+\Delta t) = \mathbf{R}(t) + \mathbf{v}(t)\,\Delta t + \frac{\mathbf{F}(t)}{2m}\,\Delta t^2
$$

$$
\mathbf{v}(t+\Delta t) = \mathbf{v}(t) + \frac{\mathbf{F}(t)+\mathbf{F}(t+\Delta t)}{2m}\,\Delta t
$$

It can be run backward in time, and its energy hardly drifts even in long runs.

### Time step

The step should be about 1/10 of the period of the fastest vibration. The O–H stretch (3600 cm⁻¹) has a period of about 9 fs.

| Condition | Δ*t* |
| :--- | :--- |
| Bonds to hydrogen vibrate freely | 0.5 to 1 fs |
| Bonds to hydrogen have fixed lengths (SHAKE, LINCS) | 2 fs |
| Coarse-grained models such as Martini | 20 to 30 fs |

A run of 1 µs with a step of 2 fs takes 500 million steps. This is why the time of MD is limited.

Energy conservation and constraints are explained in [Molecular Dynamics in Detail](MD_DETAILS.md#1-integration-and-energy-conservation).

## 2. Classical force fields

A force field writes the energy as a sum of simple terms, typically

$$
U = \sum_{\mathrm{bonds}} k_b (b-b_0)^2 + \sum_{\mathrm{angles}} k_\theta (\theta-\theta_0)^2 + \sum_{\mathrm{dihedrals}} \frac{V_n}{2}\left[1+\cos(n\varphi-\gamma)\right] + \sum_{i<j} \left[ 4\epsilon_{ij}\left(\frac{\sigma_{ij}^{12}}{r_{ij}^{12}} - \frac{\sigma_{ij}^6}{r_{ij}^6}\right) + \frac{q_i q_j}{4\pi\varepsilon_0 r_{ij}} \right]
$$

Bonds are harmonic springs and cannot break. Charges are fixed, so polarization by the surroundings is included only on average.

| System | Force fields |
| :--- | :--- |
| Proteins | AMBER ff14SB, CHARMM36m |
| Organic molecules | GAFF, OpenFF, OPLS-AA |
| Water | TIP3P, TIP4P/2005, SPC/E |
| Reactions | ReaxFF |

A force field and its water model are developed as a set. Mixing families upsets the balance of the interactions.

Combining rules and the origin of the parameters are in [Molecular Dynamics in Detail](MD_DETAILS.md#3-building-a-force-field).

## 3. Periodic boundaries and long-range forces

In a small box too many molecules are at the surface. If the box is repeated without end, and a molecule that leaves enters again on the opposite side, the liquid has no surface.

- Make each edge of the box longer than twice the cutoff. Otherwise a molecule interacts with its own image
- Van der Waals forces are cut at 10 to 12 Å, often with an average correction for the rest; follow what the force field prescribes
- Electrostatic forces decay slowly and are not cut. Particle mesh Ewald (PME) [2] calculates the near part directly and the far part in reciprocal space

![Box of water](../img/water_box.png)

Figure 1. A periodic box with 1 ibuprofen molecule in 784 water molecules (2385 atoms), a starting point for MD. Built with [MD System Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20System%20Builder) and drawn with [Large System Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Large%20System%20Viewer).

The formulas of the Ewald sum, the cutoff correction and the pressure are in [Molecular Dynamics in Detail](MD_DETAILS.md#4-long-range-interactions-and-pressure).

## 4. Why averages are properties

In equilibrium at a temperature *T*, the probability of a structure ***R*** follows the Boltzmann distribution:

$$
P(\mathbf{R}) \propto e^{-U(\mathbf{R})/k_{\mathrm{B}}T}, \qquad \langle A \rangle = \frac{\int A(\mathbf{R})\,e^{-U(\mathbf{R})/k_{\mathrm{B}}T}\,d\mathbf{R}}{\int e^{-U(\mathbf{R})/k_{\mathrm{B}}T}\,d\mathbf{R}}
$$

Experiments measure this average ⟨*A*⟩. If the MD is long enough to pass through all important structures, the average over time equals it (ergodic hypothesis). If not, the average holds only for the part that was visited.

### Ensembles

| Name | Constant | Use |
| :--- | :--- | :--- |
| NVE | Particles, volume, energy | Dynamic properties, tests |
| NVT | Particles, volume, temperature | Systems of known density |
| NPT | Particles, pressure, temperature | Conditions of experiments, finding the density |

A thermostat keeps the temperature. The Nosé–Hoover method [3, 4] and stochastic velocity rescaling [5] give the correct distribution. The Berendsen thermostat makes fluctuations too small and is for equilibration only.

How thermostats and barostats work is explained in [Molecular Dynamics in Detail](MD_DETAILS.md#5-thermostats-and-barostats).

### Monte Carlo

Atoms are moved at random, and a move is accepted with the probability [6]

$$
P_{\mathrm{acc}} = \min\left(1,\; e^{-\Delta U/k_{\mathrm{B}}T}\right)
$$

No forces are needed, and moves that do not exist in reality are allowed, such as inserting a molecule. There is no information on time.

## 5. Steps of a simulation

For the input files, see [Using GROMACS, LAMMPS and OpenMM](INPUT_MD.md).

1. Fill the box with molecules. For a protein, add solvent and ions
2. Minimize the energy to remove overlapping atoms
3. Heat to the target temperature in NVT
4. Wait in NPT until the density settles
5. Run the production and save structures at regular intervals
6. Analyze. Leave the part up to step 4 out of the averages

### Statistical error

Structures that follow each other are similar, so the number of saved structures is not the number of independent data. With the correlation time *τ* and the length *t*, the error of an average is about

$$
\mathrm{SE} \approx \sigma \sqrt{\frac{2\tau}{t}}
$$

Half the error takes 4 times the length. Running 3 or more simulations from different starting structures reveals insufficient sampling.

An example of block averaging is in [Molecular Dynamics in Detail](MD_DETAILS.md#7-statistical-error).

## 6. What can be obtained

| Quantity | How |
| :--- | :--- |
| Radial distribution function *g*(*r*) | Probability of finding a molecule at a distance, relative to a uniform system |
| Diffusion coefficient *D* | Slope of the mean squared displacement |
| Viscosity, thermal conductivity | Time correlation of the pressure or heat flux (Green–Kubo) |
| Infrared spectrum | Fourier transform of the time correlation of the dipole |
| Free energy | Methods of section 7 |

![Radial distribution function of water](../img/rdf_water.png)

Figure 2. *g*(*r*) between the oxygen atoms of liquid water (SPC/E, 298 K). The first peak, at 2.7 Å, is the neighbors joined by hydrogen bonds, and the second, at 4.5 Å, reflects their tetrahedral arrangement. Farther away the order is lost and *g*(*r*) approaches 1.

The Einstein relation gives the diffusion coefficient:

$$
D = \lim_{t\to\infty} \frac{1}{6t} \left\langle |\mathbf{r}(t) - \mathbf{r}(0)|^2 \right\rangle
$$

A small box makes *D* too small. For a cubic box, this can be corrected with the edge *L* and the viscosity *η* [7]:

$$
D_\infty = D_{\mathrm{PBC}} + \frac{2.837\,k_{\mathrm{B}}T}{6\pi\eta L}
$$

Diffusion in boxes of different sizes and the viscosity are calculated in [Molecular Dynamics in Detail](MD_DETAILS.md#6-structure-and-transport).

## 7. Free energies and rare events

A free energy cannot be obtained as an average of values of single structures; it depends on the whole distribution. Perturbation gives the difference between two states [8]:

$$
\Delta G = -k_{\mathrm{B}}T \ln \left\langle e^{-(U_1-U_0)/k_{\mathrm{B}}T} \right\rangle_0
$$

It does not converge if the two states overlap little. Intermediate states are therefore placed between them and analyzed together, often with MBAR (multistate Bennett acceptance ratio) [9]. It combines the results of all the states to give the free-energy differences with the smallest statistical error.

Binding free energies, for example of a drug molecule, can be obtained with an alchemical free-energy calculation, also called free-energy perturbation (FEP). The interactions between the molecule and its surroundings are switched off step by step in the calculation. Doing this both in the protein and in water, and taking the difference of the free energies, gives the strength of binding. The name comes from alchemy, because the calculation uses changes that do not occur in reality, such as turning one atom into another.

Ordinary MD cannot wait for processes that cross a barrier. At room temperature, crossing a barrier of 10 kcal/mol once takes µs.

| Method | Idea |
| :--- | :--- |
| Umbrella sampling | Hold the system with springs along a path and study it piece by piece |
| Metadynamics [10] | Fill visited places with small hills, which pushes the system out |
| Replica exchange | Run several temperatures side by side and exchange structures |

The first two need a coordinate that describes the change, the reaction coordinate. If it is chosen badly, the free energy is wrong too.

The methods and an example, the hydration of methane, are explained in [Molecular Dynamics in Detail](MD_DETAILS.md#8-free-energy-differences).

## 8. AIMD

AIMD takes the forces from DFT. Car and Parrinello showed how to move the orbitals along with the nuclei, as particles with a fictitious mass [11]. Born–Oppenheimer MD, which solves the SCF at every step, is also common today.

- Strengths: bond rearrangement, polarization and charge transfer are included naturally; no force field is needed
- Weaknesses: limited to about tens of ps with hundreds of atoms; the errors of the functional remain

How to choose the time step and the SCF settings, with examples, is on the [AIMD page](AIMD.md).

In all these kinds of MD the nuclei move classically. Path integral MD includes the zero-point motion and tunneling of hydrogen.

Path integral MD is explained in [Molecular Dynamics in Detail](MD_DETAILS.md#10-quantum-effects-of-the-nuclei).

## 9. QM/MM

In systems such as enzymes, where a small part reacts and the surroundings are large, quantum chemistry treats the reacting part and a force field the rest [12]:

$$
E = E_{\mathrm{QM}} + E_{\mathrm{MM}} + E_{\mathrm{QM/MM}}
$$

The last term is the interaction between them. Where the border cuts a covalent bond, it is capped, for example with hydrogen. The result depends on the size of the QM region, so enlarge it as a check. The embedding, the treatment of the border and an example are on the page [QM/MM](QMMM.md), and the steps for enzyme reactions in [Calculations of Biomolecules](BIOMOLECULES.md#8-enzyme-reactions).

## References

1. L. Verlet, *Phys. Rev.* **1967**, *159*, 98–103. [doi:10.1103/PhysRev.159.98](https://doi.org/10.1103/PhysRev.159.98)
2. T. Darden, D. York, L. Pedersen, *J. Chem. Phys.* **1993**, *98*, 10089–10092. [doi:10.1063/1.464397](https://doi.org/10.1063/1.464397)
3. S. Nosé, *J. Chem. Phys.* **1984**, *81*, 511–519. [doi:10.1063/1.447334](https://doi.org/10.1063/1.447334)
4. W. G. Hoover, *Phys. Rev. A* **1985**, *31*, 1695–1697. [doi:10.1103/PhysRevA.31.1695](https://doi.org/10.1103/PhysRevA.31.1695)
5. G. Bussi, D. Donadio, M. Parrinello, *J. Chem. Phys.* **2007**, *126*, 014101. [doi:10.1063/1.2408420](https://doi.org/10.1063/1.2408420)
6. N. Metropolis, A. W. Rosenbluth, M. N. Rosenbluth, A. H. Teller, E. Teller, *J. Chem. Phys.* **1953**, *21*, 1087–1092. [doi:10.1063/1.1699114](https://doi.org/10.1063/1.1699114)
7. I.-C. Yeh, G. Hummer, *J. Phys. Chem. B* **2004**, *108*, 15873–15879. [doi:10.1021/jp0477147](https://doi.org/10.1021/jp0477147)
8. R. W. Zwanzig, *J. Chem. Phys.* **1954**, *22*, 1420–1426. [doi:10.1063/1.1740409](https://doi.org/10.1063/1.1740409)
9. M. R. Shirts, J. D. Chodera, *J. Chem. Phys.* **2008**, *129*, 124105. [doi:10.1063/1.2978177](https://doi.org/10.1063/1.2978177)
10. A. Laio, M. Parrinello, *Proc. Natl. Acad. Sci. USA* **2002**, *99*, 12562–12566. [doi:10.1073/pnas.202427399](https://doi.org/10.1073/pnas.202427399)
11. R. Car, M. Parrinello, *Phys. Rev. Lett.* **1985**, *55*, 2471–2474. [doi:10.1103/PhysRevLett.55.2471](https://doi.org/10.1103/PhysRevLett.55.2471)
12. A. Warshel, M. Levitt, *J. Mol. Biol.* **1976**, *103*, 227–249. [doi:10.1016/0022-2836(76)90311-9](https://doi.org/10.1016/0022-2836%2876%2990311-9)
