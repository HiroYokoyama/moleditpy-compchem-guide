# Using Machine-Learning Potentials

[日本語](INPUT_MLIP_JP.md) · [Home](../index.html)

Optimization, frequencies and MD with a pretrained model in Python, with ethanol as the example. For how the models work and where they fail, see [Machine-Learning Potentials](ML_POTENTIALS.md).

## Contents

- [1. Choosing a model](#1-choosing-a-model)
- [2. Setup](#2-setup)
- [3. Optimization and frequencies](#3-optimization-and-frequencies)
- [4. MD](#4-md)
- [5. Comparing with DFT](#5-comparing-with-dft)
- [6. Fine-tuning](#6-fine-tuning)
- [7. Common problems](#7-common-problems)
- [8. In MoleditPy](#8-in-moleditpy)
- [Official manuals](#official-manuals)
- [References](#references)

## 1. Choosing a model

Table 1. Examples of pretrained models.

| Model | Suited to | Trained on | Charge and spin |
| :--- | :--- | :--- | :--- |
| MACE-OFF23 [1] | Neutral organic molecules (H, C, N, O, F, P, S, Cl, Br, I) | *ω*B97M-D3(BJ)/def2-TZVPPD | Cannot be set |
| AIMNet2 | Organic molecules and ions | *ω*B97M-D3 or B97-3c, depending on the model | Charge is set. For open-shell systems, use the model `aimnet2-nse` |
| UMA (`omol`) | A wide range of molecules, metal complexes | *ω*B97M-V/def2-TZVPD | Both are set |
| MACE-MP-0 | Inorganic crystals | PBE (+*U*) | Cannot be set |

A supported element does not mean that the training data contain structures like yours. The terms of use differ too: MACE-OFF, for example, is not for commercial use.

## 2. Setup

ASE is a Python library that handles structures, MD and the like. Only the part that calculates energies and forces is replaced by the model.

```text
pip install ase mace-torch
```

It also runs without a GPU. In that case, change `device="cuda"` below to `"cpu"`.

## 3. Optimization and frequencies

```python
from ase.build import molecule
from ase.io import read, write
from ase.optimize import BFGS
from ase.vibrations import Vibrations
from mace.calculators import mace_off

atoms = molecule("CH3CH2OH")
atoms.calc = mace_off(model="medium", device="cuda", default_dtype="float64")

BFGS(atoms).run(fmax=0.01)
print("energy", atoms.get_potential_energy())
write("ethanol_opt.xyz", atoms)

vib = Vibrations(atoms, name="vib")
vib.run()
vib.summary()
```

- To use your own structure, replace `molecule(...)` with `read("input.xyz")`
- `fmax`: convergence criterion for the forces (eV/Å)
- `default_dtype`: use `float64` for optimization and frequencies. For long MD, the faster `float32` is also fine

Energies are in eV and lengths in Å. The first 6 frequencies in the list are translations and rotations, close to 0. A large imaginary frequency, marked `i`, means the structure is not a minimum.

The zero of the total energy differs between models. Only differences between values from the same model can be compared.

## 4. MD

The script continues with 10 ps of MD at 500 K and picks structures to examine later.

```python
from ase import units
from ase.io import Trajectory, read, write
from ase.md.langevin import Langevin
from ase.md.velocitydistribution import MaxwellBoltzmannDistribution

MaxwellBoltzmannDistribution(atoms, temperature_K=500)
md = Langevin(atoms, 0.5 * units.fs, temperature_K=500, friction=0.01 / units.fs)
md.attach(Trajectory("md.traj", "w", atoms).write, interval=100)
md.run(20000)
write("snapshots.xyz", read("md.traj", "20::20"))
```

- The time step is 0.5 fs. Bonds to hydrogen are not fixed, so it [cannot be longer than about 1 fs](MOLECULAR_DYNAMICS.md#time-step)
- `friction` sets how strongly the temperature is kept. If it is too large, the molecules move too slowly

For crystals and liquids, check that `atoms` has its box and periodic boundaries (`cell`, `pbc`) set.

## 5. Comparing with DFT

Recalculate the structures with the DFT settings the model was trained on. In ORCA:

```text
! wB97M-D3BJ def2-TZVPPD TightSCF EnGrad
* xyzfile 0 1 snapshot.xyz
```

Subtract the mean before comparing energies. For 10 structures from the MD, the root-mean-square difference was 0.06 kcal/mol in energy and 0.011 eV/Å in force. For ethanol in this range, the model can replace DFT.

Stretching the C–C bond of ethane with the same model is another matter.

Table 2. Energy of ethane as the C–C bond is stretched (kcal/mol). The rest of the structure is fixed.

| C–C / Å | MACE-OFF23 | DFT |
| ---: | ---: | ---: |
| 1.52 | 0.0 | 0.0 |
| 1.70 | 7.8 | 7.7 |
| 1.90 | 33.8 | 26.5 |
| 2.10 | 89.7 | 47.6 |

Up to 1.7 Å the agreement is good, but at 2.1 Å the model is off by more than 40 kcal/mol, because the training data contain few bonds stretched this far. The calculation still finishes without a warning. For reactions and MD at high temperature, check the structures that actually occur.

The input files and the output are on [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/mace_ethanol).

## 6. Fine-tuning

Where the model does not agree, calculate structures from that range with DFT and train the pretrained model further on them.

1. Choose the missing structures from MD or a reaction path. Start with some tens to hundreds
2. Calculate energies and forces, all with the same DFT settings. The functional and basis set of the original training data are the best choice
3. Collect structures, energies (eV) and forces (eV/Å) in one file in the extended XYZ format
4. Train, and check on structures that were not used in training

```text
mace_run_train --name=my_model \
  --foundation_model=MACE-OFF23_small.model --multiheads_finetuning=False \
  --train_file=train.xyz --valid_fraction=0.2 \
  --energy_key=REF_energy --forces_key=REF_forces --E0s=foundation \
  --lr=0.0001 --batch_size=2 --max_num_epochs=100 \
  --default_dtype=float64 --device=cuda
```

- `--energy_key` and `--forces_key`: the names given to energies and forces in the file
- `--valid_fraction`: the share held back from training to check the errors
- `--lr`: learning rate. If it is too large, the model loses what it had learned

Training on a narrow range can lower the accuracy for other systems. Use the result only for the system it was made for.

## 7. Common problems

Table 3. Symptoms and what to do.

| Symptom | Main cause | What to do |
| :--- | :--- | :--- |
| Optimization does not finish | Rounding in `float32`, flat surface | Use `float64`, loosen `fmax` |
| Molecule breaks during MD | Structure absent from the training data, long time step | Shorten the step, add the structure to the training |
| Energies of ions are wrong | Model without charges | Change to a model that takes the charge |
| No interaction between distant molecules | Distant atoms are not seen | Change to a model with a long-range term |
| Not enough GPU memory | Many atoms | Use a smaller model or `float32` |

## 8. In MoleditPy

How to use MoleditPy and install plugins is explained in [Using MoleditPy](INPUT_MOLEDITPY.md).

Table 4. Plugins for these models.

| Task | Plugin |
| :--- | :--- |
| Calculate with AIMNet2 | [AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator) |
| Calculate with a model trained on OMol25 | [OrbMol Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OrbMol%20Calculator) |
| Analyze MD trajectories | [Trajectory Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Trajectory%20Analysis) |

## Official manuals

For details and the current syntax, see the official manuals.

- [ASE](https://ase-lib.org/)
- [Fine-tuning MACE](https://mace-docs.readthedocs.io/en/latest/guide/finetuning.html)
- [MACE-OFF](https://github.com/ACEsuit/mace-off)
- [MACE-MP](https://github.com/ACEsuit/mace-foundations)
- [AIMNet2](https://github.com/isayevlab/aimnetcentral)
- [UMA](https://huggingface.co/facebook/UMA)

## References

1. D. P. Kovács, J. H. Moore, N. J. Browning, I. Batatia, J. T. Horton, Y. Pu, V. Kapil, W. C. Witt, I.-B. Magdău, D. J. Cole, G. Csányi, *J. Am. Chem. Soc.* **2025**, *147*, 17598–17611. [doi:10.1021/jacs.4c07099](https://doi.org/10.1021/jacs.4c07099)
