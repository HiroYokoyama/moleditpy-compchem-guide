# VASP と Quantum ESPRESSO の使い方

[English](INPUT_PERIODIC.md) ・ [トップ](../index_JP.html)

ケイ素の結晶の構造最適化を例に、2 つのプログラムの入力と、結果の見方を並べて説明します。VASP 6 と Quantum ESPRESSO（QE）7 の書き方です。*k* 点やカットオフの意味は[周期系の DFT](PERIODIC_SYSTEMS_JP.md) を見てください。

## 目次

- [1. 違い](#1-違い)
- [2. VASP](#2-vasp)
- [3. Quantum ESPRESSO](#3-quantum-espresso)
- [4. 設定の対応](#4-設定の対応)
- [5. 結果の確認](#5-結果の確認)
- [6. バンド構造](#6-バンド構造)
- [7. 値を比べるときの注意](#7-値を比べるときの注意)
- [8. MoleditPy で使う](#8-moleditpy-で使う)
- [公式の説明書](#公式の説明書)

## 1. 違い

表 1. 2 つのプログラムの違い。

| | VASP | Quantum ESPRESSO |
| :--- | :--- | :--- |
| 利用条件 | 有償 | 公開 |
| 入力 | 4 つのファイル | 1 つのファイルと擬ポテンシャル |
| 擬ポテンシャル | 付属の PAW（POTCAR） | 自分で選んで入手する（UPF） |
| エネルギーの単位 | eV | Ry（1 Ry = 13.606 eV） |
| 汎関数の指定 | POTCAR で決まり、INCAR で変える | UPF で決まり、入力で変える |

## 2. VASP

1 つのフォルダーに、決まった名前の 4 つのファイルを置きます。

`INCAR`：計算の設定。

```text
SYSTEM = Si, cell and positions
ENCUT  = 400
EDIFF  = 1E-6
ISMEAR = 0
SIGMA  = 0.05
IBRION = 2
ISIF   = 3
NSW    = 50
EDIFFG = -0.01
```

- `ENCUT`：カットオフ（eV）。省略すると POTCAR の値になる。比べる計算どうしでそろえるため、必ず書く
- `EDIFF`：電子状態の収束条件（eV）
- `ISMEAR` と `SIGMA`：占有数のぼかし方と幅（eV）。0 はガウス型で、金属でも絶縁体でも使える。既定の 1 は金属用で、絶縁体に使ってはいけない
- `ISIF`：3 なら格子と原子の両方、2 なら原子だけを動かす
- `EDIFFG`：負なら、力の収束条件（eV/Å）になる

`POSCAR`：構造。2 行目は格子全体に掛ける倍率（Å）です。

```text
Si, diamond structure
5.431
0.0 0.5 0.5
0.5 0.0 0.5
0.5 0.5 0.0
Si
2
Direct
0.00 0.00 0.00
0.25 0.25 0.25
```

`KPOINTS`：*k* 点の格子。

```text
Regular mesh
0
Gamma
8 8 8
0 0 0
```

`POTCAR`：元素ごとの PAW データ。VASP に付属のものを、POSCAR の元素と同じ順につなげます。順番が違うと、別の元素として計算されます。ライセンスがあるので、公開や配布はできません。

```text
mpirun -np 16 vasp_std > vasp.out
```

最適化した構造は `CONTCAR` に入ります。続きを計算するときは、`CONTCAR` を `POSCAR` に写します。

## 3. Quantum ESPRESSO

構造、*k* 点、設定を 1 つのファイル `si.in` に書き、擬ポテンシャルは `pseudo_dir` のフォルダーに置きます。

```text
&CONTROL
  calculation = 'vc-relax'
  prefix = 'si'
  pseudo_dir = './pseudo'
  outdir = './tmp'
/
&SYSTEM
  ibrav = 0
  nat = 2
  ntyp = 1
  ecutwfc = 50
  ecutrho = 400
/
&ELECTRONS
  conv_thr = 1.0d-8
/
&IONS
/
&CELL
/
ATOMIC_SPECIES
Si 28.085 Si.pbe-n-rrkjus_psl.1.0.0.UPF
CELL_PARAMETERS angstrom
0.0000 2.7155 2.7155
2.7155 0.0000 2.7155
2.7155 2.7155 0.0000
ATOMIC_POSITIONS crystal
Si 0.00 0.00 0.00
Si 0.25 0.25 0.25
K_POINTS automatic
8 8 8 0 0 0
```

- `ecutwfc`：波動関数のカットオフ（Ry）。50 Ry は 680 eV
- `ecutrho`：電子密度のカットオフ（Ry）。既定は `ecutwfc` の 4 倍。ウルトラソフト型では 8〜12 倍にする
- `conv_thr`：電子状態の収束条件（Ry）。系全体の値なので、原子が多いほど厳しい条件になる
- `ATOMIC_SPECIES`：元素、原子量、擬ポテンシャルのファイル名
- `K_POINTS`：格子の数と、ずらすかどうか（0 か 1）

金属では、`&SYSTEM` に `occupations = 'smearing'`、`smearing = 'cold'`、`degauss = 0.02` などを加えます。

擬ポテンシャルは、[SSSP](https://sssp.materialscloud.org/) のように、推奨のカットオフが付いた一覧から選ぶと確実です。

```text
mpirun -np 16 pw.x -in si.in > si.out
```

入力と出力は、6 節のバンドの計算も含めて [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/qe_silicon) に置いてあります。

## 4. 設定の対応

表 2. 同じことをするための書き方。

| 設定 | VASP | Quantum ESPRESSO |
| :--- | :--- | :--- |
| エネルギーだけ | `NSW = 0` | `calculation = 'scf'` |
| 原子の最適化 | `IBRION = 2`、`ISIF = 2` | `calculation = 'relax'` |
| 格子と原子の最適化 | `IBRION = 2`、`ISIF = 3` | `calculation = 'vc-relax'` |
| 力の収束条件 | `EDIFFG`（eV/Å） | `forc_conv_thr`（Ry/bohr） |
| D3(BJ) | `IVDW = 12` | `vdw_corr = 'dft-d3'`、`dftd3_version = 4` |
| スピン分極 | `ISPIN = 2`、`MAGMOM` | `nspin = 2`、`starting_magnetization` |
| DFT+*U* | `LDAU` など | `HUBBARD` の欄 |
| 双極子補正 | `LDIPOL`、`IDIPOL` | `tefield`、`dipfield`、`edir` |
| 原子の固定 | `Selective dynamics` と `F` | 座標の後ろに `0 0 0` |

力の単位は 1 Ry/bohr = 25.7 eV/Å です。QE の既定値 10<sup>−3</sup> は、約 0.026 eV/Å になります。

スピン分極の計算は、初めの磁気モーメントで結果が変わります。QE の既定値は 0 なので、必ず指定します。

## 5. 結果の確認

表 3. 出力の中で探すもの。

| 確かめること | VASP | Quantum ESPRESSO |
| :--- | :--- | :--- |
| 最後まで進んだか | `OUTCAR` の終わりに計算時間の一覧 | `JOB DONE` |
| 最適化が収束したか | `reached required accuracy` | `Begin final coordinates` |
| エネルギー | `OUTCAR` の `energy(sigma->0)` | `!` で始まる行の `total energy` |
| 最適化した構造 | `CONTCAR` | `Begin final coordinates` の後 |
| 応力 | `external pressure` | `P=` |

- 最適化の各ステップで、電子状態が収束しているか。VASP では、`NELM` の回数まで進んで止まっていれば未収束
- 最適化の回数が、上限（`NSW`、`nstep`）に達していないか
- カットオフと *k* 点が[収束](PERIODIC_SYSTEMS_JP.md#4-収束の確認)しているか

格子を動かすと、平面波の組が初めの格子のまま残り、[応力に誤差が出ます](PERIODIC_SYSTEMS_JP.md#3-平面波とカットオフ)。カットオフを高めにし、VASP では `CONTCAR` からもう一度最適化します。最後に、構造を固定してエネルギーを計算し直します。

## 6. バンド構造

どちらも、2 回に分けて計算します。

1. 普通の *k* 点の格子で、電子密度を収束させる
2. 密度を固定し、対称性の高い点を結ぶ線の上でバンドを計算する

2 回目の設定は、VASP では `ICHARG = 11` と、線に沿って点を取る形式（line mode）の `KPOINTS`、QE では `calculation = 'bands'` と `K_POINTS crystal_b` か `tpiba_b` です。QE では、続けて `bands.x` でデータを整理します。経路は、使っている単位胞に合ったものを選びます。

## 7. 値を比べるときの注意

- 全エネルギーは擬ポテンシャルで変わる。VASP と QE の値を直接比べることも、擬ポテンシャルの違う計算の差をとることもできない
- 比べられるのは、格子定数、反応や吸着のエネルギー、バンドギャップなど
- 同じ元素でも、扱う電子の数が違う擬ポテンシャルがある。VASP では `_pv` や `_sv` が付く
- カットオフの数値は、2 つのプログラムの間でそのまま使えない。擬ポテンシャルごとに収束を確かめる

## 8. MoleditPy で使う

表 4. 使えるプラグイン。

| すること | プラグイン |
| :--- | :--- |
| 結晶や表面を作る | [Cell Editor](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Cell%20Editor)、[Slab Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Slab%20Builder) |
| 入力を作る | [VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator)、[Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator) |
| 結果を見る | [VASP Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Result%20Analyzer)、[Quantum ESPRESSO Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Result%20Analyzer) |
| 計算機に投入する | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager) |

## 公式の説明書

詳しい設定と最新の書き方は、公式の説明書で確かめてください。

- [VASP Wiki](https://www.vasp.at/wiki/)
- [pw.x の入力の説明](https://www.quantum-espresso.org/Doc/INPUT_PW.html)
