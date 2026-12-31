# ORCA、Gaussian、xTB の使い方

[English](INPUT_MOLECULE.md) ・ [トップ](../index_JP.html)

水分子の構造最適化と振動計算を例に、3 つのプログラムの入力と、結果の見方を並べて説明します。ORCA 6、Gaussian 16、xtb 6.7 の書き方です。方法の選び方は[分子の計算](MOLECULE_JP.md)を見てください。

基本の操作だけを扱います。細かい設定は、末尾の[リンク](#さらに詳しく)から探せます。

## 目次

- [1. 使い分け](#1-使い分け)
- [2. ORCA](#2-orca)
- [3. Gaussian](#3-gaussian)
- [4. xTB と CREST](#4-xtb-と-crest)
- [5. キーワードの対応](#5-キーワードの対応)
- [6. 結果の確認](#6-結果の確認)
- [7. 値を比べるときの注意](#7-値を比べるときの注意)
- [8. MoleditPy で使う](#8-moleditpy-で使う)
- [さらに詳しく](#さらに詳しく)

## 1. 使い分け

表 1. プログラムの向き不向き。

| プログラム | 向いていること |
| :--- | :--- |
| xTB | 配座探索、最初の構造最適化。DFT よりずっと速いが、エネルギーは粗い |
| ORCA | DFT 全般、r²SCAN-3c、DLPNO-CCSD(T) による高精度のエネルギー |
| Gaussian | DFT 全般、遷移状態と反応経路、分光。比べられる論文が多い |

柔らかい分子では、CREST で配座を探し、xTB で構造を整え、ORCA か Gaussian で最適化すると、計算時間を節約できます。

## 2. ORCA

次の内容を `water.inp` に保存します。

```text
! PBE0 D3BJ def2-TZVP TightSCF Opt Freq SMD(water)
%pal nprocs 8 end
%maxcore 2000

* xyz 0 1
O   0.000000   0.000000   0.117300
H   0.000000   0.757200  -0.469200
H   0.000000  -0.757200  -0.469200
*
```

- `!` の行：汎関数、分散力補正、基底関数、計算の種類、溶媒
- `%pal`：使うコア数
- `%maxcore`：1 コアあたりのメモリ（MB）。この例では 8 × 2000 MB で約 16 GB。これを超えることがあるので、計算機のメモリの 75 % 程度までにする
- `* xyz 0 1`：電荷とスピン多重度。続けて座標（Å）を書き、`*` で閉じる

```text
/full/path/to/orca water.inp > water.out
```

並列計算では、`orca` をフルパスで呼びます。`mpirun` は ORCA が自分で呼ぶので、付けません。

## 3. Gaussian

同じ計算を `water.gjf` に書きます。

```text
%NProcShared=8
%Mem=16GB
%Chk=water.chk
#P PBE1PBE/Def2TZVP EmpiricalDispersion=GD3BJ Opt Freq SCRF=(SMD,Solvent=Water)

Water, optimization and frequencies

0 1
O   0.000000   0.000000   0.117300
H   0.000000   0.757200  -0.469200
H   0.000000  -0.757200  -0.469200

```

- `%Mem`：全体のメモリ。ORCA と違い、1 コアあたりではない
- `%Chk`：軌道などを残すファイル。続きの計算や軌道の表示に使う
- `#P` の行：方法、基底関数、計算の種類。PBE0 は `PBE1PBE` と書く
- 空行：`#P` の行、題名、座標のあとに必ず 1 行ずつ入れる。ファイルの末尾の空行は忘れやすいので注意する
- 座標：`0.0` のように小数で書く。`0` のような整数で書くと、エラーで止まる

```text
g16 < water.gjf > water.log
```

## 4. xTB と CREST

xTB には入力ファイルがありません。座標のファイル `water.xyz` を用意し、条件はコマンドに書きます。

```text
3
water
O   0.000000   0.000000   0.117300
H   0.000000   0.757200  -0.469200
H   0.000000  -0.757200  -0.469200
```

```text
xtb water.xyz --ohess tight --alpb water --chrg 0 --uhf 0 -P 8 > water.out
```

- `--ohess tight`：厳しい収束条件で最適化し、続けて振動を計算する。最適化だけなら `--opt`
- `--alpb water`：連続体の溶媒モデル
- `--chrg`：電荷
- `--uhf`：不対電子の数。スピン多重度ではない。一重項は 0、二重項は 1、三重項は 2
- `-P`：使うコア数

方法は、指定しなければ GFN2-xTB です。GFN1-xTB は `--gfn 1`、GFN-FF は `--gfnff` で選びます（[使い分け](ELECTRONIC_STRUCTURE_JP.md#gfn-法の使い分け)）。最適化した構造は `xtbopt.xyz` に入ります。

配座探索は CREST で行います。

```text
crest molecule.xyz --gfn2 --alpb water -T 8 > crest.out
```

最も安定な配座は `crest_best.xyz`、見つかった配座の全体は `crest_conformers.xyz` に入ります。xTB での順位は当てにならないことがあるので、上位のいくつかを DFT で計算し直します。

## 5. キーワードの対応

表 2. 同じことをするための書き方。

| 計算 | ORCA | Gaussian | xTB |
| :--- | :--- | :--- | :--- |
| エネルギー | `SP`（省略可） | `SP`（省略可） | `--sp`（省略可） |
| 構造最適化 | `Opt` | `Opt` | `--opt` |
| 振動 | `Freq` | `Freq` | `--hess` |
| 遷移状態 | `OptTS` と `%geom Calc_Hess true end` | `Opt=(TS,CalcFC,NoEigenTest)` | |
| 反応経路（IRC） | `IRC` | `IRC=CalcFC` | |
| 励起状態 | `%tddft nroots 10 end` | `TD=(NStates=10)` | |
| PBE0 | `PBE0` | `PBE1PBE` | |
| D3(BJ) | `D3BJ` | `EmpiricalDispersion=GD3BJ` | 組み込み済み |
| def2-TZVP | `def2-TZVP` | `Def2TZVP` | 組み込み済み |
| 溶媒（水） | `SMD(water)` | `SCRF=(SMD,Solvent=Water)` | `--alpb water` |

ORCA の DLPNO-CCSD(T) は、`! DLPNO-CCSD(T) cc-pVTZ cc-pVTZ/C TightSCF` のように、相関計算用の補助基底（`/C`）も指定します。

## 6. 結果の確認

正常に終わっても、最適化が収束したとは限りません。上から順に確かめます。

表 3. 出力の中で探す文字列。

| 確かめること | ORCA | Gaussian | xTB |
| :--- | :--- | :--- | :--- |
| 正常に終わったか | `ORCA TERMINATED NORMALLY` | `Normal termination` | `normal termination` |
| 最適化が収束したか | `THE OPTIMIZATION HAS CONVERGED` | `Stationary point found` | `GEOMETRY OPTIMIZATION CONVERGED` |
| 電子エネルギー | `FINAL SINGLE POINT ENERGY` | `SCF Done` | `TOTAL ENERGY` |
| 自由エネルギー | `Final Gibbs free energy` | `Sum of electronic and thermal Free Energies` | `TOTAL FREE ENERGY` |

最適化ではエネルギーが何度も出るので、最後の値を使います。虚振動は、安定構造なら 0 個、遷移状態なら 1 個です。出力では、振動数が負の値で表示されます。

### うまくいかないとき

- 最適化が収束しない：最後の構造から続ける。初めの構造が悪ければ、xTB で整えてからやり直す
- 小さい虚振動が残る：その振動の向きに原子を少しずらし、もう一度最適化する
- メモリ不足：コア数を減らすか、1 コアあたりのメモリを増やす
- SCF が収束しない：まず、電荷、スピン多重度、構造の間違いを疑う

ORCA と xTB の[出力のサンプル](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples)を GitHub に置いてあります。

## 7. 値を比べるときの注意

同じ名前のキーワードでも、中身が違うことがあります。

- B3LYP：ORCA と Gaussian では、局所相関の式が違う。Gaussian に合わせるには、ORCA で `B3LYP/G` と書く
- TD-DFT：ORCA の既定は TDA という近似で、Gaussian の `TD` は近似なし。ORCA で `%tddft` に `tda false` を書くとそろう
- RI 近似：ORCA は、ハイブリッド汎関数で RIJCOSX 近似を自動で使う。全エネルギーがわずかに変わる
- d 関数の数：Gaussian の 6-31G は 6 個、def2 系は 5 個の d 関数を使う。ORCA は常に 5 個

反応の中のすべての分子を、同じプログラム、同じ設定で計算します。

## 8. MoleditPy で使う

MoleditPy の操作とプラグインの入れ方は、[MoleditPy の使い方](INPUT_MOLEDITPY_JP.md)で説明しています。

ここまでのような入力は、プラグインを使うと画面上で簡単に作れます。結果も、グラフや立体図ですぐに確かめられます。

表 4. 使えるプラグイン。

| すること | プラグイン |
| :--- | :--- |
| 入力を作る | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro)、[Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro) |
| 結果を見る | [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer)、[Gaussian Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Result%20Analyzer) |
| xTB で最適化する | [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer) |
| 計算機に投入する | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager) |

すぐに試したいときは、[PySCF Calculator のチュートリアル](https://hiroyokoyama.github.io/moleditpy_pyscf-calculator/tutorial/index.html)があります。MoleditPy の中で PySCF を使い、分子の計算を最初から最後まで行えます。

## さらに詳しく

設定の意味と最新の書き方は、公式の説明書で確かめてください。

- [ORCA manual](https://www.faccts.de/docs/orca/6.1/manual/)
- [ORCA tutorials](https://www.faccts.de/docs/orca/6.1/tutorials/)：反応、分光、励起状態などの例を、入力から順に説明した公式のチュートリアル
- [ORCA Input Library](https://sites.google.com/site/orcainputlibrary/)：目的ごとの入力例と、設定の選び方。ORCA 6 には更新されていないので、キーワードは説明書でも確かめる
- [Gaussian 16 keywords](https://gaussian.com/keywords/)
- [xtb documentation](https://xtb-docs.readthedocs.io/)
- [CREST documentation](https://crest-lab.github.io/crest-docs/)
