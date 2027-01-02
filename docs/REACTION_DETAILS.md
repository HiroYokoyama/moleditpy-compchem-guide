# Reactions and Transition States in Detail

[日本語](REACTION_DETAILS_JP.md) · [Home](../index.html)

This page explains the reactions of [Calculations on Molecules](MOLECULE.md) more deeply: how the energy surface leads to a transition state, how vibrations become free energies, and how free energies become rates. The last section covers electron transfer. The standard methods for structures, barriers and energies are in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#2-molecules-structures-and-energies).

## Contents

- [1. The potential energy surface](#1-the-potential-energy-surface)
- [2. Finding a transition state](#2-finding-a-transition-state)
- [3. From vibrations to free energy](#3-from-vibrations-to-free-energy)
- [4. From free energy to the rate](#4-from-free-energy-to-the-rate)
- [5. Tunneling and isotope effects](#5-tunneling-and-isotope-effects)
- [6. Electron transfer and Marcus theory](#6-electron-transfer-and-marcus-theory)
- [References](#references)

## 1. The potential energy surface

In the Born–Oppenheimer approximation, the electronic energy is a function of the positions of the nuclei. This function is the potential energy surface. Minima are stable structures, and a reaction runs from one minimum to another over the lowest pass between them.

![Potential energy surface of three hydrogen atoms on a line](../img/surface_h3.png)

Figure 1. Energy of H<sub>a</sub> + H<sub>b</sub>H<sub>c</sub> → H<sub>a</sub>H<sub>b</sub> + H<sub>c</sub> with the atoms on a line (CCSD(T)/def2-QZVPP, in kcal/mol above the separated H₂ and H). The orange line is the path of steepest descent from the transition state.

The transition state is the highest point of the path, but the lowest point across it. Here both distances are 0.930 Å, and the barrier is 9.8 kcal/mol.

### The Hessian and normal modes

At a stationary point the first derivatives are 0. The second derivatives, the Hessian, decide its kind. Each element is divided by the masses *m* of the 2 atoms involved:

$$
\tilde{H}_{ij} = \frac{1}{\sqrt{m_i m_j}}\,\frac{\partial^2 E}{\partial x_i\,\partial x_j}, \qquad \tilde{\mathbf{H}}\,\mathbf{q}_k = \lambda_k\,\mathbf{q}_k, \qquad \tilde{\nu}_k = \frac{\sqrt{\lambda_k}}{2\pi c}
$$

The eigenvectors ***q***<sub>*k*</sub> are the normal modes. A molecule of *N* atoms has 3*N* − 6 of them (3*N* − 5 if it is linear); the rest are translation and rotation. If *λ* is negative, the wavenumber is imaginary: the energy falls along this mode. A transition state has exactly 1 such mode, and programs print it as a negative number.

![The imaginary mode of the transition state from HCN to HNC](../img/hcn_ts_mode.png)

Figure 2. The imaginary mode of the transition state of HCN → HNC (1124i cm⁻¹, PBE0/def2-TZVP). Carbon is black, nitrogen blue and hydrogen white. The arrow shows the displacement: hydrogen moves from carbon to nitrogen. Drawn with [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer).

This analysis holds only at a stationary point of the same method. Elsewhere the slope mixes with the curvature.

## 2. Finding a transition state

An optimization to a minimum only has to go down. A transition state must be a maximum in 1 direction and a minimum in all others, so the search needs a good start and a good Hessian [1].

| Method | What it does | Suited to |
| :--- | :--- | :--- |
| Scan | Fixes 1 distance or angle at several values and optimizes the rest | Reactions along 1 clear coordinate; gives a guess |
| Eigenvector following [2] | Goes up along 1 mode of the Hessian and down along all others | The final optimization, from a structure near the transition state |
| NEB [3] | Connects reactant and product by a chain of structures and optimizes the chain | Reactions with known ends and an unknown path |
| NEB-TS [4] | Starts eigenvector following from the highest structure of a loosely converged NEB | The same, up to the exact transition state |

- A scan can miss the transition state if another coordinate changes at the same time. A sudden drop of the energy is a sign of this
- In a NEB, the atoms must have the same order in the reactant and the product
- Calculate the Hessian at the start. The mode to follow must have the largest displacements at the bonds that form and break

### The reaction path

The intrinsic reaction coordinate (IRC) is the path of steepest descent from the transition state in mass-weighted coordinates [5]:

$$
\frac{d\mathbf{x}}{ds} = -\frac{\mathbf{g}}{|\mathbf{g}|}, \qquad x_i = \sqrt{m_i}\,r_i
$$

***g*** is the gradient in these coordinates. The IRC shows which minima the transition state connects. It is not a trajectory: real molecules have kinetic energy and do not follow it exactly.

![Energy along the reaction path of chloride and chloromethane](../img/sn2_path.png)

Figure 3. The IRC of Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻ in the gas phase (*ω*B97X-D3 [6]/def2-TZVPD). One half was calculated; the other is its mirror image. The dashed line is the energy of the separated reactants.

![Structures of the complexes and the transition state](../img/sn2_structures.png)

Figure 4. The complexes at the two ends of the path and the transition state. Chlorine is green. In the transition state, both C–Cl distances are 2.32 Å.

In the gas phase, this S<sub>N</sub>2 reaction first forms a complex, 10.4 kcal/mol below the reactants. The transition state lies 15.1 kcal/mol above the complex, but only 4.7 kcal/mol above the separated reactants. A solvent such as water stabilizes the small chloride ion most, so the well almost disappears and the barrier becomes much higher.

## 3. From vibrations to free energy

The energy *E* of a quantum chemical calculation belongs to nuclei at rest. The free energy *G*, which is compared with experiment, also contains the zero-point vibration and the motion of the molecules at the temperature *T*.

Statistical mechanics gives the free energy from the partition function *q* of 1 molecule, which counts the states that can be reached at the temperature *T*. The more states, the lower *G*:

$$
G = E + E_{\mathrm{ZPE}} - RT\,\ln\frac{q_{\mathrm{trans}}\,q_{\mathrm{rot}}\,q_{\mathrm{vib}}\,q_{\mathrm{el}}}{N_{\mathrm{A}}}, \qquad E_{\mathrm{ZPE}} = \frac{1}{2}N_{\mathrm{A}}\sum_k hc\,\tilde{\nu}_k
$$

The division by *N*<sub>A</sub> is there because the equal molecules of 1 mol cannot be told apart. *G* from this formula is the same as *H* − *TS*.

### The partition function

The 4 parts are taken as independent, and come from an ideal gas, a rigid rotor and harmonic oscillators (RRHO):

$$
q_{\mathrm{trans}} = \left(\frac{2\pi m k_{\mathrm{B}}T}{h^2}\right)^{3/2}V_{\mathrm{m}}, \qquad q_{\mathrm{rot}} = \frac{\sqrt{\pi}}{\sigma}\left(\frac{8\pi^2 k_{\mathrm{B}}T}{h^2}\right)^{3/2}\sqrt{I_A I_B I_C}, \qquad q_{\mathrm{vib}} = \prod_k\frac{1}{1-e^{-hc\tilde{\nu}_k/k_{\mathrm{B}}T}}
$$

*V*<sub>m</sub> is the molar volume of the standard state, *m* the mass of the molecule, *I* the moments of inertia and *σ* the symmetry number. This *q*<sub>rot</sub> is for molecules that are not linear. *q*<sub>vib</sub> counts from the lowest vibrational state. The zero-point energy is added separately as *E*<sub>ZPE</sub> and is not part of it.

| Part | What it needs | *TS* of CH₃Cl (kcal/mol) |
| :--- | :--- | ---: |
| Translation | Mass, standard state | 11.23 |
| Rotation | Structure (moments of inertia), symmetry number | 5.30 |
| Vibration | Frequencies | 0.13 |
| Electrons | Number of electronic states of the lowest energy | 0 |

The values are for 298.15 K and 1 atm. In a small molecule, most of the entropy comes from translation and rotation. The lowest vibration of CH₃Cl, 762 cm⁻¹, is hardly excited at this temperature.

- *q*<sub>el</sub> is 1 for a closed-shell molecule and 2 for a doublet without orbital degeneracy. The factor of 2 lowers *G* by *RT* ln 2 = 0.41 kcal/mol
- The mode with the imaginary frequency of a transition state is left out. Along it the energy has a maximum, so the motion is the reaction and not a vibration

### The symmetry number

*σ* counts the ways to rotate a molecule into a position that looks the same as before, including no rotation at all. CH₃Cl can be turned by 120° about the C–Cl axis, which gives 3. CH₄ has 12. Reflections do not count, because they are not rotations.

The rotational entropy contains −*R* ln *σ*, so *G* contains +*RT* ln *σ*:

| *σ* | 2 | 3 | 6 | 12 |
| :--- | ---: | ---: | ---: | ---: |
| *RT* ln *σ* (298.15 K, kcal/mol) | 0.41 | 0.65 | 1.06 | 1.47 |

Programs take *σ* from the point group, so check the value in the output. In the ORCA outputs of the S<sub>N</sub>2 reaction, 2 values differ from those needed for the rate:

- Complex: the point group was found as C<sub>s</sub> with *σ* = 1. However, no atom is more than 0.001 Å away from a C<sub>3v</sub> structure. The 3 C–H bonds are equal within 0.0001 Å, and the Cl···C–Cl angle is 179.96°. This is numerical error of the optimization, not a real distortion, so *σ* is 3 as in CH₃Cl
- Transition state: the point group was found as D<sub>3h</sub> with *σ* = 6. Half of these rotations exchange the 2 chlorines. The entering and the leaving chlorine are different atoms, so these are left out and *σ* is 3. With 6, Δ*G*<sup>‡</sup> would be 0.41 kcal/mol higher and the rate half as large

### Example: the parts for the S<sub>N</sub>2 reaction

Values relative to Cl⁻ + CH₃Cl (298.15 K, kcal/mol). The entropy of the vibrations was calculated with quasi-RRHO, which is explained next.

| Term | Complex | Transition state |
| :--- | ---: | ---: |
| Electronic energy Δ*E* | −10.42 | +4.73 |
| Zero-point energy | +0.16 | −0.36 |
| Thermal energy of the vibrations | +1.48 | +1.00 |
| Thermal energy of translation, and *pV* | −1.48 | −1.48 |
| Δ*H* | **−10.26** | **+3.89** |
| −*T*Δ*S*: translation | +10.45 | +10.45 |
| −*T*Δ*S*: rotation | −1.47 | −1.39 |
| −*T*Δ*S*: vibration | −3.00 | −1.80 |
| Δ*G* (1 atm) | **−4.27** | **+11.14** |
| Change of the standard state to 1 mol/L | −1.89 | −1.89 |
| Δ*G* (1 mol/L) | **−6.17** | **+9.25** |

Because of rounding, the last digit of a sum can differ.

- Translation: 2 molecules become 1, and the translation of 1 molecule is lost. This is the largest term, 10.45 kcal/mol
- Rotation: Cl⁻ is a single atom and has no rotation to lose. The complex is longer than CH₃Cl and has larger moments of inertia, so the rotational entropy rises
- Vibration: in place of the lost translation, the complex has low vibrations between the molecules (67, 69 and 107 cm⁻¹), which give back part of the entropy. In the transition state the lowest vibration is at 206 cm⁻¹, and less comes back

The net loss of entropy is 6 to 7 kcal/mol. When both molecules are large, rotation is lost too, and the cost is often 10 kcal/mol or more at 1 atm. A reaction that splits 1 molecule into 2 gains about as much.

[`thermochemistry.py`](https://github.com/HiroYokoyama/moleditpy-compchem-guide/blob/main/examples/orca_sn2/thermochemistry.py) calculates this table from the masses, rotational constants and frequencies in the ORCA outputs. [What the output contains](#what-the-output-contains) lists the lines with these values.

### Low frequencies

The entropy of 1 harmonic vibration is

$$
S_{\mathrm{vib}} = R\left[\frac{u}{e^{u}-1} - \ln\left(1-e^{-u}\right)\right], \qquad u = \frac{hc\,\tilde{\nu}}{k_{\mathrm{B}}T}
$$

*k*<sub>B</sub>*T*/*hc* is 207 cm⁻¹ at 298.15 K. For frequencies far below this value,

$$
TS_{\mathrm{vib}} \approx RT\left(1 + \ln\frac{k_{\mathrm{B}}T}{hc\,\tilde{\nu}}\right)
$$

This grows without limit as the frequency goes to 0. At 20 cm⁻¹, *TS* is 1.98 kcal/mol, and every halving of the frequency adds *RT* ln 2 = 0.41.

![Entropy of one vibration against its wavenumber](../img/quasi_rrho.png)

Figure 5. The contribution *TS* of 1 vibration at 298.15 K. The quasi-RRHO curve changes from a free rotor to the harmonic oscillator around 100 cm⁻¹.

Low frequencies are a problem for 2 reasons:

- They are twists about single bonds and motions of whole molecules against each other, which are not harmonic
- Small differences in the settings or the structure can turn 20 cm⁻¹ into 10 cm⁻¹. This alone changes *G* by 0.41 kcal/mol, and the errors of several low modes add up

Grimme's quasi-RRHO treatment mixes the entropy of the oscillator with that of a free rotor [7]:

$$
S = w\,S_{\mathrm{vib}} + (1-w)\,S_{\mathrm{rot}}, \qquad w = \frac{1}{1+(\tilde{\nu}_0/\tilde{\nu})^4}, \qquad \tilde{\nu}_0 = 100\ \mathrm{cm^{-1}}
$$

<details markdown="1">
<summary>Formula for the entropy of free rotation</summary>

The free rotor has the moment of inertia *μ* that belongs to the same frequency:

$$
S_{\mathrm{rot}} = R\left[\frac{1}{2} + \ln\sqrt{\frac{8\pi^3\mu' k_{\mathrm{B}}T}{h^2}}\right], \qquad \mu' = \frac{\mu B_{\mathrm{av}}}{\mu + B_{\mathrm{av}}}, \qquad \mu = \frac{h}{8\pi^2 c\,\tilde{\nu}}
$$

*B*<sub>av</sub> = 10⁻⁴⁴ kg m² keeps *μ* from becoming too large at very low frequencies.

</details>

A simpler way raises all frequencies below 100 cm⁻¹ to 100 cm⁻¹ [8]. *TS* of 1 vibration (298.15 K, kcal/mol) is then

| Wavenumber (cm⁻¹) | Harmonic | Free rotor | *w* | quasi-RRHO | Raised to 100 cm⁻¹ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 2.39 | 1.53 | 0.00 | 1.53 | 1.03 |
| 20 | 1.98 | 1.33 | 0.00 | 1.33 | 1.03 |
| 50 | 1.44 | 1.06 | 0.06 | 1.08 | 1.03 |
| 100 | 1.03 | 0.85 | 0.50 | 0.94 | 1.03 |
| 200 | 0.64 | 0.65 | 0.94 | 0.64 | 0.64 |

Between 10 and 20 cm⁻¹ the values differ by 0.41 for the harmonic formula, by 0.20 for quasi-RRHO and not at all for the raised frequencies. From 200 cm⁻¹ on, all of them are nearly the same.

For the complex above, Δ*G* (1 atm) is −4.8 kcal/mol with the harmonic formula, −4.3 with quasi-RRHO and −4.4 with the raised frequencies. The transition state has no low frequencies, and the 3 ways agree within 0.01 kcal/mol. Use the same treatment and the same reference wavenumber for all structures of a study.

The correction is usually applied to the entropy only. The thermal energy of a harmonic vibration never exceeds *RT* (0.59 kcal/mol) and does not diverge. Some programs correct both, so report which was corrected.

<details markdown="1">
<summary>Processing many structures (GoodVibes)</summary>

GoodVibes [9] is often used for large sets of structures. It reads many outputs of Gaussian, ORCA and other programs and calculates *G* with the same treatment, temperature and standard state for all, which suits automated work:

```
goodvibes *.out --qs grimme -f 100 --conc 1
```

`--qs` is the treatment of low frequencies, `-f` the reference wavenumber (cm⁻¹) and `--conc` the concentration of the standard state (mol/L). The symmetry numbers are taken from the outputs, so correct them in cases like the example above.

</details>

Sometimes a low frequency comes out as a small imaginary one, such as 20i cm⁻¹. Most programs then leave it out, and 1 to 2 kcal/mol of *TS* is missing. Optimize the structure again with a finer grid and tighter convergence.

### Standard state

In a smaller volume, a molecule has less translational entropy, and *G* rises. *V*<sub>m</sub> is *RT*/*p* = 24.5 L/mol for an ideal gas at 1 atm and 298.15 K, and 1 L/mol at 1 mol/L. The change adds the same amount to *G* of every species:

$$
\Delta G^{1\,\mathrm{atm}\to 1\,\mathrm{M}} = RT\,\ln 24.5 = 1.89\ \mathrm{kcal/mol}
$$

Δ*G* of a reaction changes only if the number of molecules changes:

| Reaction | Change of Δ*G* from 1 atm to 1 mol/L (298.15 K) |
| :--- | ---: |
| A → B | 0 |
| A + B → C | −1.89 kcal/mol |
| A + B + C → D | −3.79 kcal/mol |
| A → B + C | +1.89 kcal/mol |

Reactions in solution refer to 1 mol/L. A solvent that takes part as a reactant has its own concentration: 55 mol/L for water, which is another *RT* ln 55 = 2.4 kcal/mol.

The correction only changes the reference concentration. In solution, molecules are surrounded by solvent and do not move as in a gas. The solvation free energy of a solvent model contains this effect only roughly, so the error is larger for reactions that change the number of molecules.

### What the output contains

For each molecule, every term of the table of parts is in the output of the frequency calculation. Reaction energies are not. Subtract the values of the 2 reactants from those of the complex or the transition state. In ORCA 6 the lines are:

<details markdown="1">
<summary>Where each term is in the output (ORCA, Gaussian)</summary>

| Term | Line of the output | In the printed *G* |
| :--- | :--- | :--- |
| Electronic energy *E* | `Electronic energy` | Yes |
| Zero-point energy | `Zero point energy` | Yes |
| Thermal energy of vibration, rotation, translation | `Thermal vibrational / rotational / translational correction` | Yes |
| *pV* = *RT* | `Thermal Enthalpy correction` | Yes |
| *TS* of vibration, rotation, translation | `Vibrational / Rotational / Translational entropy` | Yes |
| Correction of low frequencies (quasi-RRHO) | Part of `Vibrational entropy` | Yes |
| *H* | `Total Enthalpy` | – |
| *G* (1 atm) | `Final Gibbs free energy` | – |
| Change of the standard state to 1 mol/L | None | No |
| Correction of *σ* | The list `sn=` gives *TS* of rotation for each *σ* | Uses the *σ* found by the program |
| Other conformers | None | No |

If the values of `Final Gibbs free energy` are subtracted as they are, only *σ* and the standard state differ from the table of parts.

| Δ*G* (kcal/mol) | Complex | Transition state |
| :--- | ---: | ---: |
| Difference of the printed *G* (1 atm) | −4.92 | +11.55 |
| *σ* changed to 3 | +0.65 | −0.41 |
| Changed to 1 mol/L | −1.89 | −1.89 |
| Total | **−6.17** | **+9.25** |

- No *G* is printed for a monatomic ion such as Cl⁻, which has no frequency calculation. The formulas are in the next section
- With a continuum model (CPCM, SMD), the electronic energy already contains the solvation. Do not add Δ*G*<sub>solv</sub> again
- `Sum of electronic and thermal Free Energies` in Gaussian is also *G* at 1 atm, but low frequencies are treated as harmonic. Use a program such as GoodVibes to change to quasi-RRHO
- `G-E(el)` is *G* minus the electronic energy. Add it to an *E* recalculated at a higher level

</details>

### The proton and monatomic ions

A single atom has no rotation and no vibration, so it needs neither an optimization nor a frequency calculation. Only the translation is added.

The proton has no electrons, so there is no electronic structure to calculate either. *E* is 0, and *G* follows directly. Cl⁻ has electrons, and *E* comes from a single-point calculation.

| 298.15 K, 1 atm (kcal/mol) | H⁺ | Cl⁻ |
| :--- | ---: | ---: |
| *E* | 0 | From the single point |
| Zero-point energy, vibration, rotation | 0 | 0 |
| *H* − *E* = (5/2)*RT* | +1.48 | +1.48 |
| *TS* (translation) | 7.76 | 10.92 |
| *G* − *E* | −6.27 | −9.44 |
| *G* − *E* (1 mol/L) | −4.38 | −7.54 |

<details markdown="1">
<summary>How the values are calculated</summary>

The values come from these formulas. *H* − *E* is the sum of (3/2)*RT* for the translation and *RT* for *pV*:

$$
H - E = \frac{3}{2}RT + RT = \frac{5}{2}RT
$$

$$
TS = RT\left[\ln\left\{\left(\frac{2\pi m k_{\mathrm{B}}T}{h^2}\right)^{3/2}\frac{k_{\mathrm{B}}T}{p}\right\} + \frac{5}{2}\right]
$$

$$
G - E = (H - E) - TS = -RT\,\ln\left\{\left(\frac{2\pi m k_{\mathrm{B}}T}{h^2}\right)^{3/2}\frac{k_{\mathrm{B}}T}{p}\right\}
$$

*m* is the mass of 1 atom and *p* is 1 atm = 101325 Pa. At 298.15 K and 1 atm, only the molar mass *M* (g/mol) remains:

$$
TS = 7.749 + 0.889\,\ln M \quad (\mathrm{kcal/mol}), \qquad G - E = 1.481 - TS
$$

- H⁺ (*M* = 1.007): *TS* = 7.749 + 0.889 × 0.007 = 7.76, *G* − *E* = −6.27
- Cl⁻ (*M* = 35.45): *TS* = 7.749 + 0.889 × 3.568 = 10.92, *G* − *E* = −9.44

For 1 mol/L, add *RT* ln 24.5 = 1.89.

</details>

<details markdown="1">
<summary>Input (ORCA, Cl⁻)</summary>

```
! wB97X-D3 def2-TZVPD TightSCF
* xyz -1 1
Cl 0 0 0
*
```

</details>

- The electrons of an anion are spread out, so use a basis set with diffuse functions
- A radical such as the chlorine atom has a multiplicity of 2, and spin–orbit coupling lowers its energy further, by about 0.8 kcal/mol for chlorine. Closed-shell ions such as Cl⁻ do not need this

For the proton in water, add the experimental hydration free energy, −265.9 kcal/mol, to the value in the gas phase. With 1 mol/L as the reference, this gives −4.4 − 265.9 = −270.3 kcal/mol. H⁺ in water is bound strongly to water molecules, so a bare H⁺ in a continuum model does not give the right value. [Intermolecular forces in detail](INTERMOLECULAR_DETAILS.md#acidity-and-redox-potentials) explains the uncertainty of this number, and how to obtain p*K*<sub>a</sub> without it.

## 4. From free energy to the rate

Transition state theory assumes that the transition state is in equilibrium with the reactants, and that every molecule crossing it goes on to the product [10]:

$$
k = \kappa\,\frac{k_{\mathrm{B}}T}{h}\,(c^\circ)^{1-n}\,e^{-\Delta G^\ddagger/RT}
$$

*n* is the number of reacting molecules, *c*° the standard concentration and *κ* the correction of section 5. For *n* = 2, Δ*G*<sup>‡</sup> must refer to 1 mol/L to give *k* in L/(mol s). The S<sub>N</sub>2 reaction above, counted from the separated reactants of a dilute gas, gives 1 × 10⁶ L/(mol s).

- Δ*G*<sup>‡</sup> starts from the most stable state before the transition state. If a complex or another resting state lies lower than the reactants at the concentrations of the experiment, count from there
- Molecules can turn back after the pass. Variational theory moves the dividing surface along the path to the point where Δ*G* is highest, which matters when the barrier is low or absent [11]
- Diffusion limits reactions in solution to about 10⁹ to 10¹⁰ L/(mol s)

### Selectivity and errors

If two products A and B come from the same reactant, only the difference of the two barriers counts:

$$
\frac{[\mathrm{A}]}{[\mathrm{B}]} = \exp\left(\frac{\Delta G^\ddagger_{\mathrm{B}}-\Delta G^\ddagger_{\mathrm{A}}}{RT}\right)
$$

| Difference (kcal/mol) | Ratio (298 K) | Enantiomeric excess (298 K) | Ratio (373 K) |
| ---: | ---: | ---: | ---: |
| 0.5 | 2.3 | 40% | 2.0 |
| 1 | 5.4 | 69% | 3.9 |
| 2 | 29 | 93% | 15 |
| 3 | 158 | 99% | 57 |

The same table shows what an error in 1 barrier does to a rate: 2 kcal/mol is a factor of 29. Predicting a high selectivity needs differences to about 0.5 kcal/mol. This is possible only because most of the error is common to both transition states.

The Curtin–Hammett principle extends this to reactants with several conformers [12]. If the conformers interconvert much faster than they react, the ratio of the products depends only on the energies of the transition states, not on the populations of the conformers. The main product can come from a rare conformer. Search the conformers of the transition states as carefully as those of the reactants.

### Catalytic cycles

In a cycle, no single step sets the rate. In the energetic span model [13], the turnover frequency depends on 1 intermediate and 1 transition state:

$$
\mathrm{TOF} \approx \frac{k_{\mathrm{B}}T}{h}\,e^{-\delta E/RT}
$$

*δE* is the free energy of the transition state minus that of the intermediate, for the pair that makes it largest. If the transition state comes before the intermediate, the free energy of the whole reaction is added. The two need not belong to the same step.

## 5. Tunneling and isotope effects

Light nuclei can pass through a barrier. The simplest correction uses only the imaginary frequency [14]:

$$
\kappa = 1 + \frac{1}{24}\left(\frac{hc\,|\tilde{\nu}^\ddagger|}{k_{\mathrm{B}}T}\right)^2
$$

For HCN → HNC with 1124i cm⁻¹ it is 2.2 at 298.15 K and 1.4 at 500 K. The formula is meant for small corrections. When *κ* is well above 2, the shape of the whole barrier matters, and methods that tunnel along the path are needed.

### What an isotope changes

Isotopes have the same nuclear charge and differ in mass and nuclear spin. In the Born–Oppenheimer approximation the nuclear masses do not enter the electronic Hamiltonian, so every result of the electronic calculation is the same. Differences first appear when the motion of the nuclei is treated.

| Quantity | Changed by an isotope? | Reason |
| :--- | :--- | :--- |
| Electronic energy, orbitals, electron density, charges | No | Set only by the nuclear charges and positions |
| Equilibrium structure, transition state, Hessian | No | They lie on the same energy surface |
| Frequencies, shapes of the normal modes, zero-point energy | Yes | The Hessian is divided by the masses and diagonalized |
| Rotational constants, rotational and translational entropy | Yes | Moments of inertia and the molecular mass enter |
| Equilibrium constants, rates, tunneling | Yes | They depend on the quantities above and on how easily the barrier is penetrated |
| Bond lengths averaged over vibrations | Slightly | Because of anharmonicity, the average is shorter for a heavier isotope |
| Coupling constants of NMR and EPR | Yes | Proportional to the gyromagnetic ratio of the nucleus. Replacing H by D divides *J* at the same position by 6.5 |
| Chemical shift | Slightly | The shielding is set by the structure alone, but the vibrationally averaged structure changes |
| Structural averages of classical MD | No | In classical statistical mechanics, masses do not enter the distribution of positions |
| Diffusion and vibrations in classical MD | Yes | Masses enter the equations of motion |

<details markdown="1">
<summary>Example: thermochemistry of the isotopes of methane</summary>

The table puts different masses into the same Hessian of methane (*ω*B97X-D3/def2-TZVPD, 298.15 K, harmonic).

| | CH₄ | ¹³CH₄ | CH₃D | CD₄ |
| :--- | ---: | ---: | ---: | ---: |
| Difference in electronic energy (kcal/mol) | 0 | 0 | 0 | 0 |
| Zero-point energy (kcal/mol) | 28.20 | 28.11 | 26.36 | 20.68 |
| Totally symmetric stretch (cm⁻¹) | 3055 | 3055 | | 2161 |
| Entropy (cal mol⁻¹ K⁻¹) | 44.5 | 44.6 | 48.0 | 47.5 |

- The carbon does not move in the totally symmetric stretch, so ¹³C leaves its frequency unchanged. The modes that shift show which atoms move in them
- Replacing one H by D lowers the zero-point energy by about 1.8 kcal/mol. From ¹²C to ¹³C it is 0.1 kcal/mol: the smaller the ratio of masses, the smaller the effect
- CH₃D has a larger entropy than CD₄ because its [symmetry number](#the-symmetry-number) falls from 12 to 3

</details>

Some differences, such as that between the structures of liquid D₂O and H₂O, do not appear in classical MD. They are quantum effects of the nuclei and are treated with [path-integral MD](MD_DETAILS.md#10-quantum-effects-of-the-nuclei).

That the electronic energy is exactly the same is an approximation. The correction for the motion of the nuclei (diagonal Born–Oppenheimer correction) is inversely proportional to their mass. It is 1.62 kcal/mol in CH₄ and 1.31 kcal/mol in CD₄ (HF/cc-pVTZ, [`dboc.py`](https://github.com/HiroYokoyama/moleditpy-compchem-guide/blob/main/examples/orca_ch4_oh/dboc.py)). Most of it comes from the core electrons of carbon and nearly cancels in relative energies. The barrier of CH₄ + OH changes by +0.16 kcal/mol with H and +0.07 kcal/mol with D.

### Input for isotopes

The electronic calculation does not have to be repeated. Optimize and calculate the Hessian once, then change only the masses. The example is CD₄.

<details markdown="1">
<summary>Input (ORCA)</summary>

Write `M` and the mass (u) at the end of the coordinate line. Use the structure optimized for CH₄ as it is, without `Opt`.

```text
! RKS wB97X-D3 def2-TZVPD TightSCF defgrid3 Freq
%pal nprocs 2 end
* xyz 0 1
C   0.00000   0.00000   0.00000   M 12.0
H   0.62869   0.62869   0.62869   M 2.0141
H  -0.62869  -0.62869   0.62869   M 2.0141
H  -0.62869   0.62869  -0.62869   M 2.0141
H   0.62869  -0.62869  -0.62869   M 2.0141
*
```

If the calculation of CH₄ is finished, the Hessian can be reused too. Copy `ch4.hess` to `cd4.hess`, edit the masses in the second column of `$atoms`, and read the file with `orca_vib`.

```text
$atoms
5
 C     12.00000   ...
 H      2.01410   ...
```

```text
orca_vib cd4.hess > cd4_vib.out
```

Both ways give 1013, 1104, 2161 and 2352 cm⁻¹. `orca_vib` prints frequencies and normal modes. If the edited `.hess` is read with `PrintThermoChem`, the old frequencies kept in the file are used, and the thermochemistry remains that of CH₄. For free energies, run `Freq` with the input above that contains `M`.

</details>

<details markdown="1">
<summary>Input (Gaussian)</summary>

Read the checkpoint left by `Opt Freq` of CH₄. After a line with the temperature (K) and the pressure (atm), write the mass numbers in the order of the atoms, one per line.

```text
%Chk=ch4.chk
#P B3LYP/6-31G(d) Freq=(ReadFC,ReadIso) Geom=AllCheck Guess=Read

298.15 1.0
12
2
2
2
2

```

- `ReadFC`: uses the Hessian in the checkpoint. The job takes seconds
- `ReadIso`: reads the temperature, the pressure and the isotopes from the input. The thermochemistry uses the new masses as well
- Blank line: one is needed at the end of the file

To calculate from the start, add the mass number to the element symbols.

```text
C(Iso=12)   0.00000   0.00000   0.00000
H(Iso=2)    0.63120   0.63120   0.63120
```

</details>

The default masses differ between programs. ORCA 6.1 uses atomic weights averaged over natural isotopes (C 12.011, Cl 35.453), and Gaussian the mass of the most abundant isotope (¹²C 12.000, ³⁵Cl 34.969). For isotope effects, specify isotopic masses for both species compared.

The table for methane can be calculated with [`isotopologues.py`](https://github.com/HiroYokoyama/moleditpy-compchem-guide/blob/main/examples/orca_ch4_oh/isotopologues.py).

### Kinetic isotope effect

The electronic energy, and so the Hessian, does not depend on the masses. The effect of deuterium follows from the same calculation with other masses. What remains is a product of ratios of partition functions, as Bigeleisen and Mayer showed for equilibria [15]. An example is CH₄ + OH → CH₃ + H₂O against CD₄ + OH (*ω*B97X-D3/def2-TZVPD, 298.15 K):

![Transition state of CH4 + OH](../img/ch4_oh_ts.png)

Figure 6. Transition state of CH₄ + OH. The moving hydrogen is 1.21 Å from the carbon and 1.31 Å from the oxygen.

| Factor in *k*<sub>H</sub>/*k*<sub>D</sub> | Value |
| :--- | ---: |
| Masses and moments of inertia | 2.15 |
| Zero-point energy | 4.91 |
| Thermally excited vibrations | 0.74 |
| Product | 7.8 |
| Tunneling (Wigner), 2.40 / 1.79 | 1.35 |
| With tunneling | 10.5 |

The rate expressions of Gierczak et al. [16] give 7.3 at this temperature. One reason why the calculation is larger is the [correction to the electronic energy](#what-an-isotope-changes), which the table leaves out. Its difference of 0.09 kcal/mol in the barrier lowers 10.5 to 9.0. The zero-point energy is the largest part: a C–H bond has more of it than a C–D bond, and the bond that breaks has lost most of it at the transition state.

- A large value (about 3 to 7 or more at room temperature) shows that a bond to hydrogen breaks in the step that decides the rate
- A small effect between 0.8 and 1.4 comes from hydrogens near the reaction center (secondary effect)
- The barrier largely cancels in the ratio, so an isotope effect tests the structure of the transition state better than a rate does

## 6. Electron transfer and Marcus theory

The transfer of an electron from one molecule to another has a barrier even when no bond breaks, because the stable structure and the arrangement of the solvent are different before and after the transfer. Marcus theory [17] describes the free energy before and after the transfer by two parabolas of the same shape. The height of the barrier is set by the point where they cross.

$$
\Delta G^\ddagger = \frac{(\lambda+\Delta G^\circ)^2}{4\lambda}
$$

*λ* is the reorganization energy: the energy needed to change the structure and the solvent to those after the transfer without moving the electron. When the electronic coupling *V* between the two states is weak, the rate constant is

$$
k = \frac{2\pi}{\hbar}\,\frac{V^2}{\sqrt{4\pi\lambda k_{\mathrm{B}}T}}\,\exp\left(-\frac{(\lambda+\Delta G^\circ)^2}{4\lambda k_{\mathrm{B}}T}\right)
$$

![Parabolas and rate of Marcus theory](../img/marcus.png)

Figure 7. Free energy parabolas for *λ* = 1 eV (the three on the left) and the rate at 298.15 K (right). Blue is before the transfer, orange after it. The points on the right correspond to the three cases on the left.

- While −Δ*G*° is smaller than *λ*, a more exergonic reaction is faster (normal region)
- At −Δ*G*° = *λ* the barrier disappears and the rate is highest
- When −Δ*G*° is larger than *λ*, a more exergonic reaction is slower (inverted region)

In the inverted region, the quantum effects of vibrations usually keep the real rate from falling as much as this formula predicts.

### Calculating the reorganization energy

*λ* is the sum of a part from the structures of the molecules (inner sphere) and a part from the solvent (outer sphere). For the inner part, the structures of the neutral molecule and the ion are optimized, and a single point with the other charge is calculated at each (four-point method [18]). For the transfer of a hole between two molecules of the same kind, M⁺ + M → M + M⁺, it is

$$
\lambda_{\mathrm{i}} = \left[E_0(\mathrm{R}_+) - E_0(\mathrm{R}_0)\right] + \left[E_+(\mathrm{R}_0) - E_+(\mathrm{R}_+)\right]
$$

*E*<sub>0</sub> and *E*<sub>+</sub> are the energies of the neutral molecule and the cation, and R<sub>0</sub> and R<sub>+</sub> are their optimized structures. The table shows the values for a hole on naphthalene in the gas phase. The structures of both rows were optimized with B3LYP-D3(BJ)/def2-SVP.

| Energies | Neutral term (meV) | Cation term (meV) | *λ*<sub>i</sub> (meV) |
| :--- | ---: | ---: | ---: |
| B3LYP-D3(BJ)/def2-SVP | 89 | 90 | 179 |
| B3LYP/def2-TZVP | 104 | 74 | 177 |

<details markdown="1">
<summary>From the output to the values (ORCA)</summary>

*λ*<sub>i</sub> is not printed. It comes from `FINAL SINGLE POINT ENERGY` in four outputs. In the output of an optimization, use the last one. This is the example of the def2-SVP row.

| Energy (Eh) | Structure of the neutral molecule | Structure of the cation | Difference (meV) |
| :--- | ---: | ---: | ---: |
| Neutral molecule | −385.405694 | −385.402406 | 89 |
| Cation | −385.118181 | −385.121481 | 90 |

1 Eh is 27211.4 meV. The sum of the two differences is 179 meV.

</details>

The two separate terms are biased when the structures and the energies are calculated with different basis sets. In the sum, the bias nearly cancels. To use the separate terms, calculate structures and energies with the same method.

For the transfer of an electron, the anion takes the place of the cation. Anions need a basis set with diffuse functions, such as ma-def2-TZVP. In flexible molecules, *λ*<sub>i</sub> becomes larger when the conformation of the ion differs from that of the neutral molecule, so compare the same conformer.

The solvent part is estimated by treating the two molecules as spheres of radius *a*<sub>1</sub> and *a*<sub>2</sub> whose centers are a distance *R* apart.

$$
\lambda_{\mathrm{o}} = \frac{e^2}{4\pi\varepsilon_0}\left(\frac{1}{2a_1}+\frac{1}{2a_2}-\frac{1}{R}\right)\left(\frac{1}{n^2}-\frac{1}{\varepsilon}\right)
$$

*n* is the refractive index of the solvent and *ε* its relative permittivity. In water (*n*² = 1.78, *ε* = 78.4), for two spheres of radius 3.5 Å in contact (*R* = 7 Å), *λ*<sub>o</sub> is 1.1 eV. In polar solvents, this is often the larger part. In nonpolar solvents such as hexane, *n*² and *ε* are nearly equal and it almost vanishes.

### Electronic coupling

For two molecules of the same kind in a symmetric arrangement, *V* for a hole can be estimated as half the splitting of the HOMO in the dimer. For an electron, the splitting of the LUMO is used. The table shows the values for a hole in two naphthalene molecules stacked directly on top of each other (B3LYP/def2-SVP).

| Distance between the planes (Å) | 3.4 | 3.6 | 3.8 | 4.0 |
| :--- | ---: | ---: | ---: | ---: |
| *V* (meV) | 425 | 315 | 232 | 171 |

*V* decreases exponentially with distance, here by a factor of 0.74 for every 0.2 Å.

- The HOMO and HOMO−1 of the dimer are not always the pair formed from the HOMO of the single molecule. At 3.4 Å above, the HOMO−1 belongs to a pair formed from another orbital, and the partner is the HOMO−2. Check the shape or the symmetry of the orbitals
- When the two molecules differ in orientation or environment, the splitting also contains the difference of their orbital energies, and half of it is not *V*

<details markdown="1">
<summary>From the output to the values (ORCA)</summary>

*V* is not printed. Choose the two orbitals of the pair under `ORBITAL ENERGIES` in the output of the dimer. This is the example at 3.4 Å.

```text
  NO   OCC          E(Eh)            E(eV)    Irrep
  65   2.0000      -0.227897        -6.2014    7-B1g
  66   2.0000      -0.224207        -6.1010   11-B1u
  67   2.0000      -0.196658        -5.3513    7-Au
```

The pair formed from the HOMO of naphthalene is numbers 67 and 65: (6.2014 − 5.3513) ÷ 2 = 0.425 eV. Number 66 comes from the HOMO−1. The symmetry labels on the right appear when `UseSym` is in the input.

</details>

The rate formula above holds when *V* is much smaller than *λ*/4. When *V* reaches *λ*/2, the barrier disappears and the charge spreads over both molecules. Counting *λ*<sub>i</sub> alone, *λ*/2 of naphthalene is 90 meV, so this is the case for all arrangements in the table. For *V* = 10 meV, *λ* = 179 meV and Δ*G*° = 0, *k* at 298.15 K is 7.0 × 10¹¹ s⁻¹.

The files of this example are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_electron_transfer).

## References

1. H. B. Schlegel, *WIREs Comput. Mol. Sci.* **2011**, *1*, 790–809. [doi:10.1002/wcms.34](https://doi.org/10.1002/wcms.34)
2. A. Banerjee, N. Adams, J. Simons, R. Shepard, *J. Phys. Chem.* **1985**, *89*, 52–57. [doi:10.1021/j100247a015](https://doi.org/10.1021/j100247a015)
3. G. Henkelman, B. P. Uberuaga, H. Jónsson, *J. Chem. Phys.* **2000**, *113*, 9901–9904. [doi:10.1063/1.1329672](https://doi.org/10.1063/1.1329672)
4. V. Ásgeirsson, B. O. Birgisson, R. Bjornsson, U. Becker, F. Neese, C. Riplinger, H. Jónsson, *J. Chem. Theory Comput.* **2021**, *17*, 4929–4945. [doi:10.1021/acs.jctc.1c00462](https://doi.org/10.1021/acs.jctc.1c00462)
5. K. Fukui, *Acc. Chem. Res.* **1981**, *14*, 363–368. [doi:10.1021/ar00072a001](https://doi.org/10.1021/ar00072a001)
6. Y.-S. Lin, G.-D. Li, S.-P. Mao, J.-D. Chai, *J. Chem. Theory Comput.* **2013**, *9*, 263–272. [doi:10.1021/ct300715s](https://doi.org/10.1021/ct300715s)
7. S. Grimme, *Chem. Eur. J.* **2012**, *18*, 9955–9964. [doi:10.1002/chem.201200497](https://doi.org/10.1002/chem.201200497)
8. R. F. Ribeiro, A. V. Marenich, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2011**, *115*, 14556–14562. [doi:10.1021/jp205508z](https://doi.org/10.1021/jp205508z)
9. G. Luchini, J. V. Alegre-Requena, I. Funes-Ardoiz, R. S. Paton, *F1000Research* **2020**, *9*, 291. [doi:10.12688/f1000research.22758.1](https://doi.org/10.12688/f1000research.22758.1)
10. H. Eyring, *J. Chem. Phys.* **1935**, *3*, 107–115. [doi:10.1063/1.1749604](https://doi.org/10.1063/1.1749604)
11. D. G. Truhlar, B. C. Garrett, *Annu. Rev. Phys. Chem.* **1984**, *35*, 159–189. [doi:10.1146/annurev.pc.35.100184.001111](https://doi.org/10.1146/annurev.pc.35.100184.001111)
12. J. I. Seeman, *Chem. Rev.* **1983**, *83*, 83–134. [doi:10.1021/cr00054a001](https://doi.org/10.1021/cr00054a001)
13. S. Kozuch, S. Shaik, *Acc. Chem. Res.* **2011**, *44*, 101–110. [doi:10.1021/ar1000956](https://doi.org/10.1021/ar1000956)
14. E. Wigner, *Z. Phys. Chem. B* **1932**, *19*, 203–216. [doi:10.1515/zpch-1932-1920](https://doi.org/10.1515/zpch-1932-1920)
15. J. Bigeleisen, M. Goeppert Mayer, *J. Chem. Phys.* **1947**, *15*, 261–267. [doi:10.1063/1.1746492](https://doi.org/10.1063/1.1746492)
16. T. Gierczak, R. K. Talukdar, S. C. Herndon, G. L. Vaghjiani, A. R. Ravishankara, *J. Phys. Chem. A* **1997**, *101*, 3125–3134. [doi:10.1021/jp963892r](https://doi.org/10.1021/jp963892r)
17. R. A. Marcus, *J. Chem. Phys.* **1956**, *24*, 966–978. [doi:10.1063/1.1742723](https://doi.org/10.1063/1.1742723)
18. S. F. Nelsen, S. C. Blackstock, Y. Kim, *J. Am. Chem. Soc.* **1987**, *109*, 677–682. [doi:10.1021/ja00237a007](https://doi.org/10.1021/ja00237a007)
