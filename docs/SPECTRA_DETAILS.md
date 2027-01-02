# Spectra in Detail

[日本語](SPECTRA_DETAILS_JP.md) · [Home](../index.html)

This page explains how to calculate infrared, Raman, NMR, EPR and XPS spectra and compare them with experiment. The files of the calculated examples are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_spectra). The standard method for each spectrum is in [Recommended Methods by Purpose](RECOMMENDED_METHODS.md#3-molecules-spectra-and-excited-states).

## Contents

- [1. What is calculated](#1-what-is-calculated)
- [2. Infrared spectra](#2-infrared-spectra)
- [3. Raman spectra](#3-raman-spectra)
- [4. NMR chemical shifts](#4-nmr-chemical-shifts)
- [5. Spin–spin coupling](#5-spinspin-coupling)
- [6. EPR](#6-epr)
- [7. UV/Vis spectra](#7-uvvis-spectra)
- [8. XPS](#8-xps)
- [9. Comparing with experiment](#9-comparing-with-experiment)
- [References](#references)

## 1. What is calculated

Most spectra follow from the energy differentiated with respect to two quantities.

| Spectrum | Derivative with respect to | Result |
| :--- | :--- | :--- |
| Vibrational frequencies | Atomic positions, atomic positions | Positions of the lines |
| Infrared intensity | Electric field, atomic positions | Change of the dipole moment |
| NMR chemical shift | Magnetic field, nuclear magnetic moment | Shielding constant |
| NMR spin–spin coupling | Two nuclear magnetic moments | Coupling constant *J* |
| EPR g tensor | Magnetic field, electron spin | g value |

Raman intensities need the polarizability, a second derivative with respect to the field, differentiated once more with respect to the positions: a third derivative.

All of these belong to the one structure given to the program. A measured value is an average over vibrations, conformers and solvent, and that difference remains.

## 2. Infrared spectra

### Frequencies

The matrix of second derivatives of the energy (the Hessian), weighted with the atomic masses and diagonalized, gives the harmonic frequencies *ω*. Calculate the Hessian with the same method as the optimization. With another method, the forces are not zero at that structure and the frequencies lose their meaning.

A harmonic frequency is not the same quantity as a measured fundamental *ν*. The real potential is not harmonic, and *ν* of an X–H stretch is about 4% lower than *ω*. The table shows formaldehyde: harmonic frequencies with def2-QZVPP and the measured values [1] (cm⁻¹).

| Vibration | Measured | HF | PBE | B3LYP | PBE0 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| CH₂ out of plane | 1167 | 1338 | 1151 | 1201 | 1205 |
| CH₂ rock | 1249 | 1371 | 1223 | 1267 | 1267 |
| CH₂ scissor | 1500 | 1651 | 1481 | 1532 | 1530 |
| C=O stretch | 1746 | 1994 | 1763 | 1815 | 1850 |
| CH symmetric stretch | 2783 | 3086 | 2790 | 2878 | 2900 |
| CH antisymmetric stretch | 2843 | 3155 | 2836 | 2934 | 2961 |

![The six normal modes of formaldehyde](../img/formaldehyde_modes.png)

Figure 1. Normal modes and harmonic frequencies of formaldehyde (B3LYP). The arrows are the displacements of the atoms, drawn so that the largest has the same length in every mode. Small displacements are hidden inside the atoms. Drawn with [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer).

PBE comes close to experiment because two errors cancel: its harmonic frequencies are too low, and anharmonicity is neglected.

### Scaling factors

Most of the deviation is systematic, so it is corrected with a factor determined for each method and basis set [2]. A fit to the 9 vibrations of water and formaldehyde gives:

| | HF | PBE | B3LYP | PBE0 |
| :--- | ---: | ---: | ---: | ---: |
| Mean absolute error, uncorrected (cm⁻¹) | 268 | 22 | 75 | 99 |
| Scaling factor | 0.892 | 0.994 | 0.966 | 0.954 |
| Mean absolute error, scaled (cm⁻¹) | 28 | 22 | 14 | 28 |

These come from only 9 vibrations. For real work, use published factors fitted to many molecules. The factor for zero-point energies differs from the one for fundamentals.

### Anharmonicity

With the third and fourth derivatives, second-order vibrational perturbation theory (VPT2) gives the fundamentals without any factor [3].

$$
\nu_i = \omega_i + 2x_{ii} + \frac{1}{2}\sum_{j \neq i} x_{ij}
$$

The *x*<sub>*ij*</sub> are the anharmonic constants. Overtones and combination bands follow as well. The Hessian has to be calculated many times, so the method suits small molecules. It cannot be used as it is for soft torsions, or when levels of similar energy mix (Fermi resonance).

VPT2 with B3LYP/def2-QZVPP gives the following for water and formaldehyde (cm⁻¹).

| Molecule | Vibration | Measured [1] | Harmonic | VPT2 | VPT2 − measured |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Water | Bend | 1595 | 1630 | 1577 | −18 |
| Water | OH symmetric stretch | 3657 | 3807 | 3636 | −21 |
| Water | OH antisymmetric stretch | 3756 | 3907 | 3724 | −32 |
| Formaldehyde | CH₂ out of plane | 1167 | 1201 | 1182 | +15 |
| Formaldehyde | CH₂ rock | 1249 | 1268 | 1246 | −3 |
| Formaldehyde | CH₂ scissor | 1500 | 1532 | 1499 | −1 |
| Formaldehyde | C=O stretch | 1746 | 1816 | 1790 | +44 |
| Formaldehyde | CH symmetric stretch | 2783 | 2878 | 2728 | −55 |
| Formaldehyde | CH antisymmetric stretch | 2843 | 2935 | 2771 | −72 |

The mean absolute error drops from 75 to 29 cm⁻¹. What remains includes the error of the functional: the anharmonicity of the C=O stretch is only 26 cm⁻¹, and most of its deviation comes from the harmonic frequency. Near the CH stretches lie levels such as the combination of scissor and rock (2715 cm⁻¹ calculated). VPT2 values are uncertain when levels are this close.

### Intensities and line shapes

The infrared intensity depends on the change of the dipole moment along the vibrational coordinate *Q*.

$$
A \propto \left| \frac{\partial \boldsymbol{\mu}}{\partial Q} \right|^2
$$

The unit is km/mol. C=O and C–O stretches are strong. The symmetric stretches of a molecule with a center of inversion do not appear.

The calculation gives only positions and intensities. To resemble a measured spectrum, each line is given the shape of a Gaussian or Lorentzian of a chosen width. That width is not a calculated result.

![Calculated infrared spectrum of ethyl acetate](../img/ethyl_acetate_ir.png)

Figure 2. Infrared spectrum of ethyl acetate, calculated with r²SCAN-3c. The bars are the calculated lines, and the curve includes the width. Drawn with [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer).

### Isotopes

The Hessian does not depend on the atomic masses. The frequencies of another isotope follow from the same Hessian with different masses. In a diatomic molecule *ω* is inversely proportional to the square root of the reduced mass, so replacing O–H by O–D multiplies the stretching frequency by 0.73. This helps to confirm an assignment.

![Infrared spectra of methane isotopologues](../img/methane_isotopes_ir.png)

Figure 3. Infrared spectra of methane as H is replaced by D step by step (*ω*B97X-D3/def2-TZVPD, harmonic). All five come from the same Hessian and dipole derivatives. The width was added for display.

| Vibration of methane | CH₄ calc. | CD₄ calc. | Ratio | CH₄ exp. | CD₄ exp. | Ratio |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Stretch (infrared active) | 3176 | 2352 | 0.741 | 3019 | 2259 | 0.748 |
| Bend (infrared active) | 1340 | 1013 | 0.756 | 1306 | 996 | 0.763 |
| Totally symmetric stretch (Raman) | 3055 | 2161 | 0.707 | 2917 | 2109 | 0.723 |

Values are in cm⁻¹. The experimental ones are from NIST ([CH₄](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74828&Mask=800), [CD₄](https://webbook.nist.gov/cgi/cbook.cgi?ID=C558203&Mask=800)).

- **Only vibrations that move the replaced atom shift much**: in CH₃D the C–H stretch stays at 3176 cm⁻¹, and a C–D stretch appears at 2300 cm⁻¹. Few other bands lie in this region, so it is a useful marker
- **Ratios agree better than values**: much of the harmonic error is common to H and D. The measured ratio is slightly larger because C–H vibrates with a larger amplitude and is lowered more by anharmonicity
- **Intensities change too**: the stretch of CD₄ has 0.43 times the intensity of CH₄. The dipole derivatives are the same, but heavier atoms move less
- **Lower symmetry gives more bands**: the totally symmetric stretch of CH₄ is absent in the infrared, but the corresponding mode of CH₃D appears at 3090 cm⁻¹

For ¹³C, ¹⁵N and ¹⁸O the ratio of masses is close to 1, and the shifts are small. The stretch of methane falls by about 10 cm⁻¹ with ¹³C. This is smaller than the error of the method, so compare the size of the shift with experiment and not the frequency itself.

The values in the figure can be calculated with [`ir_isotopes.py`](https://github.com/HiroYokoyama/moleditpy-compchem-guide/blob/main/examples/orca_ch4_oh/ir_isotopes.py). See [Input for isotopes](REACTION_DETAILS.md#input-for-isotopes) for how to write the input. Effects on other quantities are listed in [What an isotope changes](REACTION_DETAILS.md#what-an-isotope-changes).

## 3. Raman spectra

Raman intensities depend on the change of the polarizability. For randomly oriented molecules the Raman activity is [4]:

$$
S = 45\,\alpha'^2 + 7\,\gamma'^2
$$

Here *α*′ and *γ*′ are the derivatives of the mean polarizability and of its anisotropy with respect to *Q*. The measured intensity also depends on the wavelength of the laser and on the temperature.

- In a molecule with a center of inversion, vibrations seen in the infrared are absent from the Raman spectrum, and vice versa (mutual exclusion)
- C=C, C≡C and S–S stretches and symmetric ring stretches are strong in Raman
- Polarizabilities need diffuse functions, so use a larger basis set than for frequencies alone
- When the laser is close to an absorption band, certain vibrations are strongly enhanced (resonance Raman). The equation above does not apply then

## 4. NMR chemical shifts

### Shielding and chemical shift

The electrons change the magnetic field at a nucleus by a factor of (1 − *σ*), where *σ* is the shielding constant. The chemical shift is the difference from a reference compound.

$$
\delta \approx \sigma_{\mathrm{ref}} - \sigma
$$

The calculated *σ* must not depend on the choice of origin. The GIAO method [5], with basis functions that depend on the magnetic field, ensures this. Some basis sets, such as pcSseg-*n* [6], are made for shielding constants.

### Why pcSseg-*n* suits shielding constants

The field that the induced electron current produces at the nucleus is weighted with the inverse cube of the distance. The shielding is therefore sensitive to the electrons very close to the nucleus, especially to the shape of the p orbitals. Ordinary basis sets, in contrast, are chosen to lower the energy. The p orbitals near the nucleus contribute little to it, so their description stays coarse.

The pcS-*n* sets, on which pcSseg-*n* is based, change the pc-*n* sets for energies as follows [7].

- One p function with a large exponent, concentrated near the nucleus, is added
- The contraction of the p functions is loosened, so that their shape near the nucleus can change

pcSseg-*n* recasts them in a form that is faster to compute (segmented contraction) [6]. For carbon:

| Basis set | Purpose | s functions | Largest s exponent | p functions | Largest p exponent |
| :--- | :--- | ---: | ---: | ---: | ---: |
| def2-TZVP | Energy | 5 | 13,575 | 3 | 35 |
| pcseg-2 | Energy | 4 | 7,320 | 3 | 34 |
| pcSseg-2 | Shielding | 4 | 7,320 | 5 | 221 |
| pcJ-2 | Spin–spin coupling | 7 | 2,455,340 | 5 | 220 |

The numbers count the contracted sets, taken from the [Basis Set Exchange](https://www.basissetexchange.org/). A larger exponent describes the region closer to the nucleus.

The basis set error of pcSseg-*n* is designed to fall steadily as *n* goes from 1 to 2 and 3. Once it is removed, the remaining deviation can be examined as an error of the functional or the solvent model.

These sets are meant for shielding constants. Infrared frequencies and absorption wavelengths depend little on the electrons near the nucleus and are calculated with ordinary basis sets.

### Example

The table compares ¹³C shifts with values measured in CDCl₃ [8] (ppm). The structures were optimized with PBE0-D3(BJ)/def2-TZVP, and the shieldings calculated with pcSseg-2 and CPCM (chloroform). Only the last column uses def2-SVP.

| Carbon | Measured | HF | PBE | TPSS | B3LYP | PBE0 | PBE0/def2-SVP |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Acetonitrile CH₃ | 1.9 | 1.6 | 0.3 | 2.6 | 0.5 | 1.1 | −0.5 |
| Ethanol CH₃ | 18.4 | 19.9 | 19.6 | 20.1 | 20.2 | 19.4 | 17.5 |
| Acetone CH₃ | 30.9 | 31.3 | 33.9 | 33.3 | 33.7 | 33.8 | 30.0 |
| Methanol CH₃ | 50.4 | 51.2 | 57.9 | 57.3 | 57.0 | 55.9 | 50.2 |
| Ethanol CH₂ | 58.3 | 58.4 | 67.8 | 66.6 | 66.6 | 64.8 | 58.0 |
| 1,4-Dioxane | 67.1 | 65.8 | 75.8 | 73.8 | 74.7 | 72.9 | 64.7 |
| Acetonitrile CN | 116.4 | 135.8 | 127.3 | 125.6 | 129.4 | 131.3 | 116.0 |
| Benzene | 128.4 | 139.2 | 137.6 | 133.8 | 139.4 | 139.4 | 127.4 |
| Acetone CO | 207.1 | 222.3 | 223.4 | 219.9 | 226.1 | 225.1 | 206.7 |
| **Dichloromethane** | 53.5 | 58.0 | 72.9 | 71.9 | 70.7 | 68.5 | 63.4 |
| **Chloroform** | 77.4 | 84.3 | 111.1 | 108.5 | 107.2 | 103.6 | 99.7 |

- The larger the shift, the more the calculated value is too high. The error is roughly proportional to the shift
- The values with def2-SVP are closest to experiment. The error of the small basis set cancels that of the functional, and a larger basis set moves the result away from experiment
- Carbons bonded to chlorine are far off with every functional. Spin–orbit coupling of a heavy atom changes the shielding of its neighbor [9], and these calculations do not include it. The effect is larger still for bromine and iodine

### Correction with a straight line

Systematic errors are removed by fitting a straight line between calculated and measured values of known compounds [10]. For PBE0, a fit to the 9 carbons without chlorine gives:

> *δ* = 0.914 (*σ*<sub>TMS</sub> − *σ*) − 0.04

The mean absolute error falls from 7.4 to 1.1 ppm.

![Differences between calculated and measured chemical shifts](../img/nmr_errors.png)

Figure 4. Errors of the ¹³C chemical shifts with PBE0/pcSseg-2. Circles are referenced to TMS, and squares are corrected with the straight line.

The line has to be determined for each combination of method, basis set, optimization and solvent.

### Averages

NMR measures the average of conformers that interchange quickly. With the fraction *p*<sub>*i*</sub> of conformer *i*, the chemical shift is *δ* = Σ *p*<sub>*i*</sub>*δ*<sub>*i*</sub>. Nuclei that exchange places, such as the three hydrogens of a methyl group, are averaged too.

The shifts of OH and NH hydrogens change greatly with hydrogen bonding, concentration and temperature. A calculation of one molecule cannot reproduce them.

## 5. Spin–spin coupling

The coupling constant *J* between nuclear spins is transmitted by the bonding electrons. Without relativity it is the sum of four terms, and between hydrogens the Fermi contact term is the largest. This term depends on the electron density at the nuclei, so the basis set has to describe the region close to them. The pcJ-*n* sets [11] are made for coupling constants and contain additional s, p, d and f functions with large exponents.

Across three bonds, ³*J*<sub>HH</sub> depends on the dihedral angle *φ* (the Karplus relation [12]).

$$
{}^{3}J(\varphi) = A\cos^2\varphi + B\cos\varphi + C
$$

![Coupling constant of ethane against the dihedral angle](../img/karplus.png)

Figure 5. ³*J*<sub>HH</sub> of ethane (B3LYP/pcJ-2). The points are calculated, and the line is the equation with *A* = 16.5, *B* = −0.9 and *C* = 0.5 Hz.

It is below 1 Hz near 90° and largest at 180°. *J* therefore reveals conformation and stereochemistry. Substituents change *A*, *B* and *C*.

When the C–C bond rotates quickly, the average is seen. For staggered ethane it is (18.0 + 4.4 + 4.4) / 3 = 8.9 Hz.

Ethyl acetate calculated with PBE0/pcJ-2 gives:

| Hydrogen | *δ* calculated (ppm) | *δ* measured [8] (ppm) | *J* calculated (Hz) | *J* measured [8] (Hz) |
| :--- | ---: | ---: | ---: | ---: |
| CH₃CO | 1.97 | 2.05 | | |
| OCH₂ | 4.03 | 4.12 | 7.7 | 7 |
| CH₂CH₃ | 1.23 | 1.26 | 7.7 | 7 |

![Calculated 1H NMR spectrum of ethyl acetate](../img/ethyl_acetate_nmr.png)

Figure 6. ¹H NMR spectrum of ethyl acetate drawn from the calculated *δ* and *J* (400 MHz). Drawn with [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer).

## 6. EPR

For molecules with unpaired electrons, two quantities determine the EPR spectrum.

- The g tensor: the position of the line. Its deviation from the free-electron value 2.0023 comes mainly from spin–orbit coupling [13]
- The hyperfine coupling constant *a*: the splitting of the line, from the interaction between nuclear spin and unpaired electron

The isotropic part of *a* is proportional to the spin density at the nucleus.

$$
a_{\mathrm{iso}} = \frac{2\mu_0}{3h}\, g_e \mu_{\mathrm{B}}\, g_{\mathrm{N}} \mu_{\mathrm{N}}\, \frac{\rho^{\alpha-\beta}(\mathbf{R}_N)}{2S}
$$

Calculated values for the methyl radical (MHz):

| Functional (EPR-III) | *a*(¹H) | *a*(¹³C) |
| :--- | ---: | ---: |
| HF | −122.1 | 162.8 |
| PBE | −64.4 | 65.1 |
| TPSS | −66.3 | 90.9 |
| B3LYP | −65.2 | 81.2 |
| PBE0 | −72.4 | 79.6 |

| Basis set (B3LYP) | *a*(¹H) | *a*(¹³C) |
| :--- | ---: | ---: |
| def2-SVP | −60.7 | 207.6 |
| def2-TZVP | −60.5 | 76.0 |
| def2-QZVPP | −63.0 | 83.8 |
| EPR-II | −66.7 | 85.3 |
| EPR-III | −65.2 | 81.2 |

- The unpaired electron occupies a carbon 2p orbital, whose density at the nucleus is zero. *a* arises from a small spin polarization of the inner electrons, so methods differ strongly
- HF overestimates the spin polarization
- def2-SVP describes the core coarsely and more than doubles the ¹³C value. Use basis sets with a fine description near the nucleus, such as EPR-II and EPR-III

The measured ¹³C value is 38.3 G (107 MHz) [14]. Calculations at the planar structure give much less, because the out-of-plane vibration mixes 2s character into the orbital of the unpaired electron and raises *a*. In the calculations of ref. [14], the planar structure gives 27.0 G and vibration adds about 11 G. For g = 2.0023, 1 G corresponds to 2.80 MHz.

The g values were also calculated with B3LYP/EPR-III.

| Radical | *g*₁ | *g*₂ | *g*₃ | Mean |
| :--- | ---: | ---: | ---: | ---: |
| Methyl | 2.0022 | 2.0029 | 2.0029 | 2.0027 |
| *p*-Benzosemiquinone anion (water, CPCM) | 2.0021 | 2.0055 | 2.0082 | 2.0053 |

The semiquinone has larger g values because much of the spin density is on oxygen, whose spin–orbit coupling is stronger than that of carbon.

Figures 7 and 8 show spectra drawn from the calculated *g* and *a*. Three equivalent hydrogens split the line of the methyl radical into 4 (1:3:3:1). The 4 hydrogens of the semiquinone have nearly the same *a* (−6.40 and −6.41 MHz), so 5 lines are seen (1:4:6:4:1).

![Window with the EPR spectrum of the methyl radical](../img/epr_methyl.png)

Figure 7. EPR spectrum of the methyl radical (B3LYP/EPR-III, 9.5 GHz), shown by opening the output in [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer). The red lines are the positions and relative intensities from the calculated values, and the blue curve gives them a width.

![EPR spectrum of the semiquinone](../img/epr_semiquinone.png)

Figure 8. EPR spectrum of the *p*-benzosemiquinone anion, calculated and drawn as in Figure 7.

The line width, the line shape and the microwave frequency are chosen, not calculated.

## 7. UV/Vis spectra

TD-DFT and related methods give excitation energies and oscillator strengths. The errors of the methods and calculated absorption wavelengths of dyes are in [Excited States in Detail](EXCITED_DETAILS.md#11-differences-between-methods).

### Circular dichroism (ECD)

A chiral molecule absorbs left and right circularly polarized light differently. The ECD spectrum plots this difference Δ*ε* against the wavelength. Comparing it with a calculation gives the absolute configuration [15].

The electric transition dipole moment ***μ*** sets the strength of an absorption. The sign and strength in ECD follow from the rotatory strength *R*, which depends on both ***μ*** and the magnetic transition dipole moment ***m***.

$$
R_{0n} = \mathrm{Im}\left(\langle 0|\boldsymbol{\mu}|n\rangle \cdot \langle n|\mathbf{m}|0\rangle\right)
$$

For the mirror image, only the sign of *R* changes.

![ECD spectrum of camphor](../img/camphor_ecd.png)

Figure 9. ECD spectrum of camphor (CAM-B3LYP/def2-TZVPD, gas phase). Gaussians with a standard deviation of 0.2 eV are placed on the rotatory strengths (vertical bars). The line of (1*S*,4*S*) is the calculated (1*R*,4*R*) with the opposite sign.

| n→π\* absorption | Wavelength (nm) | Δ*ε* (M⁻¹ cm⁻¹) |
| :--- | ---: | ---: |
| (1*R*,4*R*), calculated | 284 | +1.3 |
| (1*S*,4*S*), calculated | 284 | −1.3 |
| *S* form, measured in ethanol [16] | 290 | −1.5 |

The calculated sign agrees with experiment. The size of Δ*ε* also depends on the chosen line width.

- **Average over conformers**: the sign can differ between conformers. Camphor has only one. For a flexible molecule, take the [Boltzmann average](#averages) of the spectra of the conformers
- **Do not decide from a single line**: compare the sequence of signs over the whole measured range with both mirror images. The sign of a weak line changes with the functional and basis set
- **Watch the number of states**: below the wavelength of the last calculated state, the spectrum is cut off
- **Compare the two values of *R***: ORCA prints the length and velocity forms. A large difference means that the basis set is too small. Here they are 3.33 and 3.24 (10⁻⁴⁰ cgs) for n→π\*

<details markdown="1">
<summary>Input (ORCA)</summary>

```text
! CAM-B3LYP def2-TZVPD TightSCF
%tddft
 nroots 15
 tda false
end
* xyzfile 0 1 camphor.xyz
```

*R* is in the table `CD SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS` of the output. The files are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_ecd_camphor).

</details>

## 8. XPS

XPS removes core electrons with X-rays and measures their ionization energies (binding energies). Atoms of the same element give different values depending on their neighbors, which is called the chemical shift. The C 1s value is larger for a carbon bonded to atoms that attract electrons. There are two main ways to calculate it.

- **Orbital energies**: the energy of the core orbital with the sign changed. One calculation gives the values of all atoms. The response of the remaining electrons after the ionization (relaxation) is not included
- **ΔSCF**: an SCF calculation of the state with one core electron removed, and the difference of its total energy from that of the neutral molecule. Relaxation is included. Each atom needs its own calculation

The example is the four carbons of ethyl trifluoroacetate. The structure was optimized with r²SCAN-3c. The experimental values are vertical ionization energies measured in the gas phase [17, 18].

![C 1s of ethyl trifluoroacetate](../img/esca.png)

Figure 10. C 1s spectrum of ethyl trifluoroacetate. Blue is ΔSCF (PBE0), and the dashed orange lines are the experimental positions. The carbons are in the same order from the left as in the picture of the molecule. The line width (0.7 eV) is chosen.

| Method | CH₃ (eV) | OCH₂, shift | C=O, shift | CF₃, shift |
| :--- | ---: | ---: | ---: | ---: |
| Orbital energies, HF | 305.84 | 1.96 | 4.88 | 7.79 |
| Orbital energies, PBE0 | 278.52 | 1.81 | 4.02 | 6.86 |
| Orbital energies, B3LYP | 277.11 | 1.80 | 4.06 | 6.92 |
| ΔSCF, PBE0 | 290.75 | 1.66 | 4.20 | 7.27 |
| Experiment [17, 18] | 291.47 | 1.72 | 4.33 | 7.46 |

The shifts are differences from the CH₃ carbon in eV.

<details markdown="1">
<summary>From the output to the values (ORCA)</summary>

The ionization energy is not printed. For ΔSCF, take the difference of the total energies in two outputs. This is the example of the CH₃ carbon.

| Calculation | `FINAL SINGLE POINT ENERGY` (Eh) |
| :--- | ---: |
| Neutral molecule | −605.072649 |
| One electron removed from the 1s of CH₃ | −594.387623 |

The difference, 10.685026 Eh, times 27.2114 is 290.75 eV.

Orbital energies are listed under `ORBITAL ENERGIES` in the output of the neutral molecule. This line is the 1s of CH₃ with PBE0, which gives 278.52 eV after changing the sign.

```text
  NO   OCC          E(Eh)            E(eV)
   8   2.0000     -10.235255      -278.5155
```

The number on the left is the one used in the ΔSCF input to choose the orbital that loses an electron, as in `IonizeAlpha 8`.

</details>

- The orbital energies themselves are more than 10 eV from experiment: too large with HF, too small with PBE0 and B3LYP. The differences between the carbons agree with experiment within 0.6 eV for every method
- With ΔSCF, the values themselves agree with experiment within 1 eV
- In a ΔSCF calculation, check that the core hole is on the intended atom, for example from the spin density. With equivalent atoms, the hole can spread over several of them
- Core orbitals contract when an electron is removed, so use a basis set that lets the core change freely. For ΔSCF in the table, def2-TZVP was decontracted. The orbital energies in the table are from def2-TZVP as it is
- Include relativistic effects for the core levels of heavy elements

Values measured on solids are usually given relative to the Fermi level. They differ from values calculated for molecules, which are relative to the vacuum level, by the work function. Charging of the sample adds a further shift, so compare the differences within one sample, not the values themselves.

X-ray absorption (XAS) measures the energy that lifts a core electron to an empty orbital. TD-DFT for excitations from the core gives energies that are much too low with common functionals. Shift the whole spectrum by a constant to match experiment, then compare the spacing and the intensities of the peaks. ΔSCF values are not systematically too low [19].

The files of this example are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_xps).

## 9. Comparing with experiment

1. Search for conformers and keep all that contribute more than a few percent
2. Optimize the structures and check that there are no imaginary frequencies
3. Calculate the spectrum with a basis set suited to it
4. Correct with a scaling factor or a straight line
5. Average over the conformers
6. Check the conditions of the measurement (solvent, temperature, solid or solution)

If there are several candidate structures, calculate all of them with the same method and see which fits best. When the candidates differ by less than the error of the method, the calculation cannot decide.

| Spectrum | Starting point |
| :--- | :--- |
| Infrared, Raman | B3LYP-D3(BJ) or r²SCAN-3c, scaling factor |
| ¹H and ¹³C shifts | PBE0/pcSseg-2, GIAO, CPCM, corrected with a straight line |
| Spin–spin coupling | PBE0/pcJ-2 |
| EPR | B3LYP/EPR-III |
| XPS | ΔSCF, PBE0/def2-TZVP (decontracted) |

In ORCA, frequencies are requested with `Freq`, shieldings with `NMR`, couplings and EPR with `%eprnmr`, and core ionization with `DeltaSCF` and `%scf IonizeAlpha`. All inputs are in the example folder.

## References

1. T. Shimanouchi, *Tables of Molecular Vibrational Frequencies, Consolidated Volume I*, NSRDS-NBS 39, **1972**. [doi:10.6028/NBS.NSRDS.39](https://doi.org/10.6028/NBS.NSRDS.39)
2. A. P. Scott, L. Radom, *J. Phys. Chem.* **1996**, *100*, 16502–16513. [doi:10.1021/jp960976r](https://doi.org/10.1021/jp960976r)
3. V. Barone, *J. Chem. Phys.* **2005**, *122*, 014108. [doi:10.1063/1.1824881](https://doi.org/10.1063/1.1824881)
4. D. Porezag, M. R. Pederson, *Phys. Rev. B* **1996**, *54*, 7830–7836. [doi:10.1103/PhysRevB.54.7830](https://doi.org/10.1103/PhysRevB.54.7830)
5. K. Wolinski, J. F. Hinton, P. Pulay, *J. Am. Chem. Soc.* **1990**, *112*, 8251–8260. [doi:10.1021/ja00179a005](https://doi.org/10.1021/ja00179a005)
6. F. Jensen, *J. Chem. Theory Comput.* **2015**, *11*, 132–138. [doi:10.1021/ct5009526](https://doi.org/10.1021/ct5009526)
7. F. Jensen, *J. Chem. Theory Comput.* **2008**, *4*, 719–727. [doi:10.1021/ct800013z](https://doi.org/10.1021/ct800013z)
8. H. E. Gottlieb, V. Kotlyar, A. Nudelman, *J. Org. Chem.* **1997**, *62*, 7512–7515. [doi:10.1021/jo971176v](https://doi.org/10.1021/jo971176v)
9. M. Kaupp, O. L. Malkina, V. G. Malkin, P. Pyykkö, *Chem. Eur. J.* **1998**, *4*, 118–126. [doi:10.1002/(SICI)1521-3765(199801)4:1&lt;118::AID-CHEM118&gt;3.0.CO;2-6](https://doi.org/10.1002/%28SICI%291521-3765%28199801%294%3A1%3C118%3A%3AAID-CHEM118%3E3.0.CO%3B2-6)
10. M. W. Lodewyk, M. R. Siebert, D. J. Tantillo, *Chem. Rev.* **2012**, *112*, 1839–1862. [doi:10.1021/cr200106v](https://doi.org/10.1021/cr200106v)
11. F. Jensen, *J. Chem. Theory Comput.* **2006**, *2*, 1360–1369. [doi:10.1021/ct600166u](https://doi.org/10.1021/ct600166u)
12. M. Karplus, *J. Chem. Phys.* **1959**, *30*, 11–15. [doi:10.1063/1.1729860](https://doi.org/10.1063/1.1729860)
13. F. Neese, *J. Chem. Phys.* **2001**, *115*, 11080–11096. [doi:10.1063/1.1419058](https://doi.org/10.1063/1.1419058)
14. A. Y. Adam, A. Yachmenev, S. N. Yurchenko, P. Jensen, *J. Chem. Phys.* **2015**, *143*, 244306. [doi:10.1063/1.4938253](https://doi.org/10.1063/1.4938253)
15. I. Warnke, F. Furche, *WIREs Comput. Mol. Sci.* **2012**, *2*, 150–166. [doi:10.1002/wcms.55](https://doi.org/10.1002/wcms.55)
16. I. da L. Sousa, G. Heerdt, V. F. Ximenes, A. R. de Souza, N. H. Morgon, *J. Braz. Chem. Soc.* **2020**, *31*, 613–618. [doi:10.21577/0103-5053.20190226](https://doi.org/10.21577/0103-5053.20190226)
17. O. Travnikova, K. J. Børve, M. Patanen, J. Söderström, C. Miron, L. J. Sæthre, N. Mårtensson, S. Svensson, *J. Electron Spectrosc. Relat. Phenom.* **2012**, *185*, 191–197. [doi:10.1016/j.elspec.2012.05.009](https://doi.org/10.1016/j.elspec.2012.05.009)
18. O. Travnikova *et al.*, *J. Phys. Chem. A* **2019**, *123*, 7619–7636. [doi:10.1021/acs.jpca.9b05063](https://doi.org/10.1021/acs.jpca.9b05063)
19. N. A. Besley, A. T. B. Gilbert, P. M. W. Gill, *J. Chem. Phys.* **2009**, *130*, 124308. [doi:10.1063/1.3092928](https://doi.org/10.1063/1.3092928)
