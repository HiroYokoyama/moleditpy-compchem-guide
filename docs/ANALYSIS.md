# Analysis of the Electronic Structure

[日本語](ANALYSIS_JP.md) ・ [Top](../index.html)

How to read charges, bonds, reactive sites and aromaticity from a calculated wavefunction or electron density. Unless noted otherwise, the examples are PBE0/def2-TZVP values at PBE0-D3(BJ)/def2-TZVP structures.

## Contents

- [1. The nature of these values](#1-the-nature-of-these-values)
- [2. Atomic charges](#2-atomic-charges)
- [3. Bond orders](#3-bond-orders)
- [4. The shape of the density: QTAIM](#4-the-shape-of-the-density-qtaim)
- [5. Orbitals: localized orbitals and NBO](#5-orbitals-localized-orbitals-and-nbo)
- [6. ELF](#6-elf)
- [7. Electrostatic potential](#7-electrostatic-potential)
- [8. Reactive sites](#8-reactive-sites)
- [9. Aromaticity](#9-aromaticity)
- [References](#references)

## 1. The nature of these values

Quantum mechanics gives one definite value for the energy, the structure, the dipole moment and the electron density. Atomic charges and bond orders are different. Quantum mechanics has no rule for where an atom in a molecule ends, so each method of analysis has its own definition and gives its own values.

The values are therefore used as follows.

- Compare similar molecules with one method. Do not compare values from different methods
- Look at changes with a substituent or the environment rather than at absolute values
- Check with 2 or more methods that the conclusion does not depend on the method
- In a paper, give the method of analysis, the functional and the basis set

## 2. Atomic charges

There are 4 main ways to divide the electrons.

| Method | How the electrons are divided |
| :--- | :--- |
| Mulliken [1], Löwdin | Electrons are counted for each basis function and given to the atom that carries the function |
| NPA [2] | Mutually orthogonal orbitals close to those of the atoms (NAOs) are made, and their occupations are counted |
| Hirshfeld [3], MBIS [4], QTAIM [5] | The density in space is divided among the atoms. Hirshfeld uses the ratio of the densities of free atoms, MBIS that of atomic densities fitted to the molecule. QTAIM cuts at the valleys of the density |
| CHELPG [6] | The charges reproduce the electrostatic potential around the molecule |

### Differences between methods

| Method | O of water | N of formamide | C of formamide | O of formamide |
| :--- | ---: | ---: | ---: | ---: |
| Mulliken | −0.65 | −0.41 | +0.19 | −0.34 |
| Löwdin | −0.31 | −0.02 | −0.47 | +0.05 |
| Hirshfeld | −0.31 | −0.15 | +0.15 | −0.31 |
| CHELPG | −0.76 | −0.87 | +0.57 | −0.52 |
| MBIS | −0.90 | −0.93 | +0.65 | −0.56 |
| NPA | −0.92 | −0.81 | +0.50 | −0.58 |
| QTAIM | −1.15 | −1.23 | +1.54 | −1.20 |

With the same wavefunction, the charge of oxygen in water ranges from −0.31 to −1.15. Hirshfeld charges tend to be small and QTAIM charges large.

### Differences between basis sets

Charge of oxygen in water. The basis sets with a D contain diffuse functions.

| Basis set | Mulliken | Löwdin | Hirshfeld | CHELPG | NPA | QTAIM |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| def2-SVP | −0.31 | −0.15 | −0.32 | −0.73 | −0.90 | −1.22 |
| def2-TZVP | −0.65 | −0.31 | −0.31 | −0.76 | −0.92 | −1.15 |
| def2-QZVPP | −0.40 | +0.73 | −0.30 | −0.70 | −0.93 | −1.18 |
| def2-SVPD | −0.29 | +0.13 | −0.30 | −0.70 | −0.97 | −1.23 |
| def2-TZVPD | −0.62 | −0.06 | −0.30 | −0.69 | −0.93 | −1.16 |
| def2-QZVPPD | −0.43 | +0.84 | −0.30 | −0.69 | −0.93 | −1.18 |

Mulliken and Löwdin charges do not approach a fixed value as the basis set grows, because wide functions on hydrogen also describe electrons around oxygen. With Löwdin even the sign changes. The other methods stay within about 0.1 for all of these basis sets.

### Choosing a method

| Purpose | Method |
| :--- | :--- |
| Comparing substituent effects or charge transfer | NPA, Hirshfeld |
| Charges for a force field | CHELPG, RESP, MBIS |
| Together with an analysis of bonds | QTAIM, NPA |
| A check during the work | Mulliken (with the same basis set) |

CHELPG charges are unreliable for atoms buried inside a molecule. These are far from the surface and have little effect on the potential around it.

## 3. Bond orders

A bond order is the number of electron pairs shared by 2 atoms. The Mayer bond order [7] is obtained from the density and overlap matrices, and the delocalization index *δ* [8] from the atomic regions of QTAIM.

| Molecule | Bond | Mayer | *δ* |
| :--- | :--- | ---: | ---: |
| Ethane | C–C | 1.01 | 1.03 |
| Benzene | C–C | 1.43 | 1.39 |
| Ethylene | C=C | 2.01 | 1.92 |
| Acetylene | C≡C | 2.92 | 2.86 |
| N₂ | N≡N | 2.84 | 3.04 |
| LiF | Li–F | 0.45 | 0.25 |
| Water dimer | H···O | Below 0.1 | 0.07 |

For atoms of similar electronegativity, the values agree well with the number of bonds in the Lewis structure. They are smaller for polar bonds and approach 0 for ionic bonds. A small value does not mean a weak bond. The bond of LiF is strong, but few electrons are shared.

The Mayer bond order divides the electrons as Mulliken does, so it becomes unreliable with diffuse functions.

## 4. The shape of the density: QTAIM

QTAIM (atoms in molecules) [5] looks for the points where the gradient of the electron density *ρ* is 0 (critical points). A point between neighboring atoms is a bond critical point (BCP), and a point inside a ring is a ring critical point (RCP). The line that follows the ridge of the density from the BCP to the 2 atoms is the bond path.

![Critical points and bond paths of benzene and the water dimer](../img/qtaim_points.png)

*Green: bond critical points. Red: ring critical point. Orange: bond paths. The dashed line of the water dimer is the path of the hydrogen bond, where the density is low. Drawn with [QTAIM Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=QTAIM%20Analyzer).*

The values at the BCP show the type of bond. All are in atomic units (a.u.).

| Bond | *ρ* | ∇²*ρ* | *H* | Ellipticity *ε* |
| :--- | ---: | ---: | ---: | ---: |
| Ethane C–C | 0.247 | −0.62 | −0.21 | 0.00 |
| Benzene C–C | 0.313 | −0.91 | −0.33 | 0.19 |
| Ethylene C=C | 0.357 | −1.11 | −0.43 | 0.33 |
| Acetylene C≡C | 0.422 | −1.22 | −0.62 | 0.00 |
| N₂ | 0.719 | −2.86 | −1.35 | 0.00 |
| Formamide C=O | 0.429 | −0.17 | −0.78 | 0.10 |
| LiF | 0.080 | +0.72 | +0.01 | 0.00 |
| Water dimer H···O | 0.026 | +0.09 | +0.001 | 0.02 |

- *ρ*: for the same pair of elements, a larger value means a shorter and stronger bond
- Laplacian ∇²*ρ*: a negative value means that electrons are concentrated in the bond, as in covalent bonds. A positive value means that they are drawn to the atoms on both sides, as in ionic bonds, hydrogen bonds and van der Waals contacts
- Energy density *H*: a negative value shows covalent character. In polar bonds such as C=O, ∇²*ρ* can be near 0 while *H* is clearly negative
- Ellipticity *ε*: how far the density around the bond leans to one direction. It is large in double bonds because of the *π* electrons, and 0 in single and triple bonds that are symmetric around the axis

A bond path alone does not prove that there is an attraction. Judge it together with energies and distances. Ways to show weak interactions as regions in space are in [Intermolecular forces and solvents](INTERMOLECULAR.md).

## 5. Orbitals: localized orbitals and NBO

The canonical orbitals of a calculation extend over the whole molecule. Occupied orbitals can be mixed with each other without changing the total energy or the density. Localized orbitals use this freedom to gather each orbital on one bond or atom. With the Pipek–Mezey method [9], the 4 valence orbitals of water become 2 O–H bonds and 2 lone pairs.

Both descriptions are correct. They show different things.

| Orbitals | Used for |
| :--- | :--- |
| Canonical orbitals | Ionization, absorption of light, HOMO and LUMO |
| Localized orbitals | Bonds and lone pairs, comparison with Lewis structures |

### NBO

NBO (natural bond orbitals) [10] finds the Lewis structure that fits the density best. What does not fit is described as a transfer of electrons from occupied to empty orbitals.

| Molecule | Electrons described by the Lewis structure |
| :--- | ---: |
| N₂ | 99.9 % |
| Ethane | 99.7 % |
| Ethylene | 99.6 % |
| Benzene | 97.1 % |

The value for benzene is low because a structure with 3 fixed double bonds cannot describe the delocalized *π* electrons. The 3 *π* bonds have occupations of 1.66 instead of 2.

The stabilization by a transfer is estimated with second-order perturbation theory.

$$
E^{(2)} = -q_i\,\frac{F_{ij}^2}{\varepsilon_j-\varepsilon_i}
$$

*q*<sub>*i*</sub> is the occupation of the donor orbital, *F*<sub>*ij*</sub> the element of the Fock matrix between the 2 orbitals, and *ε* the orbital energies. In the water dimer, the transfer from the lone pair of oxygen to the O–H antibonding orbital of the other molecule gives 8.7 kcal/mol. This is the size of the stabilization (−*E*<sup>(2)</sup>). It is larger than the energy of the hydrogen bond (about 5 kcal/mol), because steric repulsion and other unfavorable terms are not included. Use *E*<sup>(2)</sup> to see the kind of interaction and to compare molecules.

## 6. ELF

ELF (electron localization function) [11] shows where electron pairs are found, with values from 0 to 1.

$$
\mathrm{ELF} = \frac{1}{1+(D/D_0)^2}
$$

*D* is the density of the additional kinetic energy caused by electrons of the same spin coming close, and *D*<sub>0</sub> is its value in a uniform electron gas of the same density. Values near 1 mean paired electrons. 0.5 is the value of a uniform electron gas.

![ELF of LiF, N₂, ethylene and acetylene](../img/elf_surfaces.png)

*Isosurfaces at ELF = 0.85. Drawn with [ELF Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ELF%20Analyzer).*

- N₂: the 2 lone pairs are on the outside and the bond is in between
- Ethylene: the region of the C=C bond extends above and below the plane of the molecule
- Acetylene: the region of the triple bond is a ring around the axis
- LiF: ELF falls below 0.1 between Li and F, and the electrons are separated into those of Li and those of F

## 7. Electrostatic potential

The electrostatic potential (ESP) is the energy of a +1 point charge at each position [12]. It depends only on the electron density and the positions of the nuclei, not on a division into atoms. It is usually shown as colors on the surface where *ρ* = 0.001 a.u.

![Electrostatic potential of benzene, water and formamide](../img/esp_surfaces.png)

*Drawn with [ESP Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ESP%20Analyzer).*

| Molecule | Minimum (kcal/mol) | Maximum (kcal/mol) |
| :--- | ---: | ---: |
| Benzene | −17.6 (above the ring) | +14.7 (end of C–H) |
| Water | −36.7 (O) | +43.5 (end of H) |
| Formamide | −41.7 (O) | +48.8 (end of N–H) |

Hydrogen-bond donors and cations approach the negative regions, lone pairs and anions the positive ones. The negative region above the ring of benzene is the reason why cations and N–H groups sit on top of aromatic rings.

When pictures are compared, use the same color range and the same density value. Some programs draw negative values in red, others in blue.

## 8. Reactive sites

### HOMO and LUMO

Electrophiles are expected to approach where the HOMO is large, nucleophiles where the LUMO is large. This is simple, but the HOMO alone is not enough when another orbital lies just below it.

For acrolein (CH₂=CH–CHO, PBE0/ma-def2-TZVP), the table compares the orbital energies with the differences in energy between the neutral molecule and its ions (ΔSCF).

| | From orbital energies (eV) | ΔSCF (eV) |
| :--- | ---: | ---: |
| Ionization energy | 7.62 (−*ε*<sub>HOMO</sub>) | 9.89 |
| Electron affinity | 1.94 (−*ε*<sub>LUMO</sub>) | −0.09 |

The 2 values differ by about 2 eV. The reason is given in [DFT in detail](DFT_DETAILS.md#7-what-orbital-energies-mean). Use HOMO and LUMO energies to compare molecules with the same functional.

### Fukui functions

Fukui functions [13] are the changes in the electron density when 1 electron is added or removed.

$$
f^{+} = \rho_{N+1}-\rho_{N}, \qquad f^{-} = \rho_{N}-\rho_{N-1}, \qquad \Delta f = f^{+}-f^{-}
$$

All 3 densities are calculated at the structure of the neutral molecule. *f*<sup>+</sup> is large where nucleophiles attack, and *f*<sup>−</sup> where electrophiles attack. The difference Δ*f* is called the dual descriptor [14]. Positive regions are open to nucleophiles, negative regions to electrophiles.

![Fukui functions of acrolein](../img/fukui_acrolein.png)

*Isosurfaces at 0.01 a.u. Blue is positive, orange is negative. Drawn with [Fukui Function Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Fukui%20Function%20Analyzer).*

Values divided among the atoms (Becke's partition):

| Atom | *f*<sup>+</sup> | *f*<sup>−</sup> | Δ*f* |
| :--- | ---: | ---: | ---: |
| *β* carbon (CH₂) | 0.23 | 0.14 | +0.10 |
| *α* carbon (CH) | 0.10 | 0.04 | +0.06 |
| Carbonyl carbon | 0.15 | 0.10 | +0.05 |
| Oxygen | 0.21 | 0.41 | −0.20 |

Among the carbons, *f*<sup>+</sup> is largest at the *β* position, which agrees with the site of conjugate addition. *f*<sup>−</sup> is concentrated on the lone pair of oxygen.

Hard nucleophiles tend to attack the carbonyl carbon, where the electrostatic attraction is strong. Fukui functions are a guide for reactions controlled by the interaction of orbitals. To confirm a selectivity, calculate and compare the [transition states](REACTION_DETAILS.md).

Points to check in the calculation:

- Use diffuse functions for the anion (ma-def2-TZVP, def2-TZVPD and others)
- If the electron affinity is negative, the added electron is not bound to the molecule. It moves further out as the basis set grows, so *f*<sup>+</sup> is only a rough guide. The −0.09 eV of acrolein above is at this limit

<details markdown="1">
<summary>Example: phenol and diffuse functions</summary>

Phenol shows the second problem clearly.

| Phenol | def2-TZVP | ma-def2-TZVP |
| :--- | ---: | ---: |
| Electron affinity (eV) | −1.58 | −0.38 |
| *f*<sup>+</sup>: sum of the 6 carbons | 0.62 | 0.16 |
| *f*<sup>+</sup>: sum of the 6 hydrogens | 0.33 | 0.79 |
| *f*<sup>−</sup>: *para* carbon | 0.16 | 0.16 |

With diffuse functions, the added electron leaves the ring and spreads outside the hydrogens, and *f*<sup>+</sup> no longer shows the reactive site. *f*<sup>−</sup> does not depend on the basis set. Among the carbons it is largest at the *para* position, which agrees with the preference for electrophilic substitution there.

</details>

## 9. Aromaticity

No single quantity measures aromaticity. Check it with 2 or more of the following: structure, magnetic properties and energy.

### HOMA

HOMA [15] shows how close the bond lengths of a ring are to ideal aromatic values.

$$
\mathrm{HOMA} = 1-\frac{1}{n}\sum_{i}\alpha_i\,(R_{\mathrm{opt},i}-R_i)^2
$$

*n* is the number of bonds. For C–C, *α* = 257.7 Å<sup>−2</sup> and *R*<sub>opt</sub> = 1.388 Å. For C–N, 93.52 Å<sup>−2</sup> and 1.334 Å. Values near 1 mean an aromatic structure.

### NICS

NICS [16] is the magnetic shielding at the center of a ring, or at a point above it, with the sign reversed. In an aromatic ring, the ring current induced by the magnetic field weakens the field inside, and NICS is negative. In an antiaromatic ring it is positive.

- NICS(0): the center of the ring. The *σ* bonds also contribute
- NICS(1): 1 Å above. This point is farther from the *σ* bonds, so their effect is smaller and that of the *π* electrons is clearer
- NICS(1)<sub>*zz*</sub>: only the component perpendicular to the ring, 1 Å above it. The ring current of the *π* electrons appears mainly in this component. The in-plane components (*xx* and *yy*) come mainly from other effects such as the *σ* bonds, so the ring current is clearer without them [17]

![NICSzz above the rings of 4 molecules](../img/nics_probes.png)

*NICS<sub>zz</sub> in ppm at 0, 0.5, 1, 1.5, 2 and 3 Å above the center of the ring. Blue is negative, red is positive. Drawn with [ORCA NICS Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20NICS%20Analyzer).*

For benzene, pyridine and pyrrole, the value at 1 Å is the most negative of these. For cyclobutadiene, the values are positive at every height.

| Molecule | HOMA | NICS(0) | NICS(1) | NICS(1)<sub>*zz*</sub> |
| :--- | ---: | ---: | ---: | ---: |
| Benzene | 1.00 | −7.9 | −10.1 | −30.0 |
| Pyridine | 1.00 | −6.6 | −10.1 | −29.8 |
| Pyrrole | 0.90 | −13.8 | −10.4 | −32.7 |
| Cyclobutadiene | −3.56 | +28.9 | +18.8 | +58.9 |

NICS values are in ppm and were calculated with GIAO. NICS(0) of pyrrole is more negative than that of benzene because the center of a 5-membered ring is closer to the *σ* bonds. The difference is in the in-plane components. The mean of *xx* and *yy* at the center of the ring is −4.0 for benzene and −13.5 for pyrrole, but 1 Å above it is close to 0 for both (−0.1 and +0.7). The difference is therefore small for NICS(1). Do not compare rings of different sizes with NICS(0) alone.

In fused rings, the ring currents of the neighboring rings also contribute to NICS.

### Methods for the current itself

NICS examines, at a point, the magnetic field that the current makes. Other methods calculate the current itself. The 2 methods below need a separate external program in addition to the quantum chemistry program.

| Method | What it shows | Program |
| :--- | :--- | :--- |
| ACID [18] | Where the electrons are delocalized, as an isosurface with arrows for the direction of the current | AICD, used together with Gaussian |
| GIMIC [19] | The strength (nA/T) and direction of the current, integrated over a plane that cuts a bond | GIMIC, which reads the results of CFOUR, Turbomole, Gaussian, Q-Chem, LSDalton and others |

With the magnetic field pointing toward the viewer, a net clockwise (diatropic) current along the ring means an aromatic ring, and a net counterclockwise (paratropic) current an antiaromatic ring. In fused rings, these methods show which rings and bonds carry the current. For inputs and steps, see [Calculating Ring Currents](RING_CURRENT.md).

### Energy

The stabilization by delocalization is estimated with the energy of a reaction.

## References

1. R. S. Mulliken, *J. Chem. Phys.* **1955**, *23*, 1833–1840. [doi:10.1063/1.1740588](https://doi.org/10.1063/1.1740588)
2. A. E. Reed, R. B. Weinstock, F. Weinhold, *J. Chem. Phys.* **1985**, *83*, 735–746. [doi:10.1063/1.449486](https://doi.org/10.1063/1.449486)
3. F. L. Hirshfeld, *Theor. Chim. Acta* **1977**, *44*, 129–138. [doi:10.1007/BF00549096](https://doi.org/10.1007/BF00549096)
4. T. Verstraelen, S. Vandenbrande, F. Heidar-Zadeh, L. Vanduyfhuys, V. Van Speybroeck, M. Waroquier, P. W. Ayers, *J. Chem. Theory Comput.* **2016**, *12*, 3894–3912. [doi:10.1021/acs.jctc.6b00456](https://doi.org/10.1021/acs.jctc.6b00456)
5. R. F. W. Bader, *Chem. Rev.* **1991**, *91*, 893–928. [doi:10.1021/cr00005a013](https://doi.org/10.1021/cr00005a013)
6. C. M. Breneman, K. B. Wiberg, *J. Comput. Chem.* **1990**, *11*, 361–373. [doi:10.1002/jcc.540110311](https://doi.org/10.1002/jcc.540110311)
7. I. Mayer, *Chem. Phys. Lett.* **1983**, *97*, 270–274. [doi:10.1016/0009-2614(83)80005-0](https://doi.org/10.1016/0009-2614(83)80005-0)
8. X. Fradera, M. A. Austen, R. F. W. Bader, *J. Phys. Chem. A* **1999**, *103*, 304–314. [doi:10.1021/jp983362q](https://doi.org/10.1021/jp983362q)
9. J. Pipek, P. G. Mezey, *J. Chem. Phys.* **1989**, *90*, 4916–4926. [doi:10.1063/1.456588](https://doi.org/10.1063/1.456588)
10. A. E. Reed, L. A. Curtiss, F. Weinhold, *Chem. Rev.* **1988**, *88*, 899–926. [doi:10.1021/cr00088a005](https://doi.org/10.1021/cr00088a005)
11. A. D. Becke, K. E. Edgecombe, *J. Chem. Phys.* **1990**, *92*, 5397–5403. [doi:10.1063/1.458517](https://doi.org/10.1063/1.458517)
12. J. S. Murray, P. Politzer, *WIREs Comput. Mol. Sci.* **2011**, *1*, 153–163. [doi:10.1002/wcms.19](https://doi.org/10.1002/wcms.19)
13. R. G. Parr, W. Yang, *J. Am. Chem. Soc.* **1984**, *106*, 4049–4050. [doi:10.1021/ja00326a036](https://doi.org/10.1021/ja00326a036)
14. C. Morell, A. Grand, A. Toro-Labbé, *J. Phys. Chem. A* **2005**, *109*, 205–212. [doi:10.1021/jp046577a](https://doi.org/10.1021/jp046577a)
15. T. M. Krygowski, *J. Chem. Inf. Comput. Sci.* **1993**, *33*, 70–78. [doi:10.1021/ci00011a011](https://doi.org/10.1021/ci00011a011)
16. P. v. R. Schleyer, C. Maerker, A. Dransfeld, H. Jiao, N. J. R. van Eikema Hommes, *J. Am. Chem. Soc.* **1996**, *118*, 6317–6318. [doi:10.1021/ja960582d](https://doi.org/10.1021/ja960582d)
17. Z. Chen, C. S. Wannere, C. Corminboeuf, R. Puchta, P. v. R. Schleyer, *Chem. Rev.* **2005**, *105*, 3842–3888. [doi:10.1021/cr030088+](https://doi.org/10.1021/cr030088+)
18. D. Geuenich, K. Hess, F. Köhler, R. Herges, *Chem. Rev.* **2005**, *105*, 3758–3772. [doi:10.1021/cr0300901](https://doi.org/10.1021/cr0300901)
19. J. Jusélius, D. Sundholm, J. Gauss, *J. Chem. Phys.* **2004**, *121*, 3952–3963. [doi:10.1063/1.1773136](https://doi.org/10.1063/1.1773136)
