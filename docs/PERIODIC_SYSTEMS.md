# DFT of Periodic Systems: Crystals and Surfaces

[日本語](PERIODIC_SYSTEMS_JP.md) · [Home](../index.html)

What is added when DFT is extended from molecules to crystals, and how to choose the settings. For DFT itself, see [How DFT Came About, and Its Functionals](DFT.md). For the input files, see [Using Quantum ESPRESSO and VASP](INPUT_PERIODIC.md).

## Contents

- [1. Differences from molecular DFT](#1-differences-from-molecular-dft)
- [2. Bloch's theorem and k points](#2-blochs-theorem-and-k-points)
- [3. Plane waves and the cutoff](#3-plane-waves-and-the-cutoff)
- [4. Checking convergence](#4-checking-convergence)
- [5. Choosing the functional](#5-choosing-the-functional)
- [6. What can be obtained](#6-what-can-be-obtained)
- [7. Phonons](#7-phonons)
- [8. Surfaces](#8-surfaces)
- [9. Defects and disorder](#9-defects-and-disorder)
- [References](#references)

## 1. Differences from molecular DFT

| | Molecules | Periodic systems |
| :--- | :--- | :--- |
| System | A finite number of atoms | A unit cell repeated without end |
| Basis functions | Gaussian | Mostly plane waves |
| Core electrons | Usually all included | Pseudopotentials, PAW |
| States of the electrons | Orbital energies | Bands *ε*<sub>*n*</sub>(***k***) |
| Usual functionals | Hybrid | GGA, meta-GGA |
| Convergence to check | Basis set | Cutoff, *k* points |

## 2. Bloch's theorem and *k* points

In a periodic potential, an orbital is a plane wave times a function with the period of the unit cell [1]:

$$
\psi_{n\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}}\,u_{n\mathbf{k}}(\mathbf{r})
$$

The Kohn–Sham equations then become a separate problem for each ***k***, solved within one unit cell:

$$
\left[\frac{1}{2}(-i\nabla+\mathbf{k})^2 + v_{\mathrm{eff}}(\mathbf{r})\right] u_{n\mathbf{k}}(\mathbf{r}) = \varepsilon_{n\mathbf{k}}\,u_{n\mathbf{k}}(\mathbf{r})
$$

The different ***k*** interact only through the electron density.

![Crystal of GaAs](../img/gaas.png)

Figure 1. A crystal of GaAs. The white, red, green and blue lines are the unit cell. Only the unit cell is calculated; the rest follows from the periodicity.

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

Figure 2. Levels of chains of *N* hydrogen atoms in the Hückel model (left) and the band of the infinite chain (right). Blue is occupied, orange empty. The levels become denser within a fixed range of energy and merge into a band.

- At *k* = 0 all neighbors are in phase and bonding. At *k* = π/*a* the sign alternates and all are antibonding
- The width of the band, 4&#124;*β*&#124;, shows the strength of the interaction. Core orbitals hardly overlap and give flat bands
- The curvature gives the effective mass, *ħ*²/*m*\* = d²*ε*/d*k*². Wide, strongly curved bands have light carriers

Each band holds 2 electrons per unit cell. With an odd number of electrons per cell, a band is only partly filled and band theory predicts a metal. With an even number, the crystal is an insulator if a gap separates the filled bands from the empty ones, and a metal if they overlap.

### Sums over *k* points

The energy and the density are averages over the Brillouin zone, in practice weighted sums over a grid. The Monkhorst–Pack scheme [2] is the standard grid. An *N*<sub>1</sub> × *N*<sub>2</sub> × *N*<sub>3</sub> grid is equivalent to a supercell of *N*<sub>1</sub> × *N*<sub>2</sub> × *N*<sub>3</sub> cells calculated at Γ only.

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

## 3. Plane waves and the cutoff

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

Raising the cutoff *E*<sub>cut</sub> improves the accuracy systematically, and the energy goes down as it does so. Plane waves do not depend on the positions of the atoms, so there is no BSSE and there are no Pulay forces.

The density is a product of orbitals and contains waves up to twice as long in ***G***, so an exact density needs 4 times *E*<sub>cut</sub>. Ultrasoft pseudopotentials and PAW add sharp charges near the nuclei, which need a separate, higher cutoff.

### Pulay stress

When the size or shape of the cell changes, the number of plane waves below a given cutoff changes. A program that keeps the plane waves of the first cell during the optimization then has an error in the stress (Pulay stress), which makes the cell too small. Use a higher cutoff to optimize lattice constants, or fit the energies at several volumes (section 6).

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

## 4. Checking convergence

Check in this order for each system:

1. Raise the cutoff and choose the value at which energy differences no longer change
2. Refine the *k* points in the same way
3. For metals, vary the width of the smearing and look at its effect

Calculations to be compared must share the cutoff and the density of *k* points. Look at the difference you are interested in, not at the total energy. A common goal is 1 meV per atom.

![Convergence with the cutoff and the k points](../img/convergence.png)

Figure 3. Convergence with PBE. (a) Error for silicon against the cutoff: the total energy, and the energy difference between lattice constants of 5.36 and 5.47 Å. (b) Error of the total energy against the number *N* of the *N* × *N* × *N* grid including Γ, for silicon and copper (cold smearing, 0.02 Ry). References: 80 Ry in (a), *N* = 14 for silicon and *N* = 20 for copper in (b).

- At 30 Ry, the total energy of silicon is still 2.3 meV per atom too high, but the energy difference is already within 0.3 meV
- The total energy falls steadily with the cutoff. With the *k* points it can also go up: a sum over a grid is not an upper bound
- Silicon is within 0.3 meV at *N* = 10. Copper needs *N* = 16 to come within 1 meV, although its cell is smaller

Forces, stress and phonons need tighter settings than energies. The density of states needs a finer grid than the SCF.

## 5. Choosing the functional

| Aim | Functional |
| :--- | :--- |
| Structure, lattice constants | PBE [8], or PBEsol [9], made for solids |
| Layered materials, molecular crystals, adsorption | Dispersion correction (D3), vdW-DF |
| Band gaps | HSE [10], *GW* |
| Transition metal oxides | DFT+*U* [11], hybrid functionals |

PBE usually gives lattice constants about 1% too long, and PBEsol shorter and closer ones. Exact exchange is expensive with plane waves, because every pair of occupied orbitals and *k* points is needed. HSE uses it only at short range, which also makes the sum over *k* points converge faster.

### Why band gaps are too small

Band gaps from GGA can be as small as about half the experimental value, for two reasons. The self-interaction error raises the occupied orbitals, and GGA lacks the jump of the exchange-correlation potential when one electron is added [12]. The true gap, the ionization energy *I* minus the electron affinity *A*, contains this jump *Δ*<sub>xc</sub>:

$$
E_{\mathrm{g}} = I - A = \left(\varepsilon_{\mathrm{CBM}} - \varepsilon_{\mathrm{VBM}}\right) + \Delta_{\mathrm{xc}}
$$

CBM is the lowest empty state and VBM the highest occupied one. The Kohn–Sham gap therefore differs from the experimental one even with the exact functional. The gap seen in light absorption is smaller again than *E*<sub>g</sub> by the binding energy of the electron and the hole (exciton). It is a few meV to tens of meV in most semiconductors, and can exceed 0.1 eV in layered and molecular materials.

![Band structure of silicon](../img/si_bands.png)

Figure 4. Bands of silicon with PBE, relative to the top of the occupied bands. The top of the occupied bands is at Γ and the bottom of the empty ones is near X (indirect gap). The gap, shaded, is 0.65 eV; the experimental value is 1.17 eV at low temperature.

### DFT+*U*

GGA spreads d and f electrons too far. *U* adds the missing repulsion between electrons on the same atom:

$$
E_{\mathrm{DFT}+U} = E_{\mathrm{DFT}} + \frac{U_{\mathrm{eff}}}{2} \sum_\sigma \mathrm{Tr}\left[\mathbf{n}^\sigma - \mathbf{n}^\sigma \mathbf{n}^\sigma\right]
$$

***n*** is the matrix of the occupations of the d orbitals. *U*<sub>eff</sub> = *U* − *J*, where *J* is the exchange parameter. The term disfavors fractional occupation. The result depends on *U*: take it from the literature or from linear response [13], and do not compare energies calculated with different values of *U*.

### Magnetism and heavy elements

- For magnetic materials, start from several arrangements of the spins (ferromagnetic, antiferromagnetic) and compare the energies. An antiferromagnetic order may need a larger cell
- For heavy elements, spin–orbit coupling splits the bands and can change the gap by a few tenths of an eV or more

## 6. What can be obtained

| Quantity | Calculation |
| :--- | :--- |
| Lattice constants, bulk modulus | Fit an equation of state to energies at several volumes |
| Band structure, density of states | Keep the SCF density and solve for other *k* points |
| Elastic constants | Stress or energy of slightly strained cells |
| Phonons | Forces with displaced atoms, or linear response (section 7) |
| Formation energy | Difference from the elements |
| Stability of a phase | Comparison with decomposition into all other phases (convex hull) |
| Permittivity, infrared intensities | Linear response (DFPT) |

### Equation of state

The Birch–Murnaghan equation [14] is fitted to energies at 7 or so volumes around the minimum:

$$
E(V) = E_0 + \frac{9V_0B_0}{16}\left\{\left[\left(\tfrac{V_0}{V}\right)^{2/3}-1\right]^3 B_0' + \left[\left(\tfrac{V_0}{V}\right)^{2/3}-1\right]^2\left[6-4\left(\tfrac{V_0}{V}\right)^{2/3}\right]\right\}
$$

*V*<sub>0</sub> is the volume at the minimum, *B*<sub>0</sub> the bulk modulus and *B*<sub>0</sub>′ its derivative with pressure. For silicon with PBE, 7 lattice constants from 5.25 to 5.67 Å give *a* = 5.471 Å and *B*<sub>0</sub> = 87 GPa. The experimental values are 5.431 Å and 98 GPa [15]. PBE makes the bond slightly too long and too soft.

### Density of states

The density of states counts the states at each energy:

$$
D(\varepsilon) = \sum_n \frac{\Omega}{(2\pi)^3}\int_{\mathrm{BZ}} 2\,\delta(\varepsilon-\varepsilon_{n\mathbf{k}})\,d\mathbf{k}
$$

![Density of states of silicon and copper](../img/dos.png)

Figure 5. Density of states of silicon and copper with PBE (24 × 24 × 24 grid, tetrahedron method). The zero is the top of the occupied bands for silicon and the Fermi level for copper. Occupied states are filled.

Silicon has no states in the gap. Copper has states at the Fermi level and is a metal. Its narrow peak from −5 to −1.5 eV consists of the 3d bands: they are flat, so many states share nearly the same energy. Projection onto atomic orbitals (PDOS) shows which atoms and orbitals contribute. The sizes of the shares depend on the method of projection.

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

Figure 6. Phonon dispersion and density of states of silicon with PBE, by linear response on a 4 × 4 × 4 grid of *q* points. The optical modes at Γ are at 496 cm<sup>−1</sup>; the Raman experiment gives 520 cm<sup>−1</sup> [16]. The difference comes mostly from the PBE bond, which is too long and soft.

### Two ways to calculate

| | Finite displacements | Linear response (DFPT) [17] |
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

*Z*\* is the Born effective charge, *ε*<sub>∞</sub> the permittivity due to the electrons and *μ* the reduced mass. A calculation for cubic SiC with LDA gave *ω*<sub>TO</sub> = 775 cm<sup>−1</sup>, *Z*\* = 2.74 and *ε*<sub>∞</sub> = 6.92, and hence *ω*<sub>LO</sub> = 954 cm<sup>−1</sup>. The experimental values are about 796 and 972 cm<sup>−1</sup>. Without *Z*\* and *ε*<sub>∞</sub> the splitting is missing.

### Temperature

In the harmonic approximation, the vibrational free energy is a sum over all modes:

$$
F_{\mathrm{vib}}(T) = \sum_{\mathbf{q}\nu}\left[\frac{\hbar\omega_{\mathbf{q}\nu}}{2} + k_{\mathrm{B}}T\ln\left(1-e^{-\hbar\omega_{\mathbf{q}\nu}/k_{\mathrm{B}}T}\right)\right]
$$

The heat capacity and the entropy follow from it. The density of states in Figure 6 gives a zero-point energy of 60 meV per atom and a heat capacity of 20.1 J/(mol K) at 298 K; the measured value is about 20 J/(mol K).

- Quasi-harmonic approximation: phonons at several volumes give the thermal expansion and the Gibbs energy
- Thermal conductivity, and strongly anharmonic crystals, need third and higher derivatives or MD

### Imaginary frequencies

If *ω*² is negative, the energy goes down along that mode: the structure is not a minimum at 0 K. Programs print such a frequency as a negative number.

1. Suspect the calculation first. A small imaginary part of the acoustic branches near Γ usually comes from a loose SCF, a coarse grid or a small supercell. The acoustic sum rule sets the 3 modes at Γ to 0
2. If the mode remains, displace the atoms along it and relax again in a cell that fits its ***q***. A mode at the edge of the zone needs a doubled cell
3. Some high-temperature phases are stabilized by the vibrations themselves. Their harmonic phonons are imaginary although the phase exists

## 8. Surfaces

A surface is calculated with a slab model, in which layers of atoms alternate with vacuum.

- Use about 15 Å of vacuum, so that neighboring slabs do not interact
- Add layers until the surface energy no longer changes
- The lowest layers are often fixed at their positions in the crystal
- A molecule adsorbed on one side only creates a dipole; use a dipole correction [18]
- Polar surfaces, whose layers carry charge and a dipole, are unstable as cut [19]; reconstruction or hydroxyl groups stabilize them

### Surface energy

The surface energy *γ* follows from a slab with the same surface on both sides:

$$
\gamma = \frac{E_{\mathrm{slab}} - N E_{\mathrm{bulk}}}{2A}
$$

*N* is the number of bulk units in the slab and *A* the area of one side. Calculate *E*<sub>bulk</sub> with the same settings and *k*-point spacing; otherwise the error grows with the number of layers.

If the surface has a different composition from the crystal, the result depends on the surroundings. The chemical potentials *μ*<sub>*i*</sub> of the elements then enter:

$$
\gamma(T,p) = \frac{1}{2A}\left[G_{\mathrm{slab}} - \sum_i n_i\,\mu_i(T,p)\right]
$$

For an oxide in oxygen gas, *μ*<sub>O</sub> follows from the temperature and the pressure. The surface with the lowest *γ* under the given conditions is the stable one [20].

### Work function

The work function is the energy needed to take an electron from the Fermi level into the vacuum:

$$
W = V_{\mathrm{vac}} - E_{\mathrm{F}}
$$

*V*<sub>vac</sub> is the electrostatic potential in the middle of the vacuum, averaged over the plane. It must be flat there; a slope means a dipole. The same reference gives the positions of the band edges of semiconductors.

### Adsorption

The adsorption energy is the difference

$$
E_{\mathrm{ads}} = E_{\mathrm{slab+mol}} - E_{\mathrm{slab}} - E_{\mathrm{mol}}
$$

Adsorption is favorable if it is negative. Some papers define the opposite sign. At high coverage the adsorbed molecules also affect each other, so compare surface cells of the same size. A gas loses its entropy when it adsorbs: at 298 K and 1 bar, *TS* is about 0.6 eV for CO, so a weak adsorption energy does not mean that the molecule stays.

### Catalysis and electrodes

The NEB method finds transition states by optimizing a path between the initial and final states. In its climbing-image form [21], the highest point moves up to the transition state itself. For electrode reactions, the computational hydrogen electrode is common: it replaces H⁺ plus an electron by half the free energy of a hydrogen molecule [22]. This holds at 0 V against the standard hydrogen electrode; at a potential *E*, −*eE* is added per electron.

## 9. Defects and disorder

An impurity or vacancy is placed once in a large supercell. The formation energy of a defect with charge *q* is [23]

$$
E_{\mathrm{f}} = E_{\mathrm{defect}} - E_{\mathrm{bulk}} - \sum_i \Delta n_i\,\mu_i + q\,(\varepsilon_{\mathrm{VBM}} + E_{\mathrm{F}}) + E_{\mathrm{corr}}
$$

Both energies are for supercells of the same size. Δ*n*<sub>*i*</sub> is the number of atoms of element *i* added (negative if removed), and *E*<sub>F</sub> is measured from the top of the occupied bands.

- *μ*<sub>*i*</sub> depends on how the crystal is grown: rich or poor in each element
- *E*<sub>corr</sub> removes the interaction of the charge with its images and with the uniform background. Its leading term is *α*<sub>M</sub>*q*²/(2*εL*), where *α*<sub>M</sub> = 2.84 is the Madelung constant of a cubic cell of length *L* and *ε* the permittivity [24]. For *q* = 1, *L* = 10 Å and *ε* = 12 it is 0.17 eV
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
8. J. P. Perdew, K. Burke, M. Ernzerhof, *Phys. Rev. Lett.* **1996**, *77*, 3865–3868. [doi:10.1103/PhysRevLett.77.3865](https://doi.org/10.1103/PhysRevLett.77.3865)
9. J. P. Perdew, A. Ruzsinszky, G. I. Csonka, O. A. Vydrov, G. E. Scuseria, L. A. Constantin, X. Zhou, K. Burke, *Phys. Rev. Lett.* **2008**, *100*, 136406. [doi:10.1103/PhysRevLett.100.136406](https://doi.org/10.1103/PhysRevLett.100.136406)
10. J. Heyd, G. E. Scuseria, M. Ernzerhof, *J. Chem. Phys.* **2003**, *118*, 8207–8215. [doi:10.1063/1.1564060](https://doi.org/10.1063/1.1564060)
11. S. L. Dudarev, G. A. Botton, S. Y. Savrasov, C. J. Humphreys, A. P. Sutton, *Phys. Rev. B* **1998**, *57*, 1505–1509. [doi:10.1103/PhysRevB.57.1505](https://doi.org/10.1103/PhysRevB.57.1505)
12. J. P. Perdew, M. Levy, *Phys. Rev. Lett.* **1983**, *51*, 1884–1887. [doi:10.1103/PhysRevLett.51.1884](https://doi.org/10.1103/PhysRevLett.51.1884)
13. M. Cococcioni, S. de Gironcoli, *Phys. Rev. B* **2005**, *71*, 035105. [doi:10.1103/PhysRevB.71.035105](https://doi.org/10.1103/PhysRevB.71.035105)
14. F. Birch, *Phys. Rev.* **1947**, *71*, 809–824. [doi:10.1103/PhysRev.71.809](https://doi.org/10.1103/PhysRev.71.809)
15. J. J. Hall, *Phys. Rev.* **1967**, *161*, 756–761. [doi:10.1103/PhysRev.161.756](https://doi.org/10.1103/PhysRev.161.756)
16. J. H. Parker, D. W. Feldman, M. Ashkin, *Phys. Rev.* **1967**, *155*, 712–714. [doi:10.1103/PhysRev.155.712](https://doi.org/10.1103/PhysRev.155.712)
17. S. Baroni, S. de Gironcoli, A. Dal Corso, P. Giannozzi, *Rev. Mod. Phys.* **2001**, *73*, 515–562. [doi:10.1103/RevModPhys.73.515](https://doi.org/10.1103/RevModPhys.73.515)
18. L. Bengtsson, *Phys. Rev. B* **1999**, *59*, 12301–12304. [doi:10.1103/PhysRevB.59.12301](https://doi.org/10.1103/PhysRevB.59.12301)
19. P. W. Tasker, *J. Phys. C* **1979**, *12*, 4977–4984. [doi:10.1088/0022-3719/12/22/036](https://doi.org/10.1088/0022-3719/12/22/036)
20. K. Reuter, M. Scheffler, *Phys. Rev. B* **2001**, *65*, 035406. [doi:10.1103/PhysRevB.65.035406](https://doi.org/10.1103/PhysRevB.65.035406)
21. G. Henkelman, B. P. Uberuaga, H. Jónsson, *J. Chem. Phys.* **2000**, *113*, 9901–9904. [doi:10.1063/1.1329672](https://doi.org/10.1063/1.1329672)
22. J. K. Nørskov, J. Rossmeisl, A. Logadottir, L. Lindqvist, J. R. Kitchin, T. Bligaard, H. Jónsson, *J. Phys. Chem. B* **2004**, *108*, 17886–17892. [doi:10.1021/jp047349j](https://doi.org/10.1021/jp047349j)
23. C. Freysoldt, B. Grabowski, T. Hickel, J. Neugebauer, G. Kresse, A. Janotti, C. G. Van de Walle, *Rev. Mod. Phys.* **2014**, *86*, 253–305. [doi:10.1103/RevModPhys.86.253](https://doi.org/10.1103/RevModPhys.86.253)
24. G. Makov, M. C. Payne, *Phys. Rev. B* **1995**, *51*, 4014–4022. [doi:10.1103/PhysRevB.51.4014](https://doi.org/10.1103/PhysRevB.51.4014)
