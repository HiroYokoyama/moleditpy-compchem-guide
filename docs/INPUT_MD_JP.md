# GROMACS、LAMMPS、OpenMM の使い方

[English](INPUT_MD.md) ・ [トップ](../index_JP.html)

水の MD を例に、GROMACS の入力ファイルと計算の流れを説明し、LAMMPS と OpenMM での書き方と対応させます。理論は[分子動力学と統計力学](MOLECULAR_DYNAMICS_JP.md)を見てください。対象ごとの力場は、[目的別のおすすめ手法](RECOMMENDED_METHODS_JP.md#6-分子動力学)にあります。

## 目次

- [1. 違い](#1-違い)
- [2. GROMACS の入力](#2-gromacs-の入力)
- [3. 実行する](#3-実行する)
- [4. 結果の確認](#4-結果の確認)
- [5. ほかの分子を入れる](#5-ほかの分子を入れる)
- [6. 設定の対応](#6-設定の対応)
- [7. 止まったとき](#7-止まったとき)
- [8. MoleditPy で使う](#8-moleditpy-で使う)
- [公式マニュアル](#公式マニュアル)
- [参考文献](#参考文献)

## 1. 違い

表 1. 3 つのプログラムの違い。

| | GROMACS | LAMMPS | OpenMM |
| :--- | :--- | :--- | :--- |
| 得意なもの | 生体分子、溶液、液体 | 材料、高分子、特殊な力場 | 独自の力や手順の組み込み |
| 操作 | コマンドと設定ファイル | 1 つの入力スクリプト | Python |
| 長さとエネルギーの単位 | nm、kJ/mol | `units` で選ぶ（`real` なら Å、kcal/mol） | nm、kJ/mol |

## 2. GROMACS の入力

次の 3 種類のファイルを使います。

表 2. GROMACS の入力ファイル。

| ファイル | 内容 |
| :--- | :--- |
| `.gro` | 原子の座標と箱の大きさ |
| `.top` | 力場と、分子の種類と数 |
| `.mdp` | 計算の設定 |

`topol.top`：SPC/E 水 [1] の例です。

```text
#include "oplsaa.ff/forcefield.itp"
#include "oplsaa.ff/spce.itp"

[ system ]
Water

[ molecules ]
```

`em.mdp`：エネルギーの最小化。`-DFLEXIBLE` は、水の結合を固定せずに動かす指定です。

```text
define      = -DFLEXIBLE
integrator  = steep
nsteps      = 5000
emtol       = 500
coulombtype = PME
rcoulomb    = 1.0
rvdw        = 1.0
```

`nvt.mdp`：温度を合わせる 100 ps の計算。

```text
integrator  = md
dt          = 0.002
nsteps      = 50000
constraints = h-bonds
coulombtype = PME
rcoulomb    = 1.0
rvdw        = 1.0
DispCorr    = EnerPres
tcoupl      = V-rescale
tc-grps     = System
tau-t       = 1.0
ref-t       = 298.15
gen-vel     = yes
gen-temp    = 298.15
nstxout-compressed = 500
nstenergy   = 500
```

- `dt` と `nsteps`：時間刻み（ps）とステップ数。積が計算の長さになる
- `constraints`：水素を含む結合の長さを固定する。2 fs の刻みに必要
- `rcoulomb` と `rvdw`：カットオフ（nm）。力場が前提とする値に合わせる
- `tcoupl`：温度を保つ方法
- `gen-vel`：初めの速度を乱数で与える。最初の計算だけ `yes` にする
- `nstxout-compressed`：座標を保存する間隔。500 ステップごとなら 1 ps ごと

`npt.mdp`：圧力も合わせる 200 ps の計算。`nvt.mdp` の `nsteps` を `100000`、`gen-vel` を `no` に変え、`gen-temp` を消して、次の行を加えます。

```text
continuation = yes
pcoupl      = C-rescale
tau-p       = 5.0
ref-p       = 1.0
compressibility = 4.5e-5
```

`md.mdp`：2 ns の本計算。`npt.mdp` の `nsteps` を `1000000` に変えます。

## 3. 実行する

1 行目で、一辺 3 nm の箱に水を詰めます。分子の数は `topol.top` に自動で書き加えられます。そのあとは、`grompp` で設定をまとめ、`mdrun` で計算することを繰り返します。`-t` は、前の計算の速度を引き継ぐ指定です。

```text
gmx solvate -cs spc216.gro -box 3 3 3 -p topol.top -o water.gro

gmx grompp -f em.mdp -c water.gro -p topol.top -o em.tpr
gmx mdrun -deffnm em

gmx grompp -f nvt.mdp -c em.gro -p topol.top -o nvt.tpr
gmx mdrun -deffnm nvt

gmx grompp -f npt.mdp -c nvt.gro -t nvt.cpt -p topol.top -o npt.tpr
gmx mdrun -deffnm npt

gmx grompp -f md.mdp -c npt.gro -t npt.cpt -p topol.top -o md.tpr
gmx mdrun -deffnm md
```

入力ファイルと出力は [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/gromacs_water) に置いてあります。

## 4. 結果の確認

```text
gmx energy -f md.edr -o energy.xvg
gmx rdf -f md.xtc -s md.tpr -ref "name OW" -sel "name OW" -o rdf.xvg
gmx msd -f md.xtc -s md.tpr -sel "name OW" -beginfit 100 -endfit 1000 -o msd.xvg
```

`gmx energy` では、`Density`、`Temperature`、`Potential` のように、見たい項目を選びます。

表 3. 水 884 分子を 298 K、1 bar で 2 ns 動かした結果。

| 量 | 計算 | 実験 |
| :--- | ---: | ---: |
| 密度 / g cm⁻³ | 0.999 | 0.997 |
| 拡散係数 / 10⁻⁵ cm² s⁻¹ | 2.44 | 2.30 [2] |

平均をとる前に、次を確かめます。

- 温度、密度、ポテンシャルエネルギーが、時間とともに一方向へずれていないか
- 前半と後半に分けて平均しても、同じ値になるか
- 構造を表示して、分子の重なりや、箱の中の空洞がないか
- 調べたい動きの何倍も長く計算しているか

瞬間の圧力は数百 bar の幅で揺れます。平均が設定値に近ければ問題ありません。

拡散係数は計算ごとにばらつきます。初めの速度を変えて同じ計算をすると、2.56 になりました。1 回の値で判断せず、何本か計算して平均します。箱の大きさの影響も受けるので、値を実験と比べるときは[補正](MOLECULAR_DYNAMICS_JP.md#6-何が求まるか)します。

## 5. ほかの分子を入れる

力場に含まれていない分子では、電荷とパラメータを用意します。

1. 分子の構造を作り、電荷の合計とプロトン化の状態を決める
2. OpenFF や GAFF で、結合、角度、ファンデルワールスのパラメータを割り当てる
3. 部分電荷を決める。力場が指定する方法を使う（GAFF なら AM1-BCC か RESP）
4. できた `.itp` を `topol.top` から読み込み、`[ molecules ]` に数を書く
5. 1 分子だけで最小化と短い MD を行い、形が崩れないか見る

- `[ molecules ]` の順番は、`.gro` の分子の順番と同じにする
- 系全体の電荷は、イオンを加えて 0 にする（`gmx genion`）
- 二面角のパラメータは誤差が出やすい。大事な回転は DFT のエネルギーと比べる

タンパク質では、`gmx pdb2gmx` が構造から `.top` を作ります。欠けた残基は、先に補います。

## 6. 設定の対応

表 4. 同じことをするための書き方。LAMMPS は `units real` の場合です。

| 設定 | GROMACS | LAMMPS | OpenMM |
| :--- | :--- | :--- | :--- |
| 時間刻み 2 fs | `dt = 0.002` | `timestep 2.0` | `2*femtoseconds` |
| ステップ数 | `nsteps = 1000000` | `run 1000000` | `simulation.step(1000000)` |
| カットオフ 10 Å | `rvdw = 1.0`、`rcoulomb = 1.0` | `pair_style lj/cut/coul/long 10.0` | `nonbondedCutoff=1*nanometer` |
| 長距離の静電力 | `coulombtype = PME` | `kspace_style pppm 1.0e-4` | `nonbondedMethod=PME` |
| 水素を含む結合の固定 | `constraints = h-bonds` | `fix shake` | `constraints=HBonds` |
| 温度 | `tcoupl = V-rescale` | `fix nvt temp` | `LangevinMiddleIntegrator` |
| 圧力 | `pcoupl = C-rescale` | `fix npt iso` | `MonteCarloBarostat` |
| 座標の保存 | `nstxout-compressed` | `dump` | `DCDReporter` |

LAMMPS では、力場の係数も入力スクリプトかデータファイルに書きます。`fix npt` は温度と圧力の両方を保つので、`fix nvt` や `fix nve` と同時に使いません。水を例にした LAMMPS の入力一式と出力は [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/lammps_water) に置いてあります。

## 7. 止まったとき

表 5. よくある問題。

| 症状 | 主な原因 | 対処 |
| :--- | :--- | :--- |
| `LINCS warning`、水の `SETTLE` の失敗 | 原子の重なり、長すぎる時間刻み | 最小化をやり直し、短い時間刻みで始める |
| 箱が急に縮む、膨らむ | 初めの密度が違いすぎる | NVT を先に行い、`tau-p` を大きくする |
| `atomtype not found` | 力場を読み込む順番 | 原子タイプを、分子の定義より前に読み込む |
| `System has non-zero total charge` | イオンの不足、電荷の丸め | イオンを加え、分子の電荷の合計を確かめる |
| 分子が箱の端で切れて見える | 周期境界をまたいだ表示 | `gmx trjconv -pbc mol` で直す |

`grompp` の警告を `-maxwarn` で消す前に、内容を読みます。

## 8. MoleditPy で使う

MoleditPy の操作とプラグインの入れ方は、[MoleditPy の使い方](INPUT_MOLEDITPY_JP.md)で説明しています。

表 6. 使えるプラグイン。

| すること | プラグイン |
| :--- | :--- |
| 箱に分子や水を詰める | [MD System Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20System%20Builder) |
| 力場のパラメータを作る | [Force Field Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Force%20Field%20Builder) |
| 入力を作る | [GROMACS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GROMACS%20Input%20Generator)、[LAMMPS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=LAMMPS%20Input%20Generator)、[OpenMM Script Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMM%20Script%20Generator) |
| トラジェクトリを見る、解析する | [MD Trajectory Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20Trajectory%20Viewer)、[Trajectory Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Trajectory%20Analysis) |
| 計算機に投入する | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager) |

## 公式マニュアル

詳しい設定と最新の書き方は、公式マニュアルで確かめてください。

- [GROMACS の mdp の設定](https://manual.gromacs.org/current/user-guide/mdp-options.html)
- [LAMMPS の説明書](https://docs.lammps.org/Manual.html)
- [OpenMM](https://openmm.org)
- [OpenFF Toolkit](https://github.com/openforcefield/openff-toolkit)

## 参考文献

1. H. J. C. Berendsen, J. R. Grigera, T. P. Straatsma, *J. Phys. Chem.* **1987**, *91*, 6269–6271. [doi:10.1021/j100308a038](https://doi.org/10.1021/j100308a038)
2. M. Holz, S. R. Heil, A. Sacco, *Phys. Chem. Chem. Phys.* **2000**, *2*, 4740–4742. [doi:10.1039/b005319h](https://doi.org/10.1039/b005319h)
