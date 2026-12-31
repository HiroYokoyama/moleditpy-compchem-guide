# MoleditPy の使い方

[English](INPUT_MOLEDITPY.md) ・ [トップ](../index_JP.html)

[MoleditPy](https://hiroyokoyama.github.io/python_molecular_editor/) は、分子を描いて立体構造を作り、計算の準備をする無料のソフトウェアです。計算プログラムの入力を作る機能や、結果を見る機能は、プラグインで加えます。このページでは、酢酸エチルを例に、分子を描くところから、ORCA で計算して結果を見るところまでを説明します。Gaussian、GAMESS、Quantum ESPRESSO、VASP でも、同じ流れで使えます。

## 目次

- [1. インストール](#1-インストール)
- [2. 分子を描く](#2-分子を描く)
- [3. 立体構造にする](#3-立体構造にする)
- [4. 測る、保存する](#4-測る保存する)
- [5. プラグインを入れる](#5-プラグインを入れる)
- [6. ORCA の入力を作る](#6-orca-の入力を作る)
- [7. 結果を見る](#7-結果を見る)
- [8. ほかの計算プログラム](#8-ほかの計算プログラム)
- [9. そのほかのプラグイン](#9-そのほかのプラグイン)
- [さらに詳しく](#さらに詳しく)

## 1. インストール

Python 3.9 以上が必要です。Windows では PowerShell、macOS と Linux ではターミナルで、次の 2 行を順に実行します。

```
python -m pip install moleditpy-installer
python -m moleditpy_installer
```

終わったら `moleditpy` で起動します。うまくいかないときは、[クイックスタート](https://github.com/HiroYokoyama/python_molecular_editor/wiki/Quick-Start-JP)を見てください。

## 2. 分子を描く

画面の左が 2D の図、右が 3D の構造です。作り方は 2 つあります。

- 描く：上のツールバーで元素や結合を選び、左の画面をクリック、ドラッグする。環は「Templates」から選ぶ
- SMILES から作る：「File > Import > SMILES...」に、酢酸エチルなら `CCOC(C)=O` と入力する

水素は自動で補われます。画面の右下に出る分子式（C4H8O2）で、描き間違いがないかを確かめます。間違えたときは `Ctrl+Z` で戻します。

## 3. 立体構造にする

「Convert 2D to 3D」を押すと、水素の付いた立体構造ができます。

![2D の図と 3D の構造を並べた MoleditPy の画面](../img/moleditpy_main.png)

図 1. 酢酸エチル。左が 2D の図、右が 3D の構造。

3D の画面は、左ドラッグで回り、ホイールで大きさが変わります。この構造は力場で最適化したもので、計算の出発点になります。力場が見つけるのは近くの安定な形なので、柔らかい分子では[配座探索](MOLECULE_JP.md#2-配座)が必要です。もう一度「Convert 2D to 3D」を押すと、2D の図から作り直すので、3D で加えた変更は消えることがあります。

## 4. 測る、保存する

「3D Select」を押し、3D の構造の原子を順にクリックします。

| 選ぶ原子の数 | 表示される値 |
| ---: | :--- |
| 2 | 距離 |
| 3 | 結合角 |
| 4 | 二面角 |

- 「File > Save Project」：2D と 3D をまとめて保存する。あとで続きを編集できる
- 画面の右下の「Export 3D」：構造を XYZ ファイルや MOL ファイル、画面を画像として書き出す

## 5. プラグインを入れる

最初に Plugin Installer を入れます。ほかのプラグインは、そのあと MoleditPy の中から入れられます。

1. [Plugin Installer のページ](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Plugin%20Installer)で「Download」を押し、`plugin_installer.py` を保存する
2. 「Plugin > Plugin Manager...」を開き、保存したファイルをその画面にドロップする
3. 名前と作者を確かめて入れ、画面を閉じる。「Plugin」メニューに「Plugin Installer...」が加わる
4. 「Plugin > Plugin Installer...」を開き、使いたいプラグインを検索して「Install」を押す
5. 画面を閉じると、入れたプラグインが使えるようになる

![Plugin Installer の画面](../img/moleditpy_plugin_installer.png)

図 2. Plugin Installer。「result analyzer」で検索したところ。

このページの例では、ORCA Input Generator Pro と ORCA Result Analyzer を入れます。更新があるときは、同じ画面の「Update All」でまとめて更新できます。

どんなプラグインがあるかは、[プラグインの一覧](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/)でも見られます。プラグインは MoleditPy と同じ権限で動くプログラムなので、信頼できる作者のものだけを入れてください。

## 6. ORCA の入力を作る

[ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro) を入れると、画面の右下の「Export 3D」に「ORCA Input...」が加わります。3D の構造を作ってから選びます。

![Export 3D のメニュー](../img/moleditpy_export.png)

図 3. 「Export 3D」のメニュー。入力を作るプラグインを入れると、項目が増えます。

![ORCA の入力を作る画面](../img/moleditpy_orca_input.png)

図 4. 酢酸エチルの構造最適化と振動計算の入力。

1. 「Simple Input Line」に計算方法を書く。ここでは `! r2SCAN-3c TightOpt Freq`（構造最適化と振動計算）。「Builder...」で項目から選んでもよい
2. 「Charge」と「Mult」で、電荷とスピン多重度を確かめる。酢酸エチルは 0 と 1
3. 「Processors」と「MaxCore」を、計算機に合わせる。`MaxCore` は 1 コアあたりのメモリ
4. 右の「Input Preview」を見て、「Save ORCA Input File...」で保存する

保存したファイルを ORCA で計算します。ORCA は別に用意します。計算のしかたと、方法の選び方は、[ORCA、Gaussian、xTB の使い方](INPUT_MOLECULE_JP.md)を見てください。

```
/path/to/orca ethyl-acetate-opt.inp > ethyl-acetate-opt.out
```

## 7. 結果を見る

[ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer) を入れておき、出力ファイル（`.out`）を MoleditPy の画面にドロップします。

![酢酸エチルの出力を開いた画面](../img/moleditpy_analyzer.png)

図 5. 最適化した構造と、ORCA Result Analyzer。

結果に含まれる項目のボタンが使えるようになります。まず「Status」が「Terminated normally」であることを確かめます。「Frequencies」を開くと、振動数の一覧と、原子の動きを見られます。安定構造なら、虚振動はありません。「Open Spectrum」で IR スペクトルを描けます。

![酢酸エチルの IR スペクトルの計算値](../img/ethyl_acetate_ir.png)

図 6. r²SCAN-3c で計算した、酢酸エチルの IR スペクトル。1788 cm⁻¹ が C=O 伸縮、1251 cm⁻¹ と 1055 cm⁻¹ が C–O 伸縮です。

このページの入力と出力は [GitHub](https://github.com/HiroYokoyama/moleditpy-compchem-guide/tree/main/examples/orca_ethyl_acetate) に置いてあります。ORCA がなくても、出力を開いて結果の見方を試せます。NMR の計算結果も入っています。

## 8. ほかの計算プログラム

Gaussian、GAMESS、Quantum ESPRESSO、VASP でも、流れは同じです。右下の「Export 3D」から入力を作り、計算し、出力を MoleditPy の画面にドロップします。

表 1. プログラムごとのプラグイン。

| プログラム | 入力を作る | 結果を見る | 開くファイル |
| :--- | :--- | :--- | :--- |
| ORCA | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro) | [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer) | `.out` |
| Gaussian | [Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro) | [Gaussian Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Result%20Analyzer) | `.log`、`.fchk` |
| GAMESS | [GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro) | [GAMESS Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Result%20Analyzer) | `.log` |
| Quantum ESPRESSO | [Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator) | [Quantum ESPRESSO Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Result%20Analyzer) | `.out` |
| VASP | [VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator) | [VASP Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Result%20Analyzer) | `vasprun.xml` |

結晶や表面の計算では、先に [Cell Editor](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Cell%20Editor) や [Slab Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Slab%20Builder) で周期構造を作ります。VASP では、擬ポテンシャルの `POTCAR` を自分で用意します。

計算方法の書き方と結果の確かめ方は、それぞれのページで説明しています。

- [ORCA、Gaussian、xTB の使い方](INPUT_MOLECULE_JP.md)
- [Quantum ESPRESSO と VASP の使い方](INPUT_PERIODIC_JP.md)
- [GROMACS、LAMMPS、OpenMM の使い方](INPUT_MD_JP.md)
- [機械学習ポテンシャルの使い方](INPUT_MLIP_JP.md)

入力を作るプラグインは、ほかに [ADF](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ADF%20Input%20Generator)、[CFOUR](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CFOUR%20Input%20Generator)、[CP2K](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CP2K%20Input%20Generator)、[Dalton](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Dalton%20Input%20Generator)、[MOPAC](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MOPAC%20Input%20Generator)、[Molpro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molpro%20Input%20Generator)、[NWChem](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NWChem%20Input%20Generator)、[OpenMolcas](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMolcas%20Input%20Generator)、[Psi4](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Psi4%20Input%20Generator)、[Q-Chem](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Q-Chem%20Input%20Generator)、[TURBOMOLE](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=TURBOMOLE%20Input%20Generator) 用もあります。

## 9. そのほかのプラグイン

プラグインは 120 種類以上あります。表 2 はその一部で、全体は[プラグインの一覧](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/)から探せます。

表 2. 目的とプラグイン。

| すること | プラグイン |
| :--- | :--- |
| MoleditPy の中で量子化学計算をする | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator) |
| 半経験的方法や機械学習ポテンシャルで計算する | [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer)、[AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator) |
| 配座を探す | [Conformational Search](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Conformational%20Search) |
| 計算機に投入して、結果を受け取る | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager) |
| 軌道や電子密度を見る | [Cube File Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Cube%20File%20Viewer)、[Molden Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molden%20Analyzer) |
| 結合や分子間の相互作用を調べる | [QTAIM Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=QTAIM%20Analyzer)、[NCI Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NCI%20Analyzer)、[IGMH Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=IGMH%20Analyzer) |
| MD の系を作る、トラジェクトリを見る | [MD System Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20System%20Builder)、[MD Trajectory Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20Trajectory%20Viewer) |
| 発表用の図を作る | [Advanced Rendering](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Advanced%20Rendering)、[Blender Export](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Blender%20Export) |

ORCA などの計算プログラムがないときは、[PySCF Calculator のチュートリアル](https://hiroyokoyama.github.io/moleditpy_pyscf-calculator/tutorial/index.html)で、計算を最初から最後まで試せます。

## さらに詳しく

- [画像付き入門](https://github.com/HiroYokoyama/python_molecular_editor/wiki/Your-First-Molecule-JP)
- [ユーザーマニュアル](https://github.com/HiroYokoyama/python_molecular_editor/wiki/User-Manual-JP)
- [プラグインの使い方](https://github.com/HiroYokoyama/python_molecular_editor/wiki/Using-Plugins-JP)
