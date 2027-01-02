# Molecular Dynamics in Detail

[日本語](MD_DETAILS_JP.md) · [Home](../index.html)

The theory behind [Molecular Dynamics and Statistical Mechanics](MOLECULAR_DYNAMICS.md): what the settings do, how errors arise and how free energies are calculated. The examples are liquid water (SPC/E) with GROMACS; the files are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/gromacs_details).

## Contents

- [1. Integration and energy conservation](#1-integration-and-energy-conservation)
- [2. Constraints](#2-constraints)
- [3. Building a force field](#3-building-a-force-field)
- [4. Long-range interactions and pressure](#4-long-range-interactions-and-pressure)
- [5. Thermostats and barostats](#5-thermostats-and-barostats)
- [6. Structure and transport](#6-structure-and-transport)
- [7. Statistical error](#7-statistical-error)
- [8. Free energy differences](#8-free-energy-differences)
- [9. Free energy along a coordinate](#9-free-energy-along-a-coordinate)
- [10. Quantum effects of the nuclei](#10-quantum-effects-of-the-nuclei)
- [References](#references)

## 1. Integration and energy conservation

The Hamiltonian is the sum of the kinetic and the potential energy, and stays constant on the exact path:

$$
H = \sum_i \frac{\mathbf{p}_i^2}{2m_i} + U(\mathbf{R})
$$

Velocity Verlet alternates two exact motions: a change of the momenta at fixed positions, and a motion at constant velocity. Such a method is symplectic, which means that it conserves volume in the space of positions and momenta. It does not follow the exact path, but it nearly conserves a slightly different Hamiltonian [1]:

$$
\tilde{H} = H + O(\Delta t^2)
$$

The calculated energy therefore fluctuates around a constant value instead of drifting away. For a vibration of angular frequency *ω*, the method is stable only for Δ*t* < 2/*ω*, about 1/3 of the period.

![Energy error of water against the time step](../img/md_timestep.png)

Figure 1. NVE runs of 1000 water molecules. (a) Fluctuation of the total energy, for rigid and flexible molecules. The dashed lines are proportional to Δ*t*². (b) Total energy of the rigid molecules during the run.

| Rigid water, Δ*t* (fs) | Fluctuation (kJ/mol) | Drift per molecule (kJ/mol per ns) |
| ---: | ---: | ---: |
| 2 | 1.1 | 0.01 |
| 4 | 4.7 | 0.01 |
| 5 | 7.4 | 0.02 |
| 6 | 11.6 | 0.44 |
| 7 | 68 | 17 |

The fluctuation grows as Δ*t*² in both cases, until the single precision of the program sets a lower limit at very short steps. Rigid molecules with 4 fs (4.7 kJ/mol) do slightly better than flexible ones with 1 fs (5.5 kJ/mol). Rigid water drifts from 6 fs on. In the flexible model, the O–H bond alone has a period of 10.4 fs, so the limit is 3.3 fs: with 3 fs the water heats up uncontrollably, and with 3.5 fs the run stops in the first steps.

A thermostat removes the heat and hides such errors, so a time step is tested in NVE. Fast forces can also be calculated at every step and slow ones less often (multiple time steps) [2].

## 2. Constraints

Fixing the lengths of bonds removes the fastest vibrations. A constraint *g* = *r*² − *b*² = 0 for each fixed bond adds a force along the bond, whose size *λ* is chosen so that the length is right after the step:

$$
m_i \ddot{\mathbf{r}}_i = -\frac{\partial U}{\partial \mathbf{r}_i} - \sum_k \lambda_k \frac{\partial g_k}{\partial \mathbf{r}_i}
$$

| Method | Solution |
| :--- | :--- |
| SHAKE [3] | Corrects one bond after another until all are within a tolerance |
| LINCS [4] | Solves all bonds together with a matrix expansion; faster and more stable |
| SETTLE [5] | Exact formula for a rigid water molecule |

Each constraint removes 1 degree of freedom. The temperature is calculated with those that remain, *N*<sub>f</sub> = 3*N* − *N*<sub>c</sub> − 3 (the last 3 for the motion of the whole system):

$$
T = \frac{2K}{N_{\mathrm{f}} k_{\mathrm{B}}}
$$

The O–H stretch has a quantum of about 17 *k*<sub>B</sub>*T* at room temperature, so a real one stays in its ground state. A rigid bond is no worse a model than a classical spring.

### Hydrogen mass repartitioning

After the bonds, the bending and rotation of hydrogen atoms are fastest. Raising the mass of hydrogen to about 3 u, and lowering that of the atom it is bonded to by the same amount, slows them, and 4 fs becomes possible [6]. Averages over structures do not contain the masses and stay the same; rates and diffusion can change slightly.

## 3. Building a force field

### Combining rules

Lennard-Jones parameters are given for each atom type. Those of a pair follow from a rule, usually Lorentz–Berthelot:

$$
\sigma_{ij} = \frac{\sigma_i+\sigma_j}{2}, \qquad \epsilon_{ij} = \sqrt{\epsilon_i \epsilon_j}
$$

Atoms separated by 3 bonds interact through the torsion term and also directly, with a scaling factor. Both conventions belong to the force field:

| Force field | *σ*<sub>*ij*</sub> | Lennard-Jones, 3 bonds apart | Electrostatics, 3 bonds apart |
| :--- | :--- | ---: | ---: |
| AMBER, GAFF | Arithmetic mean | 1/2 | 1/1.2 |
| OPLS-AA | Geometric mean | 1/2 | 1/2 |
| CHARMM | Arithmetic mean | 1, with special parameters for some types | 1 |

### Where the parameters come from

1. Charges: fitted to the electrostatic potential from quantum chemistry around the molecule. RESP adds a restraint that keeps the charges of buried atoms small [7]
2. Lennard-Jones: adjusted to densities and heats of vaporization of liquids
3. Bonds and angles: from structures and vibrations
4. Torsions: fitted last, to the difference between a quantum chemical scan and the force field without the term

Because the torsion term absorbs the errors of the others, it cannot be moved to another force field.

### Water and polarization

A water molecule has a larger dipole moment in the liquid than in the gas. Fixed charges include this on average. SPC/E also counts the energy needed to polarize the molecule, where *μ*<sub>0</sub> and *α* are the dipole moment and polarizability in the gas [8]:

$$
E_{\mathrm{pol}} = \frac{(\mu-\mu_0)^2}{2\alpha}
$$

TIP4P/2005 puts the negative charge on a fourth site near the oxygen, and describes the density and the phases of ice better [9]. Polarizable force fields such as AMOEBA calculate the induced dipoles for every structure [10]. They cost several times more, and help with ions and where a molecule passes between water and a nonpolar region.

## 4. Long-range interactions and pressure

### Lennard-Jones beyond the cutoff

If *g*(*r*) = 1 beyond the cutoff *r*<sub>c</sub>, the missing attraction can be integrated for *N* particles at a number density *ρ*:

$$
U_{\mathrm{tail}} = -\frac{8\pi}{3}N\rho\,\frac{\epsilon\sigma^6}{r_{\mathrm{c}}^3}, \qquad P_{\mathrm{tail}} = -\frac{16\pi}{3}\rho^2\,\frac{\epsilon\sigma^6}{r_{\mathrm{c}}^3}
$$

For SPC/E water with *r*<sub>c</sub> = 10 Å, this is only −0.18 kJ/mol per molecule but −200 bar, which changes the density by about 1%. The correction assumes a uniform liquid. For membranes and interfaces, a lattice sum for *r*<sup>−6</sup> is used instead.

### Ewald summation

The Coulomb interaction is divided into a part that decays fast and a smooth one:

$$
\frac{1}{r} = \frac{\operatorname{erfc}(\beta r)}{r} + \frac{\operatorname{erf}(\beta r)}{r}
$$

The first is summed directly up to the cutoff. The second is smooth, so it converges quickly as a sum over the reciprocal lattice vectors ***k*** of the box with volume *V*:

$$
U_{\mathrm{rec}} = \frac{1}{2\varepsilon_0 V} \sum_{\mathbf{k}\neq 0} \frac{e^{-k^2/4\beta^2}}{k^2} \left|\sum_j q_j e^{i\mathbf{k}\cdot\mathbf{r}_j}\right|^2
$$

The interaction of each charge with itself is then subtracted. A larger *β* moves work to reciprocal space. PME spreads the charges on a grid and uses the fast Fourier transform, so that the cost grows as *N* log *N* [11]. A box with a net charge is neutralized by a uniform background, which shifts energies; add ions instead.

### Pressure

The pressure follows from the kinetic energy and the forces between the particles (virial):

$$
P = \frac{N k_{\mathrm{B}}T}{V} + \frac{1}{3V}\left\langle \sum_{i<j} \mathbf{r}_{ij}\cdot\mathbf{F}_{ij} \right\rangle
$$

It is a small difference between large numbers. In a box of a few nm, the instantaneous pressure of a liquid fluctuates by hundreds of bar, and only a long average is meaningful.

## 5. Thermostats and barostats

### Thermostats (NVT)

At constant temperature the kinetic energy is not constant. The correct distribution has the width

$$
\frac{\sigma_T}{T} = \sqrt{\frac{2}{N_{\mathrm{f}}}}
$$

| Thermostat | How it works | Distribution |
| :--- | :--- | :--- |
| Berendsen [12] | Scales the velocities toward the target with a time constant | Too narrow |
| Velocity rescaling [13] | The same with a random term | Correct |
| Nosé–Hoover | A friction that itself moves, driven by the difference from the target | Correct; small or stiff systems need a chain of them [14] |
| Langevin | Friction and random kicks for every particle | Correct; slows diffusion |

For 1000 rigid water molecules at 298.15 K, *N*<sub>f</sub> = 5997 and the formula gives 5.44 K. In runs of 2 ns with a time constant of 1 ps, velocity rescaling gives 5.39 K and the Berendsen thermostat 4.54 K. The average is right in both cases, so only the width shows the error.

Scaling methods with too narrow a distribution can also move energy from vibrations into the motion of the whole system. The molecules then freeze while the system flies ("flying ice cube") [15]. For diffusion and time correlations, use NVE, or a global thermostat with weak coupling.

### Barostats (NPT)

A run at constant pressure and temperature (NPT) needs a barostat as well as a thermostat. It changes the volume of the box to keep the average pressure at the target. The Parrinello–Rahman method treats the box vectors as particles with a mass, so the shape can change, as crystals need [16]. It oscillates if the start is far from equilibrium. Stochastic cell rescaling adds a random term to the Berendsen barostat; it can be used for both equilibration and production [17]. With a correct method, the fluctuation of the volume gives the isothermal compressibility:

$$
\kappa_T = \frac{\langle V^2\rangle - \langle V\rangle^2}{k_{\mathrm{B}}T\,\langle V\rangle}
$$

An NPT run of 1000 SPC/E molecules for 20 ns gives (5.2 ± 0.1) × 10<sup>−10</sup> Pa<sup>−1</sup>. The experimental value is 4.5 × 10<sup>−10</sup> Pa<sup>−1</sup>.

## 6. Structure and transport

### Structure

The integral of *g*(*r*) up to its first minimum counts the neighbors, and its Fourier transform is the structure factor measured by X-ray and neutron scattering:

$$
n = 4\pi\rho\int_0^{r_{\min}} g(r)\,r^2\,dr, \qquad S(q) = 1 + 4\pi\rho\int_0^\infty \left[g(r)-1\right]\frac{\sin qr}{qr}\,r^2\,dr
$$

For the water of the [usage page](INPUT_MD.md), *n* = 4.3 up to 3.3 Å. This is close to the 4 of ice.

### Time correlation functions

Transport coefficients are integrals of how long a fluctuation lasts at equilibrium (Green–Kubo). For diffusion it is the velocity ***v***, for the viscosity the off-diagonal pressure *P*<sub>*xy*</sub>:

$$
D = \frac{1}{3}\int_0^\infty \langle \mathbf{v}(0)\cdot\mathbf{v}(t)\rangle\,dt, \qquad \eta = \frac{V}{k_{\mathrm{B}}T}\int_0^\infty \langle P_{xy}(0)\,P_{xy}(t)\rangle\,dt
$$

The first gives the same *D* as the mean squared displacement. The noise of the correlation grows with *t*, so the integral is read where it becomes flat.

### Diffusion and the size of the box

A molecule that moves drags its surroundings along, and in a periodic box it also feels the flow of its images. The correction is proportional to 1/*L* [18]:

$$
D_{\mathrm{PBC}} = D_\infty - \frac{2.837\,k_{\mathrm{B}}T}{6\pi\eta L}
$$

![Diffusion coefficient against the box size, and the viscosity](../img/md_transport.png)

Figure 2. SPC/E water at 298.15 K. (a) Diffusion coefficient for boxes of 250 to 4000 molecules, with a line fitted to the points. (b) Running integral for the viscosity: 4 runs of 3 ns (thin) and their average (thick).

| Molecules | *L* (Å) | *D* (10<sup>−9</sup> m²/s) | Corrected with *η* = 0.71 mPa s |
| ---: | ---: | ---: | ---: |
| 250 | 19.6 | 2.33 ± 0.01 | 2.77 |
| 500 | 24.6 | 2.44 ± 0.01 | 2.79 |
| 1000 | 31.0 | 2.50 ± 0.01 | 2.78 |
| 2000 | 39.1 | 2.54 ± 0.02 | 2.76 |
| 4000 | 49.3 | 2.61 ± 0.01 | 2.78 |

With 250 molecules *D* is 16% too small. The line reaches 2.78 × 10<sup>−9</sup> m²/s for an infinite box, and its slope corresponds to a viscosity of 0.70 ± 0.03 mPa s. The Green–Kubo integral gives 0.71 ± 0.01 mPa s independently. The experimental value of *D* is 2.30 × 10<sup>−9</sup> m²/s [19], so SPC/E water moves too fast. The uncorrected value of the smallest box agrees with experiment only because 2 errors cancel.

## 7. Statistical error

Neighboring values in time are alike. With the normalized time correlation *C*(*t*) of a quantity, the correlation time and the error of its average over a run of length *t*<sub>run</sub> are

$$
\tau = \int_0^\infty C(t)\,dt, \qquad \mathrm{SE} = \sigma\sqrt{\frac{2\tau}{t_{\mathrm{run}}}}
$$

Block averaging avoids calculating *τ*. The run is divided into blocks, and the error is estimated from the scatter of their averages as if they were independent. As the blocks grow, the estimate rises until they really are independent [20].

![Error from block averaging](../img/md_blocks.png)

Figure 3. Estimated error of the average against the length of the blocks, for an NPT run of 1000 water molecules (20 ns, one value every 0.6 ps). The bars show the uncertainty of the estimate.

Taking all 33,335 values as independent gives an error of 0.05 kg/m³ for the density. Blocks longer than about 50 ps give 0.19, 4 times as large, and *τ* is about 5 ps. For the temperature the factor is 2, and *τ* is about 1 ps. These times are close to the time constants chosen for the barostat (5 ps) and the thermostat (1 ps). Slow motions such as folding have correlation times of µs or more, and a run shorter than that shows no plateau, or a false one.

## 8. Free energy differences

The free energy between two systems is calculated along a path of potentials *U*(*λ*), with *λ* from 0 to 1. The path need not exist in nature: an atom can vanish, or turn into another.

### Thermodynamic integration

$$
\Delta G = \int_0^1 \left\langle \frac{\partial U}{\partial \lambda} \right\rangle_\lambda d\lambda
$$

The average is calculated at several *λ* and integrated numerically [21].

### Perturbation and BAR

The [perturbation formula](MOLECULAR_DYNAMICS.md#7-free-energies-and-rare-events) uses one state only, and is dominated by rare structures that suit the other state. The Bennett acceptance ratio (BAR) uses samples of both. With Δ*U* = *U*<sub>1</sub> − *U*<sub>0</sub> and equally many samples, Δ*G* is the value that satisfies [22]

$$
\left\langle \frac{1}{1+e^{(\Delta U-\Delta G)/k_{\mathrm{B}}T}} \right\rangle_0 = \left\langle \frac{1}{1+e^{(\Delta G-\Delta U)/k_{\mathrm{B}}T}} \right\rangle_1
$$

MBAR extends this to all states at once [23].

### Soft core

If a Lennard-Jones interaction is only scaled down, it stays infinite at *r* = 0 until the last moment, and the average diverges near the end. The distance is therefore shifted as well, so that atoms can pass through each other [24]. For an interaction that vanishes at *λ* = 1:

$$
U(r;\lambda) = (1-\lambda)\,U_{\mathrm{LJ}}(r_\lambda), \qquad r_\lambda = \left(\alpha\sigma^6\lambda + r^6\right)^{1/6}
$$

Charges are removed first. A bare charge without repulsion would attract others without limit.

### Example: hydration of methane

The interactions of one methane molecule (OPLS-AA) with 507 SPC/E water molecules are removed in 15 states: the charges in 2 steps, then Lennard-Jones in 12. Each state runs for 1 ns. The free energy of hydration is the result with the opposite sign.

![Removal of methane from water](../img/md_methane.png)

Figure 4. Removal of the Lennard-Jones interaction of methane in water, with a soft core. (a) Average of ∂*U*/∂*λ*; the shaded area is the free energy. (b) Free energy from BAR, summed over the steps.

| Method | Free energy of hydration (kJ/mol) |
| :--- | ---: |
| BAR, all 15 states | 9.6 ± 0.1 |
| Thermodynamic integration, all 15 states | 9.7 ± 0.1 |
| Perturbation in one step, from water with methane | −8.3 |
| Perturbation in one step, from water without methane | 17.0 |
| Experiment [25] | 8.4 |

The first 2 agree with each other, and the difference from experiment is the error of the force field. Perturbation in one step fails in both directions. The water around methane never fills the cavity, and water without methane almost never has a cavity of the right size. In 5 parts of the run, the last value ranges from 14 to 132 kJ/mol, a clear sign of missing overlap.

### Binding

The binding free energy of a drug follows from a cycle: the interactions of the drug are turned off once in the binding site and once in water. In the site, restraints hold the drug in place, and a term for them and for the standard state of 1 M is added. Comparing two similar drugs is easier, because only the atoms that differ are changed and much of the error cancels.

## 9. Free energy along a coordinate

The free energy as a function of a coordinate *ξ* is the logarithm of its probability:

$$
F(\xi) = -k_{\mathrm{B}}T\ln P(\xi) + \mathrm{const.}
$$

Regions that are high in *F* are hardly visited. The 3 common remedies are:

- Umbrella sampling: springs hold *ξ* near a series of values. The weighted histogram analysis method (WHAM) removes the effect of the springs and joins the pieces [26]. Neighboring histograms must overlap
- Metadynamics: a bias *V*(*ξ*, *t*) is built from small hills. In the well-tempered form, the hills shrink as the bias grows, and it converges to a known fraction of the free energy [27]:

$$
V(\xi,t\to\infty) = -\frac{\Delta T}{T+\Delta T}\,F(\xi) + \mathrm{const.}
$$

- Replica exchange: copies run at different temperatures, and neighbors are exchanged with the probability [28]

$$
P_{\mathrm{acc}} = \min\left(1,\; e^{(\beta_1-\beta_2)(U_1-U_2)}\right), \qquad \beta = \frac{1}{k_{\mathrm{B}}T}
$$

Replica exchange needs no coordinate, but the energies of neighbors must overlap, and the number of copies grows with the square root of the system size. If *ξ* is the distance between two particles, *F* contains the term −2*k*<sub>B</sub>*T* ln *ξ*, because a larger sphere offers more room. Add 2*k*<sub>B</sub>*T* ln *ξ* back before comparing with a potential.

To test convergence, check that the result no longer changes with time, and that the system passes back and forth along *ξ* several times.

## 10. Quantum effects of the nuclei

Classical mechanics fails when *ħω* is larger than *k*<sub>B</sub>*T*, that is above about 200 cm<sup>−1</sup> at room temperature. Vibrations of hydrogen are far above this. In path integral MD, each nucleus becomes a ring of *P* copies joined by springs, and the ring spreads as the quantum particle does:

$$
U_{\mathrm{ring}} = \sum_{s=1}^{P} \left[\frac{m P}{2(\beta\hbar)^2}\,(\mathbf{r}_s-\mathbf{r}_{s+1})^2 + \frac{1}{P}\,U(\mathbf{r}_s)\right], \qquad \mathbf{r}_{P+1} = \mathbf{r}_1
$$

*P* must be larger than *ħω*/*k*<sub>B</sub>*T*; 32 is common for water at room temperature. The method is needed for isotope effects, for heat capacities and for protons shared by a hydrogen bond [29]. Force fields fitted to experiment with classical MD already contain part of these effects, so adding them again counts them twice.

## References

1. R. D. Engle, R. D. Skeel, M. Drees, *J. Comput. Phys.* **2005**, *206*, 432–452. [doi:10.1016/j.jcp.2004.12.009](https://doi.org/10.1016/j.jcp.2004.12.009)
2. M. Tuckerman, B. J. Berne, G. J. Martyna, *J. Chem. Phys.* **1992**, *97*, 1990–2001. [doi:10.1063/1.463137](https://doi.org/10.1063/1.463137)
3. J.-P. Ryckaert, G. Ciccotti, H. J. C. Berendsen, *J. Comput. Phys.* **1977**, *23*, 327–341. [doi:10.1016/0021-9991(77)90098-5](https://doi.org/10.1016/0021-9991%2877%2990098-5)
4. B. Hess, H. Bekker, H. J. C. Berendsen, J. G. E. M. Fraaije, *J. Comput. Chem.* **1997**, *18*, 1463–1472. [doi:10.1002/(SICI)1096-987X(199709)18:12&lt;1463::AID-JCC4&gt;3.0.CO;2-H](https://doi.org/10.1002/%28SICI%291096-987X%28199709%2918:12%3C1463::AID-JCC4%3E3.0.CO%3B2-H)
5. S. Miyamoto, P. A. Kollman, *J. Comput. Chem.* **1992**, *13*, 952–962. [doi:10.1002/jcc.540130805](https://doi.org/10.1002/jcc.540130805)
6. C. W. Hopkins, S. Le Grand, R. C. Walker, A. E. Roitberg, *J. Chem. Theory Comput.* **2015**, *11*, 1864–1874. [doi:10.1021/ct5010406](https://doi.org/10.1021/ct5010406)
7. C. I. Bayly, P. Cieplak, W. Cornell, P. A. Kollman, *J. Phys. Chem.* **1993**, *97*, 10269–10280. [doi:10.1021/j100142a004](https://doi.org/10.1021/j100142a004)
8. H. J. C. Berendsen, J. R. Grigera, T. P. Straatsma, *J. Phys. Chem.* **1987**, *91*, 6269–6271. [doi:10.1021/j100308a038](https://doi.org/10.1021/j100308a038)
9. J. L. F. Abascal, C. Vega, *J. Chem. Phys.* **2005**, *123*, 234505. [doi:10.1063/1.2121687](https://doi.org/10.1063/1.2121687)
10. J. W. Ponder, C. Wu, P. Ren, V. S. Pande, J. D. Chodera, M. J. Schnieders, I. Haque, D. L. Mobley, D. S. Lambrecht, R. A. DiStasio, M. Head-Gordon, G. N. I. Clark, M. E. Johnson, T. Head-Gordon, *J. Phys. Chem. B* **2010**, *114*, 2549–2564. [doi:10.1021/jp910674d](https://doi.org/10.1021/jp910674d)
11. U. Essmann, L. Perera, M. L. Berkowitz, T. Darden, H. Lee, L. G. Pedersen, *J. Chem. Phys.* **1995**, *103*, 8577–8593. [doi:10.1063/1.470117](https://doi.org/10.1063/1.470117)
12. H. J. C. Berendsen, J. P. M. Postma, W. F. van Gunsteren, A. DiNola, J. R. Haak, *J. Chem. Phys.* **1984**, *81*, 3684–3690. [doi:10.1063/1.448118](https://doi.org/10.1063/1.448118)
13. G. Bussi, D. Donadio, M. Parrinello, *J. Chem. Phys.* **2007**, *126*, 014101. [doi:10.1063/1.2408420](https://doi.org/10.1063/1.2408420)
14. G. J. Martyna, M. L. Klein, M. Tuckerman, *J. Chem. Phys.* **1992**, *97*, 2635–2643. [doi:10.1063/1.463940](https://doi.org/10.1063/1.463940)
15. S. C. Harvey, R. K.-Z. Tan, T. E. Cheatham, *J. Comput. Chem.* **1998**, *19*, 726–740. [doi:10.1002/(SICI)1096-987X(199805)19:7&lt;726::AID-JCC4&gt;3.0.CO;2-S](https://doi.org/10.1002/%28SICI%291096-987X%28199805%2919:7%3C726::AID-JCC4%3E3.0.CO%3B2-S)
16. M. Parrinello, A. Rahman, *J. Appl. Phys.* **1981**, *52*, 7182–7190. [doi:10.1063/1.328693](https://doi.org/10.1063/1.328693)
17. M. Bernetti, G. Bussi, *J. Chem. Phys.* **2020**, *153*, 114107. [doi:10.1063/5.0020514](https://doi.org/10.1063/5.0020514)
18. I.-C. Yeh, G. Hummer, *J. Phys. Chem. B* **2004**, *108*, 15873–15879. [doi:10.1021/jp0477147](https://doi.org/10.1021/jp0477147)
19. M. Holz, S. R. Heil, A. Sacco, *Phys. Chem. Chem. Phys.* **2000**, *2*, 4740–4742. [doi:10.1039/b005319h](https://doi.org/10.1039/b005319h)
20. H. Flyvbjerg, H. G. Petersen, *J. Chem. Phys.* **1989**, *91*, 461–466. [doi:10.1063/1.457480](https://doi.org/10.1063/1.457480)
21. J. G. Kirkwood, *J. Chem. Phys.* **1935**, *3*, 300–313. [doi:10.1063/1.1749657](https://doi.org/10.1063/1.1749657)
22. C. H. Bennett, *J. Comput. Phys.* **1976**, *22*, 245–268. [doi:10.1016/0021-9991(76)90078-4](https://doi.org/10.1016/0021-9991%2876%2990078-4)
23. M. R. Shirts, J. D. Chodera, *J. Chem. Phys.* **2008**, *129*, 124105. [doi:10.1063/1.2978177](https://doi.org/10.1063/1.2978177)
24. T. C. Beutler, A. E. Mark, R. C. van Schaik, P. R. Gerber, W. F. van Gunsteren, *Chem. Phys. Lett.* **1994**, *222*, 529–539. [doi:10.1016/0009-2614(94)00397-1](https://doi.org/10.1016/0009-2614%2894%2900397-1)
25. A. Ben-Naim, Y. Marcus, *J. Chem. Phys.* **1984**, *81*, 2016–2027. [doi:10.1063/1.447824](https://doi.org/10.1063/1.447824)
26. S. Kumar, J. M. Rosenberg, D. Bouzida, R. H. Swendsen, P. A. Kollman, *J. Comput. Chem.* **1992**, *13*, 1011–1021. [doi:10.1002/jcc.540130812](https://doi.org/10.1002/jcc.540130812)
27. A. Barducci, G. Bussi, M. Parrinello, *Phys. Rev. Lett.* **2008**, *100*, 020603. [doi:10.1103/PhysRevLett.100.020603](https://doi.org/10.1103/PhysRevLett.100.020603)
28. Y. Sugita, Y. Okamoto, *Chem. Phys. Lett.* **1999**, *314*, 141–151. [doi:10.1016/S0009-2614(99)01123-9](https://doi.org/10.1016/S0009-2614%2899%2901123-9)
29. M. Ceriotti, W. Fang, P. G. Kusalik, R. H. McKenzie, A. Michaelides, M. A. Morales, T. E. Markland, *Chem. Rev.* **2016**, *116*, 7529–7550. [doi:10.1021/acs.chemrev.5b00674](https://doi.org/10.1021/acs.chemrev.5b00674)
