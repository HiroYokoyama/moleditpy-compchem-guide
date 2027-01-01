# 計算化学のソフトウェア

[English](SOFTWARE.md) ・ [トップ](../index_JP.html)

よく使われるプログラムを、計算の種類ごとにまとめます。

## 目次

- [1. 選び方](#1-選び方)
- [2. 分子の量子化学](#2-分子の量子化学)
- [3. 半経験的方法](#3-半経験的方法)
- [4. 結晶と表面](#4-結晶と表面)
- [5. 分子動力学](#5-分子動力学)
- [6. 機械学習ポテンシャル](#6-機械学習ポテンシャル)
- [7. 構造の作成、表示、解析](#7-構造の作成表示解析)

## 1. 選び方

先に方法を決め、それができるプログラムを選びます。方法の選び方は[計算化学の地図](MAP_JP.md)にあります。同じ方法を使えるプログラムが複数あるときは、次の点で決めます。

- 研究室や計算機センターで、すでに使えるか
- 質問できる人が近くにいるか
- 比べたい論文が何を使っているか
- 自分の立場で使える利用条件か
- GPU や多数のノードを使えるか

同じ方法と基底関数でも、積分格子、補助基底、収束条件の既定値がプログラムで違うので、全エネルギーは少しずれます。エネルギーの差をとるときは、プログラムと設定をそろえます。

利用条件の列は 2026 年 12 月時点の目安です。「公開」はオープンソースを表します。企業での利用や最新の条件は、公式サイトで確かめてください。

「注意する点」は、機能と一般的な使い方をもとにしたものです。速さや精度を測って比べたものではありません。

## 2. 分子の量子化学

| プログラム | 利用条件 | 得意なこと | 注意する点 |
| :--- | :--- | :--- | :--- |
| [ORCA](https://www.faccts.de/orca/) | 学術無料 | DFT、TD-DFT、DLPNO-CCSD(T)、多参照法。大きめの分子の高精度計算に強い | 周期系は計算できない。ソースコードは非公開 |
| [Gaussian](https://gaussian.com/) | 有償 | DFT、TD-DFT、分光。論文での使用例が多い | DLPNO-CCSD(T) のような、大きな分子向けの結合クラスター法がない |
| [GAMESS (US)](https://www.ameslab.gov/gamess-open-source-quantum-chemistry-software) | 無料、要同意 | HF から CC、多参照法、フラグメント分子軌道法 | 入力の書式が古く、慣れが必要 |
| [Q-Chem](https://www.q-chem.com/) | 有償 | 多くの汎関数、励起状態 | Gaussian や ORCA より、使用例と解説が少ない |
| [TURBOMOLE](https://www.turbomole.org/) | 有償 | RI 近似による速い DFT と CC2 | 対話式の入力作成に慣れが必要 |
| [AMS (ADF)](https://www.scm.com/) | 有償 | スレーター型の基底関数、相対論効果 | CCSD(T) などの波動関数法は使えないか、限られる |
| [Molpro](https://www.molpro.net/) | 有償 | 高精度の電子相関、多参照法 | 中心は波動関数法。DFT だけが目的なら、ほかのプログラムで足りる |
| [CFOUR](https://cfour.uni-mainz.de/cfour/) | 非商用無料 | 結合クラスター法による構造と物性 | DFT はない。小さい分子向き |
| [OpenMolcas](https://gitlab.com/Molcas/OpenMolcas) | 公開 | CASSCF、CASPT2 | 活性空間を選ぶ知識が必要 |
| [Psi4](https://psicode.org/) | 公開 | DFT、CC、SAPT。Python から使える | 複数のノードにまたがる並列計算はできない |
| [PySCF](https://pyscf.org/) | 公開 | Python のライブラリ。分子と周期系 | Python で計算を組み立てる知識が必要 |
| [NWChem](https://nwchemgit.github.io/) | 公開 | 大規模な並列計算、平面波 DFT も | 設定の項目が多く、慣れが必要 |
| [Dalton](https://daltonprogram.org/) | 公開 | 応答理論による分子の物性 | 日常的な構造最適化より、物性の計算に向く |

入力の書き方は [ORCA、Gaussian、xTB の使い方](INPUT_MOLECULE_JP.md)にあります。

## 3. 半経験的方法

| プログラム | 利用条件 | 得意なこと | 注意する点 |
| :--- | :--- | :--- | :--- |
| [xtb](https://xtb-docs.readthedocs.io/) | 公開 | GFN2-xTB などの GFN 法。最適化、振動、MD | 反応障壁や反応エネルギーの精度は、DFT より低い |
| [CREST](https://crest-lab.github.io/crest-docs/) | 公開 | GFN 法による配座探索 | 見つかった配座は、DFT で順位を付け直す |
| [MOPAC](https://openmopac.net/) | 公開 | PM6、PM7 | 誤差の大きさが、元素と結合の種類で大きく違う |
| [DFTB+](https://dftbplus.org/) | 公開 | DFTB 法。分子と周期系 | 元素の組み合わせごとにパラメータが必要 |

## 4. 結晶と表面

| プログラム | 利用条件 | 得意なこと | 注意する点 |
| :--- | :--- | :--- | :--- |
| [Quantum ESPRESSO](https://www.quantum-espresso.org/) | 公開 | 平面波 DFT。フォノンやバンドのツールが付属 | 擬ポテンシャルを自分で選ぶ。ハイブリッド汎関数は重い |
| [VASP](https://www.vasp.at/) | 有償 | PAW 法の平面波 DFT。論文での使用例が多い | 付属の PAW ポテンシャルも、ライセンスのある人しか使えない |
| [CP2K](https://www.cp2k.org/) | 公開 | ガウス関数と平面波の併用。大きい系の AIMD | 入力の項目が多い。*k* 点を使う計算では、機能が限られる |
| [ABINIT](https://www.abinit.org/) | 公開 | 平面波 DFT、応答関数、*GW* | VASP や Quantum ESPRESSO より、使用例と解説が少ない |
| [GPAW](https://gpaw.readthedocs.io/) | 公開 | PAW 法。Python と ASE から使う | Python の知識が必要 |
| [SIESTA](https://siesta-project.org/siesta/) | 公開 | 局在した原子軌道の基底。大きい系向き | 基底関数が十分かどうかを、自分で確かめる |
| [Phonopy](https://phonopy.github.io/phonopy/) | 公開 | ほかの DFT の力からフォノンを計算 | 力の計算には、別の DFT プログラムが必要 |

入力の書き方は [Quantum ESPRESSO と VASP の使い方](INPUT_PERIODIC_JP.md)にあります。

## 5. 分子動力学

| プログラム | 利用条件 | 得意なこと | 注意する点 |
| :--- | :--- | :--- | :--- |
| [GROMACS](https://www.gromacs.org/) | 公開 | 生体分子と溶液。CPU でも GPU でも速い | 特殊な形のポテンシャルや反応の計算には向かない |
| [LAMMPS](https://www.lammps.org/) | 公開 | 材料。使えるポテンシャルの種類が多い | 生体分子の構造と力場の準備には、別のツールが必要 |
| [OpenMM](https://openmm.org/) | 公開 | Python から使う GPU 向けの MD | Python の知識が必要。CPU だけでは遅い |
| [AmberTools](https://ambermd.org/) | 公開 | Amber 力場の準備と解析 | GPU で速い MD 本体（pmemd）は含まれない |
| [Amber](https://ambermd.org/) | 非商用無料 | GPU で速い MD 本体（pmemd） | 生体分子と有機分子の力場が中心。材料には向かない |
| [NAMD](https://www.tcbg.illinois.edu/Research/namd/) | 非商用無料 | 大きな生体分子の並列計算 | 構造の準備と解析は、VMD など別のソフトで行う |
| [CHARMM](https://academiccharmm.org/) | 学術無料 | CHARMM 力場、多様な解析 | 独自の入力言語に慣れが必要 |
| [PLUMED](https://www.plumed.org/) | 公開 | 拡張サンプリング。ほかの MD プログラムに組み込む | 反応座標は自分で選ぶ。選び方が結果を左右する |
| [Packmol](https://m3g.github.io/packmol/) | 公開 | 分子を詰めた初期配置 | できた配置は平衡ではない。MD の前に最適化と平衡化が必要 |

MD では、プログラムとは別に力場を選びます。同じ力場を複数のプログラムで使えることもあります。

入力の書き方は [GROMACS、LAMMPS、OpenMM の使い方](INPUT_MD_JP.md)にあります。

## 6. 機械学習ポテンシャル

| プログラム | 利用条件 | 得意なこと | 注意する点 |
| :--- | :--- | :--- | :--- |
| [AIMNet2](https://github.com/isayevlab/aimnetcentral) | 公開 | 有機分子。電荷をもつ分子も扱う | 扱える元素が限られる |
| [Orb](https://github.com/orbital-materials/orb-models) | 公開 | OrbMol は分子、ほかは材料向け | 力を直接予測するモデルでは、MD でエネルギーが保存しない |
| [MACE](https://github.com/ACEsuit/mace) | 公開 | 学習用のコードと汎用モデル | モデルごとに、利用条件と扱える系が違う |
| [CHGNet](https://github.com/CederGroupHub/chgnet) | 公開 | 無機結晶 | 分子や溶液には向かない |
| [fairchem](https://github.com/facebookresearch/fairchem) | 公開 | 分子、触媒、材料のモデル | UMA のモデルを入手するには、利用条件への同意が必要 |
| [NequIP](https://github.com/mir-group/nequip) | 公開 | 自分の系での学習 | 学習データを自分で用意する |
| [DeePMD-kit](https://github.com/deepmodeling/deepmd-kit) | 公開 | 自分の系での学習、大規模な MD | 学習データを自分で用意する。多くの構造が必要 |

コードが公開されていても、学習済みモデルには別の利用条件が付くことがあります。学習データの範囲も確かめてください（[学習していない系](ML_POTENTIALS_JP.md#学習していない系)）。

計算のしかたは[機械学習ポテンシャルの使い方](INPUT_MLIP_JP.md)にあります。

## 7. 構造の作成、表示、解析

| プログラム | 利用条件 | 得意なこと | 注意する点 |
| :--- | :--- | :--- | :--- |
| [MoleditPy](https://hiroyokoyama.github.io/python_molecular_editor/) | 公開 | 分子の作成、入力の作成、結果の表示 | 新しいソフトなので、使用例と解説が少ない |
| [Avogadro](https://avogadro.cc/) | 公開 | 分子の作成と入力の作成 | 計算結果の解析機能は限られる |
| [Chemcraft](https://www.chemcraftprog.com/) | 有償 | 多くの量子化学プログラムの結果の表示と、入力の作成 | 機能を絞った無料版は Windows 用だけ |
| [GaussView](https://gaussian.com/gaussview6/) | 有償 | Gaussian の入力の作成と結果の表示 | Gaussian 以外のプログラムには向かない |
| [VMD](https://www.tcbg.illinois.edu/Research/vmd/) | 非商用無料 | MD のトラジェクトリの表示と解析 | [下の表](#タンパク質と-md-の表示) |
| [PyMOL](https://pymol.org/) | 公開版と有償版 | タンパク質の描画 | [下の表](#タンパク質と-md-の表示) |
| [ChimeraX](https://www.cgl.ucsf.edu/chimerax/) | 非商用無料 | タンパク質と密度マップの表示 | [下の表](#タンパク質と-md-の表示) |
| [VESTA](https://jp-minerals.org/vesta/en/) | 非商用無料 | 結晶構造と体積データの表示 | 分子の計算結果の解析には向かない |
| [Multiwfn](http://sobereva.com/multiwfn/) | 公開 | 波動関数の解析 | 番号で選ぶ対話式で、項目が多く、慣れが必要 |
| [ASE](https://ase-lib.org/) | 公開 | Python から多くの計算プログラムを動かす | Python の知識が必要。計算プログラムは別に用意する |
| [RDKit](https://www.rdkit.org/) | 公開 | SMILES の処理、配座の生成 | Python の知識が必要。金属錯体は苦手 |
| [Open Babel](https://openbabel.org/) | 公開 | ファイル形式の変換 | 作った 3D 構造は粗いので、計算の前に最適化する |
| [MDAnalysis](https://www.mdanalysis.org/) | 公開 | Python での MD の解析 | Python の知識が必要。画面には表示しない |

### タンパク質と MD の表示

| プログラム | 得意なこと | 苦手なこと |
| :--- | :--- | :--- |
| PyMOL | 論文用の図。リボン、表面、影の描画と、原子を選ぶ書き方が充実している。解説も多い | 長いトラジェクトリの解析。量子化学の入力と結果 |
| ChimeraX | 大きな複合体と、クライオ電子顕微鏡の密度。画質も高い | MD の解析機能は VMD より少ない |
| VMD | トラジェクトリの再生と解析。読める形式とプラグインが多い | 操作画面が古く、慣れが必要。きれいな図には設定の手間がかかる |
| MoleditPy | 構造の編集から量子化学の入力と結果までを、1 つの画面で扱える | 表示のしかた、原子の選び方、解析の種類は、上の 3 つより少ない。タンパク質の表面は、ファンデルワールス表面だけ。新しいソフトなので、使用例と解説も少ない |

- 論文に載せるタンパク質の図：PyMOL か ChimeraX
- MD のトラジェクトリを調べる：VMD。決まった解析をくり返すなら MDAnalysis や cpptraj（AmberTools）
- MD の構造の一部を切り出して量子化学計算をする：MoleditPy

MoleditPy でタンパク質とトラジェクトリを表示するには、プラグインの [Large System Viewer](https://hiroyokoyama.github.io/moleditpy_large_system_viewer/) を使います。XTC、TRR、DCD を読むには [MD Trajectory Viewer](https://github.com/HiroYokoyama/moleditpy_md_trajectory_viewer) も入れます。

このサイトは MoleditPy の開発者が作っています。上の比較は機能と使い方をもとにしたもので、速さや画質を測って比べたものではありません。
