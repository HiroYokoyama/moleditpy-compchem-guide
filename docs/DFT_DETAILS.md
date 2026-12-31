# DFT in Detail

[日本語](DFT_DETAILS_JP.md) · [Home](../index.html)

This page explains the ideas of [How DFT Came About, and Its Functionals](DFT.md) more deeply: what the exchange-correlation energy contains, which conditions shape a functional, and where the typical errors come from.

## Contents

- [1. From the density back to a wavefunction](#1-from-the-density-back-to-a-wavefunction)
- [2. What the exchange-correlation energy contains](#2-what-the-exchange-correlation-energy-contains)
- [3. The adiabatic connection and hybrid functionals](#3-the-adiabatic-connection-and-hybrid-functionals)
- [4. Exact conditions and the form of a GGA](#4-exact-conditions-and-the-form-of-a-gga)
- [5. Fractional electrons and delocalization](#5-fractional-electrons-and-delocalization)
- [6. Static correlation and broken symmetry](#6-static-correlation-and-broken-symmetry)
- [7. What orbital energies mean](#7-what-orbital-energies-mean)
- [8. Dispersion](#8-dispersion)
- [9. Numerical settings](#9-numerical-settings)
- [References](#references)

## 1. From the density back to a wavefunction

The Hohenberg–Kohn theorems prove that a functional exists, but do not say how to find its value. Levy gave a definition [1]. Among all antisymmetric wavefunctions *Ψ* that give the density *ρ*, take the one with the lowest kinetic and repulsion energy:

$$
F[\rho] = \min_{\Psi\to\rho}\,\langle\Psi|\hat{T}+\hat{V}_{\mathrm{ee}}|\Psi\rangle
$$

The ground state then follows from a second search, this time over densities:

$$
E_0 = \min_{\rho}\left\{F[\rho] + \int v_{\mathrm{ext}}(\mathbf{r})\,\rho(\mathbf{r})\,d\mathbf{r}\right\}
$$

*F* does not contain the nuclei. It is the same functional for every molecule and crystal. Its exact evaluation is as hard as solving the Schrödinger equation, so approximations are needed.

The Kohn–Sham method uses the same search without the repulsion between electrons. The minimum over single determinants *Φ* defines the kinetic energy of noninteracting electrons:

$$
T_{\mathrm{s}}[\rho] = \min_{\Phi\to\rho}\,\langle\Phi|\hat{T}|\Phi\rangle
$$

## 2. What the exchange-correlation energy contains

The exchange-correlation energy is the rest of *F* after *T*<sub>s</sub> and the classical repulsion *J* of the density are taken out:

$$
E_{\mathrm{xc}}[\rho] = \left(T[\rho]-T_{\mathrm{s}}[\rho]\right) + \left(V_{\mathrm{ee}}[\rho]-J[\rho]\right)
$$

| Part | Origin | Sign |
| :--- | :--- | :--- |
| Exchange | Antisymmetry; also cancels the repulsion of an electron with itself in *J* | Negative |
| Correlation, potential energy | Electrons avoid each other | Negative |
| Correlation, kinetic energy | Avoiding each other makes the electrons move faster | Positive, smaller |

Because of the last part, *E*<sub>xc</sub> is not a pure interaction energy.

### The exchange-correlation hole

An electron at ***r*** lowers the probability of finding another one near it. This missing density is the exchange-correlation hole *h*<sub>xc</sub>. The energy is the attraction between the density and the hole:

$$
E_{\mathrm{xc}} = \frac{1}{2}\int \rho(\mathbf{r})\int \frac{h_{\mathrm{xc}}(\mathbf{r},\mathbf{r}')}{|\mathbf{r}-\mathbf{r}'|}\,d\mathbf{r}'\,d\mathbf{r}
$$

The hole here is an average that also covers the kinetic part (section 3). It obeys sum rules. The exchange hole removes exactly 1 electron, and the correlation hole only moves density around:

$$
\int h_{\mathrm{x}}(\mathbf{r},\mathbf{r}')\,d\mathbf{r}' = -1, \qquad \int h_{\mathrm{c}}(\mathbf{r},\mathbf{r}')\,d\mathbf{r}' = 0
$$

The energy depends only on the average of the hole over all directions, not on its exact shape. The hole of LDA comes from a real system, the uniform electron gas, and obeys the sum rules. This is why LDA works better than its simple form suggests [2].

## 3. The adiabatic connection and hybrid functionals

Imagine that the repulsion between electrons is switched on gradually by a factor *λ* from 0 to 1, while the density is kept fixed. *λ* = 0 is the Kohn–Sham system and *λ* = 1 the real one. Then [2, 3]

$$
E_{\mathrm{xc}} = \int_0^1 W_\lambda\,d\lambda, \qquad W_\lambda = \langle\Psi_\lambda|\hat{V}_{\mathrm{ee}}|\Psi_\lambda\rangle - J[\rho]
$$

The integral takes care of the kinetic part, so only the repulsion energy remains to be described.

- At *λ* = 0 the wavefunction is a single determinant, and *W*<sub>0</sub> is exactly the HF exchange energy of the Kohn–Sham orbitals
- As *λ* grows, correlation makes *W*<sub>*λ*</sub> more negative

GGA describes the end near *λ* = 1 well, where the hole is deep and close to the electron. It is worst at *λ* = 0, where the exact answer is known. Mixing in some HF exchange corrects this end. How much depends on how fast *W*<sub>*λ*</sub> changes. With the form

$$
W_\lambda = W_\lambda^{\mathrm{GGA}} + \left(E_{\mathrm{x}}^{\mathrm{HF}}-E_{\mathrm{x}}^{\mathrm{GGA}}\right)(1-\lambda)^{n-1}
$$

the integral gives a share of 1/*n* for HF exchange. Perdew, Ernzerhof and Burke argued that *n* = 4 suits typical molecules, because fourth-order perturbation theory describes their atomization energies well [4]. This is the origin of the 25% in PBE0.

The best share is not the same for every system. If *W*<sub>*λ*</sub> falls steeply at the start, as with strong static correlation, less HF exchange is better. For reaction barriers and charge transfer, more is usually better.

## 4. Exact conditions and the form of a GGA

The exact functional is unknown, but some of its properties are known. They limit the form of an approximation.

| Condition | Content |
| :--- | :--- |
| Uniform density | Agrees with the uniform electron gas |
| Sum rules | The hole integrates to −1 (exchange) and 0 (correlation) |
| Scaling [5] | If the density is compressed uniformly by a factor *γ*, exchange grows by *γ* |
| Lieb–Oxford bound [6] | *E*<sub>xc</sub> cannot be lower than a constant times the integral of *ρ*<sup>4/3</sup> |
| One electron | Exchange cancels *J* exactly, correlation is 0 |

Scaling alone fixes the exchange of LDA to the integral of *ρ*<sup>4/3</sup>. In a GGA, the only freedom left for exchange is a factor *F*<sub>x</sub> that depends on the reduced gradient *s*:

$$
E_{\mathrm{x}}^{\mathrm{GGA}} = \int \rho\,\varepsilon_{\mathrm{x}}^{\mathrm{LDA}}(\rho)\,F_{\mathrm{x}}(s)\,d\mathbf{r}, \qquad s = \frac{|\nabla\rho|}{2(3\pi^2)^{1/3}\rho^{4/3}}
$$

*s* shows how fast the density changes compared with the distance between electrons. PBE [7] uses

$$
F_{\mathrm{x}}(s) = 1 + \kappa - \frac{\kappa}{1+\mu s^2/\kappa}, \qquad \kappa = 0.804,\quad \mu = 0.2195
$$

![Enhancement factors of GGA exchange functionals](../img/enhancement.png)

Figure 1. The factor *F*<sub>x</sub> of four functionals for a density without spin polarization. The dashed line is the limit 1.804 that PBE uses to guarantee the Lieb–Oxford bound.

- *F*<sub>x</sub>(0) = 1 gives the uniform gas. *κ* keeps PBE below the Lieb–Oxford limit at every point
- *μ* sets the rise at small *s*. PBEsol [8] uses 10/81 = 0.1235, the exact value for a slowly varying density. This improves lattice constants and makes atomization energies worse
- B88 [9] was fitted to atoms and keeps rising. It gives good exchange energies for atoms and molecules, but does not keep the bound at large *s*

Atoms have regions with large *s*, and solids mostly small *s*. With one function of *s*, a GGA cannot serve both. Meta-GGA adds the kinetic energy density to tell such regions apart.

## 5. Fractional electrons and delocalization

What is the energy of a system with *N* + *δ* electrons, where *δ* lies between 0 and 1? As an average over a statistical mixture, the exact answer is a straight line between the integers [10]:

$$
E(N+\delta) = (1-\delta)\,E(N) + \delta\,E(N+1)
$$

![Energy against the number of electrons](../img/fractional.png)

Figure 2. Energy against the number of electrons (schematic). The exact result is made of straight lines. GGA gives a curve that sags below them, HF one that bulges above them.

- **GGA** makes fractional charges too stable. Electrons spread over more atoms than they should (delocalization error). Barriers, charge transfer and band gaps come out too small [11]
- **HF** has the opposite error and localizes electrons too much
- Hybrid and range-separated functionals lie in between, because the two errors partly cancel

### The hydrogen molecular ion

H₂⁺ has 1 electron, so there is no correlation, and HF is exact within the basis set. When the bond is stretched, the energy must approach that of one hydrogen atom and a bare proton. In the symmetric solution, each nucleus carries half an electron.

![Dissociation of the hydrogen molecular ion and of the hydrogen molecule](../img/dissociation.png)

Figure 3. (a) H₂⁺ and (b) H₂, both with def2-QZVPP. The zero is a separated hydrogen atom (and a proton) in (a) and 2 atoms in (b), calculated with the same method.

| Method | Error for H₂⁺ at 10 Å (kcal/mol) |
| :--- | ---: |
| HF | 0.0 |
| *ω*B97X [12] | −21.3 |
| PBE0 | −43.1 |
| PBE | −58.5 |

With PBE the energy passes a maximum near 3 Å and falls again, although nothing attracts the fragments at long distance. *ω*B97X uses full HF exchange at long range, which removes the wrong shape of the tail. The error inside each half-filled atom remains.

The same error appears whenever an electron can be shared between distant equivalent places: radical cations, mixed-valence complexes, and charge transfer in large systems.

## 6. Static correlation and broken symmetry

For H₂, the failure is a different one. When the bond is stretched, the exact wavefunction needs 2 configurations ([Wavefunction Methods](WAVEFUNCTION.md#the-hydrogen-molecule-as-an-example)). The restricted Kohn–Sham calculation puts both electrons into one orbital spread over both atoms. Each atom then has half an electron of each spin. The exact energy of such an atom equals that of a normal hydrogen atom, but approximate functionals make it too high.

| At 6 Å | Error (kcal/mol) | ⟨*S*²⟩ |
| :--- | ---: | ---: |
| PBE, restricted | +51.4 | 0 |
| PBE, unrestricted | 0.0 | 1.00 |

In the unrestricted calculation, orbitals of different spin may differ. Beyond a distance between 1.6 and 1.8 Å, a lower solution appears with one spin on each atom. This is a broken-symmetry solution: the energy is good, but the spin density is wrong, because the true singlet has none. ⟨*S*²⟩ = 1 shows a half-and-half mixture of a singlet and a triplet.

This is used for diradicals and coupled metal centers. If the two centers overlap little, the energy of the singlet is estimated from the broken-symmetry energy *E*<sub>BS</sub> and that of the triplet *E*<sub>T</sub>:

$$
E_{\mathrm{S}} \approx 2E_{\mathrm{BS}} - E_{\mathrm{T}}
$$

More HF exchange reduces the error of section 5 and increases that of the restricted solution here. No fixed share removes both [11].

## 7. What orbital energies mean

In HF, Koopmans' theorem relates orbital energies to ionization energies, if the other orbitals do not change. In Kohn–Sham theory the relations are different.

- Janak's theorem [13]: *ε*<sub>*i*</sub> is the derivative of the energy with respect to the occupation of orbital *i*
- With the exact functional, the energy is a straight line, so the highest occupied orbital gives the ionization energy exactly: *ε*<sub>HOMO</sub> = −*I* [10, 14]
- With GGA, the line is curved, and the slope at the integer is too small. The orbital energy lies far above −*I*

The ionization energy can instead be calculated as the difference between two SCF energies (ΔSCF). For water, the experimental vertical value is 12.6 eV:

| Method | −*ε*<sub>HOMO</sub> (eV) | ΔSCF (eV) |
| :--- | ---: | ---: |
| PBE | 7.2 | 12.8 |
| PBE0 | 9.0 | 12.6 |
| *ω*B97X | 11.7 | 12.7 |
| HF | 13.9 | 11.0 |

The energy differences are good with all three functionals; only the orbital energies are not. For HF it is the other way round: errors from relaxation and missing correlation partly cancel in the orbital energy.

At an integer, the slope of the exact energy jumps from −*I* to −*A*, where *A* is the electron affinity. Part of this jump comes from the exchange-correlation potential and is missing from the Kohn–Sham gap ([Why band gaps are too small](PERIODIC_SYSTEMS.md#why-band-gaps-are-too-small)). For the use of orbitals in excited states, see [Excited states](ELECTRONIC_STRUCTURE.md#8-excited-states).

## 8. Dispersion

The hole of a semilocal functional stays near its electron. The attraction of distant fragments, −*C*<sub>6</sub>/*R*⁶, comes from electrons that move together over a long distance, and is missing. The corrections differ in where *C*<sub>6</sub> comes from. The formula of D3 is in [Dispersion corrections](INTERMOLECULAR.md#2-dispersion-corrections).

| Method | Source of the coefficients | Adds to |
| :--- | :--- | :--- |
| D3(BJ) [15] | Tables for each element, by coordination number | Energy after the SCF |
| D4 [16] | As D3, and also by atomic charge | Energy after the SCF |
| VV10 [17] | The density itself, by a double integral over space | Energy, and the SCF if wanted |

D4 is better than D3 where atoms are strongly charged, as in metal compounds. The parameters at short range are fitted for each functional; do not use those of another one. D3 and D4 do not change the orbitals or the density.

## 9. Numerical settings

### Integration grids

*E*<sub>xc</sub> has no closed form and is integrated numerically. Space is divided into regions around the atoms [18], each with spherical shells of points. Meta-GGA functionals react strongly to the grid [19]. The total energy of benzene (def2-TZVP, ORCA 6.1.1), relative to the finest of the 3 grids:

| Functional | `defgrid1` (kcal/mol) | `defgrid2`, the default (kcal/mol) |
| :--- | ---: | ---: |
| PBE0 | −0.04 | 0.01 |
| M06-2X | 0.20 | −0.20 |
| r²SCAN | 0.88 | 0.16 |
| SCAN | −4.53 | −1.76 |

Part of the error cancels in energy differences. Use the same grid for all structures to be compared. A finer grid helps when small imaginary frequencies appear, or when a potential energy curve is not smooth.

### Density fitting

Two-electron integrals are the main cost. Density fitting (RI) expands the density in an auxiliary basis, so that integrals with 4 functions become integrals with 3 [20]:

$$
\rho(\mathbf{r}) \approx \sum_P c_P\,\chi_P(\mathbf{r})
$$

For GGA it saves much time at a very small error. HF exchange needs other methods, such as RIJCOSX in ORCA [21]. The auxiliary basis must match the orbital basis. Do not mix energies with and without the approximation.

### SCF convergence

The orbitals determine the density, and the density determines the orbitals, so the equations are solved by iteration. DIIS combines the results of earlier steps so that the error becomes small [22]. Convergence is difficult when the gap between occupied and empty orbitals is small.

- Start from the orbitals of a smaller basis set or of a simpler functional
- Use damping or a level shift in the first steps
- Check the charge and the spin multiplicity, and the structure

A converged result need not be the lowest one. A stability analysis tests whether a change of the orbitals lowers the energy. It finds, for example, that the restricted solution of stretched H₂ is unstable.

### Spin contamination

Unrestricted calculations give a determinant that is not a pure spin state. Compare ⟨*S*²⟩ with the exact value *S*(*S* + 1): 0.75 for a doublet and 2 for a triplet. A clearly larger value means that higher spin states are mixed in. Kohn–Sham determinants usually show less contamination than HF. In the water cation of section 7, ⟨*S*²⟩ is 0.752 with PBE and 0.757 with HF.

## References

1. M. Levy, *Proc. Natl. Acad. Sci. USA* **1979**, *76*, 6062–6065. [doi:10.1073/pnas.76.12.6062](https://doi.org/10.1073/pnas.76.12.6062)
2. O. Gunnarsson, B. I. Lundqvist, *Phys. Rev. B* **1976**, *13*, 4274–4298. [doi:10.1103/PhysRevB.13.4274](https://doi.org/10.1103/PhysRevB.13.4274)
3. D. C. Langreth, J. P. Perdew, *Solid State Commun.* **1975**, *17*, 1425–1429. [doi:10.1016/0038-1098(75)90618-3](https://doi.org/10.1016/0038-1098(75)90618-3)
4. J. P. Perdew, M. Ernzerhof, K. Burke, *J. Chem. Phys.* **1996**, *105*, 9982–9985. [doi:10.1063/1.472933](https://doi.org/10.1063/1.472933)
5. M. Levy, J. P. Perdew, *Phys. Rev. A* **1985**, *32*, 2010–2021. [doi:10.1103/PhysRevA.32.2010](https://doi.org/10.1103/PhysRevA.32.2010)
6. E. H. Lieb, S. Oxford, *Int. J. Quantum Chem.* **1981**, *19*, 427–439. [doi:10.1002/qua.560190306](https://doi.org/10.1002/qua.560190306)
7. J. P. Perdew, K. Burke, M. Ernzerhof, *Phys. Rev. Lett.* **1996**, *77*, 3865–3868. [doi:10.1103/PhysRevLett.77.3865](https://doi.org/10.1103/PhysRevLett.77.3865)
8. J. P. Perdew, A. Ruzsinszky, G. I. Csonka, O. A. Vydrov, G. E. Scuseria, L. A. Constantin, X. Zhou, K. Burke, *Phys. Rev. Lett.* **2008**, *100*, 136406. [doi:10.1103/PhysRevLett.100.136406](https://doi.org/10.1103/PhysRevLett.100.136406)
9. A. D. Becke, *Phys. Rev. A* **1988**, *38*, 3098–3100. [doi:10.1103/PhysRevA.38.3098](https://doi.org/10.1103/PhysRevA.38.3098)
10. J. P. Perdew, R. G. Parr, M. Levy, J. L. Balduz, *Phys. Rev. Lett.* **1982**, *49*, 1691–1694. [doi:10.1103/PhysRevLett.49.1691](https://doi.org/10.1103/PhysRevLett.49.1691)
11. A. J. Cohen, P. Mori-Sánchez, W. Yang, *Science* **2008**, *321*, 792–794. [doi:10.1126/science.1158722](https://doi.org/10.1126/science.1158722)
12. J.-D. Chai, M. Head-Gordon, *J. Chem. Phys.* **2008**, *128*, 084106. [doi:10.1063/1.2834918](https://doi.org/10.1063/1.2834918)
13. J. F. Janak, *Phys. Rev. B* **1978**, *18*, 7165–7168. [doi:10.1103/PhysRevB.18.7165](https://doi.org/10.1103/PhysRevB.18.7165)
14. C.-O. Almbladh, U. von Barth, *Phys. Rev. B* **1985**, *31*, 3231–3244. [doi:10.1103/PhysRevB.31.3231](https://doi.org/10.1103/PhysRevB.31.3231)
15. S. Grimme, S. Ehrlich, L. Goerigk, *J. Comput. Chem.* **2011**, *32*, 1456–1465. [doi:10.1002/jcc.21759](https://doi.org/10.1002/jcc.21759)
16. E. Caldeweyher, S. Ehlert, A. Hansen, H. Neugebauer, S. Spicher, C. Bannwarth, S. Grimme, *J. Chem. Phys.* **2019**, *150*, 154122. [doi:10.1063/1.5090222](https://doi.org/10.1063/1.5090222)
17. O. A. Vydrov, T. Van Voorhis, *J. Chem. Phys.* **2010**, *133*, 244103. [doi:10.1063/1.3521275](https://doi.org/10.1063/1.3521275)
18. A. D. Becke, *J. Chem. Phys.* **1988**, *88*, 2547–2553. [doi:10.1063/1.454033](https://doi.org/10.1063/1.454033)
19. E. R. Johnson, A. D. Becke, C. D. Sherrill, G. A. DiLabio, *J. Chem. Phys.* **2009**, *131*, 034111. [doi:10.1063/1.3177061](https://doi.org/10.1063/1.3177061)
20. K. Eichkorn, O. Treutler, H. Öhm, M. Häser, R. Ahlrichs, *Chem. Phys. Lett.* **1995**, *240*, 283–290. [doi:10.1016/0009-2614(95)00621-A](https://doi.org/10.1016/0009-2614(95)00621-A)
21. F. Neese, F. Wennmohs, A. Hansen, U. Becker, *Chem. Phys.* **2009**, *356*, 98–109. [doi:10.1016/j.chemphys.2008.10.036](https://doi.org/10.1016/j.chemphys.2008.10.036)
22. P. Pulay, *Chem. Phys. Lett.* **1980**, *73*, 393–398. [doi:10.1016/0009-2614(80)80396-4](https://doi.org/10.1016/0009-2614(80)80396-4)
