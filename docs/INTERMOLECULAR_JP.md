# 分子間力、集合体、溶液

[English](INTERMOLECULAR.md) ・ [トップ](../index_JP.html)

分子が集まったときに働く力と、溶媒の効果をどう計算するかを説明します。

![HIV-1 プロテアーゼと阻害剤](../img/hiv_protease.png)

図 1. 分子の集合体の例。HIV-1 プロテアーゼは 2 本の鎖（橙、青）が集まった酵素で、その間に薬の分子（球）が収まります（PDB 1HPV）。鎖どうしも、酵素と薬も、共有結合ではなく分子間力で集まっています。MoleditPy の Large System Viewer で描画。

## 目次

- [1. 分子間力の成分](#1-分子間力の成分)
- [2. 分散力の補正](#2-分散力の補正)
- [3. 結合エネルギー](#3-結合エネルギー)
- [4. 配置の探索](#4-配置の探索)
- [5. 溶媒の効果](#5-溶媒の効果)
- [6. 結果を図で見る](#6-結果を図で見る)
- [7. MoleditPy のプラグイン](#7-moleditpy-のプラグイン)
- [参考文献](#参考文献)

## 1. 分子間力の成分

分子間の相互作用は、起源の違う 4 つの成分に分けて考えます。対称性適応摂動論（SAPT） [1] は、この成分を直接計算する方法です。

| 成分 | 起源 | 符号 | 距離への依存 |
| :--- | :--- | :--- | :--- |
| 静電 | 電荷、双極子などの永久的な偏り | どちらもある | イオン間 *r*⁻¹、双極子間 *r*⁻³ |
| 交換反発 | 電子の雲の重なり | 反発 | 指数関数的に減る |
| 誘起 | 相手の電場による分極 | 引力 | イオンと中性分子で *r*⁻⁴ |
| 分散 | 電子のゆらぎの相関 | 引力 | *r*⁻⁶ |

水素結合は静電が主で、誘起と分散も加わります。芳香環のスタッキングや、アルカンどうしの引力は分散が主です。分散は 1 対の原子では弱いのですが、原子の数とともに増えるので、大きな分子では決定的になります。

## 2. 分散力の補正

普通の汎関数は、離れた電子の相関を含みません。D3 [2] は原子の対ごとの引力を加えます。

$$
E_{\mathrm{disp}} = -\sum_{A<B} \sum_{n=6,8} s_n \frac{C_n^{AB}}{R_{AB}^n + f(R_0^{AB})^n}
$$

*C*<sub>*n*</sub> は原子の種類と周りの配位数で決まる係数、*f* は近距離で発散しないようにする関数です（Becke–Johnson 型）。計算時間はほとんど増えません。

## 3. 結合エネルギー

2 つの分子 A と B の結合エネルギーは、錯体と、それぞれを単独で最適化した分子の差です。

$$
\Delta E_{\mathrm{bind}} = E_{\mathrm{AB}} - E_{\mathrm{A}} - E_{\mathrm{B}}
$$

相互作用エネルギーは、錯体の中での形のまま A と B を引いたものです。両者の差は、分子が錯体に合わせて変形するのに要るエネルギーで、柔らかい分子では大きくなります。論文の値と比べるときは、どちらの定義かを確かめます。

### 基底関数重なり誤差（BSSE）

小さい基底関数では、錯体の中の分子が相手の基底関数を借りて安定になりすぎます。カウンターポイズ法 [3] では、相手の原子を基底関数だけのゴースト原子に置き換えて、単独の分子を計算し直します。DFT では、トリプルゼータ以上にすると誤差はかなり小さくなります。

### 自由エネルギー

2 分子が 1 つになると並進と回転の自由度が減り、エントロピーで不利になります。新しくできる低い振動が一部を取り戻しますが、298 K、1 atm では、小さい分子で 5 kcal/mol 程度、大きい分子では 10 kcal/mol を超える損が残り、Δ*E* が負でも会合しないことがあります。会合の強さを実験と比べるときは、Δ*G* を使います。

## 4. 配置の探索

分子が集まると、置き方の数が急に増えます。

1. 分子どうしの初期配置を多数作る（ドッキング、CREST など）
2. GFN2-xTB などで最適化し、重複を除く
3. 低い構造を、分散力補正した DFT で計算し直す
4. 温度の効果が大きければ、MD で平均をとる

柔らかい大きな集合体では、1 つの最安定構造より、多数の構造の分布が意味をもちます。

## 5. 溶媒の効果

水の比誘電率は 25 °C で約 78 です。真空中で 3 Å 離れた +1 と −1 の電荷には約 111 kcal/mol の引力が働きますが、水中では単純な見積もりで約 1.4 kcal/mol まで弱まります。イオンを含む反応を気相で計算しても、溶液の結果とは比べられません。

### 連続体モデル

溶媒を、分子の形の穴があいた誘電体で置き換えます [4]。分子の電荷が誘電体を分極させ、それが分子に返ってきます。

$$
\Delta G_{\mathrm{solv}} = \Delta G_{\mathrm{elec}} + \Delta G_{\mathrm{cav}} + \Delta G_{\mathrm{disp\text{-}rep}}
$$

静電項のほかに、溶媒の中に穴をあける項、分散と反発の項があります。CPCM の静電項だけでは溶媒和自由エネルギーになりません。溶解度や p*K*<sub>a</sub> には、非静電項まで含む SMD [5] などを使います。

### 溶媒分子を入れる

| 場面 | 方法 |
| :--- | :--- |
| 溶媒が反応に加わる（プロトン移動など） | 数個の溶媒分子と連続体モデルを組み合わせる |
| イオンの溶媒和 | 第 1 溶媒和圏を入れる。配置の平均に注意 |
| 溶媒の構造、拡散 | 周期境界条件の MD |
| 溶液中の自由エネルギー | MD と自由エネルギー計算 |

溶媒分子を少しだけ加える方法は、置き方で結果が変わります。個数と配置を変えて確かめます。MD の理論は[次のページ](MOLECULAR_DYNAMICS_JP.md)で説明します。

## 6. 結果を図で見る

相互作用がどこにあるかは、NCI や IGMH の等値面で見られます。読み方は、[波動関数の読み方](https://hiroyokoyama.github.io/moleditpy_qtaim_analyzer/docs/WAVEFUNCTION_ANALYSIS_JP.html)で説明しています。図は場所を示すもので、エネルギーの代わりにはなりません。

![積み重なった塩基対の IGMH](../img/igmh_base_pairs.png)

図 2. 積み重なった 2 組のアデニン・チミン塩基対の相互作用。面の色は sign(*λ*₂)*ρ* です。塩基対の中の小さな円盤が水素結合、上下の塩基の間に広がる緑の面がスタッキングです。MoleditPy の IGMH Analyzer で描画。

## 7. MoleditPy のプラグイン

| 目的 | プラグイン |
| :--- | :--- |
| 相互作用の図 | [NCI Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NCI%20Analyzer)、[IGMH Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=IGMH%20Analyzer) |
| 静電ポテンシャル | [ESP Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ESP%20Analyzer)、[Mapped Cube Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Mapped%20Cube%20Viewer) |
| ゴースト原子の編集 | [XYZ Editor](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=XYZ%20Editor) |
| 構造の最適化 | [xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer)、[AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator)、[OrbMol Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OrbMol%20Calculator) |
| 溶媒を入れた箱 | [MD System Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20System%20Builder) |

## 参考文献

1. B. Jeziorski, R. Moszynski, K. Szalewicz, *Chem. Rev.* **1994**, *94*, 1887–1930. [doi:10.1021/cr00031a008](https://doi.org/10.1021/cr00031a008)
2. S. Grimme, J. Antony, S. Ehrlich, H. Krieg, *J. Chem. Phys.* **2010**, *132*, 154104. [doi:10.1063/1.3382344](https://doi.org/10.1063/1.3382344)
3. S. F. Boys, F. Bernardi, *Mol. Phys.* **1970**, *19*, 553–566. [doi:10.1080/00268977000101561](https://doi.org/10.1080/00268977000101561)
4. J. Tomasi, B. Mennucci, R. Cammi, *Chem. Rev.* **2005**, *105*, 2999–3094. [doi:10.1021/cr9904009](https://doi.org/10.1021/cr9904009)
5. A. V. Marenich, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2009**, *113*, 6378–6396. [doi:10.1021/jp810292n](https://doi.org/10.1021/jp810292n)
