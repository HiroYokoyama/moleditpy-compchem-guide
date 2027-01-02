# DFT of Periodic Systems: Details

[日本語](PERIODIC_DETAILS_JP.md) · [Home](../index.html)

More on the topics of [DFT of Periodic Systems](PERIODIC_SYSTEMS.md), with equations and calculated examples. The files of the examples are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples).

## Contents

- [1. Reciprocal lattice and bands](#1-reciprocal-lattice-and-bands)
- [2. Sums over k points and smearing](#2-sums-over-k-points-and-smearing)
- [3. Plane waves and pseudopotentials](#3-plane-waves-and-pseudopotentials)
- [4. An example of convergence](#4-an-example-of-convergence)
- [5. Band gaps and magnetism](#5-band-gaps-and-magnetism)
- [6. Equation of state, density of states and stability](#6-equation-of-state-density-of-states-and-stability)
- [7. Phonons](#7-phonons)
- [8. Surfaces](#8-surfaces)
- [9. Defects and disorder](#9-defects-and-disorder)
- [References](#references)

## 1. Reciprocal lattice and bands

With [Bloch's theorem](PERIODIC_SYSTEMS.md#2-blochs-theorem-and-k-points) [1], the Kohn–Sham equations become a separate problem for each ***k***, solved within one unit cell:

$$
\left[\frac{1}{2}(-i\nabla+\mathbf{k})^2 + v_{\mathrm{eff}}(\mathbf{r})\right] u_{n\mathbf{k}}(\mathbf{r}) = \varepsilon_{n\mathbf{k}}\,u_{n\mathbf{k}}(\mathbf{r})
$$

The different ***k*** interact only through the electron density.

### Reciprocal lattice and Brillouin zone

The vectors ***a***<sub>*i*</sub> of the unit cell define the vectors ***b***<sub>*j*</sub> of the reciprocal lattice:

$$
\mathbf{a}_i\cdot\mathbf{b}_j = 2\pi\delta_{ij}
$$

Values of ***k*** that differ by a reciprocal lattice vector ***G*** describe the same state. It is enough to consider the Brillouin zone, the region closer to ***k*** = 0 than to any other point of the reciprocal lattice. Points of high symmetry have names: Γ is ***k*** = 0, where all cells have the same phase. The longer the unit cell, the smaller the Brillouin zone.

### How bands form

Take a chain of hydrogen atoms with spacing *a*, one 1s orbital per atom, and an interaction *β* < 0 between neighbors. Bloch's theorem gives the energies directly:

$$
\varepsilon(k) = \alpha + 2\beta\cos(ka)
$$

![Energy levels of hydrogen chains and the band of the infinite chain](../img/chain_band.png)

Figure 1. Levels of chains of *N* hydrogen atoms in the Hückel model (left) and the band of the infinite chain (right). Blue is occupied, orange empty. The levels become denser within a fixed range of energy and merge into a band.

- At *k* = 0 all neighbors are in phase and bonding. At *k* = π/*a* the sign alternates and all are antibonding
- The width of the band, 4&#124;*β*&#124;, shows the strength of the interaction. Core orbitals hardly overlap and give flat bands
- The curvature gives the effective mass, *ħ*²/*m*\* = d²*ε*/d*k*². Wide, strongly curved bands have light carriers

Each band holds 2 electrons per unit cell. With an odd number of electrons per cell, a band is only partly filled and band theory predicts a metal. With an even number, the crystal is an insulator if a gap separates the filled bands from the empty ones, and a metal if they overlap.

## 2. Sums over *k* points and smearing

The energy and the density are averages over the Brillouin zone, in practice weighted sums over a grid. The Monkhorst–Pack scheme [2] is the standard grid. A Γ-centered *N*<sub>1</sub> × *N*<sub>2</sub> × *N*<sub>3</sub> grid is equivalent to a supercell of *N*<sub>1</sub> × *N*<sub>2</sub> × *N*<sub>3</sub> cells calculated at Γ only.

- Symmetry reduces the number of points: an 8 × 8 × 8 grid for silicon has 512 points, of which 29 are calculated
- The larger the unit cell, the fewer *k* points are needed. When the cell is doubled along one direction, halve the number of points there
- To compare different cells, keep the spacing of the points, &#124;***b***&#124;/*N*, the same
- One point is enough along the vacuum of a slab and for isolated molecules
- For hexagonal cells, use a grid that includes Γ. A shifted grid breaks the symmetry

### Metals and smearing

In metals, some bands cross the Fermi level, and the occupation jumps from 2 to 0 there. A sum over a grid then converges slowly. Smearing replaces the jump by a smooth function of width *σ*. The quantity that is minimized becomes the free energy *F* = *E* − *TS*, where *S* is the entropy of the partial occupation.

| Smearing | Use |
| :--- | :--- |
| Fermi–Dirac | High electronic temperature; *σ* is a real temperature |
| Gaussian | Metals and insulators; use the energy extrapolated to *σ* = 0, about (*E* + *F*)/2 |
| Methfessel–Paxton [3] | Forces and relaxation of metals. Not for insulators, where occupations below 0 or above the maximum cause errors |
| Cold (Marzari–Vanderbilt) [4] | Metals; *F* stays close to the energy at *σ* = 0 |
| Tetrahedron method [5] | Density of states and accurate energies at a fixed structure |

A large *σ* converges with few *k* points but changes the result; a small one needs more points. Keep *TS* below about 1 meV per atom.

## 3. Plane waves and pseudopotentials

### Number of plane waves

The periodic part of an orbital is a Fourier series over the reciprocal lattice vectors ***G***:

$$
\psi_{n\mathbf{k}}(\mathbf{r}) = \frac{1}{\sqrt{\Omega}}\sum_{\mathbf{G}} c_{n\mathbf{k}}(\mathbf{G})\,e^{i(\mathbf{k}+\mathbf{G})\cdot\mathbf{r}}
$$

*Ω* is the volume of the unit cell. Only plane waves with a kinetic energy up to a limit are used:

$$
\frac{1}{2}|\mathbf{k}+\mathbf{G}|^2 \le E_{\mathrm{cut}}
$$

Their number is about

$$
N_{\mathrm{PW}} \approx \frac{\Omega\,(2E_{\mathrm{cut}})^{3/2}}{6\pi^2}
$$

For silicon with 2 atoms per cell and a cutoff of 50 Ry (25 hartree) this is about 1,650. The number grows with the volume, not with the number of atoms: vacuum costs as much as matter.

The density is a product of orbitals and contains waves up to twice as long in ***G***, so an exact density needs 4 times *E*<sub>cut</sub>. Ultrasoft pseudopotentials and PAW add sharp charges near the nuclei, which need a separate, higher cutoff.

### Pseudopotentials and PAW

Core orbitals, and valence orbitals near the nuclei, oscillate too quickly for plane waves. The core hardly changes in chemical bonds, so its effect is replaced by a smooth potential.

| Type | Idea | Cutoff |
| :--- | :--- | :--- |
| Norm-conserving | Same charge inside the core radius as the true orbital | High |
| Ultrasoft [6] | Gives up this condition and adds the missing charge separately | Low |
| PAW [7] | Keeps the transformation back to the true orbitals near the nuclei | Low |

- Outer core electrons, such as 3s and 3p of the first transition metals, may take part in bonds. Pseudopotentials that treat them as valence are safer, and more expensive
- Use a pseudopotential made with the same functional as the calculation
- Properties at the nuclei, such as chemical shifts, need PAW or all-electron methods

### Charge and the zero of energy

The Coulomb energy of an infinite charged crystal diverges. In a neutral cell, the divergent terms of the electrons and the nuclei cancel. A charged cell is calculated with a uniform background of opposite charge, which adds an error that falls only slowly with the size of the cell (section 9).

The average potential in a crystal is also arbitrary. Orbital energies of different crystals cannot be compared directly, unlike those of molecules. To put them on one scale, calculate a slab and use the vacuum as zero (section 8).

## 4. An example of convergence

![Unit cells of silicon and copper](../img/crystal_cells.png)

Figure 2. Cubic unit cells of silicon (diamond structure) and copper (fcc). The calculations use the primitive cell, which has a quarter of this volume and contains two atoms for silicon and one for copper. Drawn with [CIF Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CIF%20Viewer).

![Convergence with the cutoff and the k points](../img/convergence.png)

Figure 3. Convergence with PBE. (a) Error for silicon against the cutoff: the total energy, and the energy difference between lattice constants of 5.36 and 5.47 Å. (b) Error of the total energy against the number *N* of the *N* × *N* × *N* grid including Γ, for silicon and copper (cold smearing, 0.02 Ry). References: 80 Ry in (a), *N* = 14 for silicon and *N* = 20 for copper in (b).

- At 30 Ry, the total energy of silicon is still 2.3 meV per atom too high, but the energy difference is already about 0.3 meV
- The total energy falls steadily with the cutoff. With the *k* points it can also go up: a sum over a grid is not an upper bound
- Silicon is about 0.3 meV at *N* = 10. Copper needs *N* = 16 to come within 1 meV, both because its smaller unit cell gives a larger Brillouin zone and because it is a metal

Forces, stress and phonons need tighter settings than energies. The density of states needs a finer grid than the SCF.

## 5. Band gaps and magnetism

### Exchange and cost

PBE usually gives lattice constants about 1% too long, and PBEsol shorter and closer ones. Exact exchange is expensive with plane waves, because every pair of occupied orbitals and *k* points is needed. HSE uses it only at short range, which also makes the sum over *k* points converge faster.

### The discontinuity in the gap

The true gap, the ionization energy *I* minus the electron affinity *A*, contains *Δ*<sub>xc</sub>, the jump of the exchange-correlation potential when one electron is added [8]. GGA functionals lack it:

$$
E_{\mathrm{g}} = I - A = \left(\varepsilon_{\mathrm{CBM}} - \varepsilon_{\mathrm{VBM}}\right) + \Delta_{\mathrm{xc}}
$$

CBM is the lowest empty state and VBM the highest occupied one. The Kohn–Sham gap therefore differs from the experimental one even with the exact functional. The gap seen in light absorption is smaller again than *E*<sub>g</sub> by the binding energy of the electron and the hole (exciton). It is a few meV to tens of meV in most semiconductors, and can exceed 0.1 eV in layered and molecular materials.

### Magnetism and heavy elements

- For magnetic materials, start from several arrangements of the spins (ferromagnetic, antiferromagnetic) and compare the energies. An antiferromagnetic order may need a larger cell
- For heavy elements, spin–orbit coupling splits the bands and can change the gap by a few tenths of an eV or more

## 6. Equation of state, density of states and stability

### Equation of state

The Birch–Murnaghan equation [9] is fitted to energies at 7 or so volumes around the minimum:

$$
E(V) = E_0 + \frac{9V_0B_0}{16}\left\{\left[\left(\tfrac{V_0}{V}\right)^{2/3}-1\right]^3 B_0' + \left[\left(\tfrac{V_0}{V}\right)^{2/3}-1\right]^2\left[6-4\left(\tfrac{V_0}{V}\right)^{2/3}\right]\right\}
$$

*V*<sub>0</sub> is the volume at the minimum, *B*<sub>0</sub> the bulk modulus and *B*<sub>0</sub>′ its derivative with pressure. For silicon with PBE, 7 lattice constants from 5.25 to 5.67 Å give *a* = 5.471 Å and *B*<sub>0</sub> = 87 GPa. The experimental values are 5.431 Å and 98 GPa [10]. PBE makes the bond slightly too long and too soft.

### Density of states

The density of states counts the states at each energy (the factor of 2 assumes spin degeneracy):

$$
D(\varepsilon) = \sum_n \frac{\Omega}{(2\pi)^3}\int_{\mathrm{BZ}} 2\,\delta(\varepsilon-\varepsilon_{n\mathbf{k}})\,d\mathbf{k}
$$

![Bands and density of states of copper](../img/cu_bands_dos.png)

Figure 4. Bands and density of states (DOS) of copper with PBE. The zero is the Fermi level. Occupied states are filled.

Unlike [silicon](PERIODIC_SYSTEMS.md#why-band-gaps-are-too-small) with its gap, copper has a band that crosses the Fermi level, so it is a metal. The flat bands from −5 to −1.5 eV come from the 3d orbitals. Many of their states share nearly the same energy, which gives a large peak in the density of states. Projection onto atomic orbitals (PDOS) shows which atoms and orbitals contribute. The sizes of the shares depend on the method of projection.

### Formation energy and stability

The formation energy per atom compares a compound with its elements:

$$
\Delta E_{\mathrm{f}} = \frac{E_{\mathrm{compound}} - \sum_i n_i E_i}{\sum_i n_i}
$$

*n*<sub>*i*</sub> is the number of atoms of element *i* and *E*<sub>*i*</sub> the energy per atom of the element. A negative value is not enough for stability: the compound must also lie lower than every mixture of other compounds. The distance above this convex hull measures how unstable it is. Compounds up to some tens of meV per atom above the hull are often made, as metastable phases.

## 7. Phonons

Phonons are the vibrations of a crystal. They correspond to the normal modes of a molecule, and like electrons they have a wave vector ***q***.

### Dynamical matrix

The energy is expanded to second order in the displacements *u* of the atoms. *κ* labels the atoms in the cell, *α* and *β* the directions *x*, *y*, *z*, and *l* the cell at position ***R***<sub>*l*</sub>. The second derivatives *Φ* are the force constants:

$$
\Phi_{\kappa\alpha,\kappa'\beta}(l) = \frac{\partial^2 E}{\partial u_{\kappa\alpha}(0)\,\partial u_{\kappa'\beta}(l)}
$$

$$
D_{\kappa\alpha,\kappa'\beta}(\mathbf{q}) = \frac{1}{\sqrt{M_\kappa M_{\kappa'}}}\sum_l \Phi_{\kappa\alpha,\kappa'\beta}(l)\,e^{i\mathbf{q}\cdot\mathbf{R}_l}
$$

The eigenvalues of the dynamical matrix ***D***(***q***) are the squared frequencies *ω*². With *N* atoms per cell there are 3*N* branches.

- 3 acoustic branches: neighboring cells move almost together. Their frequency goes to 0 at Γ, and the slope is the speed of sound
- 3*N* − 3 optical branches: the atoms within a cell move against each other. Infrared and Raman spectra see these at Γ
- Longitudinal (L) modes move along ***q***, transverse (T) modes across it

![Phonons of silicon](../img/si_phonon.png)

Figure 5. Phonon dispersion and density of states of silicon with PBE, by linear response on a 4 × 4 × 4 grid of *q* points. The optical modes at Γ are at 496 cm<sup>−1</sup>; the Raman experiment gives 520 cm<sup>−1</sup> [11]. The difference comes mostly from the PBE bond, which is too long and soft.

### Two ways to calculate

| | Finite displacements | Linear response (DFPT) [12] |
| :--- | :--- | :--- |
| Method | Move atoms by about 0.01 Å in a supercell and use the forces | Response of the density to a displacement with wave vector ***q*** |
| Cell | Supercell | Unit cell |
| Functionals | Any that gives forces | Limited by the program |

Both give force constants up to a certain distance; the frequencies at any ***q*** follow by Fourier interpolation. A 4 × 4 × 4 grid of *q* points corresponds to a 4 × 4 × 4 supercell. Relax the structure tightly first, and converge the forces and the SCF more strictly than usual.

### Polar crystals

In polar crystals, longitudinal optical modes create an electric field that raises their frequency at Γ (LO–TO splitting). For a cubic crystal with 2 atoms per cell, in atomic units:

$$
\omega_{\mathrm{LO}}^2 = \omega_{\mathrm{TO}}^2 + \frac{4\pi Z^{*2}}{\Omega\,\varepsilon_\infty\,\mu}
$$

*Z*\* is the Born effective charge, *ε*<sub>∞</sub> the permittivity due to the electrons and *μ* the reduced mass. A calculation for cubic SiC with PBE gave *ω*<sub>TO</sub> = 759 cm<sup>−1</sup>, *Z*\* = 2.69 and *ε*<sub>∞</sub> = 7.02, and hence *ω*<sub>LO</sub> = 929 cm<sup>−1</sup>. The experimental values are about 796 and 972 cm<sup>−1</sup>; as with silicon, PBE gives values about 5% too low. Without *Z*\* and *ε*<sub>∞</sub> the splitting is missing.

### Temperature

In the harmonic approximation, the vibrational free energy is a sum over all modes:

$$
F_{\mathrm{vib}}(T) = \sum_{\mathbf{q}\nu}\left[\frac{\hbar\omega_{\mathbf{q}\nu}}{2} + k_{\mathrm{B}}T\ln\left(1-e^{-\hbar\omega_{\mathbf{q}\nu}/k_{\mathrm{B}}T}\right)\right]
$$

The heat capacity and the entropy follow from it. The density of states in Figure 5 gives a zero-point energy of 60 meV per atom and a heat capacity of 20.1 J/(mol K) at 298 K; the measured value is about 20 J/(mol K).

- Quasi-harmonic approximation: phonons at several volumes give the thermal expansion and the Gibbs energy
- Thermal conductivity, and strongly anharmonic crystals, need third and higher derivatives or MD

### Imaginary frequencies

If *ω*² is negative, the energy goes down along that mode: the structure is not a minimum at 0 K. Programs print such a frequency as a negative number.

1. Suspect the calculation first. A small imaginary part of the acoustic branches near Γ usually comes from a loose SCF, a coarse grid or a small supercell. The acoustic sum rule sets the 3 modes at Γ to 0
2. If the mode remains, displace the atoms along it and relax again in a cell that fits its ***q***. A mode at the edge of the zone needs a doubled cell
3. Some high-temperature phases are stabilized by the vibrations themselves. Their harmonic phonons are imaginary although the phase exists

## 8. Surfaces

### Surface energy

For the [surface energy](PERIODIC_SYSTEMS.md#7-surfaces), calculate the crystal with the same settings and *k*-point spacing as the slab; otherwise the error grows with the number of layers.

If the surface has a different composition from the crystal, the result depends on the surroundings. The chemical potentials *μ*<sub>*i*</sub> of the elements then enter:

$$
\gamma(T,p) = \frac{1}{2A}\left[G_{\mathrm{slab}} - \sum_i n_i\,\mu_i(T,p)\right]
$$

For an oxide in oxygen gas, *μ*<sub>O</sub> follows from the temperature and the pressure. The surface with the lowest *γ* under the given conditions is the stable one [13].

### Work function

The work function is the energy needed to take an electron from the Fermi level into the vacuum:

$$
W = V_{\mathrm{vac}} - E_{\mathrm{F}}
$$

*V*<sub>vac</sub> is the electrostatic potential in the middle of the vacuum, averaged over the plane. It must be flat there; a slope means a dipole. The same reference gives the positions of the band edges of semiconductors.

### Dipoles and polar surfaces

A slab with a molecule on one side only has a dipole. With periodic boundaries this creates an artificial field in the vacuum, which a dipole correction removes [14]. Polar surfaces, whose layers carry charge and a dipole across the surface, are unstable as cut [15]. Reconstruction or hydroxyl groups stabilize them.

### Free energy of adsorption

A gas loses its entropy when it adsorbs: at 298 K and 1 bar, *TS* is about 0.6 eV for CO, so a weak adsorption energy does not mean that the molecule stays.

### Transition states

The NEB method connects structures between the initial and final states with springs and optimizes the path. In its climbing-image form [16], the highest point moves up to the transition state itself. 

When NEB does not work, check the following.

- The two end structures are well optimized, and their atoms are numbered in the same order
- There is no other minimum along the path. If there is, split the path in two there
- Atoms do not collide in the initial path. Instead of a straight line, supply intermediate structures by hand
- The vibrations of the transition state found have exactly one imaginary frequency, along the reaction

### Coverage

The ratio of adsorbed molecules to surface atoms is called the coverage *θ*. Adsorbed molecules usually repel one another through electrostatics, steric repulsion and the surface itself, so the adsorption energy changes with *θ*. Distinguish the average value from that of the next molecule.

$$
\bar{E}_{\mathrm{ads}}(n) = \frac{E_{\mathrm{slab}+n} - E_{\mathrm{slab}} - nE_{\mathrm{mol}}}{n}, \qquad \Delta E_{\mathrm{ads}}(n) = E_{\mathrm{slab}+n} - E_{\mathrm{slab}+(n-1)} - E_{\mathrm{mol}}
$$

Whether more molecules adsorb is decided by the value for the next molecule, Δ*E*<sub>ads</sub>(*n*).

1. Make several *θ* by changing the size of the cell and the number of molecules. One molecule gives 1/4 in p(2×2) and 1/9 in p(3×3)
2. For each *θ*, try several sites and arrangements and take the lowest
3. Compare the free energies per area with the chemical potential *μ*(*T*, *p*). The *θ* that is lowest under the reaction conditions represents the surface
4. Calculate the reaction path again on the surface with that *θ*

A reaction can look fast at low *θ* while the real surface is filled with CO or O and has no room for it. When there are many *θ* and arrangements, describe the energy with a cluster expansion or a machine-learning potential and average with Monte Carlo.

### Catalytic cycles and rates

1. Write out all elementary steps from reactants to products, including other paths, desorption and side reactions
2. Calculate the free energies of every intermediate and transition state at the temperature and pressure of the reaction, and put them in one diagram
3. Check that the sum around the cycle agrees with the free energy of the gas-phase reaction. If not, the gas molecules have an error or something was not counted
4. Set up the rate equations and solve them (microkinetics) [17]

In the steady state, the coverage of every intermediate is constant, and together with the empty sites they add up to 1.

$$
\frac{d\theta_i}{dt} = \sum_j \nu_{ij}\,r_j = 0, \qquad \theta_* + \sum_i \theta_i = 1
$$

*ν*<sub>*ij*</sub> is the number of intermediates *i* made or used in step *j*, *r*<sub>*j*</sub> is its rate, and *θ*<sub>\*</sub> is the fraction of empty sites. The degree of rate control [18] shows which step decides the overall rate *r*. It is the change when only the rate constant *k*<sub>*i*</sub> of step *i* is varied with its equilibrium constant fixed.

$$
X_i = \left(\frac{\partial \ln r}{\partial \ln k_i}\right)_{K_i,\,k_{j \neq i}}
$$

A step with a value near 1 is rate-determining, and the control can be shared by several steps. The highest barrier is not always the rate-determining one.

To compare many catalysts, the linear relations between adsorption energies of intermediates [19] and between barriers and reaction energies express the activity with one or two adsorption energies. When adsorption is too weak, the reactants are not activated; when it is too strong, the surface fills up. The activity is highest in between, which gives a volcano plot. The linear relations scatter by about 0.1–0.3 eV, so use them to narrow down candidates, and calculate the remaining ones individually.

An error in a barrier enters the rate exponentially. At 500 K, 0.1 eV changes the rate about 10 times. Change the functional and see whether the rate-determining step and the order of the catalysts are kept.

## 9. Defects and disorder

An impurity or vacancy is placed once in a large supercell. The formation energy of a defect with charge *q* is [20]

$$
E_{\mathrm{f}} = E_{\mathrm{defect}} - E_{\mathrm{bulk}} - \sum_i \Delta n_i\,\mu_i + q\,(\varepsilon_{\mathrm{VBM}} + E_{\mathrm{F}}) + E_{\mathrm{corr}}
$$

Both energies are for supercells of the same size. Δ*n*<sub>*i*</sub> is the number of atoms of element *i* added (negative if removed), and *E*<sub>F</sub> is measured from the top of the occupied bands.

- *μ*<sub>*i*</sub> depends on how the crystal is grown: rich or poor in each element
- *E*<sub>corr</sub> removes the interaction of the charge with its images and with the uniform background. Its leading term is *α*<sub>M</sub>*q*²/(2*εL*), where *α*<sub>M</sub> = 2.84 is the Madelung constant of a cubic cell of length *L* and *ε* the permittivity [21]. For *q* = 1, *L* = 10 Å and *ε* = 12 it is 0.17 eV
- The Fermi level at which the stable charge changes is the level of the defect in the gap. A gap that is too small distorts it, so hybrid functionals are often used
- In equilibrium, the fraction of sites with the defect is about exp(−*E*<sub>f</sub>/*k*<sub>B</sub>*T*). With 1 eV at 1000 K it is about 10<sup>−5</sup>

Solid solutions and amorphous materials have no single structure. Many arrangements are averaged, or one supercell is built whose correlations between neighbors match those of a random mixture (special quasirandom structure). If there are very many, [machine-learning potentials](ML_POTENTIALS.md) help.

## References

1. F. Bloch, *Z. Phys.* **1929**, *52*, 555–600. [doi:10.1007/BF01339455](https://doi.org/10.1007/BF01339455)
2. H. J. Monkhorst, J. D. Pack, *Phys. Rev. B* **1976**, *13*, 5188–5192. [doi:10.1103/PhysRevB.13.5188](https://doi.org/10.1103/PhysRevB.13.5188)
3. M. Methfessel, A. T. Paxton, *Phys. Rev. B* **1989**, *40*, 3616–3621. [doi:10.1103/PhysRevB.40.3616](https://doi.org/10.1103/PhysRevB.40.3616)
4. N. Marzari, D. Vanderbilt, A. De Vita, M. C. Payne, *Phys. Rev. Lett.* **1999**, *82*, 3296–3299. [doi:10.1103/PhysRevLett.82.3296](https://doi.org/10.1103/PhysRevLett.82.3296)
5. P. E. Blöchl, O. Jepsen, O. K. Andersen, *Phys. Rev. B* **1994**, *49*, 16223–16233. [doi:10.1103/PhysRevB.49.16223](https://doi.org/10.1103/PhysRevB.49.16223)
6. D. Vanderbilt, *Phys. Rev. B* **1990**, *41*, 7892–7895. [doi:10.1103/PhysRevB.41.7892](https://doi.org/10.1103/PhysRevB.41.7892)
7. P. E. Blöchl, *Phys. Rev. B* **1994**, *50*, 17953–17979. [doi:10.1103/PhysRevB.50.17953](https://doi.org/10.1103/PhysRevB.50.17953)
8. J. P. Perdew, M. Levy, *Phys. Rev. Lett.* **1983**, *51*, 1884–1887. [doi:10.1103/PhysRevLett.51.1884](https://doi.org/10.1103/PhysRevLett.51.1884)
9. F. Birch, *Phys. Rev.* **1947**, *71*, 809–824. [doi:10.1103/PhysRev.71.809](https://doi.org/10.1103/PhysRev.71.809)
10. J. J. Hall, *Phys. Rev.* **1967**, *161*, 756–761. [doi:10.1103/PhysRev.161.756](https://doi.org/10.1103/PhysRev.161.756)
11. J. H. Parker, D. W. Feldman, M. Ashkin, *Phys. Rev.* **1967**, *155*, 712–714. [doi:10.1103/PhysRev.155.712](https://doi.org/10.1103/PhysRev.155.712)
12. S. Baroni, S. de Gironcoli, A. Dal Corso, P. Giannozzi, *Rev. Mod. Phys.* **2001**, *73*, 515–562. [doi:10.1103/RevModPhys.73.515](https://doi.org/10.1103/RevModPhys.73.515)
13. K. Reuter, M. Scheffler, *Phys. Rev. B* **2001**, *65*, 035406. [doi:10.1103/PhysRevB.65.035406](https://doi.org/10.1103/PhysRevB.65.035406)
14. L. Bengtsson, *Phys. Rev. B* **1999**, *59*, 12301–12304. [doi:10.1103/PhysRevB.59.12301](https://doi.org/10.1103/PhysRevB.59.12301)
15. P. W. Tasker, *J. Phys. C* **1979**, *12*, 4977–4984. [doi:10.1088/0022-3719/12/22/036](https://doi.org/10.1088/0022-3719/12/22/036)
16. G. Henkelman, B. P. Uberuaga, H. Jónsson, *J. Chem. Phys.* **2000**, *113*, 9901–9904. [doi:10.1063/1.1329672](https://doi.org/10.1063/1.1329672)
17. A. H. Motagamwala, J. A. Dumesic, *Chem. Rev.* **2021**, *121*, 1049–1076. [doi:10.1021/acs.chemrev.0c00394](https://doi.org/10.1021/acs.chemrev.0c00394)
18. C. T. Campbell, *ACS Catal.* **2017**, *7*, 2770–2779. [doi:10.1021/acscatal.7b00115](https://doi.org/10.1021/acscatal.7b00115)
19. F. Abild-Pedersen, J. Greeley, F. Studt, J. Rossmeisl, T. R. Munter, P. G. Moses, E. Skúlason, T. Bligaard, J. K. Nørskov, *Phys. Rev. Lett.* **2007**, *99*, 016105. [doi:10.1103/PhysRevLett.99.016105](https://doi.org/10.1103/PhysRevLett.99.016105)
20. C. Freysoldt, B. Grabowski, T. Hickel, J. Neugebauer, G. Kresse, A. Janotti, C. G. Van de Walle, *Rev. Mod. Phys.* **2014**, *86*, 253–305. [doi:10.1103/RevModPhys.86.253](https://doi.org/10.1103/RevModPhys.86.253)
21. G. Makov, M. C. Payne, *Phys. Rev. B* **1995**, *51*, 4014–4022. [doi:10.1103/PhysRevB.51.4014](https://doi.org/10.1103/PhysRevB.51.4014)
