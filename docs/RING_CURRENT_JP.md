# 環電流の計算（AICD、GIMIC）

[English](RING_CURRENT.md) ・ [トップ](../index_JP.html)

Gaussian の計算結果から、AICD で ACID の図を描き、GIMIC で環電流の強さを求める手順です。例はベンゼンとシクロブタジエンです。芳香族性のほかの指標は、[電子状態の解析](ANALYSIS_JP.md#9-芳香族性)にあります。

## 目次

- [1. どちらを使うか](#1-どちらを使うか)
- [2. 準備](#2-準備)
- [3. AICD：Gaussian の計算](#3-aicdgaussian-の計算)
- [4. AICD：図を描く](#4-aicd図を描く)
- [5. GIMIC：Gaussian の計算と変換](#5-gimicgaussian-の計算と変換)
- [6. GIMIC：電流の強さ](#6-gimic電流の強さ)
- [7. GIMIC：電流の図](#7-gimic電流の図)
- [8. よくある問題](#8-よくある問題)
- [公式の説明書](#公式の説明書)
- [参考文献](#参考文献)

## 1. どちらを使うか

| プログラム | 得られるもの | 向いていること |
| :--- | :--- | :--- |
| AICD [1, 2] | ACID の等値面と、電流の向きの矢印 | 電子がどこまで非局在化しているかを、分子全体で見る |
| GIMIC [3] | 面を通る電流の強さ（nA/T）、電流密度の 3 次元データ | 環や結合ごとに、電流の強さを数値で比べる |

どちらも、磁場をかけたときに生じる電流を、遮蔽定数の計算と同じ摂動計算から求めます。構造は、先に最適化しておきます。環の面を *xy* 平面に置き、磁場を *z* 方向にかけると、入力も図も簡単になります。

## 2. 準備

| プログラム | 役割 | 必要なもの |
| :--- | :--- | :--- |
| Gaussian | 遮蔽定数の計算 | AICD に使うオプションは Gaussian 09 D.01 以降 |
| AICD | ACID の計算と作図 | POV-Ray、PovChem 1.00 |
| GIMIC | 電流の計算 | CMake と Fortran コンパイラー、Python |

PovChem は AICD に含まれません。配布元から取得し、`povchem.cfg` と `periodic.tab` を AICD の `povchem` フォルダーに置きます。GIMIC は Gaussian のほかに、Turbomole、CFOUR、Q-Chem、LSDalton などの結果も読めます。

## 3. AICD：Gaussian の計算

`nmr=csgt` に `iop(10/93=1)` を付けると、電流のデータがファイルに書き出されます。

<details markdown="1">
<summary>入力例（Gaussian）</summary>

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

- 座標のあとに空行を置き、**書き出すファイルの名前**を書きます。さらに空行で終えます。名前がないと、計算はエラーで止まります
- `nosymm` は付けません。AICD は出力の "Standard orientation" を読みます

## 4. AICD：図を描く

```bash
AICD -m 2 -s -b 0 0 1 --scale 0.72 --rotate 0 -50 0 --runpovray -c cyclobutadiene_aicd.log
```

| オプション | 意味 |
| :--- | :--- |
| `-m 2` | 図の型。等値面に電流の矢印を重ねる |
| `-s` | 等値面をなめらかに描く |
| `-b 0 0 1` | 磁場の向き。環に垂直にする |
| `-l 0.05` | 等値面の値（既定値 0.05） |
| `-p 40000` | 格子点の数（既定値 40000） |
| `--scale`、`--rotate` | 大きさと向き |
| `--maxarrowlength` | これより長い矢印を省く |
| `--runpovray` | POV-Ray で画像まで作る |
| `-c` | POV-Ray のファイルを残す |

画像（PNG）のほかに、ACID の cube ファイル（`.cub`）ができます。cube ファイルは、ほかの可視化ソフトでも開けます。

![ベンゼンとシクロブタジエンの ACID](../img/aicd_rings.png)

*図 1. ACID の等値面（0.05）と電流の向き。PBE0/def2-TZVP。青い矢印が磁場の向き。*

磁場の矢印の側から見て、環に沿った矢印が時計回りなら diatropic、反時計回りなら paratropic です。

- ベンゼン：環の上下と外側で、時計回りの電流が環を一周する。芳香族
- シクロブタジエン：環の上下で、反時計回りの電流が一周する。反芳香族。外側の縁には逆向きの電流がある

どの分子でも、環の内側には反時計回り、外側には時計回りの電流が含まれます。1 か所の矢印ではなく、環を一周する流れを見ます。

磁場の矢印は、AICD が描くものではありません。`-c` で残した `RenderMich.pov` の `object { Pfeile }` の次に、[field.inc](https://github.com/HiroYokoyama/moleditpy-compchem-guide/blob/main/examples/ring_current/field.inc) を読む行を足し、POV-Ray で描き直しました。

```text
#include "field.inc"
```

等値面が環でつながっているかは、等値面の値で変わります。分子を比べるときは同じ値を使い、図の説明に書きます。

## 5. GIMIC：Gaussian の計算と変換

<details markdown="1">
<summary>入力例（Gaussian）</summary>

```text
%chk=benzene_gimic.chk
%nproc=4
%mem=8gb
#p PBE1PBE/Def2TZVP scf=tight int=(ultrafine,NoBasisTransform) nosymm nmr=giao iop(10/33=2)
```

</details>

- `iop(10/33=2)`：磁場による密度行列の変化を書き出す
- `NoBasisTransform`：基底関数を変形せずに使う
- `nosymm`：分子の向きを変えない。入力の座標が、そのまま GIMIC の座標になる

チェックポイントを変換し、GIMIC に付属するスクリプトで読み込みます。

```bash
formchk benzene_gimic.chk benzene_gimic.fchk
python Gaussian2gimic.py -i benzene_gimic.fchk
```

`MOL`（構造と基底関数）と `XDENS`（密度行列）ができます。次の計算は、この 2 つがあるフォルダーで行います。

## 6. GIMIC：電流の強さ

結合を横切る面を置き、面を通る電流を積分します。長さの単位は bohr です。

<details markdown="1">
<summary>入力例（GIMIC、電流の強さ）</summary>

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

| 項目 | 意味 |
| :--- | :--- |
| `magnet` | 磁場の向き |
| `bond` | 面が横切る結合の、2 つの原子の番号 |
| `fixpoint` | 環の面を決める 3 つ目の原子 |
| `distance` | 1 つ目の原子から面までの距離。結合の長さの半分にする |
| `height` | 環の上下の範囲 |
| `width` | 環の面内の範囲。負の側を環の中心まで、正の側を分子の外まで取る |

残りの `Advanced` と `Essential` の部分は、[入力例](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/ring_current)にあります。

</details>

```bash
gimic benzene_integral.inp > benzene_integral.out
```

強さは、出力の最後の `Induced current (nA/T)` です。

<details markdown="1">
<summary>出力の例（GIMIC）</summary>

```text
    Induced current (au)    :     0.430831
       Positive contribution:     0.608491  (  17.146915 )
       Negative contribution:    -0.177660  (  -5.006342 )

    Induced current (nA/T)  :    12.140574
```

</details>

表 1. 環電流の強さ（PBE0/def2-TZVP）。時計回りを正とする。

| 分子 | 横切る結合 | 時計回り（nA/T） | 反時計回り（nA/T） | 合計（nA/T） |
| :--- | :--- | ---: | ---: | ---: |
| ベンゼン | C–C | 17.1 | −5.0 | +12.1 |
| シクロブタジエン | 長い C–C | 2.7 | −23.6 | −21.0 |
| シクロブタジエン | 短い C–C | 3.5 | −24.3 | −20.8 |

合計が正なら芳香族、負なら反芳香族、0 に近ければ非芳香族です。同じ環なら、どの結合で切っても値はほぼ同じになります。シクロブタジエンの 2 つの値の差は 0.1 nA/T で、計算の確認になります。

**出力の符号は、面の置き方で変わることがあります。** シクロブタジエンの短い結合では、反時計回りの電流が +20.8 と出力されました。表 1 では、電流の向きに合わせて符号を直しています。向きは、次の節の図か AICD の矢印で確かめます。

縮環した分子では、結合ごとに積分すると、電流がどの環を回っているかがわかります。

## 7. GIMIC：電流の図

`calc=cdens` にすると、格子点での電流密度のベクトルを書き出します。

<details markdown="1">
<summary>入力例（GIMIC、電流の図）</summary>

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

`jvec.vti`（電流密度のベクトル）、`jmod.vti`（大きさ）、`acid.vti`（ACID）ができます。ParaView で開き、流線や矢印で描けます。Python の PyVista でも読めます。

![ベンゼンとシクロブタジエンの電流密度](../img/gimic_rings.png)

*図 2. 環の面から 2 bohr（1.06 Å）上の電流密度。磁場は手前に向く。緑の破線は、電流の強さを求めた面の位置。*

ベンゼンでは時計回り、シクロブタジエンでは反時計回りの電流が、環の上を流れています。

## 8. よくある問題

| 症状 | 原因と対処 |
| :--- | :--- |
| Gaussian が `nmr=csgt iop(10/93=1)` の計算で止まる | 入力の最後に、書き出すファイルの名前がない。座標のあとに空行を入れて書く |
| AICD が構造を読めない | `nosymm` を外す |
| AICD が画像を作らない | POV-Ray と PovChem が `PATH` にあるか、`povchem.cfg` と `periodic.tab` を置いたかを確かめる |
| ACID の図の矢印が重なって見にくい | `--maxarrowlength` で長い矢印を省く。`--scale` で全体を縮める |
| GIMIC の符号が予想と逆 | 電流の向きを図で確かめる |
| GIMIC の値が結合によって大きく違う | `width` が環の中心で始まっているか、`distance` が結合の半分になっているかを確かめる。縮環の分子では、実際に違うこともある |
| 環の向きが磁場に垂直でない | 環の面を *xy* 平面に合わせてから計算する。または `-b` や `magnet` を環に垂直な向きにする |

## 公式の説明書

- [ACID と AICD（開発した研究室のページ。入手方法の案内がある）](https://www.otto-diels-institut.de/herges/pages_en/projects_acid.html)
- [PovChem](https://www.chemicalgraphics.com/paul/Distribution.html)
- [POV-Ray](https://www.povray.org/)
- [GIMIC の説明書](https://gimic.readthedocs.io/)、[GIMIC のソースコード](https://github.com/qmcurrents/gimic)
- [ParaView](https://www.paraview.org/)

## 参考文献

1. R. Herges, D. Geuenich, *J. Phys. Chem. A* **2001**, *105*, 3214–3220. [doi:10.1021/jp0034426](https://doi.org/10.1021/jp0034426)
2. D. Geuenich, K. Hess, F. Köhler, R. Herges, *Chem. Rev.* **2005**, *105*, 3758–3772. [doi:10.1021/cr0300901](https://doi.org/10.1021/cr0300901)
3. J. Jusélius, D. Sundholm, J. Gauss, *J. Chem. Phys.* **2004**, *121*, 3952–3963. [doi:10.1063/1.1773136](https://doi.org/10.1063/1.1773136)
