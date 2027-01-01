# Calculating Ring Currents (AICD and GIMIC)

[日本語](RING_CURRENT_JP.md) · [Home](../index.html)

How to draw an ACID plot with AICD and obtain the strength of a ring current with GIMIC, starting from Gaussian calculations. The examples are benzene and cyclobutadiene. For other measures of aromaticity, see [Analysis of the Electronic Structure](ANALYSIS.md#9-aromaticity).

## Contents

- [1. Which one to use](#1-which-one-to-use)
- [2. Setup](#2-setup)
- [3. AICD: the Gaussian calculation](#3-aicd-the-gaussian-calculation)
- [4. AICD: drawing the plot](#4-aicd-drawing-the-plot)
- [5. GIMIC: the Gaussian calculation and conversion](#5-gimic-the-gaussian-calculation-and-conversion)
- [6. GIMIC: strength of the current](#6-gimic-strength-of-the-current)
- [7. GIMIC: plotting the current](#7-gimic-plotting-the-current)
- [8. Common problems](#8-common-problems)
- [Official manuals](#official-manuals)
- [References](#references)

## 1. Which one to use

| Program | What it gives | Suited to |
| :--- | :--- | :--- |
| AICD [1, 2] | The ACID isosurface with arrows for the direction of the current | Seeing how far the electrons are delocalized over the whole molecule |
| GIMIC [3] | The strength of the current through a plane (nA/T) and the current density in 3 dimensions | Comparing rings and bonds with numbers |

Both obtain the current induced by a magnetic field from the same perturbation calculation as the shielding constants. Optimize the structure first. Inputs and pictures are simpler when the ring lies in the *xy* plane and the field points along *z*.

## 2. Setup

| Program | Role | Needs |
| :--- | :--- | :--- |
| Gaussian | Shielding calculation | The option used for AICD needs Gaussian 09 D.01 or later |
| AICD | Calculating and drawing ACID | POV-Ray, PovChem 1.00 |
| GIMIC | Calculating the current | CMake, a Fortran compiler and Python |

PovChem is not included in AICD. Download it from its own site and put `povchem.cfg` and `periodic.tab` in the `povchem` folder of AICD. Besides Gaussian, GIMIC reads results of Turbomole, CFOUR, Q-Chem, LSDalton and others.

## 3. AICD: the Gaussian calculation

With `iop(10/93=1)` added to `nmr=csgt`, the data of the current are written to a file.

<details markdown="1">
<summary>Input (Gaussian)</summary>

```text
%nproc=4
%mem=8gb
#p PBE1PBE/Def2TZVP scf=tight int=ultrafine nmr=csgt iop(10/93=1)

cyclobutadiene

0 1
C  0.783146  0.664093  0.000001
…

cyclobutadiene_current.txt

```

</details>

- After the coordinates, leave a blank line and give **the name of the file to write**, then end with another blank line. Without the name, the calculation stops with an error
- Do not add `nosymm`. AICD reads the "Standard orientation" of the output

## 4. AICD: drawing the plot

```bash
AICD -m 2 -s -b 0 0 1 --scale 0.72 --rotate 0 -50 0 --runpovray -c cyclobutadiene_aicd.log
```

| Option | Meaning |
| :--- | :--- |
| `-m 2` | Type of picture: the isosurface with arrows of the current |
| `-s` | Draws a smooth isosurface |
| `-b 0 0 1` | Direction of the magnetic field, perpendicular to the ring |
| `-l 0.05` | Isovalue (default 0.05) |
| `-p 40000` | Number of grid points (default 40000) |
| `--scale`, `--rotate` | Size and orientation |
| `--maxarrowlength` | Leaves out arrows longer than this |
| `--runpovray` | Runs POV-Ray to make the image |
| `-c` | Keeps the POV-Ray files |

Besides the image (PNG), a cube file of ACID (`.cub`) is written. Other visualization programs can open it.

![ACID of benzene and cyclobutadiene](../img/aicd_rings.png)

*Figure 1. ACID isosurface (0.05) and direction of the current, PBE0/def2-TZVP. The blue arrow is the magnetic field.*

Seen from the tip of the field arrow, arrows that run clockwise along the ring are diatropic, and counterclockwise ones paratropic.

- Benzene: above, below and outside the ring, a clockwise current runs around the whole ring. Aromatic
- Cyclobutadiene: above and below the ring, a counterclockwise current runs around it. Antiaromatic. The outer edge carries a current in the opposite direction

In any molecule, part of the current is counterclockwise inside the ring and clockwise outside it. Look at the flow around the whole ring, not at the arrows in one place.

AICD does not draw the arrow of the magnetic field. In `RenderMich.pov`, one of the files kept by `-c`, a line that reads [field.inc](https://github.com/HiroYokoyama/moleditpy-compchem-guide/blob/main/examples/ring_current/field.inc) was added after `object { Pfeile }`, and POV-Ray was run again.

```text
#include "field.inc"
```

Whether the isosurface is connected around the ring depends on the isovalue. Use the same value when comparing molecules, and state it in the caption.

## 5. GIMIC: the Gaussian calculation and conversion

<details markdown="1">
<summary>Input (Gaussian)</summary>

```text
%chk=benzene_gimic.chk
%nproc=4
%mem=8gb
#p PBE1PBE/Def2TZVP scf=tight int=(ultrafine,NoBasisTransform) nosymm nmr=giao iop(10/33=2)
```

</details>

- `iop(10/33=2)`: writes the change of the density matrix caused by the magnetic field
- `NoBasisTransform`: uses the basis functions without transforming them
- `nosymm`: keeps the orientation, so that the input coordinates are also the coordinates in GIMIC

Convert the checkpoint file and read it with the script that comes with GIMIC.

```bash
formchk benzene_gimic.chk benzene_gimic.fchk
python Gaussian2gimic.py -i benzene_gimic.fchk
```

This makes `MOL` (structure and basis set) and `XDENS` (density matrices). Run the next calculations in the folder that has both.

## 6. GIMIC: strength of the current

The current is integrated over a plane that cuts a bond. Lengths are in bohr.

<details markdown="1">
<summary>Input (GIMIC, strength of the current)</summary>

```text
calc=integral
title=""
basis="MOL"
xdens="XDENS"
debug=1
openshell=false
magnet=[0.0, 0.0, 1.0]
Grid(bond) {
 type=gauss
 bond=[1,2]
 fixpoint=4
 distance=1.322
 gauss_order=9
 grid_points=[90, 90, 0]
 height=[-8.0, 8.0]
 width=[-2.28, 8.0]
}
```

| Item | Meaning |
| :--- | :--- |
| `magnet` | Direction of the magnetic field |
| `bond` | Numbers of the 2 atoms of the bond that the plane cuts |
| `fixpoint` | A third atom that defines the plane of the ring |
| `distance` | Distance from the first atom to the plane; half the bond length |
| `height` | Range above and below the ring |
| `width` | Range in the plane of the ring: the negative side to the ring center, the positive side to the outside of the molecule |

The remaining `Advanced` and `Essential` blocks are in the [sample inputs](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/ring_current).

</details>

```bash
gimic benzene_integral.inp > benzene_integral.out
```

The strength is `Induced current (nA/T)` at the end of the output.

<details markdown="1">
<summary>Output (GIMIC)</summary>

```text
    Induced current (au)    :     0.430831
       Positive contribution:     0.608491  (  17.146915 )
       Negative contribution:    -0.177660  (  -5.006342 )

    Induced current (nA/T)  :    12.140574
```

</details>

Table 1. Strength of the ring current (PBE0/def2-TZVP), clockwise positive.

| Molecule | Bond cut | Clockwise (nA/T) | Counterclockwise (nA/T) | Total (nA/T) |
| :--- | :--- | ---: | ---: | ---: |
| Benzene | C–C | 17.1 | −5.0 | +12.1 |
| Cyclobutadiene | Long C–C | 2.7 | −23.6 | −21.0 |
| Cyclobutadiene | Short C–C | 3.5 | −24.3 | −20.8 |

A positive total means aromatic, a negative one antiaromatic, and one close to 0 nonaromatic. Within one ring, the value is almost the same for every bond. The 2 values of cyclobutadiene differ by 0.1 nA/T, which serves as a check of the calculation.

**The sign in the output can change with how the plane is placed.** For the short bond of cyclobutadiene, the counterclockwise current was printed as +20.8. In Table 1, the sign was corrected to match the direction of the current. Check the direction with the plot in the next section or the arrows of AICD.

In fused rings, integrating bond by bond shows which ring the current follows.

## 7. GIMIC: plotting the current

`calc=cdens` writes the vectors of the current density on a grid.

<details markdown="1">
<summary>Input (GIMIC, picture of the current)</summary>

```text
calc=cdens
…
Grid(base) {
 type=even
 origin=[-8.0, -8.0, -4.0]
 ivec=[1.0, 0.0, 0.0]
 jvec=[0.0, 1.0, 0.0]
 lengths=[16.0, 16.0, 8.0]
 grid_points=[65, 65, 33]
}
```

</details>

This makes `jvec.vti` (vectors of the current density), `jmod.vti` (magnitude) and `acid.vti` (ACID). Open them in ParaView to draw streamlines or arrows. PyVista reads them in Python.

![Current density of benzene and cyclobutadiene](../img/gimic_rings.png)

*Figure 2. Current density 2 bohr (1.06 Å) above the plane of the ring. The magnetic field points toward the viewer. The green dashed line is the plane used for the strength of the current.*

Above the ring, the current is clockwise in benzene and counterclockwise in cyclobutadiene.

## 8. Common problems

| Symptom | Cause and remedy |
| :--- | :--- |
| Gaussian stops in the `nmr=csgt iop(10/93=1)` calculation | The name of the file to write is missing at the end of the input. Add it after a blank line below the coordinates |
| AICD cannot read the structure | Remove `nosymm` |
| AICD makes no image | Check that POV-Ray and PovChem are in `PATH`, and that `povchem.cfg` and `periodic.tab` are in place |
| The arrows of the ACID plot overlap | Leave out long arrows with `--maxarrowlength`, or shrink the picture with `--scale` |
| The sign from GIMIC is the opposite of what is expected | Check the direction of the current in a plot |
| The GIMIC value differs greatly between bonds | Check that `width` starts at the ring center and that `distance` is half the bond length. In fused rings, the values can really differ |
| The ring is not perpendicular to the field | Place the ring in the *xy* plane before the calculation, or set `-b` or `magnet` perpendicular to the ring |

## Official manuals

- [ACID and AICD (page of the developing group, with how to obtain it)](https://www.otto-diels-institut.de/herges/pages_en/projects_acid.html)
- [PovChem](https://www.chemicalgraphics.com/paul/Distribution.html)
- [POV-Ray](https://www.povray.org/)
- [GIMIC manual](https://gimic.readthedocs.io/), [GIMIC source code](https://github.com/qmcurrents/gimic)
- [ParaView](https://www.paraview.org/)

## References

1. R. Herges, D. Geuenich, *J. Phys. Chem. A* **2001**, *105*, 3214–3220. [doi:10.1021/jp0034426](https://doi.org/10.1021/jp0034426)
2. D. Geuenich, K. Hess, F. Köhler, R. Herges, *Chem. Rev.* **2005**, *105*, 3758–3772. [doi:10.1021/cr0300901](https://doi.org/10.1021/cr0300901)
3. J. Jusélius, D. Sundholm, J. Gauss, *J. Chem. Phys.* **2004**, *121*, 3952–3963. [doi:10.1063/1.1773136](https://doi.org/10.1063/1.1773136)
