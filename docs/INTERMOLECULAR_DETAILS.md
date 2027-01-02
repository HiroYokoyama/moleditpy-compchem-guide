# Intermolecular Forces and Solvents in Detail

[日本語](INTERMOLECULAR_DETAILS_JP.md) · [Home](../index.html)

This page goes further than [Intermolecular Forces, Aggregates and Solutions](INTERMOLECULAR.md). It covers where each force comes from, how to calculate interaction energies reliably, and how solvent models work.

## Contents

- [1. Electrostatics](#1-electrostatics)
- [2. Induction](#2-induction)
- [3. Dispersion](#3-dispersion)
- [4. Exchange repulsion](#4-exchange-repulsion)
- [5. Energy decomposition](#5-energy-decomposition)
- [6. Basis sets and interaction energies](#6-basis-sets-and-interaction-energies)
- [7. From the interaction to the binding free energy](#7-from-the-interaction-to-the-binding-free-energy)
- [8. Continuum models](#8-continuum-models)
- [9. Solvation free energies](#9-solvation-free-energies)
- [References](#references)

## 1. Electrostatics

Outside a molecule, its field can be written as a series: charge, dipole, quadrupole and so on. This is the multipole expansion. For two dipoles ***μ***<sub>A</sub> and ***μ***<sub>B</sub> at a distance *R*, with the unit vector ***n*** along the line between them,

$$
E_{\mathrm{dd}} = \frac{\boldsymbol{\mu}_{\mathrm{A}}\cdot\boldsymbol{\mu}_{\mathrm{B}} - 3(\boldsymbol{\mu}_{\mathrm{A}}\cdot\mathbf{n})(\boldsymbol{\mu}_{\mathrm{B}}\cdot\mathbf{n})}{R^3}
$$

Atomic units are used on this page. Two multipoles of order *l* and *l*′ (0 for a charge, 1 for a dipole, 2 for a quadrupole) give *R*<sup>−(*l* + *l*′ + 1)</sup>.

| Pair | Distance dependence | Example |
| :--- | :--- | :--- |
| Charge–charge | *R*⁻¹ | Salt |
| Charge–dipole | *R*⁻² | Na⁺ and water |
| Charge–quadrupole | *R*⁻³ | Na⁺ above a benzene ring |
| Dipole–dipole, fixed | *R*⁻³ | Water and water |
| Quadrupole–quadrupole | *R*⁻⁵ | Benzene and benzene |
| Dipole–dipole, rotating freely | *R*⁻⁶ | Polar gases |

In the last row, the arrangements with low energy are slightly more probable. The average is attractive and becomes weaker with temperature:

$$
\langle E\rangle = -\frac{2\mu_{\mathrm{A}}^2\mu_{\mathrm{B}}^2}{3k_{\mathrm{B}}T\,R^6}
$$

The expansion holds only where the electron clouds do not overlap. At the distance of a hydrogen bond they do. Each nucleus is then less shielded from the electrons of the partner, and the real attraction is stronger than that of the multipoles (charge penetration). A force field with point charges on the atoms misses this part.

## 2. Induction

A field *F* changes the electron distribution of a molecule. With the polarizability *α*, the energy goes down by

$$
E_{\mathrm{ind}} = -\frac{1}{2}\alpha F^2
$$

A charge *q* makes the field *q*/*R*², so its attraction to a neutral molecule is −*αq*²/(2*R*⁴).

Induction is not additive. The fields of 2 neighbors may add up or cancel. In water, a molecule that is polarized by one hydrogen bond forms the next one more strongly. For a cluster of 3 molecules, the part that no sum over pairs contains is

$$
\Delta E_{3} = E_{\mathrm{ABC}} - \left(E_{\mathrm{AB}}+E_{\mathrm{BC}}+E_{\mathrm{CA}}\right) + \left(E_{\mathrm{A}}+E_{\mathrm{B}}+E_{\mathrm{C}}\right)
$$

For the ring of 3 water molecules, MP2/aug-cc-pVTZ gives −2.8 kcal/mol, which is 18% of the interaction energy of −15.3 kcal/mol. Force fields with fixed charges include such effects only on average, by using larger dipoles than those of the free molecule. Polarizable force fields calculate them.

![Structures of the methane dimer, water dimer and water trimer](../img/cluster_structures.png)

Figure 1. Structures used in the examples on this page: methane dimer (C–C distance 3.6 Å), water dimer and cyclic water trimer. The dotted lines are hydrogen bonds.

## 3. Dispersion

Second-order perturbation theory describes two distant molecules whose electrons move in a correlated way. Both are excited at the same time by the interaction *V*:

$$
E_{\mathrm{disp}} = -\sum_{m\neq 0}\sum_{n\neq 0}\frac{\left|\langle 0_{\mathrm{A}}0_{\mathrm{B}}|V|m_{\mathrm{A}}n_{\mathrm{B}}\rangle\right|^2}{(E_m^{\mathrm{A}}-E_0^{\mathrm{A}})+(E_n^{\mathrm{B}}-E_0^{\mathrm{B}})}
$$

Every term lowers the energy, so dispersion between molecules in their ground states is always attractive. The dipole part of *V* goes as *R*⁻³, and its square gives −*C*<sub>6</sub>/*R*⁶. The next terms are −*C*<sub>8</sub>/*R*⁸ and −*C*<sub>10</sub>/*R*¹⁰.

The coefficient follows from properties of the single molecules, their polarizabilities at imaginary frequency [1]:

$$
C_6 = \frac{3}{\pi}\int_0^\infty \alpha_{\mathrm{A}}(i\omega)\,\alpha_{\mathrm{B}}(i\omega)\,d\omega
$$

This is the origin of the tables in D3 and D4. London's older formula [2] uses only the static polarizability and the ionization energy *I*:

$$
C_6 \approx \frac{3}{2}\,\alpha_{\mathrm{A}}\alpha_{\mathrm{B}}\,\frac{I_{\mathrm{A}}I_{\mathrm{B}}}{I_{\mathrm{A}}+I_{\mathrm{B}}}
$$

It shows why large, soft atoms such as iodine attract each other strongly. For two methane molecules, a polarizability of 16.8 and an ionization energy of 14.2 eV (PBE0) give *C*<sub>6</sub> = 111. The value from the D3 tables is 128 (atomic units).

![Interaction energy of two methane molecules](../img/methane_dimer.png)

Figure 2. Two methane molecules that face each other with 3 hydrogen atoms each. PBE values are PBE/def2-QZVPP. CCSD(T) is an estimate for the complete basis set, from extrapolated MP2 and DLPNO-CCSD(T) with counterpoise correction (section 6).

Methane has neither charge nor dipole, so nearly all of the attraction is dispersion. The minimum of CCSD(T) is −0.51 kcal/mol. PBE gives −0.17 kcal/mol, and PBE-D3(BJ) −0.68 kcal/mol.

### Many-body dispersion

Dispersion is not strictly additive either. The leading correction for 3 atoms is the Axilrod–Teller term [3]:

$$
E_{\mathrm{ABC}} = C_9\,\frac{1+3\cos\theta_{\mathrm{A}}\cos\theta_{\mathrm{B}}\cos\theta_{\mathrm{C}}}{(R_{\mathrm{AB}}R_{\mathrm{BC}}R_{\mathrm{CA}})^3}
$$

The angles are those of the triangle. The term is repulsive for a compact triangle and attractive for 3 atoms in a row. It is small for a pair of small molecules, and matters for large complexes, molecular crystals and layered materials. The many-body dispersion method (MBD) goes further and treats all atoms as coupled oscillators [4].

## 4. Exchange repulsion

When two closed shells overlap, the Pauli principle forbids their electrons to share the same region. The orbitals must stay orthogonal, which raises the kinetic energy. The repulsion follows the overlap, so it decays roughly exponentially:

$$
E_{\mathrm{exch}} \approx A\,e^{-BR}
$$

It sets the size of molecules, that is, the van der Waals radii. The *R*⁻¹² term of a Lennard-Jones potential is chosen for convenience, and is too steep at short distance.

At the same distances the series in *R*<sup>−*n*</sup> stops being valid. The formulas of dispersion corrections therefore multiply each term by a damping function or shift the distance, so that the energy stays finite. This part has no exact form, and is fitted for each functional.

## 5. Energy decomposition

SAPT takes the separate molecules as the starting point and the interaction between them as the perturbation, and adds antisymmetry [5]. Up to second order,

$$
E_{\mathrm{int}} = E_{\mathrm{elst}}^{(1)} + E_{\mathrm{exch}}^{(1)} + E_{\mathrm{ind}}^{(2)} + E_{\mathrm{exch\text{-}ind}}^{(2)} + E_{\mathrm{disp}}^{(2)} + E_{\mathrm{exch\text{-}disp}}^{(2)} + \delta_{\mathrm{HF}}
$$

*δ*<sub>HF</sub> collects higher orders of induction from a Hartree–Fock calculation. The total energy of the complex never appears, so the result has no basis set superposition error. There are several levels, which differ in how they treat correlation inside each molecule [6]:

| Level | Description of the molecules | Use |
| :--- | :--- | :--- |
| SAPT0 | HF | Large systems; relies on error cancellation |
| SAPT(DFT) | DFT, with a corrected potential | Good accuracy at moderate cost |
| SAPT2+(3) and higher | HF with correlation corrections | Small systems |

Other methods divide the energy of the whole complex. EDA goes through intermediate wavefunctions [7], and LED divides the local pair energies of DLPNO-CCSD(T) [8].

The total interaction energy is well defined, but its parts are not. Keep these limits in mind.

- Methods differ most in what they call charge transfer, polarization and orbital interaction. Compare values from one method only
- At short distance the parts become large and cancel each other. For covalent bonds the picture of separate molecules fails
- The parts change with the geometry. Compare similar distances, or follow a whole curve

## 6. Basis sets and interaction energies

Interaction energies are small differences of large numbers. With a finite basis set, 2 errors remain: the borrowing of functions from the partner (BSSE), and the poor description of correlation and of the outer region of the density.

The counterpoise method calculates the molecules in the basis set of the whole complex, shown here by the superscript:

$$
\Delta E^{\mathrm{CP}} = E_{\mathrm{AB}}^{\mathrm{AB}} - E_{\mathrm{A}}^{\mathrm{AB}} - E_{\mathrm{B}}^{\mathrm{AB}}
$$

![Water dimer against the basis set](../img/counterpoise.png)

Figure 3. Interaction energy of the water dimer against the size of the basis set, with and without counterpoise correction. The O–O distance is 2.91 Å (MP2/aug-cc-pVTZ).

| Basis set | MP2 (kcal/mol) | MP2, counterpoise | PBE0 (kcal/mol) | PBE0, counterpoise |
| :--- | ---: | ---: | ---: | ---: |
| aug-cc-pVDZ | −5.27 | −4.42 | −5.17 | −4.96 |
| aug-cc-pVTZ | −5.22 | −4.75 | −4.99 | −4.95 |
| aug-cc-pVQZ | −5.16 | −4.92 | −5.00 | −4.99 |

Without diffuse functions the error is large even for DFT: with cc-pVTZ, PBE0 is too strong by 1.3 kcal/mol before the correction. Diffuse functions (aug-) help more than the next larger basis set.

The two methods behave differently after the correction. PBE0 is then converged to about 0.1 kcal/mol with the smallest basis set. MP2 is not: the counterpoise values approach the limit from the weak side, because the correction removes only the borrowed functions and not the missing correlation. A corrected value in a small basis set can therefore be further from the limit than an uncorrected one, as with aug-cc-pVDZ here.

### Extrapolation

The correlation energy approaches its limit slowly, as the inverse cube of the cardinal number *X* (3 for triple zeta, 4 for quadruple zeta) [9]. Two calculations give an estimate of the limit:

$$
E_{\mathrm{corr}}^{\mathrm{CBS}} = \frac{X^3E_{\mathrm{corr}}(X) - Y^3E_{\mathrm{corr}}(Y)}{X^3-Y^3}
$$

The HF energy converges much faster and is taken from the larger basis set or extrapolated separately. For the water dimer, the counterpoise-corrected MP2 values with cc-pVTZ and cc-pVQZ (−4.49 and −4.78 kcal/mol) extrapolate to −4.97 kcal/mol, and those with the aug-cc-pV*X*Z sets of the same size to −5.02 kcal/mol.

CCSD(T) is too expensive for large basis sets. Since the difference between CCSD(T) and MP2 depends little on the basis set, it is calculated in a smaller one and added to the MP2 limit. Figure 2 was made in this way, with the difference from aug-cc-pVTZ.

DFT converges like HF. A triple-zeta set with diffuse functions, or a quadruple-zeta set, is usually enough without extrapolation.

## 7. From the interaction to the binding free energy

The free energy of binding in solution is a sum of terms with different signs:

$$
\Delta G_{\mathrm{bind}} = \Delta E_{\mathrm{int}} + \Delta E_{\mathrm{def}} + \Delta G_{\mathrm{RRHO}} + \Delta\Delta G_{\mathrm{solv}}
$$

- Δ*E*<sub>def</sub> is the energy to bring the molecules from their own best shape into that of the complex. It is never negative
- Δ*G*<sub>RRHO</sub> contains the zero-point energy, the thermal energy and the entropy
- ΔΔ*G*<sub>solv</sub> is the solvation free energy of the complex minus those of the molecules. Polar groups lose their solvent when they bind, so it is usually positive for hydrogen bonds and salt bridges in water

The sum is much smaller than its terms. For a set of 13 host–guest complexes, the free energies of association lie between 0 and −21 kcal/mol, while dispersion alone contributes −5 to −60 kcal/mol. With all terms calculated carefully, an average error of about 2 kcal/mol remained [10].

The harmonic approximation is poor for the soft vibrations of a complex: the entropy diverges as the frequency goes to 0. Vibrations below about 100 cm⁻¹ are therefore treated partly as rotations (quasi-RRHO).

### Hydrogen bonds and stacking

In a hydrogen bond D–H···A, electrostatics favors a linear arrangement. In addition, a lone pair of A donates a little into the empty σ\* orbital of D–H [11]. This makes the D–H bond longer and lowers its stretching frequency, which can be seen in the infrared spectrum.

Stacking of aromatic rings is a balance. Dispersion pulls the rings on top of each other. The quadrupoles and the exchange repulsion disfavor a perfect overlap, so the rings shift sideways or stand in a T shape [12].

| Benzene dimer | PBE (kcal/mol) | PBE-D3(BJ) (kcal/mol) | CCSD(T) [13] (kcal/mol) |
| :--- | ---: | ---: | ---: |
| Sandwich, 3.9 Å | 1.2 | −1.9 | −1.8 |
| Parallel displaced, 3.6 Å and 1.6 Å | 0.8 | −2.8 | −2.8 |
| T-shaped, 5.0 Å | −0.4 | −2.8 | −2.7 |

The DFT values are for the fixed geometries in the table, with def2-QZVPP. The CCSD(T) values are from the literature. Without dispersion, the 2 stacked arrangements are not bound at all. With D3(BJ), all 3 values agree with CCSD(T) within 0.2 kcal/mol. The 2 best arrangements are nearly equal in energy, so in proteins and crystals the surroundings decide which one is found.

## 8. Continuum models

### Born and Onsager

An ion of charge *q* in the center of a sphere of radius *a* is the simplest case [14]:

$$
\Delta G_{\mathrm{elec}} = -\left(1-\frac{1}{\varepsilon}\right)\frac{q^2}{2a}
$$

For a dipole in the center of the sphere, Onsager's model gives [15]

$$
\Delta G_{\mathrm{elec}} = -\frac{\varepsilon-1}{2\varepsilon+1}\,\frac{\mu^2}{a^3}
$$

if the dipole is fixed. A real molecule is polarized by the field it creates in the solvent. Its dipole grows, and the energy goes down further.

![Electrostatic solvation energy against the permittivity](../img/permittivity.png)

Figure 4. Electrostatic solvation energy from C-PCM (PBE0/def2-TZVPD), as a share of the limit for *ε* → ∞. The limit is estimated from the value at *ε* = 80. The line is the factor of the Born formula.

| *ε* | Na⁺ (kcal/mol) | Cl⁻ (kcal/mol) | Water (kcal/mol) |
| ---: | ---: | ---: | ---: |
| 2 | −30.5 | −35.6 | −2.9 |
| 4 | −45.7 | −53.6 | −4.5 |
| 20 | −57.9 | −68.2 | −5.8 |
| 80 | −60.2 | −70.9 | −6.1 |

About half of the effect is reached at *ε* = 2, and about 95% at *ε* = 20. The ions follow the Born formula to within 1%, because C-PCM puts a single ion in a sphere (radius 2.72 Å for Na⁺). Between acetone (*ε* about 21) and water, the electrostatic term changes little. Real differences between polar solvents come mostly from hydrogen bonds and other specific contacts.

### Cavities in the shape of the molecule

Modern models build the cavity from spheres around the atoms. The polarized solvent is replaced by a charge *σ* on the surface of the cavity [16]:

$$
\Delta G_{\mathrm{int}} = \int_{\Gamma}\sigma(\mathbf{s})\,V(\mathbf{s})\,d\mathbf{s}
$$

*V* is the potential of the molecule. Half of this energy is spent on polarizing the solvent, so the electrostatic solvation free energy is Δ*G*<sub>elec</sub> = (1/2)Δ*G*<sub>int</sub>. The charge depends on the density of the molecule and changes it in turn, so both are solved together in the SCF (self-consistent reaction field).

| Model | Surface charge | Other terms |
| :--- | :--- | :--- |
| IEF-PCM | Solution for a dielectric | None, unless added |
| C-PCM [17] | Solution for a conductor, multiplied by (*ε* − 1)/*ε* | None, unless added |
| SMD [18] | IEF-PCM or C-PCM, with its own radii | Surface area of each atom times a surface tension |
| ALPB [19] | None: a formula with atomic charges and Born radii | Surface area and hydrogen bonds |

The conductor is simpler to solve than a dielectric, and the error is small for polar solvents. ALPB belongs to the generalized Born models:

$$
\Delta G_{\mathrm{GB}} = -\frac{1}{2}\left(1-\frac{1}{\varepsilon}\right)\sum_{A,B}\frac{q_Aq_B}{f(R_{AB},a_A,a_B)}
$$

The function *f* becomes the Born radius for *A* = *B* and the distance *R*<sub>AB</sub> for distant atoms. ALPB adds a term for the shape of the whole molecule. The cost is negligible, which suits xTB and force fields.

The radii matter as much as the model. In the Born formula, a change of the radius by 5% changes the energy by 5%, which is several kcal/mol for an ion.

## 9. Solvation free energies

The solvation free energy is the change on moving a molecule from the gas into the solvent at the same concentration, usually 1 mol/L in both. SMD in water (M06-2X/def2-TZVP) compares as follows with experiment [20]:

| Molecule | Electrostatic (kcal/mol) | Other terms (kcal/mol) | Total (kcal/mol) | Experiment (kcal/mol) |
| :--- | ---: | ---: | ---: | ---: |
| Methane | −0.7 | 2.8 | 2.1 | 2.0 |
| Benzene | −3.9 | 2.7 | −1.3 | −0.9 |
| Methanol | −7.1 | 2.5 | −4.6 | −5.1 |
| Acetamide | −13.4 | 3.6 | −9.9 | −9.7 |

The electrostatic term alone has the wrong sign for methane and is too large for the others. Making the cavity costs energy, which the attraction by dispersion only partly returns. This is why nonpolar molecules dissolve poorly in water.

### Why ions are difficult

- The energies are large. The value for the proton in water is −265.9 kcal/mol, with an uncertainty of no less than 2 kcal/mol [21]. The [value in the gas phase](REACTION_DETAILS.md#the-proton-and-monatomic-ions) can be calculated. Single ions cannot be measured separately, so all other ions depend on this value
- The nearest solvent molecules are held tightly, and are not a uniform dielectric. The mean error of SMD is 0.6–1.0 kcal/mol for neutral molecules but about 4 kcal/mol for ions [18]
- Anions with a concentrated charge, such as OH⁻, are the worst cases

### Mixing explicit molecules and a continuum

The first shell is calculated explicitly and the rest as a continuum. The added molecules must be accounted for consistently. If *n* water molecules bind to an ion, use a cluster (H₂O)<sub>*n*</sub> as the reactant, not *n* separate molecules. The numbers of hydrogen bonds on both sides are then similar, and the errors cancel. In one study, the mean error for H⁺ was 0.8 kcal/mol with clusters and more than 10 kcal/mol with separate molecules [22]. The standard state of liquid water, 55.3 mol/L, must also be included.

Whether enough molecules were added can be tested only by adding more. For flexible first shells, sampling by MD is better than a single structure.

### Acidity and redox potentials

A thermodynamic cycle combines an accurate reaction free energy in the gas phase with solvation free energies. For HA → A⁻ + H⁺,

$$
\Delta G_{\mathrm{aq}} = \Delta G_{\mathrm{gas}} + \Delta G_{\mathrm{solv}}(\mathrm{A}^-) + \Delta G_{\mathrm{solv}}(\mathrm{H}^+) - \Delta G_{\mathrm{solv}}(\mathrm{HA})
$$

$$
\mathrm{p}K_{\mathrm{a}} = \frac{\Delta G_{\mathrm{aq}}}{RT\ln 10}
$$

All terms refer to 1 mol/L. At 298 K, an error of 1.36 kcal/mol changes p*K*<sub>a</sub> by 1 unit, so a direct calculation is often wrong by several units [23]. An exchange of the proton with a similar acid of known p*K*<sub>a</sub> removes the value of the proton and most of the error for the ion:

$$
\mathrm{HA} + \mathrm{Ref}^- \rightarrow \mathrm{A}^- + \mathrm{HRef}
$$

The potential of a reduction with *n* electrons follows in the same way:

$$
E^\circ = -\frac{\Delta G_{\mathrm{aq}}}{nF} - E_{\mathrm{abs}}(\mathrm{SHE})
$$

*E*<sub>abs</sub>(SHE) is the absolute potential of the standard hydrogen electrode, for example 4.28 V [24]. Published values range up to 4.44 V, depending on the value for the proton and on the convention for the electron. Use one that matches the other terms, or compare with a similar couple of known potential.

## References

1. H. B. G. Casimir, D. Polder, *Phys. Rev.* **1948**, *73*, 360–372. [doi:10.1103/PhysRev.73.360](https://doi.org/10.1103/PhysRev.73.360)
2. F. London, *Z. Phys.* **1930**, *63*, 245–279. [doi:10.1007/BF01421741](https://doi.org/10.1007/BF01421741)
3. B. M. Axilrod, E. Teller, *J. Chem. Phys.* **1943**, *11*, 299–300. [doi:10.1063/1.1723844](https://doi.org/10.1063/1.1723844)
4. A. Tkatchenko, R. A. DiStasio Jr., R. Car, M. Scheffler, *Phys. Rev. Lett.* **2012**, *108*, 236402. [doi:10.1103/PhysRevLett.108.236402](https://doi.org/10.1103/PhysRevLett.108.236402)
5. K. Szalewicz, *WIREs Comput. Mol. Sci.* **2012**, *2*, 254–272. [doi:10.1002/wcms.86](https://doi.org/10.1002/wcms.86)
6. T. M. Parker, L. A. Burns, R. M. Parrish, A. G. Ryno, C. D. Sherrill, *J. Chem. Phys.* **2014**, *140*, 094106. [doi:10.1063/1.4867135](https://doi.org/10.1063/1.4867135)
7. M. J. S. Phipps, T. Fox, C. S. Tautermann, C.-K. Skylaris, *Chem. Soc. Rev.* **2015**, *44*, 3177–3211. [doi:10.1039/C4CS00375F](https://doi.org/10.1039/C4CS00375F)
8. W. B. Schneider, G. Bistoni, M. Sparta, M. Saitow, C. Riplinger, A. A. Auer, F. Neese, *J. Chem. Theory Comput.* **2016**, *12*, 4778–4792. [doi:10.1021/acs.jctc.6b00523](https://doi.org/10.1021/acs.jctc.6b00523)
9. A. Halkier, T. Helgaker, P. Jørgensen, W. Klopper, H. Koch, J. Olsen, A. K. Wilson, *Chem. Phys. Lett.* **1998**, *286*, 243–252. [doi:10.1016/S0009-2614(98)00111-0](https://doi.org/10.1016/S0009-2614(98)00111-0)
10. S. Grimme, *Chem. Eur. J.* **2012**, *18*, 9955–9964. [doi:10.1002/chem.201200497](https://doi.org/10.1002/chem.201200497)
11. A. E. Reed, L. A. Curtiss, F. Weinhold, *Chem. Rev.* **1988**, *88*, 899–926. [doi:10.1021/cr00088a005](https://doi.org/10.1021/cr00088a005)
12. C. A. Hunter, J. K. M. Sanders, *J. Am. Chem. Soc.* **1990**, *112*, 5525–5534. [doi:10.1021/ja00170a016](https://doi.org/10.1021/ja00170a016)
13. M. O. Sinnokrot, E. F. Valeev, C. D. Sherrill, *J. Am. Chem. Soc.* **2002**, *124*, 10887–10893. [doi:10.1021/ja025896h](https://doi.org/10.1021/ja025896h)
14. M. Born, *Z. Phys.* **1920**, *1*, 45–48. [doi:10.1007/BF01881023](https://doi.org/10.1007/BF01881023)
15. L. Onsager, *J. Am. Chem. Soc.* **1936**, *58*, 1486–1493. [doi:10.1021/ja01299a050](https://doi.org/10.1021/ja01299a050)
16. J. Tomasi, B. Mennucci, R. Cammi, *Chem. Rev.* **2005**, *105*, 2999–3094. [doi:10.1021/cr9904009](https://doi.org/10.1021/cr9904009)
17. V. Barone, M. Cossi, *J. Phys. Chem. A* **1998**, *102*, 1995–2001. [doi:10.1021/jp9716997](https://doi.org/10.1021/jp9716997)
18. A. V. Marenich, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2009**, *113*, 6378–6396. [doi:10.1021/jp810292n](https://doi.org/10.1021/jp810292n)
19. S. Ehlert, M. Stahn, S. Spicher, S. Grimme, *J. Chem. Theory Comput.* **2021**, *17*, 4250–4261. [doi:10.1021/acs.jctc.1c00471](https://doi.org/10.1021/acs.jctc.1c00471)
20. D. L. Mobley, J. P. Guthrie, *J. Comput.-Aided Mol. Des.* **2014**, *28*, 711–720. [doi:10.1007/s10822-014-9747-x](https://doi.org/10.1007/s10822-014-9747-x)
21. C. P. Kelly, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2006**, *110*, 16066–16081. [doi:10.1021/jp063552y](https://doi.org/10.1021/jp063552y)
22. V. S. Bryantsev, M. S. Diallo, W. A. Goddard III, *J. Phys. Chem. B* **2008**, *112*, 9709–9719. [doi:10.1021/jp802665d](https://doi.org/10.1021/jp802665d)
23. J. Ho, M. L. Coote, *Theor. Chem. Acc.* **2010**, *125*, 3–21. [doi:10.1007/s00214-009-0667-0](https://doi.org/10.1007/s00214-009-0667-0)
24. A. A. Isse, A. Gennaro, *J. Phys. Chem. B* **2010**, *114*, 7894–7899. [doi:10.1021/jp100402x](https://doi.org/10.1021/jp100402x)
