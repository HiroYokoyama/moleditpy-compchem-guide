# Machine-Learning Potentials (MLIP)

[日本語](ML_POTENTIALS_JP.md) · [Home](../index.md)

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
- [9. Plugins for MoleditPy](#9-plugins-for-moleditpy)
- [References](#references)

## 1. What they do

A function is trained that returns the energy from the elements and positions of the atoms. The electrons are not solved for. In most models the total energy is a sum of contributions of the atoms [1]:

$$
E = \sum_i E_i(\mathcal{N}_i), \qquad \mathbf{F}_A = -\frac{\partial E}{\partial \mathbf{R}_A}
$$

𝒩 is the set of atoms within a certain distance (about 5 to 6 Å) of atom *i*. As each atom sees only its neighborhood, the cost is proportional to the number of atoms, and a model trained on small systems can be used for large ones. If the forces are derivatives of the energy, MD conserves the energy.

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

## 3. Training

The errors of energies and forces are reduced together, with weights:

$$
\mathcal{L} = w_E \sum_s \left( \frac{E_s - E_s^{\mathrm{ref}}}{N_s} \right)^2 + w_F \sum_s \frac{1}{3N_s} \sum_A \left| \mathbf{F}_A - \mathbf{F}_A^{\mathrm{ref}} \right|^2
$$

One structure of *N* atoms gives 1 energy but 3*N* force components. Forces carry much more information and are essential for training.

A model cannot be more accurate than its reference data. Trained on PBE, it also learns the errors of PBE. Use the same settings for all reference calculations.

### Active learning

The structures that will be needed cannot all be prepared in advance. Repeat these steps:

1. Train on a few structures
2. Run MD with the model under the conditions of interest
3. Pick uncertain structures, for example where several models disagree
4. Calculate them with DFT, add them to the data and train again

## 4. General-purpose models

Models trained on a wide range of elements and structures are available and can be used without training.

| Systems | Examples | Watch out for |
| :--- | :--- | :--- |
| Organic molecules | AIMNet2 [4], ANI | Limited set of elements |
| Wide range of molecules, metal complexes | Models trained on OMol25 | Charge and spin must be given |
| Inorganic crystals | MACE-MP, CHGNet | The reference is mostly PBE (+*U*) |

If a model does not fit your purpose, it can be trained further on a small amount of DFT data (fine-tuning).

![Paclitaxel](../img/paclitaxel.png)

Figure 1. Paclitaxel (C₄₇H₅₁NO₁₄, 113 atoms). Optimizing it with DFT takes long, but a general-purpose model for organic molecules does it quickly. Drawn in MoleditPy.

## 5. Checking a model

The mean error on test data is not enough. If the test data resemble the training data, the error looks small.

- Compare the properties you need with reference calculations: barriers, frequencies, *g*(*r*), lattice constants
- Run MD in NVE and check that the energy does not drift
- Run for a long time at a higher temperature and look for overlapping atoms and bonds that break for no reason
- Take some structures from the MD and recalculate them with DFT

The last check is easy and effective, because it tests structures that really occur in your calculation.

## 6. Limits

| Limit | Reason | Remedy |
| :--- | :--- | :--- |
| Sudden errors outside the training range | No physical formula, no guarantee for extrapolation | Monitor the uncertainty, add training data |
| Distant electrostatic forces are missing | Only nearby atoms are seen | Models that predict charges and add an electrostatic term |
| Charge and spin states are not distinguished | Only elements and coordinates are given | Models that take charge and spin as input |
| Reactions may fail | No transition states in the training data | Add structures along reaction paths |
| No orbitals or spectra | The electrons are not solved for | Run DFT on the structures obtained |

Wrong results also come out as smooth and plausible numbers. That a run has finished is no proof that it is right.

## 7. Δ-learning

Only the difference between a cheap and an expensive method is learned:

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

A review [6] gives the whole picture.

## 9. Plugins for MoleditPy

| Purpose | Plugins |
| :--- | :--- |
| Organic molecules | [AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator) |
| Molecules including metal complexes | [OrbMol Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OrbMol%20Calculator) |
| Confirmation with DFT | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator), [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro) |

## References

1. J. Behler, M. Parrinello, *Phys. Rev. Lett.* **2007**, *98*, 146401. [doi:10.1103/PhysRevLett.98.146401](https://doi.org/10.1103/PhysRevLett.98.146401)
2. A. P. Bartók, M. C. Payne, R. Kondor, G. Csányi, *Phys. Rev. Lett.* **2010**, *104*, 136403. [doi:10.1103/PhysRevLett.104.136403](https://doi.org/10.1103/PhysRevLett.104.136403)
3. A. P. Bartók, R. Kondor, G. Csányi, *Phys. Rev. B* **2013**, *87*, 184115. [doi:10.1103/PhysRevB.87.184115](https://doi.org/10.1103/PhysRevB.87.184115)
4. D. M. Anstine, R. Zubatyuk, O. Isayev, *Chem. Sci.* **2025**, *16*, 10228–10244. [doi:10.1039/D4SC08572H](https://doi.org/10.1039/D4SC08572H)
5. S. Batzner, A. Musaelian, L. Sun, M. Geiger, J. P. Mailoa, M. Kornbluth, N. Molinari, T. E. Smidt, B. Kozinsky, *Nat. Commun.* **2022**, *13*, 2453. [doi:10.1038/s41467-022-29939-5](https://doi.org/10.1038/s41467-022-29939-5)
6. O. T. Unke, S. Chmiela, H. E. Sauceda, M. Gastegger, I. Poltavsky, K. T. Schütt, A. Tkatchenko, K.-R. Müller, *Chem. Rev.* **2021**, *121*, 10142–10186. [doi:10.1021/acs.chemrev.0c01111](https://doi.org/10.1021/acs.chemrev.0c01111)
