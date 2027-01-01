# QM/MM

[日本語](QMMM_JP.md) · [Home](../index.html)

QM/MM treats the part involved in a reaction or in light absorption with quantum chemistry (QM) and its surroundings with a force field (MM). This page explains the energy expressions, the treatment of the boundary, and the choice of the QM region. Its use for enzyme reactions is in [Calculations of Biomolecules](BIOMOLECULES.md#8-enzyme-reactions).

## Contents

- [1. When to use QM/MM](#1-when-to-use-qmmm)
- [2. Energy expressions](#2-energy-expressions)
- [3. Including the charges of the surroundings](#3-including-the-charges-of-the-surroundings)
- [4. Boundaries that cut bonds](#4-boundaries-that-cut-bonds)
- [5. Example: light absorption of acetone in water](#5-example-light-absorption-of-acetone-in-water)
- [6. Size of the QM region](#6-size-of-the-qm-region)
- [7. Choosing structures](#7-choosing-structures)
- [8. Procedure](#8-procedure)
- [9. Common problems](#9-common-problems)
- [References](#references)

## 1. When to use QM/MM

| Question | Suitable method |
| :--- | :--- |
| Mechanism and barrier of an enzyme reaction | QM/MM, cluster model of the active site |
| Light absorption in solution or in a protein | QM/MM |
| Molecules without strong hydrogen bonds to the solvent | A [continuum model](INTERMOLECULAR_DETAILS.md) is often enough |
| Solvent molecules take part in the reaction and exchange | [AIMD](MOLECULAR_DYNAMICS.md#8-aimd) |
| Motion of a protein, binding strength of a drug | Classical MD |

## 2. Energy expressions

The total energy can be written in two ways.

The **additive** scheme calculates QM, MM and the interaction between them separately [1, 2].

$$
E = E_{\mathrm{QM}}(\mathrm{QM}) + E_{\mathrm{MM}}(\mathrm{MM}) + E_{\mathrm{QM/MM}}
$$

The interaction *E*<sub>QM/MM</sub> consists of the electrostatic interaction, van der Waals forces, and terms for bonds across the boundary.

The **subtractive** scheme calculates everything with MM and replaces only the QM region. ONIOM [3] works this way.

$$
E = E_{\mathrm{MM}}(\mathrm{QM + MM}) + E_{\mathrm{QM}}(\mathrm{QM}) - E_{\mathrm{MM}}(\mathrm{QM})
$$

It is easy to implement, but the QM region needs force-field parameters too.

## 3. Including the charges of the surroundings

| Method | Effect on the QM electrons | Features |
| :--- | :--- | :--- |
| Mechanical embedding | None. The force field also handles the electrostatic interaction | Cheap. The polarization of the electrons by the surroundings is missing |
| Electrostatic embedding | The field of the MM point charges enters the Hamiltonian | The standard method |
| Polarizable embedding | QM and MM polarize each other | Needs a polarizable force field. Matters for excited states whose charge distribution changes a lot |

Electrostatic embedding adds the following term to the one-electron Hamiltonian of the QM region (atomic units). *q*<sub>*m*</sub> and ***R***<sub>*m*</sub> are the charge and position of an MM atom.

$$
\hat{v}(\mathbf{r}) = -\sum_{m \in \mathrm{MM}} \frac{q_m}{|\mathbf{r} - \mathbf{R}_m|}
$$

Point charges have no extent and no Pauli repulsion. A positive charge close to the QM region can therefore draw electrons toward itself through diffuse functions.

## 4. Boundaries that cut bonds

In a protein, the boundary between QM and MM cuts covalent bonds. The cut ends are treated as follows.

- **Link atoms**: hydrogen atoms close the cut ends. The most widely used method [2]
- **Localized orbitals**: orbitals determined beforehand are placed on the bond at the boundary
- **Pseudopotentials**: the boundary atom is replaced by one adjusted to behave like a single bond

With any of them, the place of the cut matters.

- Cut single bonds of low polarity, such as C–C. Do not cut peptide bonds or conjugated bonds
- Keep the cut at least three bonds away from the reacting atoms
- MM charges right next to a link atom would polarize the electrons strongly. Many programs delete these charges or move them to neighboring atoms

Charges near the boundary are treated in these ways.

| Treatment | What is done | Watch out for |
| :--- | :--- | :--- |
| Delete | The charge of the boundary MM atom is set to 0 | The total charge is no longer an integer, which can act over long distances |
| Shift | It is divided among the neighboring MM atoms, which keeps the total. Some schemes also keep the bond dipoles [4] | The standard choice |
| Smear | The point charge is spread out like a Gaussian | The width has to be chosen |

When charges are deleted, delete them in groups of atoms whose charges add up to an integer.

## 5. Example: light absorption of acetone in water

The lowest absorption of acetone (n→π\*) moves to higher energy in water. The measured shift from the gas phase to water is +0.22 eV (1785 cm⁻¹) [5]. Here 50 structures are taken from MD with a force field, the excitation energy of each is calculated with a QM/MM single point, and the results are averaged.

![QM and MM regions of acetone in water](../img/qmmm_acetone.png)

Figure 1. One of the 50 structures. Balls and sticks are the QM region (acetone and the five water molecules closest to the carbonyl oxygen), and the pale sticks are water described by point charges. Only water within 10 Å of the center is drawn. Drawn with [Large System Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Large%20System%20Viewer).

- **MD**: GROMACS, OPLS-AA, TIP3P water, 298.15 K, 1 bar. The structure of acetone was fixed, and structures were taken every 20 ps
- **QM/MM**: TD-DFT with *ω*B97X-D3 and electrostatic embedding. The basis set is ma-def2-TZVP for acetone and def2-SVP for water

This procedure is sequential QM/MM ([section 7](#7-choosing-structures)). QM/MM is used only for the excitation energies, and the force field moves the structures. It differs from a general QM/MM calculation in these points.

- The van der Waals term between QM and MM is not calculated. For a given structure it is the same in the ground and excited states and cancels in the difference. It cannot be left out of geometry optimizations or reaction barriers
- The boundary between QM and MM lies between molecules, so no [bonds are cut](#4-boundaries-that-cut-bonds)

| Method | Treatment of water | Structures | Excitation energy (eV) | Shift from the gas phase (eV) |
| :--- | :--- | ---: | ---: | ---: |
| Gas phase | None | 1 | 4.48 | 0 |
| QM/MM | All point charges | 50 | 4.65 | +0.16 |
| QM/MM | 2 molecules QM, the rest point charges | 50 | 4.64 | +0.16 |
| QM/MM | 5 molecules QM, the rest point charges | 50 | 4.63 | +0.15 |
| QM/MM | 10 molecules QM, the rest point charges | 25 | 4.64 | +0.16 |
| Cluster | 5 molecules QM, the rest left out | 50 | 4.56 | +0.08 |
| Continuum | CPCM | 1 | 4.67 | +0.19 |
| Continuum | SMD | 1 | 4.76 | +0.28 |
| Experiment [5] | | | | +0.22 |

The cluster and continuum rows are not QM/MM and serve as comparisons. The statistical error of the averages over MD structures is about 0.01 eV.

- **Distant water matters**: with five water molecules and no point charges, the shift is half as large. A cluster of only the nearest molecules is not enough
- **The number of QM water molecules matters little**: for the same 25 structures, the averages with 0 to 10 molecules agree within 0.02 eV
- **Structures differ widely**: with five QM molecules, the 50 values range from 4.51 to 4.77 eV. This is wider than the shift itself, so a single structure is not enough to judge
- **About 0.06 eV below experiment**: the point charges do not respond to the excitation, and the charges of water and acetone in the MD are fixed. Changes in the structure of acetone are not included either. The error of the functional also remains

In a difference such as the shift from the gas phase, part of the error of the functional cancels. The files of this example are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_qmmm_acetone).

## 6. Size of the QM region

Results converge slowly with the size of the QM region. Two examples from enzymes:

- In catechol *O*-methyltransferase, the barrier needed 500 to 600 atoms to converge when residues were chosen only by distance from the substrate. Choosing them by analyzing charge transfer reduced this to 200 to 300 atoms [6]
- In acetylene hydratase, relative energies converged to within 1 to 2 kcal/mol with 408 atoms [7]

Calculate with at least two sizes of the QM region and report the difference. To find the residues that matter, delete the MM charges one residue at a time and look at the change in energy.

## 7. Choosing structures

The surroundings move all the time, so the result for one structure is not representative.

- **Average**: take structures from MD at sufficiently long intervals, calculate each with QM/MM, and average. Suited to light absorption and NMR
- **Find paths**: for reactions, start from several structures and search for the transition state in each. Report the spread of the barriers
- **Calculate free energies**: run MD with QM/MM and use [umbrella sampling](MD_DETAILS.md#9-free-energy-along-a-coordinate) or similar methods. This is expensive, so the MD is sometimes done with GFN2-xTB or DFTB and corrected with DFT

Generating structures by MD with a force field and then calculating them with QM/MM is called **sequential QM/MM** (see the [example in section 5](#5-example-light-absorption-of-acetone-in-water)). When QM/MM also gives the forces of the MD, it is QM/MM MD. Sequential QM/MM is cheaper, but the distribution of structures is only as good as the force field.

If hydrogen bonds far from the reaction change between reactant and product, they hide the energy difference of the reaction. Fix the distant parts and keep the same arrangement before and after the reaction.

## 8. Procedure

1. Equilibrate the system with a force field and run MD
2. Choose the QM region. Count its charge and spin multiplicity for the QM region alone
3. Choose the bonds at the boundary
4. For one structure, vary the size of the QM region, the basis set and the functional
5. Calculate several structures and obtain the mean and the spread
6. Compare with a continuum model or a cluster model

<details markdown="1">
<summary>Input (QM/MM optimization with ORCA)</summary>

This input takes a droplet of water with a radius of 14 Å from one of the structures of [Section 5](#5-example-light-absorption-of-acetone-in-water) and optimizes the acetone in it.

```text
! QMMM r2SCAN-3c Opt
%pal nprocs 2 end
%maxcore 2500
%qmmm
 QMAtoms {0:24} end
 ActiveAtoms {0:9} end
 ORCAFFFilename "s07_w384.prms"
end
* xyzfile 0 1 s07_drop.xyz
```

| Item | Meaning |
| :--- | :--- |
| `QMAtoms` | Atoms of the QM region, counted from 0. Here the acetone (0–9) and the five water molecules nearest to the carbonyl oxygen (10–24) |
| `ActiveAtoms` | Atoms that move. The others stay where the MD put them |
| `ORCAFFFilename` | Force field file with the charges, the van der Waals terms, the bonds and so on of all atoms |
| `0 1` | Charge and spin multiplicity of the QM region alone |
| `s07_drop.xyz` | Coordinates of all QM and MM atoms |

- Electrostatic embedding is used unless another scheme is set
- If the boundary cuts a bond, link atoms are added automatically
- `orca_mm -convff` converts CHARMM, AMBER and OpenMM files to the force field file. `orca_mm -makeff` makes a simple one for a small molecule
- A structure from force-field MD differs a little from one with a low QM energy. Here C=O lengthens from 1.214 Å to 1.229 Å
- If the water moves too, the hydrogen bonds rearrange and convergence is slow. The result also depends on the arrangement reached, so decide what moves before comparing structures

The input, force field and output are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_qmmm_acetone) (`s07_*`).

</details>

## 9. Common problems

| Symptom | Cause and remedy |
| :--- | :--- |
| The SCF does not converge, or orbital energies are extremely low | Electrons gather near a positive point charge. Review the charges at the boundary and compare without diffuse functions. Move nearby water or ions into the QM region |
| Charge and spin multiplicity of the QM region do not match | Count the cut bonds, protonation and oxidation states again. Count the hydrogen of a link atom as neutral |
| The energy jumps during optimization | Distant water or side chains moved to another arrangement. Fix atoms far from the reacting part |
| The optimization does not finish | Too many MM atoms move. Optimize the MM part first, and use a scheme that relaxes the MM part after every QM step |
| The energy difference between reactant and product is too large | The hydrogen bonds are arranged differently on the two sides. Also follow the path back from the product and see whether it returns to the same structure |
| The barrier changes every time the QM region is enlarged | Charged residues or parts of a hydrogen-bond network are split at the boundary. Add whole residues and whole groups of hydrogen bonds |
| QM and MM water exchange during MD | Common in solution. Restrain the QM water to stay near, or use a method that switches between QM and MM by distance |
| Bonds near a link atom stretch or shrink unnaturally | Cut farther from the reacting part |
| Barriers differ by several kcal/mol between structures | Often not a mistake but the fluctuation of the surroundings. Use more structures and show the distribution |

When the cause is unclear, calculate the QM region alone in the gas phase, then add the point charges, and finally the whole MM part. This shows at which step the value changes.

## References

1. A. Warshel, M. Levitt, *J. Mol. Biol.* **1976**, *103*, 227–249. [doi:10.1016/0022-2836(76)90311-9](https://doi.org/10.1016/0022-2836%2876%2990311-9)
2. M. J. Field, P. A. Bash, M. Karplus, *J. Comput. Chem.* **1990**, *11*, 700–733. [doi:10.1002/jcc.540110605](https://doi.org/10.1002/jcc.540110605)
3. S. Dapprich, I. Komáromi, K. S. Byun, K. Morokuma, M. J. Frisch, *J. Mol. Struct. THEOCHEM* **1999**, *461–462*, 1–21. [doi:10.1016/S0166-1280(98)00475-8](https://doi.org/10.1016/S0166-1280%2898%2900475-8)
4. H. Lin, D. G. Truhlar, *J. Phys. Chem. A* **2005**, *109*, 3991–4004. [doi:10.1021/jp0446332](https://doi.org/10.1021/jp0446332)
5. I. Renge, *J. Phys. Chem. A* **2009**, *113*, 10678–10686. [doi:10.1021/jp9033886](https://doi.org/10.1021/jp9033886)
6. H. J. Kulik, J. Zhang, J. P. Klinman, T. J. Martínez, *J. Phys. Chem. B* **2016**, *120*, 11381–11394. [doi:10.1021/acs.jpcb.6b07814](https://doi.org/10.1021/acs.jpcb.6b07814)
7. R.-Z. Liao, W. Thiel, *J. Comput. Chem.* **2013**, *34*, 2389–2397. [doi:10.1002/jcc.23403](https://doi.org/10.1002/jcc.23403)
