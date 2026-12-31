# How DFT Came About, and Its Functionals

[日本語](DFT_JP.md) · [Home](../index.html)

The ideas behind density functional theory, the kinds of functionals and how they differ. See [Theory of Electronic Structure](ELECTRONIC_STRUCTURE.md) for its place among the other methods.

## Contents

- [1. The density in place of the wavefunction](#1-the-density-in-place-of-the-wavefunction)
- [2. History](#2-history)
- [3. The Hohenberg–Kohn theorems](#3-the-hohenbergkohn-theorems)
- [4. The Kohn–Sham method](#4-the-kohnsham-method)
- [5. Kinds of functionals](#5-kinds-of-functionals)
- [6. Reading the names](#6-reading-the-names)
- [7. How to choose](#7-how-to-choose)
- [References](#references)

## 1. The density in place of the wavefunction

The wavefunction of *N* electrons depends on 3*N* coordinates. Even for water with its 10 electrons these are 30 dimensions, far too many to handle directly. The electron density *ρ*(***r***) is a function in 3 dimensions, however many electrons there are. If the energy can be found from the density alone, the problem becomes much smaller.

## 2. History

| Year | Event | Meaning |
| :--- | :--- | :--- |
| 1927 | Thomas–Fermi model | First attempt to write even the kinetic energy with the density; molecules do not bind |
| 1964 | Hohenberg–Kohn theorems [1] | Proof that the density is enough |
| 1965 | Kohn–Sham equations [2] | A practical method that uses orbitals |
| 1980 | Accurate calculation of the uniform electron gas [3] | Basis of the correlation in LDA |
| 1988 | B88 exchange [4], LYP correlation [5] | GGA becomes accurate enough for chemistry |
| 1993 to 1994 | Mixing of HF exchange [6], B3LYP [7] | Wide use in chemistry |
| 1996 | PBE [8] | Becomes the standard for solids |
| 1998 | Nobel Prize in Chemistry (Kohn, Pople) | |
| 2010 | D3 dispersion correction [9] | Weak interactions become routine |
| 2015 | SCAN [10] | Satisfies all 17 known exact constraints that a meta-GGA can satisfy |

The failure of the Thomas–Fermi model showed how hard it is to get the kinetic energy directly from the density. Kohn and Sham solved this by returning to orbitals for this part alone.

## 3. The Hohenberg–Kohn theorems

There are two theorems:

1. The density of the ground state belongs to one external potential only, that is, to one arrangement of the nuclei. The density therefore determines all properties, including the energy.
2. The correct density gives the lowest energy.

The first one can be understood without the proof. The cusps of the density show where the nuclei are, their steepness gives the atomic numbers, and the integral gives the number of electrons. This is all that is needed to write down the Hamiltonian.

The theorems say that a functional exists that gives the energy from the density. They do not say what it looks like.

How the functional is defined through wavefunctions is explained in [DFT in Detail](DFT_DETAILS.md#1-from-the-density-back-to-a-wavefunction).

## 4. The Kohn–Sham method

Consider electrons that do not interact but have the same density as the real system:

$$
\left[ -\frac{1}{2}\nabla^2 + v_{\mathrm{ext}}(\mathbf{r}) + \int \frac{\rho(\mathbf{r}')}{|\mathbf{r}-\mathbf{r}'|}\,d\mathbf{r}' + v_{\mathrm{xc}}(\mathbf{r}) \right] \phi_i = \varepsilon_i \phi_i, \qquad \rho(\mathbf{r}) = \sum_i^{\mathrm{occ}} |\phi_i(\mathbf{r})|^2
$$

The sum runs over the occupied spin orbitals.

This looks much like the HF equations, with the exchange term replaced by the exchange-correlation potential *v*<sub>xc</sub>:

$$
v_{\mathrm{xc}}(\mathbf{r}) = \frac{\delta E_{\mathrm{xc}}[\rho]}{\delta \rho(\mathbf{r})}
$$

The orbitals give most of the kinetic energy exactly. The small rest, and all of exchange and correlation, go into *E*<sub>xc</sub>.

Kohn–Sham orbitals are a tool to build the density. Their shapes are useful in chemistry, but differences of their energies are not excitation energies. With the exact functional, only the energy of the highest occupied orbital has a direct meaning: it is the ionization energy with the opposite sign.

What *E*<sub>xc</sub> contains and [what orbital energies mean](DFT_DETAILS.md#7-what-orbital-energies-mean) are explained in [DFT in Detail](DFT_DETAILS.md#2-what-the-exchange-correlation-energy-contains).

## 5. Kinds of functionals

Functionals are sorted into rungs by the information they use. Perdew compared this to Jacob's ladder, which reaches from the earth to heaven [11]. At the bottom is the world of the Hartree approximation, at the top chemical accuracy.

![Jacob's ladder of functionals](../img/jacobs_ladder.png)

Figure 1. Jacob's ladder of density functionals. Each rung adds one more kind of information. Examples are on the right.

Higher rungs are more accurate on average, and more expensive. They are not better for every system, and for some purposes a lower rung is the best choice.

### LDA

Each point takes the value of a uniform electron gas of the same density:

$$
E_{\mathrm{xc}}^{\mathrm{LDA}} = \int \rho(\mathbf{r})\,\varepsilon_{\mathrm{xc}}(\rho(\mathbf{r}))\,d\mathbf{r}
$$

In molecules, where the density changes quickly, bonds come out too strong.

### GGA

The gradient of the density is added, which tells how quickly it changes. PBE was derived from physical conditions, while the B88 part of BLYP has one parameter fitted to noble gas atoms.

The conditions that fix the form of PBE are in [DFT in Detail](DFT_DETAILS.md#4-exact-conditions-and-the-form-of-a-gga).

### Meta-GGA

The kinetic energy density *τ* is added. It distinguishes regions of covalent bonds, metallic bonds and weak interactions. r²SCAN [12] removes the numerical instability of SCAN and works for molecules and solids.

### Hybrid functionals

Part of the exchange is taken from HF:

$$
E_{\mathrm{xc}} = a E_{\mathrm{x}}^{\mathrm{HF}} + (1-a) E_{\mathrm{x}}^{\mathrm{DFT}} + E_{\mathrm{c}}^{\mathrm{DFT}}
$$

PBE0 has this form. B3LYP uses 3 parameters, which also set the shares of GGA in exchange and correlation.

| Functional | HF exchange | Notes |
| :--- | ---: | :--- |
| TPSSh | 10 % | Often used for transition metal complexes |
| B3LYP | 20 % | Long record with organic molecules |
| PBE0 [13] | 25 % | Share derived from theory |
| M06-2X | 54 % | Thermochemistry and barriers of main group elements; less reliable for transition metals |

More HF exchange reduces the self-interaction error but makes systems with static correlation worse. The spin states of transition metals are sensitive to its share: HF exchange tends to favor high spin, and GGA low spin.

Where the 25% comes from, and [static correlation](DFT_DETAILS.md#6-static-correlation-and-broken-symmetry), are explained in [DFT in Detail](DFT_DETAILS.md#3-the-adiabatic-connection-and-hybrid-functionals).

### Range-separated functionals

The functional changes with the distance between the electrons:

$$
\frac{1}{r_{12}} = \frac{\operatorname{erfc}(\omega r_{12})}{r_{12}} + \frac{\operatorname{erf}(\omega r_{12})}{r_{12}}
$$

The first term is the short range and the second the long range. CAM-B3LYP and *ω*B97X-D use more HF exchange at long range, which improves charge transfer. HSE, used for solids, does the opposite: it has HF exchange only at short range, which makes the calculation faster.

Calculated examples of the self-interaction error are in [DFT in Detail](DFT_DETAILS.md#5-fractional-electrons-and-delocalization).

### Double hybrids

Correlation of MP2 type is mixed in as well as HF exchange [14]. They are accurate, but their cost and dependence on the basis set are close to those of MP2.

### How the parameters are set

The numbers in a functional are set in 2 ways.

- **From conditions**: PBE takes its constants from properties that the exact functional must have
- **By fitting**: the form is chosen first, and its coefficients are fitted by least squares to accurate energies of many molecules

A fitted functional is accurate for systems like those it was trained on, but less reliable far from them. With too many parameters, it also follows accidental features of the data (overfitting). Its quality is therefore judged with data that were not used in the fit. For *ω*B97M-V, about 10¹⁰ candidates were fitted to 870 data points and compared with 2964 others [15].

| Functional | Fitted parameters | HF exchange, short to long range | *ω* (bohr⁻¹) | Dispersion |
| :--- | ---: | :--- | ---: | :--- |
| PBE0 [13] | 0 | 25% | – | Added separately |
| B3LYP [6, 7] | 3 | 20% | – | Added separately |
| *ω*B97X-D [16] | 15 | 22% to 100% | 0.2 | Included (-D), fitted together |
| *ω*B97M-V [15] | 12 | 15% to 100% | 0.3 | Included (VV10), fitted together |

The 3 parameters of B3LYP were determined with PW91 correlation, and were not fitted again when LYP replaced it.

The parameters of a dispersion correction belong to their functional as well: D3(BJ) has 3 for each functional [17], and those of another one must not be used.

#### Tuning *ω* for one molecule

In a range-separated functional, *ω* can be chosen for each molecule without experimental data [18]. With the exact functional, the energy of the highest occupied orbital equals −*I*. *ω* is changed until this holds as closely as possible, with the ionization energy *I* from the energies of the molecule and its cation in the same functional:

$$
J(\omega) = \left|\,\varepsilon_{\mathrm{HOMO}}^{\omega}(N) + I^{\omega}(N)\,\right|, \qquad I^{\omega}(N) = E^{\omega}(N-1) - E^{\omega}(N)
$$

The *ω* that makes *J* smallest is used. Often the same condition for the anion is added. The method improves orbital energies, gaps and charge-transfer excitations, but has limits:

- *ω* depends on the molecule. In polyenes and oligoacenes, 1/*ω* grows almost linearly with the length of the chain. It levels off at about 10 units in oligothiophenes, and after 5–6 units in alkanes [19]
- Energies calculated with different *ω* cannot be compared. If each molecule has its own *ω*, the energy of two separated parts no longer equals the sum of their separate energies. In diatomic molecules this error can reach several eV, so binding energies are not reliable [20]. For reactions, use one *ω* for all
- Changing *ω* or the share of HF exchange until one result agrees with an experiment is a fit to one number, and says little about other systems

## 6. Reading the names

| Part | Meaning | Example |
| :--- | :--- | :--- |
| Exchange first, correlation second | B (B88) + LYP | BLYP |
| The number 3 | 3 mixing parameters | B3LYP |
| 0 at the end | Hybrid with 25 % HF exchange | PBE0 |
| h at the end | Hybrid | TPSSh |
| CAM-, LC-, *ω* | Range-separated | CAM-B3LYP |
| -D3(BJ), -D4 | Dispersion correction | PBE0-D3(BJ) |
| -V | Nonlocal correlation VV10 | *ω*B97M-V [15] |
| B2, (2) | Double hybrid | B2PLYP |

The same name can stand for different things in different programs. The energy of B3LYP depends on which of the VWN formulas is used for the local correlation. Check this before comparing values from two programs.

The kinds of dispersion correction are compared in [DFT in Detail](DFT_DETAILS.md#8-dispersion).

## 7. How to choose

The functionals and basis sets to try first are in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#2-molecules-structures-and-energies).

1. Look for a paper that compares functionals on systems like yours. For general molecules, GMTKN55 [21] helps; [Comparing DFT Functionals](DFT_COMPARISON.md) shows some of its numbers
2. Add a dispersion correction
3. Use 2 or 3 functionals from different rungs and see whether the conclusion stays the same
4. If it does not, check with CCSD(T) or experiment

Changing the functional until the result agrees is fitting, not prediction. Choose it before you see the answer.

Integration grids, density fitting and SCF convergence are covered in [DFT in Detail](DFT_DETAILS.md#9-numerical-settings).

## References

1. P. Hohenberg, W. Kohn, *Phys. Rev.* **1964**, *136*, B864–B871. [doi:10.1103/PhysRev.136.B864](https://doi.org/10.1103/PhysRev.136.B864)
2. W. Kohn, L. J. Sham, *Phys. Rev.* **1965**, *140*, A1133–A1138. [doi:10.1103/PhysRev.140.A1133](https://doi.org/10.1103/PhysRev.140.A1133)
3. D. M. Ceperley, B. J. Alder, *Phys. Rev. Lett.* **1980**, *45*, 566–569. [doi:10.1103/PhysRevLett.45.566](https://doi.org/10.1103/PhysRevLett.45.566)
4. A. D. Becke, *Phys. Rev. A* **1988**, *38*, 3098–3100. [doi:10.1103/PhysRevA.38.3098](https://doi.org/10.1103/PhysRevA.38.3098)
5. C. Lee, W. Yang, R. G. Parr, *Phys. Rev. B* **1988**, *37*, 785–789. [doi:10.1103/PhysRevB.37.785](https://doi.org/10.1103/PhysRevB.37.785)
6. A. D. Becke, *J. Chem. Phys.* **1993**, *98*, 5648–5652. [doi:10.1063/1.464913](https://doi.org/10.1063/1.464913)
7. P. J. Stephens, F. J. Devlin, C. F. Chabalowski, M. J. Frisch, *J. Phys. Chem.* **1994**, *98*, 11623–11627. [doi:10.1021/j100096a001](https://doi.org/10.1021/j100096a001)
8. J. P. Perdew, K. Burke, M. Ernzerhof, *Phys. Rev. Lett.* **1996**, *77*, 3865–3868. [doi:10.1103/PhysRevLett.77.3865](https://doi.org/10.1103/PhysRevLett.77.3865)
9. S. Grimme, J. Antony, S. Ehrlich, H. Krieg, *J. Chem. Phys.* **2010**, *132*, 154104. [doi:10.1063/1.3382344](https://doi.org/10.1063/1.3382344)
10. J. Sun, A. Ruzsinszky, J. P. Perdew, *Phys. Rev. Lett.* **2015**, *115*, 036402. [doi:10.1103/PhysRevLett.115.036402](https://doi.org/10.1103/PhysRevLett.115.036402)
11. J. P. Perdew, K. Schmidt, *AIP Conf. Proc.* **2001**, *577*, 1–20. [doi:10.1063/1.1390175](https://doi.org/10.1063/1.1390175)
12. J. W. Furness, A. D. Kaplan, J. Ning, J. P. Perdew, J. Sun, *J. Phys. Chem. Lett.* **2020**, *11*, 8208–8215. [doi:10.1021/acs.jpclett.0c02405](https://doi.org/10.1021/acs.jpclett.0c02405)
13. C. Adamo, V. Barone, *J. Chem. Phys.* **1999**, *110*, 6158–6170. [doi:10.1063/1.478522](https://doi.org/10.1063/1.478522)
14. S. Grimme, *J. Chem. Phys.* **2006**, *124*, 034108. [doi:10.1063/1.2148954](https://doi.org/10.1063/1.2148954)
15. N. Mardirossian, M. Head-Gordon, *J. Chem. Phys.* **2016**, *144*, 214110. [doi:10.1063/1.4952647](https://doi.org/10.1063/1.4952647)
16. J.-D. Chai, M. Head-Gordon, *Phys. Chem. Chem. Phys.* **2008**, *10*, 6615–6620. [doi:10.1039/b810189b](https://doi.org/10.1039/b810189b)
17. S. Grimme, S. Ehrlich, L. Goerigk, *J. Comput. Chem.* **2011**, *32*, 1456–1465. [doi:10.1002/jcc.21759](https://doi.org/10.1002/jcc.21759)
18. R. Baer, E. Livshits, U. Salzner, *Annu. Rev. Phys. Chem.* **2010**, *61*, 85–109. [doi:10.1146/annurev.physchem.012809.103321](https://doi.org/10.1146/annurev.physchem.012809.103321)
19. T. Körzdörfer, J. S. Sears, C. Sutton, J.-L. Brédas, *J. Chem. Phys.* **2011**, *135*, 204107. [doi:10.1063/1.3663856](https://doi.org/10.1063/1.3663856)
20. A. Karolewski, L. Kronik, S. Kümmel, *J. Chem. Phys.* **2013**, *138*, 204115. [doi:10.1063/1.4807325](https://doi.org/10.1063/1.4807325)
21. L. Goerigk, A. Hansen, C. Bauer, S. Ehrlich, A. Najibi, S. Grimme, *Phys. Chem. Chem. Phys.* **2017**, *19*, 32184–32215. [doi:10.1039/C7CP04913G](https://doi.org/10.1039/C7CP04913G)
