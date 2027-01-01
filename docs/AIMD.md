# Ab Initio Molecular Dynamics (AIMD)

[日本語](AIMD_JP.md) · [Home](../index.html)

This page explains when to use molecular dynamics with forces from DFT (AIMD), how to choose the settings, and how to read the results. The theory shared by all kinds of MD is in [Molecular Dynamics and Statistical Mechanics](MOLECULAR_DYNAMICS.md).

## Contents

- [1. When to use AIMD](#1-when-to-use-aimd)
- [2. How the forces are obtained](#2-how-the-forces-are-obtained)
- [3. Settings](#3-settings)
- [4. Example: time step and energy conservation](#4-example-time-step-and-energy-conservation)
- [5. Example: vibrational spectrum](#5-example-vibrational-spectrum)
- [6. Example: crystalline and liquid silicon](#6-example-crystalline-and-liquid-silicon)
- [7. Limits of length and size](#7-limits-of-length-and-size)
- [8. Example inputs](#8-example-inputs)
- [9. Procedure](#9-procedure)
- [References](#references)

## 1. When to use AIMD

The force fields of classical MD fix the bonds and the charges at the start. AIMD calculates the electronic state at every step, so it also handles systems in which these change.

| Question | Suitable method |
| :--- | :--- |
| Proton transfer in aqueous solution, reactions in which the solvent takes part | AIMD |
| Systems without a good force field, such as liquid metals and molten salts | AIMD, machine-learning potentials |
| Vibrational spectra with anharmonicity and solvent effects | AIMD |
| Motion of molecules adsorbed on a surface | AIMD, machine-learning potentials |
| Anything that takes a long time, such as diffusion coefficients, viscosities and phase changes | Classical MD, machine-learning potentials |
| Energy of a molecule with a single well-defined structure | Optimization and frequency calculation |

## 2. How the forces are obtained

The nuclei move as classical particles according to Newton's equations of motion. The methods differ in how the electrons are treated to get the forces.

| Method | Electrons | Features |
| :--- | :--- | :--- |
| Born–Oppenheimer MD (BOMD) | The SCF is converged at every step | The motion of the nuclei sets the time step. Energy is not conserved if the convergence is loose |
| Car–Parrinello MD (CPMD) [1] | The orbitals move along as particles with a fictitious mass | No SCF at each step. The time step is short, about 0.1 fs. A large fictitious mass slows the nuclei down |

Most programs today use BOMD. Predicting the initial orbitals or density of a step from the previous steps reduces the number of SCF iterations.

## 3. Settings

| Item | Guide |
| :--- | :--- |
| Time step | 0.5 fs with hydrogen, 1 to 2 fs with heavy atoms only. Replacing hydrogen with deuterium allows a slightly longer step |
| SCF convergence | Tighter than the default for single points. Decide by looking at the energy drift in NVE |
| Functional | A GGA or meta-GGA with a dispersion correction. For reaction barriers, check with a hybrid functional |
| *k* points | Γ only for large cells. This is not enough for metals in small cells |
| Thermostat | Velocity rescaling [2] or similar for equilibration and structural averages. For vibrations and diffusion, couple weakly or use NVE |
| Equilibration | Shorter if the system is first equilibrated with a force field or a machine-learning potential |

Liquid water from GGA functionals tends to be more structured and to move more slowly than real water [3]. Temperature also has a large effect, so report both the functional and the temperature [4].

## 4. Example: time step and energy conservation

One water molecule was run in NVE to follow the total energy (PBE/def2-SVP, initial velocities at 300 K). In a correct simulation the total energy is constant.

![Effect of the time step and the SCF convergence](../img/aimd_water.png)

Figure 1. (a) Change of the total energy. (b) Spectrum of the OH stretches from the velocities. The dashed lines are the harmonic frequencies from the same method.

| Time step (fs) | SCF convergence (Eh) | Fluctuation (kJ/mol) | Drift (kJ/mol per ps) |
| ---: | ---: | ---: | ---: |
| 0.5 | 10⁻⁸ | 0.02 | 0.08 |
| 1 | 10⁻⁸ | 0.09 | 0.08 |
| 2 | 10⁻⁸ | 0.41 | 0.08 |
| 3 | 10⁻⁸ | The molecule broke up at 42 fs | |
| 0.5 | 10⁻⁵ | 0.15 | 3.2 |

The values are for the first 2 ps.

- The fluctuation grows roughly with the square of the time step. The OH stretch has a period of about 9 fs, so the simulation fails at 3 fs
- With loose SCF convergence the energy keeps rising even with a short time step: by 6.6 kJ/mol in 2 ps. An SCF that starts from the orbitals of the previous step and stops early tends to leave an error in the forces of the same sign every time
- A thermostat hides this drift. Check the settings in NVE

## 5. Example: vibrational spectrum

The Fourier transform of the velocity autocorrelation function gives the vibrational spectrum [5]. *m*<sub>*i*</sub> and ***v***<sub>*i*</sub> are the mass and velocity of atom *i*.

$$
I(\omega) \propto \int \sum_i m_i \left\langle \mathbf{v}_i(0) \cdot \mathbf{v}_i(t) \right\rangle e^{-i\omega t}\, dt
$$

All vibrations appear in this spectrum. For an infrared spectrum, the time dependence of the dipole moment takes the place of the velocities.

Frequencies of water from the simulations in Figure 1 (cm⁻¹):

| Vibration | Harmonic | MD, 0.5 fs | MD, 1 fs | MD, 2 fs |
| :--- | ---: | ---: | ---: | ---: |
| Bend | 1608 | 1588 | 1593 | 1611 |
| Symmetric OH stretch | 3690 | 3697 | 3755 | 4060 |
| Antisymmetric OH stretch | 3789 | 3799 | 3863 | 4207 |

**Shift from the time step**: a long time step makes the frequencies too high. The frequency *ω*′ in the Verlet method follows from the true frequency *ω*:

$$
\omega' = \frac{2}{\Delta t} \arcsin\frac{\omega\, \Delta t}{2}
$$

A vibration at 3700 cm⁻¹ comes out about 20 cm⁻¹ too high at 0.5 fs and about 80 cm⁻¹ at 1 fs. Corrected with this equation, the symmetric stretch at 0.5 fs is 3678 cm⁻¹.

**Anharmonicity**: the corrected values are only about 10 cm⁻¹ below the harmonic frequencies. In real water, anharmonicity lowers the OH stretches by 170 to 180 cm⁻¹ ([VPT2 example](SPECTRA_DETAILS.md#anharmonicity)). Nuclei that move classically at room temperature swing less than in zero-point motion. AIMD alone does not fully capture the anharmonicity of high frequencies.

AIMD is useful for the spectra of molecules that keep changing their structure, or that are in a solvent. The length of the simulation sets the resolution, about 7 cm⁻¹ for 5 ps.

## 6. Example: crystalline and liquid silicon

Silicon with 64 atoms was simulated as a crystal (300 K) and as a liquid (1800 K) with LDA, the Γ point and a time step of 1.9 fs. For the liquid, the crystal was melted at 4000 K for 1 ps and then run at 1800 K for 3 ps. The density was fixed at 2.37 g/cm³ for the crystal and 2.57 g/cm³ for the liquid. The first third of each run is left out as equilibration.

![Structures of crystalline and liquid silicon](../img/aimd_silicon_structures.png)

Figure 2. Last structures of the simulations, drawn with [CIF Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CIF%20Viewer) in MoleditPy. Atoms within 2.67 Å are connected. Bonds across the cell boundary are not drawn.

![Radial distribution function and mean square displacement of crystalline and liquid silicon](../img/aimd_silicon.png)

Figure 3. (a) Radial distribution function. (b) Mean square displacement.

| Quantity | Crystal | Liquid |
| :--- | ---: | ---: |
| Mean temperature (K) | 297 | 1840 |
| First peak (Å) | 2.33 | 2.43 |
| Atoms within 3.1 Å | 4.0 | 6.3 |
| Self-diffusion coefficient (10⁻⁴ cm²/s) | 0 | 2.5–2.7 |
| Mean HOMO–LUMO gap (eV) | 0.50 | 0.07 |

- **Bonds rearrange**: in the crystal, every atom stays bonded to the same 4 atoms. In the liquid, the number of neighbors spreads over 4–8, and the partners change: after 1 ps, only about 20% of them are still within 3.1 Å. A force field with fixed bonds cannot describe this
- **From semiconductor to metal**: the gap almost disappears in the liquid. The electronic structure is calculated at every step, so this change comes from the same simulation. A published AIMD study of silicon [6] also reports that the liquid is a metal, in which bonds keep breaking and forming
- **Limits of accuracy**: the range of the diffusion coefficient is the difference between the first and second halves of the run. This is a single run of 2 ps, so the true error may be larger. The size of the cell also shifts the value

## 7. Limits of length and size

AIMD reaches a few hundred atoms for a few tens of ps. Keep the following in mind.

- **Rare events do not happen**: at room temperature, a reaction with a barrier of 10 kcal/mol takes about 3 µs on average ([calculation](REACTION_DETAILS.md#4-from-free-energy-to-the-rate)). To make it happen, use [umbrella sampling or metadynamics](MD_DETAILS.md#9-free-energy-along-a-coordinate)
- **Averages have large errors**: successive structures resemble each other, so there are far fewer independent data than steps. Estimate the error with [block averaging](MD_DETAILS.md#7-statistical-error)
- **The cell is small**: molecules interact with their own periodic images. Check with a different size
- **The nuclei move classically**: zero-point motion and tunneling of hydrogen are missing. To include them, use [path-integral MD](MD_DETAILS.md#10-quantum-effects-of-the-nuclei)

If longer simulations are needed, train a [machine-learning potential](ML_POTENTIALS.md) on the structures and forces from AIMD, and run MD with it.

## 8. Example inputs

The ORCA input for Figure 1:

```text
! PBE def2-SVP def2/J TightSCF
%md
 timestep 0.5_fs
 initvel 300_K
 thermostat none
 dump position stride 1 filename "traj.xyz"
 run 10000
end
* xyzfile 0 1 opt.xyz
```

<details markdown="1">
<summary>Input (Quantum ESPRESSO)</summary>

The input for the liquid in Figure 2. `dt` is in Rydberg atomic units, and 40 is 1.94 fs. `svr` is velocity rescaling [2].

```text
&CONTROL
  calculation = 'md', dt = 40, nstep = 1500, pseudo_dir = './pseudo'
/
&SYSTEM
  ibrav = 1, A = 10.51, nat = 64, ntyp = 1, ecutwfc = 14, nosym = .true.
  occupations = 'smearing', smearing = 'gaussian', degauss = 0.01
/
&ELECTRONS
  conv_thr = 1.0d-6
/
&IONS
  ion_dynamics = 'verlet', ion_temperature = 'svr', tempw = 1800, nraise = 50
  pot_extrapolation = 'second_order', wfc_extrapolation = 'second_order'
/
ATOMIC_SPECIES
Si 28.085 Si.pz-vbc.UPF
K_POINTS gamma
ATOMIC_POSITIONS crystal
Si 0.0 0.0 0.0
...
```

</details>

## 9. Procedure

1. Equilibrate the starting structure with a force field or a machine-learning potential
2. For one structure, vary the cutoff, basis set and *k* points to find settings at which the forces no longer change
3. Decide the time step and the SCF convergence with a short NVE run
4. Equilibrate at the target temperature, until the temperature and the potential energy fluctuate around constant values
5. Run the production simulation, if possible two or more times with different initial velocities
6. Estimate the errors with block averaging
7. Do not conclude from a single functional. Compare with another functional or with experiment

## References

1. R. Car, M. Parrinello, *Phys. Rev. Lett.* **1985**, *55*, 2471–2474. [doi:10.1103/PhysRevLett.55.2471](https://doi.org/10.1103/PhysRevLett.55.2471)
2. G. Bussi, D. Donadio, M. Parrinello, *J. Chem. Phys.* **2007**, *126*, 014101. [doi:10.1063/1.2408420](https://doi.org/10.1063/1.2408420)
3. M. J. Gillan, D. Alfè, A. Michaelides, *J. Chem. Phys.* **2016**, *144*, 130901. [doi:10.1063/1.4944633](https://doi.org/10.1063/1.4944633)
4. J. VandeVondele, F. Mohamed, M. Krack, J. Hutter, M. Sprik, M. Parrinello, *J. Chem. Phys.* **2005**, *122*, 014515. [doi:10.1063/1.1828433](https://doi.org/10.1063/1.1828433)
5. M. Thomas, M. Brehm, R. Fligg, P. Vöhringer, B. Kirchner, *Phys. Chem. Chem. Phys.* **2013**, *15*, 6608–6622. [doi:10.1039/C3CP44302G](https://doi.org/10.1039/C3CP44302G)
6. I. Štich, R. Car, M. Parrinello, *Phys. Rev. B* **1991**, *44*, 4262–4274. [doi:10.1103/PhysRevB.44.4262](https://doi.org/10.1103/PhysRevB.44.4262)
