# Machine-Learning Potentials in Detail

[日本語](ML_DETAILS_JP.md) · [Home](../index.html)

This page explains the ideas of [Machine-Learning Potentials](ML_POTENTIALS.md) more deeply: how a model describes the surroundings of an atom, what a short range leaves out, and what decides the quality of the training. The files of the calculated examples are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/mlip_details).

## Contents

- [1. Atomic energies and the cutoff](#1-atomic-energies-and-the-cutoff)
- [2. Describing the surroundings](#2-describing-the-surroundings)
- [3. From the description to the energy](#3-from-the-description-to-the-energy)
- [4. Message passing and equivariance](#4-message-passing-and-equivariance)
- [5. Forces and energy conservation](#5-forces-and-energy-conservation)
- [6. Long range, charge and spin](#6-long-range-charge-and-spin)
- [7. Training](#7-training)
- [8. Uncertainty and active learning](#8-uncertainty-and-active-learning)
- [9. What the error does not show](#9-what-the-error-does-not-show)
- [10. Fine-tuning and forgetting](#10-fine-tuning-and-forgetting)
- [11. Speed and size](#11-speed-and-size)
- [References](#references)

## 1. Atomic energies and the cutoff

The energy is written as a sum over atoms, and each term depends only on the neighbors within a distance *r*<sub>c</sub>, the cutoff [1]. The assumption behind it is that distant atoms hardly affect the energy of a bond. It holds well for covalent bonds and metals, and badly for charges (section 6).

The single terms *E*<sub>*i*</sub> are not observable. Training uses only the total energy and the forces, so energy can be moved from one atom to its neighbor without changing the result.

When an atom crosses the cutoff during MD, the energy must not jump. Each neighbor is therefore multiplied by a function that goes smoothly to 0, for example

$$
f_{\mathrm{c}}(r) = \frac{1}{2}\left[\cos\left(\frac{\pi r}{r_{\mathrm{c}}}\right)+1\right] \quad (r\le r_{\mathrm{c}}), \qquad f_{\mathrm{c}}(r) = 0 \quad (r>r_{\mathrm{c}})
$$

Its first derivative is also 0 at the cutoff, so the forces are continuous. Phonons and free energies need smooth second derivatives as well, for which polynomials with more vanishing derivatives are used.

The number of neighbors grows with the cube of the cutoff. In water, with 0.10 atoms per Å³, there are about 50 within 5 Å and 90 within 6 Å.

## 2. Describing the surroundings

Shifting, rotating and exchanging equal atoms must not change the energy. In descriptor models, the surroundings are first turned into numbers that already have this property.

### Symmetry functions

The radial functions of Behler count the neighbors near a distance *r*<sub>s</sub> [2]:

$$
G_i = \sum_j e^{-\eta\,(r_{ij}-r_{\mathrm{s}})^2} f_{\mathrm{c}}(r_{ij})
$$

Functions with several *η* and *r*<sub>s</sub> together describe how the distances are distributed. Similar functions of the angle between 2 neighbors are added. There is one set for each element or pair of elements, so the number grows quickly with the number of elements.

### SOAP

In SOAP [3], each neighbor is replaced by a Gaussian, and the resulting density around atom *i* is expanded in radial functions and spherical harmonics:

$$
\rho_i(\mathbf{r}) = \sum_{nlm} c_{nlm}\,R_n(r)\,Y_{lm}(\hat{\mathbf{r}}), \qquad p_{nn'l} = \sum_m c_{nlm}^{*}\,c_{n'lm}
$$

The coefficients *c* change on rotation, but the sum over *m* does not. The numbers *p* contain products of 2 neighbors, that is, distances and angles.

### Body order

With the central atom, a term with *ν* neighbors has the body order *ν* + 1. Pair distances have order 2, and SOAP has order 3. Descriptors of low order are not complete: there are different structures with exactly the same distances and angles around an atom [4].

The atomic cluster expansion (ACE) reaches any order at low cost [5]. The sum over neighbors is taken first, and only then are the products formed:

$$
A_{i,v} = \sum_j \phi_v(\mathbf{r}_{ij}), \qquad E_i = \sum_{v} c_v A_{i,v} + \sum_{v_1 v_2} c_{v_1 v_2} A_{i,v_1} A_{i,v_2} + \cdots
$$

*φ*<sub>*v*</sub> is a radial function times a spherical harmonic, and only the combinations that do not change on rotation are kept. The cost of *A* grows in proportion to the number of neighbors, whatever the order.

## 3. From the description to the energy

| | Kernel method | Neural network |
| :--- | :--- | :--- |
| Form | Weighted sum of similarities to the training structures | Many layers of a simple nonlinear function |
| Training | A linear equation with one solution | Step-by-step minimization with many possible results |
| Cost of a prediction | Grows with the number of training structures | Does not depend on it |
| Suited to | Hundreds to thousands of structures | Large data sets |

A kernel model (Gaussian process regression) [6] predicts

$$
E(x) = \sum_s \alpha_s\,k(x,x_s), \qquad \boldsymbol{\alpha} = (\mathbf{K}+\sigma^2\mathbf{I})^{-1}\,\mathbf{E}^{\mathrm{ref}}
$$

*k* measures how similar 2 structures are, **K** contains *k* for all pairs of training structures, and *σ* is the expected noise. Far from all training structures, *k* goes to 0. The prediction then returns to the average and has no meaning, but the method also gives a variance that is large there.

## 4. Message passing and equivariance

### Message passing

Instead of a fixed descriptor, each atom carries a set of numbers ***h***<sub>*i*</sub> that is learned [7]. In every layer it collects messages from its neighbors and is updated:

$$
\mathbf{m}_i = \sum_{j} M(\mathbf{h}_i,\mathbf{h}_j,\mathbf{r}_{ij})\,f_{\mathrm{c}}(r_{ij}), \qquad \mathbf{h}_i' = U(\mathbf{h}_i,\mathbf{m}_i)
$$

After *L* layers, information has come from up to *L* times the cutoff. With a cutoff of 5 Å and 2 layers this is 10 Å. It travels only from neighbor to neighbor: if no atom lies between 2 molecules, nothing passes a gap wider than the cutoff.

### Equivariant features

If the features are plain numbers, a message contains only the distance. Equivariant models [8] also use features with a direction. They are sorted by *l*, like atomic orbitals: *l* = 0 is a number, *l* = 1 a vector. When the molecule turns, they turn with it. Two features are multiplied so that this property is kept (tensor product), with the Clebsch–Gordan coefficients *C* known from angular momentum:

$$
(\mathbf{u}\otimes\mathbf{v})_{LM} = \sum_{m_1 m_2} C^{LM}_{l_1 m_1\,l_2 m_2}\,u_{l_1 m_1}\,v_{l_2 m_2}
$$

For 2 vectors, *L* = 0 is the scalar product and *L* = 1 the vector product. The energy is read from the features with *L* = 0. These products take much of the computing time.

MACE combines this with the products of ACE. Its messages contain up to 4 bodies, and 2 layers are enough [9].

## 5. Forces and energy conservation

If the force is the derivative of the energy, the work along a closed path is 0, and MD without a thermostat conserves the energy. Some models predict the forces directly, without the derivative. This is faster, but such forces are not the gradient of any energy:

$$
\oint \mathbf{F}\cdot d\mathbf{R} \neq 0
$$

Bigi and coworkers found poorly defined convergence in geometry optimization and instabilities in several kinds of MD with direct forces [10]. A thermostat hides the drift of the energy but does not remove its cause. Direct forces are useful for fast pretraining, followed by training with derivatives.

Derivatives alone are not enough. The energy must also be smooth. Low errors on test data correlate better with phonons and other properties if the model passes a test of energy conservation in MD [11].

## 6. Long range, charge and spin

### What the cutoff leaves out

The interaction of 2 water molecules decays with the third power of the distance. A model with a cutoff loses it completely at some point.

![Interaction of two water molecules](../img/ml_water_dimer.png)

Figure 1. Interaction energy of 2 water molecules whose geometry is kept fixed. The dotted lines show where the closest atoms of the 2 molecules pass the cutoff of 4.5 Å (small) and 5 Å (medium).

| O···O (Å) | DFT | MACE-OFF23 small | MACE-OFF23 medium | MACE-POLAR-1-M |
| ---: | ---: | ---: | ---: | ---: |
| 2.9 | −4.33 | −4.50 | −4.39 | −4.37 |
| 4.0 | −1.90 | −1.92 | −1.87 | −1.92 |
| 5.0 | −0.82 | −0.48 | −0.71 | −0.82 |
| 6.0 | −0.42 | 0.00 | 0.00 | −0.41 |
| 8.0 | −0.16 | 0.00 | 0.00 | −0.17 |

The energies are in kcal/mol. DFT is *ω*B97M-D3(BJ)/def2-TZVPPD, the method on which MACE-OFF23 was trained [12]. MACE-POLAR-1 has a term for long-range electrostatics [13] and was trained on a similar functional, *ω*B97M-V.

Near the minimum all models agree with DFT. MACE-OFF23 then falls to exactly 0: at 6 Å, no atom of one molecule sees the other. MACE-POLAR-1 stays within 0.02 kcal/mol of DFT from 4 to 8 Å. In a liquid, the missing parts from all sides cancel to a large extent. This is why short-range models can describe liquids well. Ions, interfaces and separated molecules are harder.

### Adding electrostatics

The charges of the atoms are predicted, and their Coulomb energy is added. If each charge is predicted from the near surroundings only, the total charge can come out wrong, and charge cannot move over a long distance. In charge equilibration, the charges *q*<sub>*i*</sub> minimize an energy of the whole system (atomic units) [14]:

$$
E(\{q\}) = \sum_i \left(\chi_i q_i + \frac{1}{2}J_i q_i^2\right) + \sum_{i<j}\frac{q_i q_j}{r_{ij}}, \qquad \sum_i q_i = Q
$$

The electronegativity *χ*<sub>*i*</sub> is learned from the surroundings of the atom, *J*<sub>*i*</sub> is its hardness and *Q* the total charge. At short distance the Coulomb term is damped. Dispersion is often added with a formula such as D3. AIMNet2 contains both terms [15].

### Total charge and spin

Elements and positions do not tell a radical from an anion with the same structure. Two states with different energies then have the same input, and the model learns something in between. Models for such systems take the total charge and the spin as input. The numbers have to be given correctly, as in a DFT calculation.

## 7. Training

### Weights and reference energies

[The error to be minimized](ML_POTENTIALS.md#3-training) contains energies, forces and, for crystals, the stress. Their units differ, so the weights decide what is learned first. Many schemes begin with a large weight on the forces and raise the weight of the energy at the end.

A total energy consists mostly of the energies of the inner electrons. The energies of the atoms are subtracted before training:

$$
E^{\mathrm{train}} = E^{\mathrm{ref}} - \sum_i E_0(Z_i)
$$

If *E*<sub>0</sub> is the DFT energy of the isolated atom, the energy of separated atoms is right by construction. A value fitted to the average of the data gives smaller numbers, but no such guarantee.

### Learning curves

The error on test data usually falls as a power of the number *N* of training structures [16]:

$$
\mathrm{error} \approx a\,N^{-b}
$$

On logarithmic axes this is a straight line, which shows how much more data a smaller error needs. If the curve becomes flat, more data of the same kind do not help: the model is too simple, or the reference data contain noise.

![Learning curves for ethanol](../img/ml_learning_curve.png)

Figure 2. Error of a kernel model for ethanol at 500 K against the number of training structures (PBE/def2-SVP, 100 test structures from separate runs). The structures come from MD with GFN2-xTB, their energies and forces from DFT.

| Trained on | Error of the energy with 25 structures | with 100 | with 400 |
| :--- | ---: | ---: | ---: |
| Energies only | 3.51 | 3.60 | 2.11 |
| Energies and forces | 2.28 | 0.90 | 0.31 |
| Energies and forces, with exchange of equal H atoms | 1.65 | 0.34 | 0.10 |

The errors are root-mean-square values in kcal/mol. The test energies themselves spread by 3.2 kcal/mol. The kernel compares the distances between the atoms.

A structure of ethanol gives 1 energy and 27 components of the force. With the forces, 25 structures are about as good as 400 energies alone. The third model also knows that the H atoms within CH₃ and within CH₂ can be exchanged [17], and its error at 400 structures is a third of that of the second. Exchange is one of the [symmetries](ML_POTENTIALS.md#2-symmetries-to-respect) that descriptors and message passing contain from the start. The gain from forces has been studied in detail [18].

### Test data that are too similar

Structures that follow each other in an MD run are almost the same. If a run is divided at random, every test structure has a close neighbor in the training data, and the error looks too small.

For the third model trained on 150 structures from 1 ps of MD, the error is 0.09 kcal/mol for other structures of the same run and 0.59 kcal/mol for those of separate runs. Use separate runs for the test, or, for a general model, molecules that do not occur in the training data at all.

## 8. Uncertainty and active learning

### Committees

Several models are trained with different starting values or different parts of the data. The spread of their predictions serves as a measure of the uncertainty [19]:

$$
\sigma_E^2 = \frac{1}{M-1}\sum_{m=1}^{M}\left(E_m-\bar{E}\right)^2
$$

![Stretching the C–C bond of ethane](../img/ml_ethane.png)

Figure 3. Energy of ethane as the C–C bond is stretched, with 3 sizes of MACE-OFF23. The rest of the structure is fixed.

| C–C (Å) | DFT | Mean of the 3 models | *σ*<sub>*E*</sub> | Error of the mean |
| ---: | ---: | ---: | ---: | ---: |
| 1.40 | 6.4 | 6.4 | 0.0 | 0.0 |
| 1.70 | 7.7 | 7.8 | 0.1 | 0.1 |
| 1.80 | 16.4 | 17.7 | 0.8 | 1.3 |
| 1.90 | 26.5 | 35.0 | 5.4 | 8.6 |
| 2.10 | 47.6 | 88.6 | 8.5 | 41.0 |
| 2.20 | 58.1 | 107.5 | 3.8 | 49.4 |

All values are in kcal/mol. Up to 1.7 Å the models agree with each other and with DFT. From 1.8 Å both the spread and the error grow. At 2.2 Å the spread is small again, although the error is the largest. MACE-POLAR-1, whose training data also contain reactive structures [20], stays within 0.5 kcal/mol of DFT over the whole range. The spread shows where a model should not be trusted, but it is not the size of the error. Models trained on the same data share the same gaps, and can be wrong together.

### Choosing new structures

In active learning, structures with a large spread are calculated with DFT and added. This needs far fewer calculations than random choice. Smith and coworkers reached the accuracy of the first ANI model with 10% of its data, chosen in this way [21]. Structures that are clearly unphysical, for example with atoms on top of each other, are left out, or only a few are kept, since they are hard to fit and rarely visited.

## 9. What the error does not show

The mean error of the forces describes the average structure, while a simulation can fail at a single rare one. In a comparison of several models, the force error did not match well with the quality of the simulated properties, and the stability of the MD was a separate problem [22].

| Test | What it shows |
| :--- | :--- |
| Vibrations and phonons | Curvature of the energy. General models trained near equilibrium give values that are too low [23] |
| Barriers, torsion curves | Structures away from the minimum |
| Dimers at several distances | Intermolecular forces, repulsion at short distance, cutoff |
| MD without a thermostat | Smoothness, energy conservation |
| Long MD at a higher temperature | Holes in the energy surface into which the system falls |
| Density, *g*(*r*), diffusion | Many small errors that add up in the same direction |

A small error for each molecule can matter in a liquid. An error of 0.1 kcal/mol for each hydrogen bond has the same sign everywhere and shifts the density or the melting point.

## 10. Fine-tuning and forgetting

Fine-tuning starts from the parameters of a trained model, so far less data are needed than from the beginning. While the new data are learned, the parameters also move away from the values that were good for the old data. This is called catastrophic forgetting [24]. There are several ways to limit it.

- Use a small learning rate and stop early
- Change only some of the layers
- Train on part of the original data at the same time, with a separate output layer for each method (multihead)

The new reference energies must fit the old ones. With another functional, the energies of the isolated atoms have to be replaced as well.

Test the result in 2 ways: on the new system, and on simple molecules that the original model described well.

## 11. Speed and size

The time of one step grows in proportion to the number of atoms, while DFT grows with about the third power. The factor in front depends on the number of neighbors, on the largest *l* and on the number of layers.

On several GPUs, the system is divided into regions, and each needs the atoms around it. With message passing this border is *L* times the cutoff wide. At 10 Å, a region with an edge of 20 Å has to include 8 times its own volume. Strictly local models such as Allegro avoid this, and have been run with 100 million atoms [25].

Compared with a classical force field, a machine-learning potential is still much slower. Where a force field is accurate enough, it allows longer simulations and better averages.

## References

1. J. Behler, M. Parrinello, *Phys. Rev. Lett.* **2007**, *98*, 146401. [doi:10.1103/PhysRevLett.98.146401](https://doi.org/10.1103/PhysRevLett.98.146401)
2. J. Behler, *J. Chem. Phys.* **2011**, *134*, 074106. [doi:10.1063/1.3553717](https://doi.org/10.1063/1.3553717)
3. A. P. Bartók, R. Kondor, G. Csányi, *Phys. Rev. B* **2013**, *87*, 184115. [doi:10.1103/PhysRevB.87.184115](https://doi.org/10.1103/PhysRevB.87.184115)
4. S. N. Pozdnyakov, M. J. Willatt, A. P. Bartók, C. Ortner, G. Csányi, M. Ceriotti, *Phys. Rev. Lett.* **2020**, *125*, 166001. [doi:10.1103/PhysRevLett.125.166001](https://doi.org/10.1103/PhysRevLett.125.166001)
5. R. Drautz, *Phys. Rev. B* **2019**, *99*, 014104. [doi:10.1103/PhysRevB.99.014104](https://doi.org/10.1103/PhysRevB.99.014104)
6. V. L. Deringer, A. P. Bartók, N. Bernstein, D. M. Wilkins, M. Ceriotti, G. Csányi, *Chem. Rev.* **2021**, *121*, 10073–10141. [doi:10.1021/acs.chemrev.1c00022](https://doi.org/10.1021/acs.chemrev.1c00022)
7. K. T. Schütt, H. E. Sauceda, P.-J. Kindermans, A. Tkatchenko, K.-R. Müller, *J. Chem. Phys.* **2018**, *148*, 241722. [doi:10.1063/1.5019779](https://doi.org/10.1063/1.5019779)
8. S. Batzner, A. Musaelian, L. Sun, M. Geiger, J. P. Mailoa, M. Kornbluth, N. Molinari, T. E. Smidt, B. Kozinsky, *Nat. Commun.* **2022**, *13*, 2453. [doi:10.1038/s41467-022-29939-5](https://doi.org/10.1038/s41467-022-29939-5)
9. I. Batatia, D. P. Kovács, G. N. C. Simm, C. Ortner, G. Csányi, *arXiv* **2022**, 2206.07697. [doi:10.48550/arXiv.2206.07697](https://doi.org/10.48550/arXiv.2206.07697)
10. F. Bigi, M. Langer, M. Ceriotti, *arXiv* **2024**, 2412.11569. [doi:10.48550/arXiv.2412.11569](https://doi.org/10.48550/arXiv.2412.11569)
11. X. Fu, B. M. Wood, L. Barroso-Luque, D. S. Levine, M. Gao, M. Dzamba, C. L. Zitnick, *arXiv* **2025**, 2502.12147. [doi:10.48550/arXiv.2502.12147](https://doi.org/10.48550/arXiv.2502.12147)
12. D. P. Kovács, J. H. Moore, N. J. Browning, I. Batatia, J. T. Horton, Y. Pu, V. Kapil, W. C. Witt, I.-B. Magdău, D. J. Cole, G. Csányi, *J. Am. Chem. Soc.* **2025**, *147*, 17598–17611. [doi:10.1021/jacs.4c07099](https://doi.org/10.1021/jacs.4c07099)
13. I. Batatia, W. J. Baldwin, D. Kuryla, J. Hart, E. Kasoar, A. M. Elena, H. Moore, M. J. Gawkowski, B. X. Shi, V. Kapil, P. Kourtis, I.-B. Magdău, G. Csányi, *arXiv* **2026**, 2602.19411. [doi:10.48550/arXiv.2602.19411](https://doi.org/10.48550/arXiv.2602.19411)
14. T. W. Ko, J. A. Finkler, S. Goedecker, J. Behler, *Nat. Commun.* **2021**, *12*, 398. [doi:10.1038/s41467-020-20427-2](https://doi.org/10.1038/s41467-020-20427-2)
15. D. M. Anstine, R. Zubatyuk, O. Isayev, *Chem. Sci.* **2025**, *16*, 10228–10244. [doi:10.1039/D4SC08572H](https://doi.org/10.1039/D4SC08572H)
16. B. Huang, O. A. von Lilienfeld, *Chem. Rev.* **2021**, *121*, 10001–10036. [doi:10.1021/acs.chemrev.0c01303](https://doi.org/10.1021/acs.chemrev.0c01303)
17. S. Chmiela, H. E. Sauceda, K.-R. Müller, A. Tkatchenko, *Nat. Commun.* **2018**, *9*, 3887. [doi:10.1038/s41467-018-06169-2](https://doi.org/10.1038/s41467-018-06169-2)
18. A. S. Christensen, O. A. von Lilienfeld, *Mach. Learn.: Sci. Technol.* **2020**, *1*, 045018. [doi:10.1088/2632-2153/abba6f](https://doi.org/10.1088/2632-2153/abba6f)
19. A. A. Peterson, R. Christensen, A. Khorshidi, *Phys. Chem. Chem. Phys.* **2017**, *19*, 10978–10985. [doi:10.1039/C7CP00375G](https://doi.org/10.1039/C7CP00375G)
20. D. S. Levine, M. Shuaibi, E. W. C. Spotte-Smith, et al., *arXiv* **2025**, 2505.08762. [doi:10.48550/arXiv.2505.08762](https://doi.org/10.48550/arXiv.2505.08762)
21. J. S. Smith, B. Nebgen, N. Lubbers, O. Isayev, A. E. Roitberg, *J. Chem. Phys.* **2018**, *148*, 241733. [doi:10.1063/1.5023802](https://doi.org/10.1063/1.5023802)
22. X. Fu, Z. Wu, W. Wang, T. Xie, S. Keten, R. Gomez-Bombarelli, T. Jaakkola, *arXiv* **2022**, 2210.07237. [doi:10.48550/arXiv.2210.07237](https://doi.org/10.48550/arXiv.2210.07237)
23. B. Deng, Y. Choi, P. Zhong, J. Riebesell, S. Anand, Z. Li, K. Jun, K. A. Persson, G. Ceder, *npj Comput. Mater.* **2025**, *11*, 9. [doi:10.1038/s41524-024-01500-6](https://doi.org/10.1038/s41524-024-01500-6)
24. J. Kirkpatrick, R. Pascanu, N. Rabinowitz, J. Veness, G. Desjardins, A. A. Rusu, K. Milan, J. Quan, T. Ramalho, A. Grabska-Barwinska, D. Hassabis, C. Clopath, D. Kumaran, R. Hadsell, *Proc. Natl. Acad. Sci. USA* **2017**, *114*, 3521–3526. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
25. A. Musaelian, S. Batzner, A. Johansson, L. Sun, C. J. Owen, M. Kornbluth, B. Kozinsky, *Nat. Commun.* **2023**, *14*, 579. [doi:10.1038/s41467-023-36329-y](https://doi.org/10.1038/s41467-023-36329-y)
