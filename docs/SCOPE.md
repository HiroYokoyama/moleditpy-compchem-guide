# What Computational Chemistry Can Tell You

[日本語](SCOPE_JP.md) · [Home](../index.html)

Which questions a calculation can answer, how accurate the answers are, and which questions are hard. Use this page to judge whether your question suits a calculation before you start. The methods to try first for each purpose are in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md).

## Contents

- [1. What calculations are good at](#1-what-calculations-are-good-at)
- [2. What can be calculated](#2-what-can-be-calculated)
- [3. How well results agree](#3-how-well-results-agree)
- [4. Questions that are hard to answer](#4-questions-that-are-hard-to-answer)
- [5. What limits the range of a method](#5-what-limits-the-range-of-a-method)
- [6. Can the calculation lead to that conclusion?](#6-can-the-calculation-lead-to-that-conclusion)
- [7. Before you trust a result](#7-before-you-trust-a-result)
- [References](#references)

## 1. What calculations are good at

- Seeing what experiments cannot: transition states, short-lived intermediates, the distribution of electrons, the motion of atoms
- Explaining: which interaction matters, why a certain product forms
- Assigning experimental results: peaks in spectra, configurations, adsorption structures
- Comparing: trends with the substituent, catalyst or solvent
- Narrowing down: choosing what to try from many candidates

All of these ask for differences or trends. Errors of the same kind cancel in a difference, so differences agree better than absolute values.

## 2. What can be calculated

| Field | What you learn | Main methods |
| :--- | :--- | :--- |
| Structure | Bond lengths, conformers, crystal structures, adsorption sites | DFT, xTB, MLIP |
| Thermodynamics | Heats of reaction, equilibrium constants, binding strength, stability of phases | DFT, CCSD(T), free-energy calculations |
| Kinetics | Barriers, selectivity, rate-limiting step | DFT with transition state theory |
| Spectroscopy | Infrared, Raman, NMR, UV/Vis, EPR, XPS | DFT, TD-DFT |
| Electronic properties | Orbitals, charges, bands, densities of states, redox potentials | DFT, *GW* |
| Motion and transport | Diffusion coefficients, viscosity, ion conduction | MD |
| Collective structure | Solvation, self-assembly, membranes, motion of proteins | Classical MD, coarse-grained MD |
| Mechanics | Elastic moduli, phonons, thermal expansion | Plane-wave DFT, MLIP |

## 3. How well results agree

Rough errors of standard methods used properly. They vary a lot between systems, so check against experimental values close to your own case.

| Quantity | Method | Typical error |
| :--- | :--- | :--- |
| Bond length | DFT | 0.01 to 0.02 Å |
| Lattice constant | GGA (PBE) | About 1 % too long [1] |
| Vibrational frequency | DFT, after scaling | 30 to 40 cm⁻¹ [2] |
| Reaction energy, barrier | Hybrid DFT | 2 to 5 kcal/mol [3] |
| Reaction energy | CCSD(T), basis set limit | About 1 kcal/mol |
| ¹H chemical shift | DFT, after linear regression | 0.1 to 0.2 ppm [4] |
| ¹³C chemical shift | DFT, after linear regression | 1 to 3 ppm [4] |
| Excitation energy | TD-DFT, suitable hybrid | Around 0.3 eV [5] |
| Band gap | GGA | Too small, by up to about half |
| Solvation free energy, neutral molecules | SMD [6] | Around 1 kcal/mol |
| Solvation free energy, ions | SMD [6] | About 4 kcal/mol |
| Difference in binding affinity, similar ligands | Free-energy calculations | Around 1 kcal/mol [7] |

The goal of 1 kcal/mol is called chemical accuracy. At room temperature it corresponds to a factor of 5.4 in an equilibrium constant or rate. CCSD(T) reaches it for molecules that one electron configuration describes well.

## 4. Questions that are hard to answer

| Question | Why it is hard | What can be done |
| :--- | :--- | :--- |
| What % yield will this reaction give? | Side reactions, concentrations, mixing and workup matter | Compare the barriers of competing paths |
| Can this molecule be made? | There are countless routes | Thermodynamics and barriers of the steps of a given route |
| Absolute reaction rates | The error of the barrier enters exponentially | Ratios between similar reactions |
| All unknown reaction paths | Only the paths that were tried are calculated | Automatic searches widen the range |
| Melting point, solubility | A small difference between two phases decides | Predict an order; free-energy calculations |
| Predicting the crystal form | Polymorphs often differ by less than 1 kcal/mol [8] | Narrow down the candidates |
| Processes that take seconds | MD reaches ms at most | Coarse graining, enhanced sampling, kinetic models |
| Strongly correlated electrons, as in some multinuclear metal complexes | One configuration is not enough | Multireference methods, together with experiment |

A calculation answers a question about the model it was given. The lowest path it finds is the lowest of those that were tried.

## 5. What limits the range of a method

Every method rests on assumptions. Outside them a calculation can finish normally and still give a wrong result.

| Method | Assumption | Where it fails |
| :--- | :--- | :--- |
| Calculations at fixed structures | Nuclei are classical, and the electrons stay in one state | Tunneling of hydrogen, decay after light absorption |
| DFT | An approximate functional works for similar systems | Charge transfer, strong correlation, dispersion without a correction |
| CCSD(T) | One electron configuration dominates | Bond breaking, diradicals |
| Transition state theory | The barrier is crossed once, without return | Reactions without a barrier, solvent that lags behind |
| Classical force fields | The bonds stay the same | Reactions, proton transfer |
| Machine-learning potentials | Structures resemble the training data | Elements or bonds absent from the data, bond breaking, high temperature and pressure |
| Continuum solvent | The solvent is an averaged dielectric | Strong hydrogen bonds, ion pairs |

## 6. Can the calculation lead to that conclusion?

**There is no point in using a calculation to argue about something its theory and assumptions cannot produce.** A calculation can answer only the questions that lie within them.

What the theory leaves out does not appear however accurate the calculation is, and no warning is given. "The calculation did not show it" is not evidence that it does not exist.

Before the discussion, ask one question. If the truth were the opposite, could this calculation give a different answer? If not, the conclusion was not obtained from the calculation. It was assumed before the calculation began.

**Not contained in the equations**

| Conclusion | Calculation | Why it does not follow | What is needed |
| :--- | :--- | :--- | :--- |
| Nonpolar molecules do not attract each other | Hartree–Fock | Dispersion comes from electron correlation, which the method leaves out | [A method with dispersion](DFT_DETAILS.md#8-dispersion) |
| No low excited state is a double excitation | Ordinary TD-DFT | Only single excitations are treated | [Multireference and other methods](EXCITED_DETAILS.md#10-other-methods) |
| Intersystem crossing does not occur | No spin–orbit coupling | No term connects singlets and triplets | [Spin–orbit coupling](EXCITED_DETAILS.md#spinorbit-coupling) |
| H and D give the same liquid structure | Classical MD | Masses do not enter the distribution of positions | [Path-integral MD](MD_DETAILS.md#10-quantum-effects-of-the-nuclei) |
| The molecule does not decompose | MD with a classical force field of fixed bonds | The equations do not let bonds break | A method that can treat reactions |

**Excluded by the settings or the input**

| Conclusion | Calculation | Why it does not follow | What is needed |
| :--- | :--- | :--- | :--- |
| The material is not magnetic | No spin polarization | Up and down electrons are forced to be the same | Spin polarization with several initial moments |
| The structure is symmetric | Optimization with fixed symmetry | It cannot move to a less symmetric structure | Optimization without symmetry, and frequencies |
| There is no structure with a long period | A small unit cell | Periods longer than the cell do not fit | A larger cell, [phonons](PERIODIC_DETAILS.md#imaginary-frequencies) |
| The reaction follows this path | One path only | There is nothing to compare it with | Competing paths |

**A gap between the calculated quantity and the conclusion**

| Calculated quantity | What it does not show by itself | Reason |
| :--- | :--- | :--- |
| Reaction energy | That the reaction is fast | The barrier decides the rate |
| Difference in total energy | That steric repulsion is the cause | The energy is not divided by cause. Compare other substituents, or use [energy decomposition](INTERMOLECULAR_DETAILS.md) |
| A property of one conformer | The average property in solution | Measurements average over many conformers |
| An event seen once in MD | How likely it is | A frequency needs a run long enough for many events |

Agreement with experiment does not prove the mechanism either, because separate errors can cancel. Calculate several similar systems and check that the trend agrees as well.

With a method whose parameters were fitted to experiment, reproducing the fitted quantity is not a prediction. If the *U* of DFT+*U* was chosen to match the measured gap, the correct gap is not a conclusion. Test a quantity that was not fitted.

## 7. Before you trust a result

1. [Can the conclusion follow](#6-can-the-calculation-lead-to-that-conclusion) from the theory and the settings?
2. Is the calculation converged: optimization, SCF, frequencies, sampling?
3. Does the conclusion stay the same with other settings: functional, basis set, *k* points, starting structure?
4. Does the method reproduce experiments on similar systems?
5. Is the error of the method smaller than the accuracy you need?

Answer the last question with numbers. If two paths differ by 1 kcal/mol and the error is 3 kcal/mol, the calculation cannot tell which one is preferred.

In a paper, give the program and its version, the method, basis set, solvent model, temperature and standard state, and the coordinates, so that others can repeat the calculation.

## References

1. F. Tran, J. Stelzl, P. Blaha, *J. Chem. Phys.* **2016**, *144*, 204120. [doi:10.1063/1.4948636](https://doi.org/10.1063/1.4948636)
2. A. P. Scott, L. Radom, *J. Phys. Chem.* **1996**, *100*, 16502–16513. [doi:10.1021/jp960976r](https://doi.org/10.1021/jp960976r)
3. A. D. Kaplan, C. Shahi, P. Bhetwal, R. K. Sah, J. P. Perdew, *J. Chem. Theory Comput.* **2023**, *19*, 532–543. [doi:10.1021/acs.jctc.2c00953](https://doi.org/10.1021/acs.jctc.2c00953)
4. R. D. Cohen, J. S. Wood, Y.-H. Lam, A. V. Buevich, E. C. Sherer, M. Reibarkh, R. T. Williamson, G. E. Martin, *Molecules* **2023**, *28*, 2449. [doi:10.3390/molecules28062449](https://doi.org/10.3390/molecules28062449)
5. J. Liang, X. Feng, D. Hait, M. Head-Gordon, *J. Chem. Theory Comput.* **2022**, *18*, 3460–3473. [doi:10.1021/acs.jctc.2c00160](https://doi.org/10.1021/acs.jctc.2c00160)
6. A. V. Marenich, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2009**, *113*, 6378–6396. [doi:10.1021/jp810292n](https://doi.org/10.1021/jp810292n)
7. G. A. Ross, C. Lu, G. Scarabelli, S. K. Albanese, E. Houang, R. Abel, E. D. Harder, L. Wang, *Commun. Chem.* **2023**, *6*, 222. [doi:10.1038/s42004-023-01019-9](https://doi.org/10.1038/s42004-023-01019-9)
8. J. Nyman, G. M. Day, *CrystEngComm* **2015**, *17*, 5154–5165. [doi:10.1039/C5CE00045A](https://doi.org/10.1039/C5CE00045A)
