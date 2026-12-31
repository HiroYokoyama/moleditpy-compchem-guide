# Machine-Learning Potentials (MLIP)

[日本語](ML_POTENTIALS_JP.md) · [Home](../index.html)

These potentials learn energies and forces from DFT or similar calculations and come close to the accuracy of DFT at a speed nearer to that of a force field. This page explains how they work and how to check where they can be used.

## Contents

- [1. What they do](#1-what-they-do)
- [2. Symmetries to respect](#2-symmetries-to-respect)
- [3. Training](#3-training)
- [4. General-purpose models](#4-general-purpose-models)
- [5. Checking a model](#5-checking-a-model)
- [6. Limits](#6-limits)
- [7. Δ-learning](#7-δ-learning)
- [8. When to use them](#8-when-to-use-them)
- [References](#references)

## 1. What they do

A function is trained that returns the energy from the elements and positions of the atoms. The electrons are not solved for. In most models the total energy is a sum of contributions of the atoms [1]:

$$
E = \sum_i E_i(\mathcal{N}_i), \qquad \mathbf{F}_A = -\frac{\partial E}{\partial \mathbf{R}_A}
$$

𝒩 is the set of atoms within a certain distance (about 5 to 6 Å) of atom *i*. In models with message passing, some information from farther away arrives through the neighbors. As each atom sees only its neighborhood, the cost is proportional to the number of atoms, and a model trained on small systems can be used for large ones. If the forces are derivatives of the energy, MD conserves the energy.

The role of the cutoff is explained in [Machine-Learning Potentials in Detail](ML_DETAILS.md#1-atomic-energies-and-the-cutoff).

## 2. Symmetries to respect

| Operation | Energy | Forces |
| :--- | :--- | :--- |
| Shift the whole system | Unchanged | Unchanged |
| Rotate the whole system | Unchanged | Rotate with it |
| Exchange atoms of the same element | Unchanged | Exchanged with them |

A neural network fed with plain coordinates does not respect them. The way in which symmetry is built in separates the generations of models.

| Type | Idea | Examples |
| :--- | :--- | :--- |
| Descriptors | Turn the environment into numbers that do not change on rotation | Behler–Parrinello [1], GAP [2] (SOAP [3]) |
| Message passing | Atoms exchange information and learn features of their surroundings | SchNet, AIMNet2 [4] |
| Equivariant models | Features with a direction rotate with the molecule | NequIP [5], MACE |

Equivariant models tend to be accurate with little data, but each step is slower.

Descriptors and [equivariant features](ML_DETAILS.md#4-message-passing-and-equivariance) are explained with formulas in [Machine-Learning Potentials in Detail](ML_DETAILS.md#2-describing-the-surroundings).

## 3. Training

The errors of energies and forces are reduced together, with weights:

$$
\mathcal{L} = w_E \sum_s \left( \frac{E_s - E_s^{\mathrm{ref}}}{N_s} \right)^2 + w_F \sum_s \frac{1}{3N_s} \sum_A \left| \mathbf{F}_A - \mathbf{F}_A^{\mathrm{ref}} \right|^2
$$

One structure of *N* atoms gives 1 energy but 3*N* force components. Forces carry much more information and are essential for training.

A model cannot be more accurate than its reference data. Trained on PBE, it also learns the errors of PBE. Use the same settings for all reference calculations.

Calculated learning curves are in [Machine-Learning Potentials in Detail](ML_DETAILS.md#7-training).

### Active learning

The structures that will be needed cannot all be prepared in advance. Repeat these steps:

1. Train on a few structures
2. Run MD with the model under the conditions of interest
3. Pick uncertain structures, for example where several models disagree
4. Calculate them with DFT, add them to the data and train again

An example of the disagreement between models is in [Machine-Learning Potentials in Detail](ML_DETAILS.md#8-uncertainty-and-active-learning).

## 4. General-purpose models

For how to run them, see [Using Machine-Learning Potentials](INPUT_MLIP.md).

Models trained on a wide range of elements and structures are available and can be used without training.

| Systems | Examples | Watch out for |
| :--- | :--- | :--- |
| Organic molecules | AIMNet2 [4], MACE-OFF23, ANI | Limited set of elements |
| Wide range of molecules, metal complexes | Models trained on OMol25, such as UMA and OrbMol | Charge and spin must be given |
| Inorganic crystals | MACE-MP, CHGNet | The reference is mostly PBE (+*U*) |

If a model does not fit your purpose, it can be trained further on a small amount of DFT data (fine-tuning).

![Paclitaxel](../img/paclitaxel.png)

Figure 1. Paclitaxel (C₄₇H₅₁NO₁₄, 113 atoms). Optimizing it with DFT takes long, but a general-purpose model for organic molecules does it quickly.

Fine-tuning and its risks are covered in [Machine-Learning Potentials in Detail](ML_DETAILS.md#10-fine-tuning-and-forgetting).

## 5. Checking a model

The mean error on test data is not enough. If the test data resemble the training data, the error looks small.

- Compare the properties you need with reference calculations: barriers, frequencies, *g*(*r*), lattice constants
- Run MD in NVE and check that the energy does not drift
- Run for a long time at a higher temperature and look for overlapping atoms and bonds that break for no reason
- Take some structures from the MD and recalculate them with DFT

The last check is easy and effective, because it tests structures that really occur in your calculation.

What each test shows is listed in [Machine-Learning Potentials in Detail](ML_DETAILS.md#9-what-the-error-does-not-show).

## 6. Limits

### Systems the model has not seen

The greatest weakness is predicting systems that are absent from the training data. DFT solves the same equations for an unusual molecule as for any other. A machine-learning potential interpolates between the examples it has learned, and without similar examples its prediction has no basis. A larger number of atoms alone matters little. These cases are at a disadvantage:

- Elements, oxidation states, charges or spin states absent from the data
- Types of bonds or functional groups absent from the data
- Structures far from equilibrium: transition states, half-broken bonds, high temperature and pressure
- Other surroundings: a model trained only on crystals, used for surfaces or defects

The last two have been observed. Three general-purpose models trained mostly on structures near equilibrium (M3GNet, CHGNet, MACE-MP-0) systematically underestimated energies and forces for surfaces, defects, ion migration barriers, phonons and others [6]. Further training on a small amount of data reduced this error greatly.

Before use, look up which elements and kinds of structures are in the training data. If nothing resembles your system, compare a few structures with DFT; if they disagree, train the model further or use DFT.

### Other limits

| Limit | Reason | Remedy |
| :--- | :--- | :--- |
| Sudden errors outside the training range | No physical formula, no guarantee for extrapolation | Monitor the uncertainty, add training data |
| Distant electrostatic forces are missing | Only nearby atoms are seen | Models that predict charges and add an electrostatic term, such as AIMNet2 |
| Charge and spin states are not distinguished | Only elements and coordinates are given | Models that take charge and spin as input |
| Reactions may fail | No transition states in the training data | Add structures along reaction paths |
| No orbitals or spectra | The electrons are not solved for | Run DFT on the structures obtained |

Wrong results also come out as smooth and plausible numbers. That a run has finished is no proof that it is right.

An example of the missing long range is in [Machine-Learning Potentials in Detail](ML_DETAILS.md#6-long-range-charge-and-spin).

## 7. Δ-learning

Only the difference between a cheap and an expensive method is learned [7]:

$$
E \approx E_{\mathrm{low}} + \Delta E_{\mathrm{ML}}
$$

The difference is smoother than the energy itself, so less data is needed. This can bring GFN2-xTB close to DFT, or DFT close to CCSD(T). The cheap calculation is needed every time and sets the speed.

## 8. When to use them

| Situation | Decision |
| :--- | :--- |
| Reaction energies of a few molecules | DFT is enough |
| Thousands of conformers or candidates | A general-purpose model helps; confirm the best ones with DFT |
| MD of ns with reactions | A model trained on your own system |
| MD of µs of a protein in water | A classical force field is faster |
| Unusual elements or oxidation states | Check the training data; if they are missing, use DFT |

A review [8] gives the whole picture.

## References

1. J. Behler, M. Parrinello, *Phys. Rev. Lett.* **2007**, *98*, 146401. [doi:10.1103/PhysRevLett.98.146401](https://doi.org/10.1103/PhysRevLett.98.146401)
2. A. P. Bartók, M. C. Payne, R. Kondor, G. Csányi, *Phys. Rev. Lett.* **2010**, *104*, 136403. [doi:10.1103/PhysRevLett.104.136403](https://doi.org/10.1103/PhysRevLett.104.136403)
3. A. P. Bartók, R. Kondor, G. Csányi, *Phys. Rev. B* **2013**, *87*, 184115. [doi:10.1103/PhysRevB.87.184115](https://doi.org/10.1103/PhysRevB.87.184115)
4. D. M. Anstine, R. Zubatyuk, O. Isayev, *Chem. Sci.* **2025**, *16*, 10228–10244. [doi:10.1039/D4SC08572H](https://doi.org/10.1039/D4SC08572H)
5. S. Batzner, A. Musaelian, L. Sun, M. Geiger, J. P. Mailoa, M. Kornbluth, N. Molinari, T. E. Smidt, B. Kozinsky, *Nat. Commun.* **2022**, *13*, 2453. [doi:10.1038/s41467-022-29939-5](https://doi.org/10.1038/s41467-022-29939-5)
6. B. Deng, Y. Choi, P. Zhong, J. Riebesell, S. Anand, Z. Li, K. Jun, K. A. Persson, G. Ceder, *npj Comput. Mater.* **2025**, *11*, 9. [doi:10.1038/s41524-024-01500-6](https://doi.org/10.1038/s41524-024-01500-6)
7. R. Ramakrishnan, P. O. Dral, M. Rupp, O. A. von Lilienfeld, *J. Chem. Theory Comput.* **2015**, *11*, 2087–2096. [doi:10.1021/acs.jctc.5b00099](https://doi.org/10.1021/acs.jctc.5b00099)
8. O. T. Unke, S. Chmiela, H. E. Sauceda, M. Gastegger, I. Poltavsky, K. T. Schütt, A. Tkatchenko, K.-R. Müller, *Chem. Rev.* **2021**, *121*, 10142–10186. [doi:10.1021/acs.chemrev.0c01111](https://doi.org/10.1021/acs.chemrev.0c01111)
