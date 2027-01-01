# Calculations of Biomolecules

[日本語](BIOMOLECULES_JP.md) · [Home](../index.html)

This page covers calculations of proteins, with notes on nucleic acids and membranes: preparing a structure, its motion, the binding of drugs, and enzyme reactions. The principles of MD are in [Molecular Dynamics and Statistical Mechanics](MOLECULAR_DYNAMICS.md), and the input files in [Using GROMACS, LAMMPS and OpenMM](INPUT_MD.md).

## Contents

- [1. What to study](#1-what-to-study)
- [2. Obtaining a structure](#2-obtaining-a-structure)
- [3. Preparing the structure](#3-preparing-the-structure)
- [4. Force fields and water](#4-force-fields-and-water)
- [5. Running MD](#5-running-md)
- [6. Docking](#6-docking)
- [7. Binding strength](#7-binding-strength)
- [8. Enzyme reactions](#8-enzyme-reactions)
- [9. Nucleic acids, membranes and disordered proteins](#9-nucleic-acids-membranes-and-disordered-proteins)
- [10. What to check](#10-what-to-check)
- [References](#references)

## 1. What to study

| Question | Method | Range |
| :--- | :--- | :--- |
| Structure of a protein | Experimental structure, prediction with AlphaFold and others | One representative structure |
| Fluctuations, motion of side chains and loops | Classical MD | ns to µs |
| Folding, large conformational changes | Long MD, [enhanced sampling](MOLECULAR_DYNAMICS.md#7-free-energies-and-rare-events), coarse-grained MD | µs to ms |
| Where and how a drug binds | Docking, then MD | Up to millions of candidates |
| Binding strength | Free energy calculations | Differences between similar molecules |
| Mechanism and barrier of an enzyme reaction | QM/MM, cluster model of the active site | About 100 reacting atoms with quantum chemistry |

With classical force fields, bonds do not break and charges do not move. Reactions need quantum chemistry as well.

## 2. Obtaining a structure

Experimental structures are in the [Protein Data Bank (PDB)](https://www.rcsb.org/) [1]. Check the following when choosing one.

| Item | Guideline |
| :--- | :--- |
| Resolution | At 2 Å or better by X-ray, even side chains are mostly well defined. Above 3 Å they are uncertain |
| Missing parts | Flexible loops and termini often have no coordinates |
| Mutations and additions | Mutations or tags introduced for crystallization |
| Bound molecules | The pocket has a different shape with and without a drug |
| Assembly | The unit in the crystal is not always the form that works in solution, such as a dimer |

Without an experimental structure, use a prediction from AlphaFold [2] or similar programs. Do not treat regions with a confidence pLDDT below 70 as a structure. The relative orientation of separate domains has its own measure (PAE). The first versions of AlphaFold give structures without drugs or ions.

## 3. Preparing the structure

PDB coordinates cannot be used as they are. Work through these steps in order.

1. Keep only the chains and molecules needed. Retain metals in the active site and conserved crystal waters
2. Add missing residues and atoms. For long missing loops, use a predicted structure
3. Decide the protonation states
4. Specify disulfide bonds and the form of the termini
5. Decide the hydrogens and charge of the ligand and assign force field parameters
6. Place everything in a box of water and neutralize with ions. For physiological conditions add about 0.15 mol/L of salt

### Protonation states

Hydrogens are usually not visible in X-ray structures. The p*K*<sub>a</sub> of Asp, Glu, His, Lys and Cys depends on the surroundings and is estimated with programs such as PROPKA [3]. His can carry its hydrogen on N<sub>δ</sub>, on N<sub>ε</sub>, or on both with a positive charge. Decide from its hydrogen-bonding partners. A mistake in the active site spoils both binding and reactions.

Protonation states do not change during classical MD. If a change matters, simulate the states separately or use constant-pH MD.

## 4. Force fields and water

| System | Example | Matching water |
| :--- | :--- | :--- |
| Protein | ff19SB [4] | OPC |
| Protein | ff14SB | TIP3P |
| Protein, lipids | CHARMM36m | TIP3P of CHARMM |
| DNA, RNA | OL15, OL3 | As for the protein force field |
| Drugs | GAFF2, OpenFF | With AMBER protein force fields |
| Drugs | CGenFF | With CHARMM protein force fields |

A force field is fitted with a particular water model and treatment of the cutoff. Do not mix the AMBER and CHARMM families.

With a simple model of only a charge and a radius, a metal ion may have the wrong coordination number or distances. If the coordination matters, add bonded terms to the ligands or use QM/MM.

## 5. Running MD

Example with GROMACS. Choose the force field from those installed.

```bash
gmx pdb2gmx -f protein.pdb -ff amber99sb-ildn -water tip3p -ignh -o p.gro
gmx editconf -f p.gro -o box.gro -bt dodecahedron -d 1.2
gmx solvate -cp box.gro -cs spc216.gro -p topol.top -o solv.gro
gmx grompp -f em.mdp -c solv.gro -p topol.top -o ions.tpr
gmx genion -s ions.tpr -p topol.top -o start.gro -neutral -conc 0.15
```

Then run the following steps.

1. Minimize the energy
2. Heat to 300 K with the heavy atoms of the protein restrained (NVT, 0.1 to 0.5 ns)
3. Bring the system to 1 bar with the restraints on, so that the density settles (NPT, 0.5 to 1 ns)
4. Release the restraints and run the production
5. Repeat at least 3 times with different initial velocities

### Reading the results

| Quantity | Shows | Watch out for |
| :--- | :--- | :--- |
| RMSD | Deviation from the initial structure | A plateau does not prove equilibrium |
| RMSF | Fluctuation of each residue | Depends on the atoms used for the fit |
| Radius of gyration | Overall size | |
| Hydrogen bonds, contacts | Whether interactions persist | Use the same distance and angle criteria |
| Principal components, clustering | Main motions and representative structures | Depends on the length of the run |

Fluctuations can be compared with the B factors of the crystal.

$$
B = \frac{8\pi^2}{3}\langle u^2 \rangle
$$

Here ⟨*u*²⟩ is the mean square displacement of an atom from its average position, the square of the RMSF. B factors also include disorder in the crystal and contacts with neighboring molecules.

Several independent runs show the spread better than one long run. The frequency of a change seen only once cannot be determined.

Programs for viewing structures and trajectories are compared on the [software page](SOFTWARE.md#7-building-viewing-analyzing).

### Example: ubiquitin

Ubiquitin (76 residues, PDB 1UBQ [5]) was placed in water with 0.15 mol/L NaCl by the steps above, and run 3 times for 50 ns with different initial velocities.

![RMSD and fluctuations of ubiquitin](../img/ubiquitin.png)

Figure 1. For the Cα atoms, (a) RMSD from the crystal structure in the 3 runs, and (b) fluctuation of each residue after 5 ns. In (b) the structures are fitted on residues 1–70; the blue line is the mean of the 3 runs and the band spans the minimum to the maximum. The dashed line is converted from the B factors of the crystal with the equation above.

- The RMSD over all residues averages 1.7 to 2.1 Å and jumps up and down. Over residues 1–70 it settles at 0.9 to 1.0 Å in all 3 runs
- The difference comes from the mobile C-terminus (residues 71–76). When the RMSD is large, first recompute it without the mobile parts
- The mean fluctuation is 0.57 Å both in MD and from the B factors. The loop of residues 8–10 fluctuates 1.3 to 2.1 times as much in MD as in the crystal

![Motion of ubiquitin during 50 ns](../img/ubiquitin_md.gif)

Figure 2. One of the 3 runs, shown every 0.5 ns with the structures fitted on residues 1–70, drawn with [Large System Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Large%20System%20Viewer). The color runs from the N-terminus (blue) to the C-terminus (red). The red end, which swings widely, is the C-terminus, and the blue loop at the upper right is residues 8–10. The helices and sheets are those assigned in the crystal structure.

The inputs and tables of the results are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/gromacs_ubiquitin).

## 6. Docking

Docking places a drug in the pocket and varies its orientation and shape to find poses with a good score. AutoDock Vina [6] is one of the programs. A molecule takes seconds to minutes, so many candidates can be screened.

- Good at: proposing binding poses, reducing a large library to a few candidates
- Poor at: ranking binding strength. The score treats protein motion, water and entropy only roughly
- The protein is kept almost rigid. Use a structure with a bound drug, or try several structures from MD

First check that the program reproduces the pose of a drug in the PDB. An RMSD within 2 Å usually counts as success. Then test with MD whether the pose persists.

## 7. Binding strength

The standard free energy of binding follows from the dissociation constant *K*<sub>d</sub>, where *c*° is 1 mol/L.

$$
\Delta G^\circ = RT \ln \frac{K_{\mathrm{d}}}{c^\circ}
$$

| *K*<sub>d</sub> | Δ*G*° (298 K, kcal/mol) |
| :--- | ---: |
| 1 mmol/L | −4.1 |
| 1 µmol/L | −8.2 |
| 1 nmol/L | −12.3 |

A factor of 10 in *K*<sub>d</sub> is 1.4 kcal/mol. An error of 1 kcal/mol changes *K*<sub>d</sub> by a factor of about 5.

| Method | What is calculated | Cost | Use |
| :--- | :--- | :--- | :--- |
| Docking score | One pose | Low | Selecting candidates |
| MM/PBSA, MM/GBSA [7] | Interactions at MD structures plus continuum solvation | Medium | Rough ranking of similar molecules. Do not use the absolute values |
| Relative free energy | Drug A is gradually changed into drug B | High | Differences between molecules with the same scaffold |
| Absolute free energy | The interactions of the drug are gradually removed | Higher | Molecules with different scaffolds |

Relative free energies use a thermodynamic cycle [8].

$$
\Delta\Delta G = \Delta G_{\mathrm{A \to B}}^{\mathrm{complex}} - \Delta G_{\mathrm{A \to B}}^{\mathrm{solvent}}
$$

The change from A to B, which does not happen in reality, is calculated in the protein and in water, and the difference is taken. For similar molecules the deviation from experiment is about 1 kcal/mol [9]. Errors grow when:

- A and B bind in different orientations
- The total charge changes
- The shape of the pocket or the number of waters does not interconvert within the simulation

The principle and the choice of intermediate states are in [Molecular Dynamics in Detail](MD_DETAILS.md#8-free-energy-differences).

## 8. Enzyme reactions

| | QM/MM [10] | Cluster model [11] |
| :--- | :--- | :--- |
| Idea | Quantum chemistry for the reacting part, a force field for the rest | Only the active site, with a dielectric around it |
| Size | The whole system, with 50 to several hundred QM atoms | 100 to 300 atoms |
| Field and steric constraints of the surroundings | Included | Approximated by fixing atoms at the edge |
| Difficulties | Treatment of the boundary, many structures | Depends on the part cut out |

QM/MM was proposed in 1976 to study the reaction of lysozyme [12]. The energy expressions, the embedding and examples of the size of the QM region are on the page [QM/MM](QMMM.md). A calculation proceeds as follows.

1. Run MD with the substrate bound and select several arrangements that can react
2. Choose the QM region: the substrate, catalytic residues, metals with their ligands, and waters taking part in the reaction
3. Cut the boundary at bonds of low polarity, such as C–C single bonds
4. Find the reaction path and recalculate the energies at a higher level
5. Obtain the barrier for several arrangements and look at the spread

Free energy barriers come from QM/MM MD with umbrella sampling. To limit the cost, a light method such as GFN2-xTB or DFTB may be used and corrected with DFT.

A measured rate constant *k*<sub>cat</sub> can be converted to a barrier with [transition state theory](REACTION_DETAILS.md#4-from-free-energy-to-the-rate). At 298 K, *k*<sub>cat</sub> = 1 s⁻¹ corresponds to 17.4 kcal/mol. If the chemical step does not limit the rate, the two cannot be compared directly.

## 9. Nucleic acids, membranes and disordered proteins

- Nucleic acids: the charge is large, so the type, concentration and model of the ions matter. The coordination of Mg²⁺ hardly exchanges within ordinary MD
- Membranes: match the lipid composition, and control the pressure in the plane and perpendicular to it separately. Compare the area per lipid and the thickness with experiment. Mixing of lipids takes µs or longer
- Disordered proteins: older force fields with TIP3P often make them too compact. Use ff19SB with OPC, CHARMM36m or similar, and compare with the radius of gyration or NMR data

## 10. What to check

- Does the initial structure have overlapping atoms or wrong stereochemistry, such as D-amino acids?
- Have the protonation of the active site and the charge of the ligand been checked?
- Is the distance to the edge of the box at least 10 Å, and does the protein never touch its own image during the run?
- Are temperature, density and energy stable?
- Do independent runs lead to the same conclusion?
- Do the results agree with data not used in the calculation, such as NMR, B factors or mutants?

## References

1. H. M. Berman, J. Westbrook, Z. Feng, G. Gilliland, T. N. Bhat, H. Weissig, I. N. Shindyalov, P. E. Bourne, *Nucleic Acids Res.* **2000**, *28*, 235–242. [doi:10.1093/nar/28.1.235](https://doi.org/10.1093/nar/28.1.235)
2. J. Jumper, R. Evans, A. Pritzel, et al., *Nature* **2021**, *596*, 583–589. [doi:10.1038/s41586-021-03819-2](https://doi.org/10.1038/s41586-021-03819-2)
3. M. H. M. Olsson, C. R. Søndergaard, M. Rostkowski, J. H. Jensen, *J. Chem. Theory Comput.* **2011**, *7*, 525–537. [doi:10.1021/ct100578z](https://doi.org/10.1021/ct100578z)
4. C. Tian, K. Kasavajhala, K. A. A. Belfon, L. Raguette, H. Huang, A. N. Migues, J. Bickel, Y. Wang, J. Pincay, Q. Wu, C. Simmerling, *J. Chem. Theory Comput.* **2020**, *16*, 528–552. [doi:10.1021/acs.jctc.9b00591](https://doi.org/10.1021/acs.jctc.9b00591)
5. S. Vijay-Kumar, C. E. Bugg, W. J. Cook, *J. Mol. Biol.* **1987**, *194*, 531–544. [doi:10.1016/0022-2836(87)90679-6](https://doi.org/10.1016/0022-2836%2887%2990679-6)
6. O. Trott, A. J. Olson, *J. Comput. Chem.* **2010**, *31*, 455–461. [doi:10.1002/jcc.21334](https://doi.org/10.1002/jcc.21334)
7. S. Genheden, U. Ryde, *Expert Opin. Drug Discov.* **2015**, *10*, 449–461. [doi:10.1517/17460441.2015.1032936](https://doi.org/10.1517/17460441.2015.1032936)
8. A. S. J. S. Mey, B. K. Allen, H. E. Bruce Macdonald, J. D. Chodera, et al., *Living J. Comput. Mol. Sci.* **2020**, *2*, 18378. [doi:10.33011/livecoms.2.1.18378](https://doi.org/10.33011/livecoms.2.1.18378)
9. L. Wang, Y. Wu, Y. Deng, B. Kim, et al., *J. Am. Chem. Soc.* **2015**, *137*, 2695–2703. [doi:10.1021/ja512751q](https://doi.org/10.1021/ja512751q)
10. H. M. Senn, W. Thiel, *Angew. Chem. Int. Ed.* **2009**, *48*, 1198–1229. [doi:10.1002/anie.200802019](https://doi.org/10.1002/anie.200802019)
11. P. E. M. Siegbahn, F. Himo, *WIREs Comput. Mol. Sci.* **2011**, *1*, 323–336. [doi:10.1002/wcms.13](https://doi.org/10.1002/wcms.13)
12. A. Warshel, M. Levitt, *J. Mol. Biol.* **1976**, *103*, 227–249. [doi:10.1016/0022-2836(76)90311-9](https://doi.org/10.1016/0022-2836%2876%2990311-9)
