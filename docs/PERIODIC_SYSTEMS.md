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
- [7. Surfaces](#7-surfaces)
- [8. Defects and disorder](#8-defects-and-disorder)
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

In a periodic potential, an orbital is a plane wave times a function with the period of the unit cell:

$$
\psi_{n\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}}\,u_{n\mathbf{k}}(\mathbf{r})
$$

Instead of infinitely many electrons, one unit cell is solved for many values of ***k***. The energy and other quantities are integrals over the Brillouin zone, in practice sums over a grid of *k* points. The Monkhorst–Pack scheme [1] is the standard grid.

- The larger the unit cell, the fewer *k* points are needed
- Metals need more *k* points than insulators
- One point is enough along the vacuum of a slab and for isolated molecules

In metals the occupation changes abruptly at the Fermi surface. Smearing, which blurs the occupation slightly, helps convergence.

![Crystal of GaAs](../img/gaas.png)

Figure 1. A crystal of GaAs. The white, red, green and blue lines are the unit cell. Only the unit cell is calculated; the rest follows from the periodicity. Drawn with [CIF Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CIF%20Viewer).

For the reciprocal lattice, how bands form and the kinds of smearing, see the [details](PERIODIC_DETAILS.md#1-reciprocal-lattice-and-bands).

## 3. Plane waves and the cutoff

A periodic function is a Fourier series. Only plane waves with a kinetic energy up to a limit are used:

$$
\frac{1}{2}|\mathbf{k}+\mathbf{G}|^2 \le E_{\mathrm{cut}}
$$

Raising the cutoff *E*<sub>cut</sub> improves the accuracy systematically. Plane waves do not depend on the positions of the atoms, so there is no BSSE and there are no Pulay forces. When the size or shape of the cell changes, however, the number of plane waves below a given cutoff changes. A program that keeps the plane waves of the first cell during the optimization then has an error in the stress (Pulay stress). Use a higher cutoff to optimize lattice constants.

Core orbitals oscillate too quickly for plane waves. A pseudopotential replaces the effect of the core, or the PAW method [2] treats the region near the nuclei separately. VASP [3] uses PAW. Each pseudopotential has a recommended cutoff.

For the number of plane waves, the types of pseudopotentials and charged cells, see the [details](PERIODIC_DETAILS.md#3-plane-waves-and-pseudopotentials).

## 4. Checking convergence

Check in this order for each system:

1. Raise the cutoff and choose the value at which energy differences no longer change
2. Refine the *k* points in the same way
3. For metals, vary the width of the smearing and look at its effect

Calculations to be compared must share the cutoff and the density of *k* points. Look at the difference you are interested in, not at the total energy. A common goal is 1 meV per atom.

For an example with silicon and copper, see the [details](PERIODIC_DETAILS.md#4-an-example-of-convergence).

## 5. Choosing the functional

Methods for each purpose, with points to watch, are also listed in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#5-crystals-and-surfaces).

| Aim | Functional |
| :--- | :--- |
| Structure, lattice constants | PBE [4], or PBEsol, made for solids |
| Layered materials, molecular crystals, adsorption | Dispersion correction (D3), vdW-DF |
| Band gaps | HSE [5], *GW* |
| Transition metal oxides | DFT+*U* [6], hybrid functionals |

### Why band gaps are too small

Band gaps from GGA can be as small as about half the experimental value, for two reasons. The self-interaction error raises the occupied orbitals, and GGA lacks the jump of the exchange-correlation potential when one electron is added. Because of this jump, the Kohn–Sham gap differs from the experimental one even with the exact functional.

![Band structure of silicon](../img/si_bands.png)

Figure 2. Bands of silicon with PBE, relative to the top of the occupied bands. The top of the occupied bands is at Γ and the bottom of the empty ones is near X (indirect gap). The gap, shaded, is 0.65 eV; the experimental value is 1.17 eV at low temperature.

### DFT+*U*

GGA spreads d and f electrons too far. *U* adds the missing repulsion between electrons on the same atom:

$$
E_{\mathrm{DFT}+U} = E_{\mathrm{DFT}} + \frac{U_{\mathrm{eff}}}{2} \sum_\sigma \mathrm{Tr}\left[\mathbf{n}^\sigma - \mathbf{n}^\sigma \mathbf{n}^\sigma\right]
$$

***n*** is the matrix of the occupations of the d orbitals. *U*<sub>eff</sub> = *U* − *J*, where *J* is the exchange parameter. The term disfavors fractional occupation. The result depends on *U*: take it from the literature or from linear response, and do not compare energies calculated with different values of *U*.

## 6. What can be obtained

| Quantity | Calculation |
| :--- | :--- |
| Lattice constants, bulk modulus | Fit an equation of state to energies at several volumes |
| Band structure, density of states | Keep the SCF density and solve for other *k* points |
| Phonons | Forces with displaced atoms, or linear response |
| Formation energy | Difference from the elements |
| Stability of a phase | Comparison with decomposition into all other phases (convex hull) |
| Permittivity, infrared intensities | Linear response (DFPT) |

Imaginary phonons mean that the structure is unstable at 0 K. Look for a structure of lower symmetry. The free energy of the phonons gives an estimate of the effect of temperature.

For the equation of state, the density of states and [phonons](PERIODIC_DETAILS.md#7-phonons), see the [details](PERIODIC_DETAILS.md#6-equation-of-state-density-of-states-and-stability).

## 7. Surfaces

A surface is calculated with a slab model, in which layers of atoms alternate with vacuum.

![Slab model of the copper (111) surface](../img/slab_model.png)

Figure 3. Example of a slab model: five layers of the copper (111) surface with 7.5 Å of vacuum above and below. The lines are the unit cell. It repeats in all directions, so neighboring slabs are 15 Å apart. Drawn with [Slab Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Slab%20Builder).

- Use about 15 Å of vacuum, so that neighboring slabs do not interact
- Add layers until the surface energy no longer changes
- The lowest layers are often fixed at their positions in the crystal
- A molecule adsorbed on one side only creates a dipole; use a dipole correction
- Polar surfaces are unstable as cut; reconstruction or hydroxyl groups stabilize them

The surface energy *γ* follows from a slab with the same surface on both sides:

$$
\gamma = \frac{E_{\mathrm{slab}} - N E_{\mathrm{bulk}}}{2A}
$$

*N* is the number of bulk units in the slab and *A* the area of one side. The adsorption energy is the difference

$$
E_{\mathrm{ads}} = E_{\mathrm{slab+mol}} - E_{\mathrm{slab}} - E_{\mathrm{mol}}
$$

Adsorption is favorable if it is negative. Some papers define the opposite sign. At high coverage the adsorbed molecules also affect each other, so compare surface cells of the same size.

### Catalysis and electrodes

The NEB method finds transition states by optimizing a path between the initial and final states. For electrode reactions, the computational hydrogen electrode is common: it replaces H⁺ plus an electron by half the free energy of a hydrogen molecule [7]. This holds at 0 V against the standard hydrogen electrode; at a potential *E*, −*eE* is added per electron.

For the work function, dipoles and the effect of a surrounding gas, see the [details](PERIODIC_DETAILS.md#8-surfaces).

## 8. Defects and disorder

An impurity or vacancy is placed once in a large supercell. Charged defects need a correction for the electrostatic interaction between their images. Solid solutions and amorphous materials have no single structure, so many arrangements are studied. If there are very many, [machine-learning potentials](ML_POTENTIALS.md) help.

For the formation energy and its corrections, see the [details](PERIODIC_DETAILS.md#9-defects-and-disorder).

## References

1. H. J. Monkhorst, J. D. Pack, *Phys. Rev. B* **1976**, *13*, 5188–5192. [doi:10.1103/PhysRevB.13.5188](https://doi.org/10.1103/PhysRevB.13.5188)
2. P. E. Blöchl, *Phys. Rev. B* **1994**, *50*, 17953–17979. [doi:10.1103/PhysRevB.50.17953](https://doi.org/10.1103/PhysRevB.50.17953)
3. G. Kresse, J. Furthmüller, *Phys. Rev. B* **1996**, *54*, 11169–11186. [doi:10.1103/PhysRevB.54.11169](https://doi.org/10.1103/PhysRevB.54.11169)
4. J. P. Perdew, K. Burke, M. Ernzerhof, *Phys. Rev. Lett.* **1996**, *77*, 3865–3868. [doi:10.1103/PhysRevLett.77.3865](https://doi.org/10.1103/PhysRevLett.77.3865)
5. J. Heyd, G. E. Scuseria, M. Ernzerhof, *J. Chem. Phys.* **2003**, *118*, 8207–8215. [doi:10.1063/1.1564060](https://doi.org/10.1063/1.1564060)
6. S. L. Dudarev, G. A. Botton, S. Y. Savrasov, C. J. Humphreys, A. P. Sutton, *Phys. Rev. B* **1998**, *57*, 1505–1509. [doi:10.1103/PhysRevB.57.1505](https://doi.org/10.1103/PhysRevB.57.1505)
7. J. K. Nørskov, J. Rossmeisl, A. Logadottir, L. Lindqvist, J. R. Kitchin, T. Bligaard, H. Jónsson, *J. Phys. Chem. B* **2004**, *108*, 17886–17892. [doi:10.1021/jp047349j](https://doi.org/10.1021/jp047349j)
