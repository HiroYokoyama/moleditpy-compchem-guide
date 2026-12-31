# 計算化学のソフトウェア

[English](SOFTWARE.md) ・ [トップ](../index_JP.html)

よく使われるプログラムを、計算の種類ごとにまとめます。すべてを挙げた表ではありません。

## 目次

- [1. 選び方](#1-選び方)
- [2. 分子の量子化学](#2-分子の量子化学)
- [3. 半経験的方法](#3-半経験的方法)
- [4. 結晶と表面](#4-結晶と表面)
- [5. 分子動力学](#5-分子動力学)
- [6. 機械学習ポテンシャル](#6-機械学習ポテンシャル)
- [7. 構造の作成、表示、解析](#7-構造の作成表示解析)
- [8. MoleditPy のプラグイン](#8-moleditpy-のプラグイン)

## 1. 選び方

先に方法を決め、それができるプログラムを選びます。方法の選び方は[計算化学の地図](MAP_JP.md)にあります。同じ方法を使えるプログラムが複数あるときは、次の点で決めます。

- 研究室や計算機センターで、すでに使えるか
- 質問できる人が近くにいるか
- 比べたい論文が何を使っているか
- 自分の立場で使える利用条件か
- GPU や多数のノードを使えるか

同じ方法と基底関数でも、積分格子、補助基底、収束条件の既定値がプログラムで違うので、全エネルギーは少しずれます。エネルギーの差をとるときは、同じプログラムと同じ設定でそろえます。

利用条件の列は 2026 年 12 月時点の目安です。「公開」はオープンソースを表します。企業での利用や最新の条件は、公式サイトで確かめてください。

## 2. 分子の量子化学

| プログラム | 利用条件 | 得意なこと |
| :--- | :--- | :--- |
| [ORCA](https://www.faccts.de/orca/) | 学術無料 | DFT、TD-DFT、DLPNO-CCSD(T)、多参照法。大きめの分子の高精度計算に強い |
| [Gaussian](https://gaussian.com/) | 有償 | DFT、TD-DFT、分光。論文での使用例が多い |
| [GAMESS (US)](https://www.ameslab.gov/gamess-open-source-quantum-chemistry-software) | 無料、要同意 | HF から CC、多参照法、フラグメント分子軌道法 |
| [Q-Chem](https://www.q-chem.com/) | 有償 | 多くの汎関数、励起状態 |
| [TURBOMOLE](https://www.turbomole.org/) | 有償 | RI 近似による速い DFT と CC2 |
| [AMS (ADF)](https://www.scm.com/) | 有償 | スレーター型の基底関数、相対論効果 |
| [Molpro](https://www.molpro.net/) | 有償 | 高精度の電子相関、多参照法 |
| [CFOUR](https://cfour.uni-mainz.de/cfour/) | 非商用無料 | 結合クラスター法による構造と物性 |
| [OpenMolcas](https://gitlab.com/Molcas/OpenMolcas) | 公開 | CASSCF、CASPT2 |
| [Psi4](https://psicode.org/) | 公開 | DFT、CC、SAPT。Python から使える |
| [PySCF](https://pyscf.org/) | 公開 | Python のライブラリ。分子と周期系 |
| [NWChem](https://nwchemgit.github.io/) | 公開 | 大規模な並列計算、平面波 DFT も |
| [Dalton](https://daltonprogram.org/) | 公開 | 応答理論による分子の物性 |

## 3. 半経験的方法

| プログラム | 利用条件 | 得意なこと |
| :--- | :--- | :--- |
| [xtb](https://xtb-docs.readthedocs.io/) | 公開 | GFN2-xTB などの GFN 法。最適化、振動、MD |
| [CREST](https://crest-lab.github.io/crest-docs/) | 公開 | GFN 法による配座探索 |
| [MOPAC](https://openmopac.net/) | 公開 | PM6、PM7 |
| [DFTB+](https://dftbplus.org/) | 公開 | DFTB 法。分子と周期系 |

## 4. 結晶と表面

| プログラム | 利用条件 | 得意なこと |
| :--- | :--- | :--- |
| [VASP](https://www.vasp.at/) | 有償 | PAW 法の平面波 DFT。論文での使用例が多い |
| [Quantum ESPRESSO](https://www.quantum-espresso.org/) | 公開 | 平面波 DFT。フォノンやバンドのツールが付属 |
| [CP2K](https://www.cp2k.org/) | 公開 | ガウス関数と平面波の併用。大きい系の AIMD |
| [ABINIT](https://www.abinit.org/) | 公開 | 平面波 DFT、応答関数、*GW* |
| [GPAW](https://gpaw.readthedocs.io/) | 公開 | PAW 法。Python と ASE から使う |
| [SIESTA](https://siesta-project.org/siesta/) | 公開 | 局在した原子軌道の基底。大きい系向き |
| [Phonopy](https://phonopy.github.io/phonopy/) | 公開 | ほかの DFT の力からフォノンを計算 |

## 5. 分子動力学

| プログラム | 利用条件 | 得意なこと |
| :--- | :--- | :--- |
| [GROMACS](https://www.gromacs.org/) | 公開 | 生体分子と溶液。CPU でも GPU でも速い |
| [LAMMPS](https://www.lammps.org/) | 公開 | 材料。使えるポテンシャルの種類が多い |
| [OpenMM](https://openmm.org/) | 公開 | Python から使う GPU 向けの MD |
| [AmberTools](https://ambermd.org/) | 公開 | Amber 力場の準備と解析 |
| [Amber](https://ambermd.org/) | 非商用無料 | GPU で速い MD 本体（pmemd） |
| [NAMD](https://www.tcbg.illinois.edu/Research/namd/) | 非商用無料 | 大きな生体分子の並列計算 |
| [CHARMM](https://academiccharmm.org/) | 学術無料 | CHARMM 力場、多様な解析 |
| [PLUMED](https://www.plumed.org/) | 公開 | 拡張サンプリング。ほかの MD プログラムに組み込む |
| [Packmol](https://m3g.github.io/packmol/) | 公開 | 分子を詰めた初期配置 |

MD では、プログラムとは別に力場を選びます。同じ力場を複数のプログラムで使えることもあります。

## 6. 機械学習ポテンシャル

| プログラム | 利用条件 | 得意なこと |
| :--- | :--- | :--- |
| [AIMNet2](https://github.com/isayevlab/aimnetcentral) | 公開 | 有機分子。電荷をもつ分子も扱う |
| [Orb](https://github.com/orbital-materials/orb-models) | 公開 | OrbMol は分子、ほかは材料向け |
| [MACE](https://github.com/ACEsuit/mace) | 公開 | 学習用のコードと汎用モデル |
| [CHGNet](https://github.com/CederGroupHub/chgnet) | 公開 | 無機結晶 |
| [fairchem](https://github.com/facebookresearch/fairchem) | 公開 | 分子、触媒、材料のモデル |
| [NequIP](https://github.com/mir-group/nequip) | 公開 | 自分の系での学習 |
| [DeePMD-kit](https://github.com/deepmodeling/deepmd-kit) | 公開 | 自分の系での学習、大規模な MD |

コードが公開されていても、学習済みモデルには別の利用条件が付くことがあります。学習データの範囲も確かめてください（[学習していない系](ML_POTENTIALS_JP.md#学習していない系)）。

## 7. 構造の作成、表示、解析

| プログラム | 利用条件 | 得意なこと |
| :--- | :--- | :--- |
| [MoleditPy](https://hiroyokoyama.github.io/python_molecular_editor/) | 公開 | 分子の作成、入力の作成、結果の表示 |
| [Avogadro](https://avogadro.cc/) | 公開 | 分子の作成と入力の作成 |
| [VMD](https://www.tcbg.illinois.edu/Research/vmd/) | 非商用無料 | MD のトラジェクトリの表示と解析 |
| [PyMOL](https://pymol.org/) | 公開版と有償版 | タンパク質の描画 |
| [VESTA](https://jp-minerals.org/vesta/en/) | 非商用無料 | 結晶構造と体積データの表示 |
| [Multiwfn](http://sobereva.com/multiwfn/) | 公開 | 波動関数の解析 |
| [ASE](https://ase-lib.org/) | 公開 | Python から多くの計算プログラムを動かす |
| [RDKit](https://www.rdkit.org/) | 公開 | SMILES の処理、配座の生成 |
| [Open Babel](https://openbabel.org/) | 公開 | ファイル形式の変換 |
| [MDAnalysis](https://www.mdanalysis.org/) | 公開 | Python での MD の解析 |

## 8. MoleditPy のプラグイン

入力の作成や結果の表示に、次のプラグインを使えます。計算プログラム自体は、別に用意が要るものがほとんどです。

| プログラム | プラグイン |
| :--- | :--- |
| ORCA | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro)、[ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer)、[ORCA Batch Runner](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Batch%20Runner) |
| Gaussian | [Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro)、[Gaussian Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Result%20Analyzer) |
| GAMESS (US) | [GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro)、[GAMESS Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Result%20Analyzer) |
| Q-Chem | [Q-Chem Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Q-Chem%20Input%20Generator) |
| TURBOMOLE | [TURBOMOLE Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=TURBOMOLE%20Input%20Generator) |
| AMS (ADF) | [ADF Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ADF%20Input%20Generator) |
| Molpro | [Molpro Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molpro%20Input%20Generator) |
| CFOUR | [CFOUR Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CFOUR%20Input%20Generator) |
| OpenMolcas | [OpenMolcas Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMolcas%20Input%20Generator) |
| Psi4 | [Psi4 Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Psi4%20Input%20Generator) |
| PySCF | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator)、[PySCF Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Input%20Generator) |
| NWChem | [NWChem Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NWChem%20Input%20Generator) |
| Dalton | [Dalton Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Dalton%20Input%20Generator) |
| xtb | [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer)、[Tblite Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Tblite%20Calculator) |
| MOPAC | [MOPAC Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MOPAC%20Input%20Generator) |
| VASP | [VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator)、[VASP Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Result%20Analyzer) |
| Quantum ESPRESSO | [Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator)、[Quantum ESPRESSO Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Result%20Analyzer) |
| CP2K | [CP2K Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CP2K%20Input%20Generator) |
| GROMACS | [GROMACS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GROMACS%20Input%20Generator) |
| LAMMPS | [LAMMPS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=LAMMPS%20Input%20Generator) |
| OpenMM | [OpenMM Script Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMM%20Script%20Generator) |
| Packmol | [Bilayer Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Bilayer%20Builder%20%28Packmol-GUI%20for%20MoleditPy%29) |
| AIMNet2 | [AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator) |
| Orb | [OrbMol Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OrbMol%20Calculator) |
| VMD | [VMD-Tachyon Export](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VMD-Tachyon%20Export) |
| Multiwfn | [Multiwfn Console](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Multiwfn%20Console) |
| Open Babel | [OpenBabel Conversion Tool](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenBabel%20Conversion%20Tool)、[Open Babel Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Open%20Babel%20Optimizer) |
