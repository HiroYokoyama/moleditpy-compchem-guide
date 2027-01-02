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

### Ligand parameters

Parameters of a drug molecule are decided in this order.

1. Decide the protonation state and tautomer. A wrong total charge cannot be repaired in the later steps
2. Decide the charges. GAFF2 uses AM1-BCC [4] or RESP. For a flexible molecule, fit them to several conformers
3. Assign bonds, angles, torsions and Lennard-Jones values with a program
4. Check the assignment. CGenFF gives a penalty to values borrowed from similar structures [5]. Below 10 they can usually be used as they are, 10–50 calls for a check, and above 50 they should be determined again
5. Rotate the main rotatable bonds one at a time and compare with quantum chemistry. If the energies differ by 1 kcal/mol or more, refit the torsion term
6. Run a short MD of the ligand alone in water, and see whether planar rings, stereochemistry and the total charge are kept

Drugs bound covalently to the protein and molecules coordinated to a metal are often beyond automatic assignment, and the parameters around that bond are made separately.

## 4. Force fields and water

| System | Example | Matching water |
| :--- | :--- | :--- |
| Protein | ff19SB [6] | OPC |
| Protein | ff14SB | TIP3P |
| Protein, lipids | CHARMM36m | TIP3P of CHARMM |
| DNA, RNA | OL15, OL3 | As for the protein force field |
| Drugs | GAFF2, OpenFF | With AMBER protein force fields |
| Drugs | CGenFF | With CHARMM protein force fields |

A force field is fitted with a particular water model and treatment of the cutoff. Do not mix the AMBER and CHARMM families.

With a simple model of only a charge and a radius, a metal ion may have the wrong coordination number or distances. If the coordination matters, add bonded terms to the ligands or use QM/MM.

## 5. Running MD

<details markdown="1">
<summary>Example of the steps (GROMACS)</summary>

Example with GROMACS. Choose the force field from those installed.

```bash
gmx pdb2gmx -f protein.pdb -ff amber99sb-ildn -water tip3p -ignh -o p.gro
gmx editconf -f p.gro -o box.gro -bt dodecahedron -d 1.2
gmx solvate -cp box.gro -cs spc216.gro -p topol.top -o solv.gro
gmx grompp -f em.mdp -c solv.gro -p topol.top -o ions.tpr
gmx genion -s ions.tpr -p topol.top -o start.gro -neutral -conc 0.15
```

</details>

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

### Is the sampling sufficient?

Sufficient sampling cannot be proved. Look for signs that it is insufficient [7].

| Check | Sign of insufficient sampling |
| :--- | :--- |
| Compare independent runs | Their averages differ by more than their errors |
| Start from different structures, such as crystal structures with and without the ligand | Each run stays near its starting structure and the distributions do not overlap |
| Compare the first and second halves | Distributions or cluster populations differ |
| Compute the average for different lengths of the run | The value keeps moving in one direction |
| Estimate the error by [block averaging](MD_DETAILS.md#7-statistical-error) | The error does not level off as the blocks get longer |
| Count the transitions | There are from none to a few. Neither populations nor rates can be determined |

If sampling is insufficient, add independent runs before extending one. When a barrier is too high to cross, more runs do not help, and [enhanced sampling](MD_DETAILS.md#9-free-energy-along-a-coordinate) is needed.

### Example: ubiquitin

Ubiquitin (76 residues, PDB 1UBQ [8]) was placed in water with 0.15 mol/L NaCl by the steps above, and run 3 times for 50 ns with different initial velocities.

![RMSD and fluctuations of ubiquitin](../img/ubiquitin.png)

Figure 1. For the Cα atoms, (a) RMSD from the crystal structure in the 3 runs, and (b) fluctuation of each residue after 5 ns. In (b) the structures are fitted on residues 1–70; the blue line is the mean of the 3 runs and the band spans the minimum to the maximum. The dashed line is converted from the B factors of the crystal with the equation above.

- The RMSD over all residues averages 1.7 to 2.1 Å and jumps up and down. Over residues 1–70 it settles at 0.9 to 1.0 Å in all 3 runs
- The difference comes from the mobile C-terminus (residues 71–76). When the RMSD is large, first recompute it without the mobile parts
- Over residues 1–70, the mean fluctuation is 0.57 Å both in MD and from the B factors. The loop of residues 8–10 fluctuates 1.3 to 2.1 times as much in MD as in the crystal

![Motion of ubiquitin during 50 ns](../img/ubiquitin_md.gif)

Figure 2. One of the 3 runs, shown every 0.5 ns with the structures fitted on residues 1–70, drawn with [Large System Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Large%20System%20Viewer). The color runs from the N-terminus (blue) to the C-terminus (red). The red end, which swings widely, is the C-terminus, and the blue loop at the upper right is residues 8–10. The helices and sheets are those assigned in the crystal structure.

The inputs and tables of the results are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/gromacs_ubiquitin).

## 6. Docking

Docking places a drug in the pocket and varies its orientation and shape to find poses with a good score. AutoDock Vina [9] is one of the programs. A molecule takes seconds to minutes, so many candidates can be screened.

- Good at: proposing binding poses, reducing a large library to a few candidates
- Poor at: ranking binding strength. The score treats protein motion, water and entropy only roughly
- The protein is kept almost rigid. Use a structure with a bound drug, or try several structures from MD

First check that the program reproduces the pose of a drug in the PDB. An RMSD within 2 Å usually counts as success. Then test with MD whether the pose persists.

When the original pose is not reproduced, review these in order.

- Tautomer, protonation and ring conformation of the ligand. Ring shapes usually do not change during docking
- Protonation of His, Asp and Glu in the pocket
- Metal ions, and water that connects the ligand and the protein. Keep water conserved in crystal structures
- Size and position of the search box, and the number of searches
- Whether the correct pose is only ranked low or is missing from all candidates. The first is a problem of the score, the second of the search or of the shape of the protein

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
| MM/PBSA, MM/GBSA [10] | Interactions at MD structures plus continuum solvation | Medium | Rough ranking of similar molecules. Do not use the absolute values |
| Relative free energy | Drug A is gradually changed into drug B | High | Differences between molecules with the same scaffold |
| Absolute free energy | The interactions of the drug are gradually removed | Higher | Molecules with different scaffolds |

Relative free energies use a thermodynamic cycle [11].

$$
\Delta\Delta G = \Delta G_{\mathrm{A \to B}}^{\mathrm{complex}} - \Delta G_{\mathrm{A \to B}}^{\mathrm{solvent}}
$$

The change from A to B, which does not happen in reality, is calculated in the protein and in water, and the difference is taken. For similar molecules the deviation from experiment is about 1 kcal/mol [12]. Errors grow when:

- A and B bind in different orientations
- The total charge changes
- The shape of the pocket or the number of waters does not interconvert within the simulation

The principle and the choice of intermediate states are in [Molecular Dynamics in Detail](MD_DETAILS.md#8-free-energy-differences).

### Checking convergence

In free-energy calculations, a small statistical error does not mean that the value is right. Check the following [13].

| Check | Sign of a problem | Remedy |
| :--- | :--- | :--- |
| Whether the energy distributions of neighboring *λ* states overlap | Some pairs overlap little | Add states between them |
| The value for different lengths of the run, taken from the start and from the end | The two do not agree | Discard the first part or extend the run |
| 3 or more independent runs | They scatter more than the error estimated from one run | Report the scatter as the error. Structures are not exchanging enough |
| A closed cycle such as A → B → C → A | The sum is far from 0 | Review the changes in that cycle |
| Orientation of the ligand, water and side chains in the pocket | They differ between states, or change during the run | Compare different starting structures. Use replica exchange |

A cycle that sums to nearly 0 does not reveal errors of the force field, nor sampling problems shared by all runs. In the end, test the procedure on molecules with measured values.

## 8. Enzyme reactions

| | QM/MM [14] | Cluster model [15] |
| :--- | :--- | :--- |
| Idea | Quantum chemistry for the reacting part, a force field for the rest | Only the active site, with a dielectric around it |
| Size | The whole system, with 50 to several hundred QM atoms | 100 to 300 atoms |
| Field and steric constraints of the surroundings | Included | Approximated by fixing atoms at the edge |
| Difficulties | Treatment of the boundary, many structures | Depends on the part cut out |

QM/MM was proposed in 1976 to study the reaction of lysozyme [16]. The energy expressions, the embedding and examples of the size of the QM region are on the page [QM/MM](QMMM.md). A calculation proceeds as follows.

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
4. A. Jakalian, D. B. Jack, C. I. Bayly, *J. Comput. Chem.* **2002**, *23*, 1623–1641. [doi:10.1002/jcc.10128](https://doi.org/10.1002/jcc.10128)
5. K. Vanommeslaeghe, E. P. Raman, A. D. MacKerell, *J. Chem. Inf. Model.* **2012**, *52*, 3155–3168. [doi:10.1021/ci3003649](https://doi.org/10.1021/ci3003649)
6. C. Tian, K. Kasavajhala, K. A. A. Belfon, L. Raguette, H. Huang, A. N. Migues, J. Bickel, Y. Wang, J. Pincay, Q. Wu, C. Simmerling, *J. Chem. Theory Comput.* **2020**, *16*, 528–552. [doi:10.1021/acs.jctc.9b00591](https://doi.org/10.1021/acs.jctc.9b00591)
7. A. Grossfield, P. N. Patrone, D. R. Roe, A. J. Schultz, D. Siderius, D. M. Zuckerman, *Living J. Comput. Mol. Sci.* **2019**, *1*, 5067. [doi:10.33011/livecoms.1.1.5067](https://doi.org/10.33011/livecoms.1.1.5067)
8. S. Vijay-Kumar, C. E. Bugg, W. J. Cook, *J. Mol. Biol.* **1987**, *194*, 531–544. [doi:10.1016/0022-2836(87)90679-6](https://doi.org/10.1016/0022-2836%2887%2990679-6)
9. O. Trott, A. J. Olson, *J. Comput. Chem.* **2010**, *31*, 455–461. [doi:10.1002/jcc.21334](https://doi.org/10.1002/jcc.21334)
10. S. Genheden, U. Ryde, *Expert Opin. Drug Discov.* **2015**, *10*, 449–461. [doi:10.1517/17460441.2015.1032936](https://doi.org/10.1517/17460441.2015.1032936)
11. A. S. J. S. Mey, B. K. Allen, H. E. Bruce Macdonald, J. D. Chodera, et al., *Living J. Comput. Mol. Sci.* **2020**, *2*, 18378. [doi:10.33011/livecoms.2.1.18378](https://doi.org/10.33011/livecoms.2.1.18378)
12. L. Wang, Y. Wu, Y. Deng, B. Kim, et al., *J. Am. Chem. Soc.* **2015**, *137*, 2695–2703. [doi:10.1021/ja512751q](https://doi.org/10.1021/ja512751q)
13. P. V. Klimovich, M. R. Shirts, D. L. Mobley, *J. Comput.-Aided Mol. Des.* **2015**, *29*, 397–411. [doi:10.1007/s10822-015-9840-9](https://doi.org/10.1007/s10822-015-9840-9)
14. H. M. Senn, W. Thiel, *Angew. Chem. Int. Ed.* **2009**, *48*, 1198–1229. [doi:10.1002/anie.200802019](https://doi.org/10.1002/anie.200802019)
15. P. E. M. Siegbahn, F. Himo, *WIREs Comput. Mol. Sci.* **2011**, *1*, 323–336. [doi:10.1002/wcms.13](https://doi.org/10.1002/wcms.13)
16. A. Warshel, M. Levitt, *J. Mol. Biol.* **1976**, *103*, 227–249. [doi:10.1016/0022-2836(76)90311-9](https://doi.org/10.1016/0022-2836%2876%2990311-9)
