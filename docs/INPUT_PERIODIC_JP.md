# Quantum ESPRESSO と VASP の使い方

[English](INPUT_PERIODIC.md) ・ [トップ](../index_JP.html)

ケイ素の結晶の構造最適化を例に、2 つのプログラムの入力と、結果の見方を並べて説明します。Quantum ESPRESSO（QE）7 と VASP 6 の書き方です。*k* 点やカットオフの意味は[周期系の DFT](PERIODIC_SYSTEMS_JP.md)を見てください。目的ごとの汎関数は、[目的別のおすすめ手法](RECOMMENDED_METHODS_JP.md#5-結晶と表面)にあります。

基本の操作だけを扱います。細かい設定は、末尾の[リンク](#さらに詳しく)から探せます。

## 目次

- [1. 違い](#1-違い)
- [2. Quantum ESPRESSO](#2-quantum-espresso)
- [3. VASP](#3-vasp)
- [4. 設定の対応](#4-設定の対応)
- [5. 結果の確認](#5-結果の確認)
- [6. バンド構造](#6-バンド構造)
- [7. 状態密度とフォノン](#7-状態密度とフォノン)
- [8. 値を比べるときの注意](#8-値を比べるときの注意)
- [9. MoleditPy で使う](#9-moleditpy-で使う)
- [さらに詳しく](#さらに詳しく)

## 1. 違い

表 1. 2 つのプログラムの違い。

| | Quantum ESPRESSO | VASP |
| :--- | :--- | :--- |
| 利用条件 | オープンソース | 有償 |
| 入力 | 1 つのファイルと擬ポテンシャル | 4 つのファイル |
| 擬ポテンシャル | 自分で選んで入手する（UPF） | 付属の PAW（POTCAR） |
| エネルギーの単位 | Ry（1 Ry = 13.606 eV） | eV |
| 汎関数の指定 | UPF で決まり、入力で変える | POTCAR で決まり、INCAR で変える |

QE は無料で使えるので、初めて試すのに向いています。VASP を使うには、ライセンスが必要です。

## 2. Quantum ESPRESSO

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
- `K_POINTS`：メッシュの分割数と、ずらすかどうか（0 か 1）

金属では、`&SYSTEM` に `occupations = 'smearing'`、`smearing = 'cold'`、`degauss = 0.02` などを加えます。

擬ポテンシャルは、[SSSP](https://sssp.materialscloud.org/) のように、推奨のカットオフが付いた一覧から選ぶと確実です。

```text
mpirun -np 16 pw.x -in si.in > si.out
```

入力と出力は、6 節のバンドの計算も含めて [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/qe_silicon) に置いてあります。

## 3. VASP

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
- `ISMEAR` と `SIGMA`：スメアリング（占有数のぼかし）の種類と幅（eV）。0 はガウス型で、金属でも絶縁体でも使える。既定の 1 は金属用で、絶縁体に使ってはいけない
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

`KPOINTS`：*k* 点メッシュ。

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

最適化した構造は `CONTCAR` に入ります。続きを計算するときは、`CONTCAR` を `POSCAR` にコピーします。

## 4. 設定の対応

表 2. 同じことをするための書き方。

| 設定 | Quantum ESPRESSO | VASP |
| :--- | :--- | :--- |
| エネルギーだけ | `calculation = 'scf'` | `NSW = 0` |
| 原子の最適化 | `calculation = 'relax'` | `IBRION = 2`、`ISIF = 2` |
| 格子と原子の最適化 | `calculation = 'vc-relax'` | `IBRION = 2`、`ISIF = 3` |
| 力の収束条件 | `forc_conv_thr`（Ry/bohr） | `EDIFFG`（eV/Å） |
| D3(BJ) | `vdw_corr = 'dft-d3'`、`dftd3_version = 4` | `IVDW = 12` |
| スピン分極 | `nspin = 2`、`starting_magnetization` | `ISPIN = 2`、`MAGMOM` |
| DFT+*U* | `HUBBARD` の欄 | `LDAU` など |
| 双極子補正 | `tefield`、`dipfield`、`edir` | `LDIPOL`、`IDIPOL` |
| スメアリング | `occupations = 'smearing'`、`smearing`、`degauss`（Ry） | `ISMEAR`、`SIGMA`（eV） |
| テトラヘドロン法 | `occupations = 'tetrahedra_opt'` | `ISMEAR = -5` |
| 原子の固定 | 座標の後ろに `0 0 0` | `Selective dynamics` と `F` |

力の単位は 1 Ry/bohr = 25.7 eV/Å です。QE の既定値 10<sup>−3</sup> は、約 0.026 eV/Å になります。

スピン分極の計算は、初めの磁気モーメントで結果が変わります。QE の既定値は 0 なので、必ず指定します。

## 5. 結果の確認

表 3. 出力の中で探すもの。

| 確かめること | Quantum ESPRESSO | VASP |
| :--- | :--- | :--- |
| 最後まで進んだか | `JOB DONE` | `OUTCAR` の終わりに計算時間の一覧 |
| 最適化が収束したか | `Begin final coordinates` | `reached required accuracy` |
| エネルギー | `!` で始まる行の `total energy` | `OUTCAR` の `energy(sigma->0)` |
| 最適化した構造 | `Begin final coordinates` の後 | `CONTCAR` |
| 応力 | `P=` | `external pressure` |

- 最適化の各ステップで、電子状態が収束しているか。VASP では、`NELM` の回数まで進んで止まっていれば未収束
- 最適化の回数が、上限（QE は `nstep`、VASP は `NSW`）に達していないか
- カットオフと *k* 点が[収束](PERIODIC_SYSTEMS_JP.md#4-収束の確認)しているか

格子を動かすと、平面波の組が初めの格子のまま残り、[応力に誤差が出ます](PERIODIC_SYSTEMS_JP.md#3-平面波とカットオフ)。カットオフを高めにし、VASP では `CONTCAR` からもう一度最適化します。最後に、構造を固定してエネルギーを計算し直します。

## 6. バンド構造

どちらも、2 回に分けて計算します。

1. 普通の *k* 点メッシュで、電子密度を収束させる
2. 密度を固定し、対称性の高い点を結ぶ線の上でバンドを計算する

2 回目の設定は、QE では `calculation = 'bands'` と `K_POINTS crystal_b` か `tpiba_b`、VASP では `ICHARG = 11` と、線に沿って点を取る形式（line mode）の `KPOINTS` です。QE では、続けて `bands.x` でデータを整理します。経路は、使っている単位胞に合ったものを選びます。

## 7. 状態密度とフォノン

### 状態密度

1. 普通に電子密度を収束させる
2. 細かいメッシュで、テトラヘドロン法を使って軌道エネルギーを求める。QE では `calculation = 'nscf'` と `occupations = 'tetrahedra_opt'`、VASP では `ICHARG = 11` と `ISMEAR = -5`
3. QE では続けて `dos.x` を実行する。軌道ごとの寄与は `projwfc.x` で求める。VASP では `DOSCAR` に書き出され、`LORBIT = 11` で寄与も加わる

```text
&DOS
  prefix = 'cu'
  outdir = './tmp'
  fildos = 'cu.dos'
  DeltaE = 0.05
/
```

### Quantum ESPRESSO でのフォノン

`conv_thr = 1.0d-12` のような厳しい条件で SCF を計算してから、3 つのプログラムを順に実行します。それぞれの意味は[フォノンの説明](PERIODIC_DETAILS_JP.md#7-フォノン)にあります。

<details markdown="1">
<summary>入力例（ph.x、q2r.x、matdyn.x）</summary>

`ph.in`：格子状の *q* 点での線形応答。1 行目はタイトル行です。

```text
Phonons of silicon
&INPUTPH
  prefix = 'si'
  outdir = './tmp'
  fildyn = 'si.dyn'
  ldisp = .true.
  nq1 = 4, nq2 = 4, nq3 = 4
  tr2_ph = 1.0d-15
/
```

`q2r.in`：力定数への変換。

```text
&INPUT
  fildyn = 'si.dyn'
  zasr = 'crystal'
  flfrc = 'si.fc'
/
```

`matdyn.in`：線に沿った振動数。各点の後ろの数は、次の点までの分割数です。

```text
&INPUT
  asr = 'crystal'
  flfrc = 'si.fc'
  flfrq = 'si.freq'
  q_in_band_form = .true.
  q_in_cryst_coord = .true.
/
3
0.5 0.5 0.5 40
0.0 0.0 0.0 46
0.5 0.0 0.5 1
```

```text
mpirun -np 16 ph.x -in ph.in > ph.out
q2r.x < q2r.in > q2r.out
matdyn.x < matdyn.in > matdyn.out
```

</details>

- *q* 点メッシュは、*k* 点メッシュを割り切る大きさにする。4 × 4 × 4 なら、*k* 点は 8 × 8 × 8 など
- 状態密度を求めるには、`matdyn.in` で `dos = .true.` と `nk1`、`nk2`、`nk3` を指定する
- 絶縁体では、`ldisp` を使うと、`ph.x` は Γ 点でボルン有効電荷と誘電率も求める。Γ 点だけの計算では `epsil = .true.` を指定する。極性のある結晶では、LO–TO 分裂に必要
- `asr` と `zasr` は、Γ 点の音響モードを 0 に補正する設定

### VASP でのフォノン

`IBRION = 6` は有限変位法、`IBRION = 8` は線形応答です。どちらも `POSCAR` の単位胞の Γ 点での振動数を求めます。ほかの *q* 点に必要な力定数を得るには、スーパーセルを使います。`LEPSILON = .TRUE.` でボルン有効電荷と誘電率が求まります。フォノン分散を求めるときは、[phonopy](https://phonopy.github.io/phonopy/) がよく使われます。phonopy は QE でも使えます。

銅の状態密度、ケイ素のフォノン、収束の確認に使ったファイルは [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples) に置いてあります。

## 8. 値を比べるときの注意

- 全エネルギーは擬ポテンシャルで変わる。QE と VASP の値を直接比べることも、擬ポテンシャルの違う計算の差をとることもできない
- 比べられるのは、格子定数、反応や吸着のエネルギー、バンドギャップなど
- 同じ元素でも、扱う電子の数が違う擬ポテンシャルがある。VASP では `_pv` や `_sv` が付く
- カットオフの数値は、2 つのプログラムの間でそのまま使えない。擬ポテンシャルごとに収束を確かめる

## 9. MoleditPy で使う

MoleditPy の操作とプラグインの入れ方は、[MoleditPy の使い方](INPUT_MOLEDITPY_JP.md)で説明しています。

表 4. 使えるプラグイン。

| すること | プラグイン |
| :--- | :--- |
| 結晶や表面を作る | [Cell Editor](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Cell%20Editor)、[Slab Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Slab%20Builder) |
| 入力を作る | [Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator)、[VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator) |
| 結果を見る | [Quantum ESPRESSO Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Result%20Analyzer)、[VASP Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Result%20Analyzer) |
| 計算機に投入する | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager) |

## さらに詳しく

設定の意味と最新の書き方は、公式マニュアルで確かめてください。

- [pw.x の入力の説明](https://www.quantum-espresso.org/Doc/INPUT_PW.html)
- [ph.x の入力の説明](https://www.quantum-espresso.org/Doc/INPUT_PH.html)
- [Quantum ESPRESSO Tutorials](https://pranabdas.github.io/espresso/)：バンド、状態密度、フォノンなどの例を、入力から順に説明した非公式のサイト
- [VASP Wiki](https://www.vasp.at/wiki/)
