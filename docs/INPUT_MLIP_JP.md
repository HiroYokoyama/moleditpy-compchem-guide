# 機械学習ポテンシャルの使い方

[English](INPUT_MLIP.md) ・ [トップ](../index_JP.html)

学習済みのモデルを Python から使い、構造最適化、振動数、MD を行う方法を、エタノールの例で説明します。仕組みと限界は[機械学習ポテンシャル](ML_POTENTIALS_JP.md)を見てください。

## 目次

- [1. モデルを選ぶ](#1-モデルを選ぶ)
- [2. 準備](#2-準備)
- [3. 構造最適化と振動数](#3-構造最適化と振動数)
- [4. MD](#4-md)
- [5. DFT と比べる](#5-dft-と比べる)
- [6. 追加学習](#6-追加学習)
- [7. よくある問題](#7-よくある問題)
- [8. MoleditPy で使う](#8-moleditpy-で使う)
- [公式マニュアル](#公式マニュアル)
- [参考文献](#参考文献)

## 1. モデルを選ぶ

表 1. 学習済みモデルの例。

| モデル | 向いている系 | 学習に使った計算 | 電荷とスピン |
| :--- | :--- | :--- | :--- |
| MACE-OFF23 [1] | 中性の有機分子（H、C、N、O、F、P、S、Cl、Br、I） | *ω*B97M-D3(BJ)/def2-TZVPPD | 指定できない |
| AIMNet2 | 有機分子とイオン | *ω*B97M-D3 か B97-3c（モデルによる） | 電荷を指定する。開殻の系には `aimnet2-nse` を使う |
| UMA（`omol`） | 広い範囲の分子、金属錯体 | *ω*B97M-V/def2-TZVPD | 両方を指定する |
| MACE-MP-0 | 無機結晶 | PBE（+*U*） | 指定できない |

元素が対応していても、学習データに近い構造があるとは限りません。モデルごとに利用条件も違います。たとえば MACE-OFF は、商用に使えません。

## 2. 準備

ASE は、構造の操作や MD を受けもつ Python のライブラリです。エネルギーと力を計算する部分だけを、モデルに差し替えて使います。

```text
pip install ase mace-torch
```

GPU がなくても動きます。その場合は、以下の `device="cuda"` を `"cpu"` に変えます。

## 3. 構造最適化と振動数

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

- `molecule(...)` の代わりに `read("input.xyz")` とすれば、手持ちの構造を使える
- `fmax`：力の収束条件（eV/Å）
- `default_dtype`：最適化と振動数には `float64` を使う。長い MD では、速い `float32` でもよい

エネルギーの単位は eV、長さは Å です。振動数の一覧では、最初の 6 個が並進と回転で、0 に近い値になります。末尾に `i` が付いた大きな虚振動数があれば、極小点ではありません。

全エネルギーの基準はモデルによって違います。比べられるのは、同じモデルで計算した値どうしの差だけです。

## 4. MD

続けて、500 K で 10 ps の MD を行い、あとで調べる構造を取り出します。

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

- 時間刻みは 0.5 fs。水素を含む結合を固定しないので、[長くても 1 fs 程度まで](MOLECULAR_DYNAMICS_JP.md#時間刻み)
- `friction` は、温度を保つ強さ。大きすぎると分子の動きが遅くなる

結晶や液体では、`atoms` に箱と周期境界（`cell`、`pbc`）が設定されているか確かめます。

## 5. DFT と比べる

取り出した構造を、モデルの学習と同じ条件の DFT で計算し直します。ORCA では次のように書きます。

```text
! wB97M-D3BJ def2-TZVPPD TightSCF EnGrad
* xyzfile 0 1 snapshot.xyz
```

エネルギーは、平均を引いてから比べます。MD から取り出した 10 個の構造では、差の二乗平均平方根が、エネルギーで 0.06 kcal/mol、力で 0.011 eV/Å でした。この範囲のエタノールなら、DFT の代わりに使えます。

同じモデルでエタンの C–C 結合を伸ばすと、結果は変わります。

表 2. エタンの C–C 結合を伸ばしたときのエネルギー（kcal/mol）。ほかの部分の形は固定しています。

| C–C / Å | MACE-OFF23 | DFT |
| ---: | ---: | ---: |
| 1.52 | 0.0 | 0.0 |
| 1.70 | 7.8 | 7.7 |
| 1.90 | 33.8 | 26.5 |
| 2.10 | 89.7 | 47.6 |

1.7 Å まではよく合いますが、2.1 Å では 40 kcal/mol 以上も外れます。学習データに、このように伸びた結合がほとんどないためです。それでも計算は、警告なしに終わります。反応や高温の MD では、実際に通る構造で確かめる必要があります。

入力ファイルと出力は [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/mace_ethanol) に置いてあります。

## 6. 追加学習

合わない範囲があれば、その範囲の構造を DFT で計算し、学習済みモデルに追加で学習させます。

1. MD や反応経路から、不足している構造を選ぶ。数十から数百個で始める
2. エネルギーと力を、すべて同じ設定の DFT で計算する。元の学習データと同じ汎関数と基底関数にするのがよい
3. 構造、エネルギー（eV）、力（eV/Å）を、拡張 XYZ 形式の 1 つのファイルにまとめる
4. 学習させ、学習に使わなかった構造で確かめる

```text
mace_run_train --name=my_model \
  --foundation_model=MACE-OFF23_small.model --multiheads_finetuning=False \
  --train_file=train.xyz --valid_fraction=0.2 \
  --energy_key=REF_energy --forces_key=REF_forces --E0s=foundation \
  --lr=0.0001 --batch_size=2 --max_num_epochs=100 \
  --default_dtype=float64 --device=cuda
```

- `--energy_key` と `--forces_key`：ファイルの中でエネルギーと力に付けた名前
- `--valid_fraction`：学習に使わず、誤差の確認に回す割合
- `--lr`：学習率。大きすぎると、元のモデルが覚えていたことが失われる

狭い範囲だけで学習させると、ほかの系での精度が下がることがあります。目的の系以外には使いません。

## 7. よくある問題

表 3. 症状と対処。

| 症状 | 主な原因 | 対処 |
| :--- | :--- | :--- |
| 最適化が終わらない | `float32` の丸め誤差、平らな面 | `float64` にする、`fmax` を緩める |
| MD の途中で分子が壊れる | 学習データにない構造、長すぎる時間刻み | 時間刻みを短くする、その構造を学習に加える |
| イオンのエネルギーがおかしい | 電荷を扱えないモデル | 電荷を指定できるモデルに替える |
| 離れた分子の相互作用がない | 遠くの原子を見ていない | 長距離の項をもつモデルに替える |
| GPU のメモリが足りない | 原子が多い | 小さいモデルか `float32` を使う |

## 8. MoleditPy で使う

MoleditPy の操作とプラグインの入れ方は、[MoleditPy の使い方](INPUT_MOLEDITPY_JP.md)で説明しています。

表 4. 使えるプラグイン。

| すること | プラグイン |
| :--- | :--- |
| AIMNet2 で計算する | [AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator) |
| OMol25 で学習したモデルで計算する | [OrbMol Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OrbMol%20Calculator) |
| MD のトラジェクトリを解析する | [Trajectory Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Trajectory%20Analysis) |

## 公式マニュアル

詳しい設定と最新の書き方は、公式マニュアルで確かめてください。

- [ASE](https://ase-lib.org/)
- [MACE の追加学習](https://mace-docs.readthedocs.io/en/latest/guide/finetuning.html)
- [MACE-OFF](https://github.com/ACEsuit/mace-off)
- [MACE-MP](https://github.com/ACEsuit/mace-foundations)
- [AIMNet2](https://github.com/isayevlab/aimnetcentral)
- [UMA](https://huggingface.co/facebook/UMA)

## 参考文献

1. D. P. Kovács, J. H. Moore, N. J. Browning, I. Batatia, J. T. Horton, Y. Pu, V. Kapil, W. C. Witt, I.-B. Magdău, D. J. Cole, G. Csányi, *J. Am. Chem. Soc.* **2025**, *147*, 17598–17611. [doi:10.1021/jacs.4c07099](https://doi.org/10.1021/jacs.4c07099)
