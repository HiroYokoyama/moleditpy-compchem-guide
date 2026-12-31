# 計算化学の地図

[English](MAP.md) ・ [トップ](../index_JP.html)

DFT、MD、AIMD、MLIP といった言葉は、同じ種類のものを並べた一覧ではありません。DFT と MLIP はエネルギーを求める方法、MD は原子を動かす方法、AIMD はその組み合わせです。このページでは、計算を 3 つの選択に分けて整理します。

1. 何を見るか：原子、分子、集合体、溶液、生体分子、結晶、表面
2. エネルギーをどう求めるか：波動関数法、DFT、半経験的方法、機械学習ポテンシャル、力場
3. 構造をどう扱うか：1 つの構造、最適化、分子動力学、モンテカルロ

どれか 1 種類の計算をしたことがあり、ほかの分野との関係を知りたい方に向けて書いています。

## 目次

- [1. 何を見るか](#1-何を見るか)
- [2. エネルギーをどう求めるか](#2-エネルギーをどう求めるか)
- [3. 構造をどう扱うか](#3-構造をどう扱うか)
- [4. 2 と 3 の組み合わせ](#4-2-と-3-の組み合わせ)
- [5. 周りの環境をどう入れるか](#5-周りの環境をどう入れるか)
- [6. 問いから選ぶ](#6-問いから選ぶ)
- [7. 誤差はどこから来るか](#7-誤差はどこから来るか)
- [8. 原子より上のスケール](#8-原子より上のスケール)
- [9. MoleditPy のプラグイン](#9-moleditpy-のプラグイン)
- [参考文献](#参考文献)

## 1. 何を見るか

対象が大きくなると、原子の数が増えるだけでなく、それまで考えなくてよかった問題が加わります。

| 対象 | 代表的な問い | 新しく加わる問題 | よく使う方法 |
| :--- | :--- | :--- | :--- |
| 原子 | イオン化エネルギー、スピン状態 | 電子相関、相対論効果 | 波動関数法 |
| [分子](MOLECULE_JP.md) | 構造、反応、スペクトル | 結合の組み替え、配座 | DFT、CCSD(T) |
| [集合体（錯体、クラスター）](INTERMOLECULAR_JP.md) | 会合の強さ、並び方 | 分散力、多数の配置 | 分散力補正 DFT、xTB |
| [溶液・液体](INTERMOLECULAR_JP.md) | 溶解度、p*K*<sub>a</sub>、溶媒の構造 | 熱運動、統計平均 | 連続体モデル、MD |
| [高分子・生体分子](MOLECULAR_DYNAMICS_JP.md) | 折りたたみ、結合親和性 | 長い時間スケール | 古典 MD、QM/MM |
| [結晶](PERIODIC_SYSTEMS_JP.md) | バンド、格子定数、弾性 | 周期性、*k* 点 | 平面波 DFT |
| [表面・界面](PERIODIC_SYSTEMS_JP.md) | 吸着、触媒、電極 | 周期性と乱れの共存 | スラブ模型の DFT、MLIP |

## 2. エネルギーをどう求めるか

原子の位置を与えるとエネルギーと力が返ってくる、という点はどの方法も同じです。違いは、電子をどこまで解くかにあります。

| 方法 | 電子の扱い | 計算量の目安 | 注意する点 |
| :--- | :--- | :--- | :--- |
| [波動関数法](ELECTRONIC_STRUCTURE_JP.md)（MP2、CCSD(T)） | 波動関数を近似的に解く | MP2 は *N*⁵、CCSD(T) は *N*⁷ | 小さい系に限られる。基底関数の影響が大きい |
| [DFT](DFT_JP.md) [1, 2] | 電子密度から求める | *N*³〜*N*⁴ | 汎関数で結果が変わる。分散力は補正が要る [3] |
| 半経験的方法（GFN2-xTB [4]、PM7） | 積分を減らし、パラメータで補う | *N*³（係数が小さい） | 反応障壁や珍しい結合では誤差が大きい |
| [機械学習ポテンシャル](ML_POTENTIALS_JP.md)（MLIP） [5, 6] | 解かない。DFT などの結果を学習 | *N* | 学習データから離れた構造では信頼できない |
| [古典力場](MOLECULAR_DYNAMICS_JP.md) | 解かない。結合・電荷・ファンデルワールスの式 | *N*〜*N* log *N* | ふつうは結合の組み替えを扱えない |
| 粗視化模型 | 解かない。数個の原子を 1 粒子にする | *N* | 原子レベルの細部が消える |

*N* は系の大きさです。CCSD(T) は、系を 2 倍にすると計算量がおよそ 2⁷ = 128 倍になります。局所相関を使う DLPNO-CCSD(T) [7] はこの増え方を大きく抑え、数百原子まで届きます。

## 3. 構造をどう扱うか

| 扱い方 | わかること |
| :--- | :--- |
| 一点計算 | その構造でのエネルギーと性質 |
| 構造最適化 | 安定構造、遷移状態 |
| 振動計算 | 赤外・ラマン、熱力学量 |
| 分子動力学（MD） | 温度のある状態での平均と、時間変化 |
| モンテカルロ（MC） | 平均だけ。時間の情報はない |
| 拡張サンプリング（メタダイナミクス [8] など） | まれな変化の自由エネルギー |

## 4. 2 と 3 の組み合わせ

MD は、力をどこから得るかで名前が変わります。

| 力の出どころ | 1 つの構造・最適化 | MD と組み合わせたとき |
| :--- | :--- | :--- |
| 波動関数法 | 高精度の反応エネルギー | ほとんど行われない |
| DFT | 量子化学計算の標準 | 第一原理 MD（AIMD） [9] |
| 半経験的方法 | 配座探索、前処理 | xTB-MD など |
| 機械学習ポテンシャル | DFT の代わりの最適化 | MLIP-MD |
| 古典力場 | 分子力学（MM） | 古典 MD |

AIMD は電子を毎ステップ解くので、結合の組み替えを扱えます。その代わり、数百原子で数十 ps 程度が普通です。古典 MD は µs まで届きますが、ふつうは反応を扱えません。MLIP-MD はその間を埋めます。

![計算できる原子数と時間の目安](../img/scales.png)

図 1. よく行われる計算の範囲。上は MD、下は 1 つの構造の計算です。境界は目安で、計算機や設定で動きます。

系の一部だけを高い精度で解く方法もあります。QM/MM [10] では、反応する部分を DFT などで、周りを力場で扱います。

## 5. 周りの環境をどう入れるか

| 方法 | 内容 | 向いている場面 |
| :--- | :--- | :--- |
| 気相 | 何も入れない | 気相の実験、方法どうしの比較 |
| 連続体モデル（CPCM、SMD [11]） | 溶媒を誘電体で置き換える | 溶媒と特別な相互作用をしない分子 |
| 明示的な溶媒 | 溶媒分子を置き、MD で平均をとる | 水素結合、溶媒の構造、拡散 |
| 周期境界条件 | 箱を無限に繰り返す | 液体、結晶、表面 |

## 6. 問いから選ぶ

| 知りたいこと | 最初に試す計算 | 足りないとき |
| :--- | :--- | :--- |
| 分子の構造、反応の起こりやすさ | DFT の最適化と振動計算 | DLPNO-CCSD(T) の一点計算 |
| 柔らかい分子の形 | xTB の配座探索、続けて DFT | 溶媒を入れた MD |
| 溶媒の構造、拡散係数 | 古典 MD | MLIP-MD、AIMD |
| 溶液中の反応 | DFT と連続体モデル | AIMD と拡張サンプリング、QM/MM |
| タンパク質と薬の結合 | 古典 MD、自由エネルギー計算 | QM/MM |
| バンド構造 | 平面波 DFT（GGA） | ハイブリッド汎関数、*GW* |
| 結晶の安定性 | DFT による全エネルギーの比較 | フォノンを含む自由エネルギー |
| 表面への吸着 | スラブ模型の DFT | MLIP で多数の配置を調べる |

## 7. 誤差はどこから来るか

結果が実験と合わないときは、次のどれが原因かを分けて考えます。1 つだけを良くしても、ほかの誤差は残ります。

- 模型：分子を切り出しすぎた、溶媒や対イオンがない、プロトン化状態が違う
- エネルギー：汎関数、力場、学習データの限界
- 数値：基底関数、カットオフ、*k* 点、積分格子
- サンプリング：別の配座がある、MD が短すぎる
- 比べ方：電子エネルギーと、実験の自由エネルギーを比べている

高い精度の方法を選ぶ前に、模型とサンプリングを確かめる方が、効果が大きいことがよくあります。

## 8. 原子より上のスケール

原子を数えられない大きさでは、原子をまとめた量を変数にします。このサイトの範囲は分子の化学なので、名前だけ挙げます。

| 方法 | 変数 | 対象 |
| :--- | :--- | :--- |
| 速度論モンテカルロ | 状態と、状態間の速度定数 | 触媒反応、結晶成長 |
| 散逸粒子動力学（DPD） | 分子の塊 | 相分離、ミセル |
| フェーズフィールド法 | 相や組成の場 | 組織の成長 |
| 有限要素法、流体計算 | 応力、温度、流速の場 | 部品、反応器 |

下のスケールの計算は、上のスケールに値を渡します。DFT の障壁は速度論モデルの速度定数に、MD の粘度や弾性率は連続体の計算に使えます。どの段でも、渡した値の誤差は上へ伝わります。

## 9. MoleditPy のプラグイン

[MoleditPy](https://hiroyokoyama.github.io/python_molecular_editor/) は、構造を作って計算の入力と結果を扱うエディタです。このページの内容に対応するプラグインを挙げます。

| 用途 | プラグイン |
| :--- | :--- |
| 分子の量子化学計算 | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator)、[ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro)、[Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro)、[GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro) |
| 半経験的方法 | [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer)、[Tblite Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Tblite%20Calculator)、[MOPAC Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MOPAC%20Input%20Generator) |
| 機械学習ポテンシャル | [AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator)、[OrbMol Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OrbMol%20Calculator) |
| 古典 MD | [Force Field Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Force%20Field%20Builder)、[MD System Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20System%20Builder)、[GROMACS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GROMACS%20Input%20Generator)、[LAMMPS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=LAMMPS%20Input%20Generator)、[OpenMM Script Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMM%20Script%20Generator) |
| トラジェクトリの解析 | [MD Trajectory Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20Trajectory%20Viewer)、[Trajectory Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Trajectory%20Analysis) |
| 脂質膜 | [Bilayer Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Bilayer%20Builder%20%28Packmol-GUI%20for%20MoleditPy%29)、[Membrane Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Membrane%20Analysis) |
| 結晶・表面 | [CIF Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CIF%20Viewer)、[Cell Editor](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Cell%20Editor)、[Slab Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Slab%20Builder)、[VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator)、[Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator)、[CP2K Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CP2K%20Input%20Generator) |
| 計算の投入 | [Job Manager](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Job%20Manager)、[ORCA Batch Runner](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Batch%20Runner) |

すべての一覧は [Plugin Explorer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/) にあります。

## 参考文献

1. P. Hohenberg, W. Kohn, *Phys. Rev.* **1964**, *136*, B864–B871. [doi:10.1103/PhysRev.136.B864](https://doi.org/10.1103/PhysRev.136.B864)
2. W. Kohn, L. J. Sham, *Phys. Rev.* **1965**, *140*, A1133–A1138. [doi:10.1103/PhysRev.140.A1133](https://doi.org/10.1103/PhysRev.140.A1133)
3. S. Grimme, J. Antony, S. Ehrlich, H. Krieg, *J. Chem. Phys.* **2010**, *132*, 154104. [doi:10.1063/1.3382344](https://doi.org/10.1063/1.3382344)
4. C. Bannwarth, S. Ehlert, S. Grimme, *J. Chem. Theory Comput.* **2019**, *15*, 1652–1671. [doi:10.1021/acs.jctc.8b01176](https://doi.org/10.1021/acs.jctc.8b01176)
5. J. Behler, M. Parrinello, *Phys. Rev. Lett.* **2007**, *98*, 146401. [doi:10.1103/PhysRevLett.98.146401](https://doi.org/10.1103/PhysRevLett.98.146401)
6. O. T. Unke, S. Chmiela, H. E. Sauceda, M. Gastegger, I. Poltavsky, K. T. Schütt, A. Tkatchenko, K.-R. Müller, *Chem. Rev.* **2021**, *121*, 10142–10186. [doi:10.1021/acs.chemrev.0c01111](https://doi.org/10.1021/acs.chemrev.0c01111)
7. C. Riplinger, B. Sandhoefer, A. Hansen, F. Neese, *J. Chem. Phys.* **2013**, *139*, 134101. [doi:10.1063/1.4821834](https://doi.org/10.1063/1.4821834)
8. A. Laio, M. Parrinello, *Proc. Natl. Acad. Sci. USA* **2002**, *99*, 12562–12566. [doi:10.1073/pnas.202427399](https://doi.org/10.1073/pnas.202427399)
9. R. Car, M. Parrinello, *Phys. Rev. Lett.* **1985**, *55*, 2471–2474. [doi:10.1103/PhysRevLett.55.2471](https://doi.org/10.1103/PhysRevLett.55.2471)
10. A. Warshel, M. Levitt, *J. Mol. Biol.* **1976**, *103*, 227–249. [doi:10.1016/0022-2836(76)90311-9](https://doi.org/10.1016/0022-2836%2876%2990311-9)
11. A. V. Marenich, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2009**, *113*, 6378–6396. [doi:10.1021/jp810292n](https://doi.org/10.1021/jp810292n)
