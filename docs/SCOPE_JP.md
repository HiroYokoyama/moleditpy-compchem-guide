# 計算化学で何がわかるか

[English](SCOPE.md) ・ [トップ](../index_JP.html)

計算で答えられる問い、答えの精度、答えにくい問いをまとめます。計算を始める前に、知りたいことが計算向きかどうかを判断するためのページです。

## 目次

- [1. 計算が得意なこと](#1-計算が得意なこと)
- [2. 何が計算できるか](#2-何が計算できるか)
- [3. どれくらい合うか](#3-どれくらい合うか)
- [4. 答えにくい問い](#4-答えにくい問い)
- [5. 適用範囲を決めるもの](#5-適用範囲を決めるもの)
- [6. 結果を信じる前に](#6-結果を信じる前に)
- [7. MoleditPy のプラグイン](#7-moleditpy-のプラグイン)
- [参考文献](#参考文献)

## 1. 計算が得意なこと

- 実験で見えないものを見る：遷移状態、短寿命の中間体、電子の分布、原子の動き
- 理由を説明する：どの相互作用が効いているか、なぜその生成物ができるか
- 実験の結果を割り当てる：スペクトルのピーク、立体配置、吸着の構造
- 比べる：置換基、触媒、溶媒を変えたときの傾向
- 作る前に絞り込む：多数の候補から、試すものを選ぶ

共通しているのは、差や傾向を問うている点です。同じ種類の誤差は差をとると打ち消し合うので、絶対値より差の方がよく合います。

## 2. 何が計算できるか

| 分野 | わかること | 主な方法 |
| :--- | :--- | :--- |
| 構造 | 結合長、配座、結晶構造、吸着位置 | DFT、xTB、MLIP |
| 熱力学 | 反応熱、平衡定数、会合の強さ、相の安定性 | DFT、CCSD(T)、自由エネルギー計算 |
| 速度 | 反応障壁、選択性、律速段階 | DFT と遷移状態理論 |
| 分光 | 赤外、ラマン、NMR、紫外・可視、EPR、XPS | DFT、TD-DFT |
| 電子的性質 | 軌道、電荷、バンド、状態密度、酸化還元電位 | DFT、*GW* |
| 運動と輸送 | 拡散係数、粘度、イオン伝導 | MD |
| 集団の構造 | 溶媒和、自己集合、膜、タンパク質の動き | 古典 MD、粗視化 MD |
| 力学 | 弾性率、フォノン、熱膨張 | 平面波 DFT、MLIP |

## 3. どれくらい合うか

標準的な方法を適切に使ったときの、おおよその誤差です。系によって大きく変わるので、自分の系に近い実験値で確かめてください。

| 量 | 方法 | 誤差の目安 |
| :--- | :--- | :--- |
| 結合長 | DFT | 0.01〜0.02 Å |
| 格子定数 | GGA（PBE） | 1 % 程度長い [1] |
| 振動数 | DFT（係数を掛けた後） | 30〜40 cm⁻¹ [2] |
| 反応エネルギー、障壁 | ハイブリッド DFT | 2〜5 kcal/mol [3] |
| 反応エネルギー | CCSD(T)、基底関数極限 | 約 1 kcal/mol |
| ¹H の化学シフト | DFT（回帰で補正した後） | 0.1〜0.2 ppm [4] |
| ¹³C の化学シフト | DFT（回帰で補正した後） | 1〜3 ppm [4] |
| 励起エネルギー | TD-DFT（適したハイブリッド） | 0.3 eV 前後 [5] |
| バンドギャップ | GGA | 半分近くまで小さく出る |
| 溶媒和自由エネルギー（中性分子） | SMD [6] | 1 kcal/mol 前後 |
| 溶媒和自由エネルギー（イオン） | SMD [6] | 約 4 kcal/mol |
| 結合親和性の差（似たリガンド） | 自由エネルギー計算 | 1 kcal/mol 前後 [7] |

1 kcal/mol は「化学的精度」と呼ばれる目標で、室温の平衡定数や速度では 5.4 倍に当たります。CCSD(T) がこの精度に届くのは、1 つの電子配置でよく表せる分子の場合です。

## 4. 答えにくい問い

| 問い | 難しい理由 | できること |
| :--- | :--- | :--- |
| この反応は何 % の収率になるか | 副反応、濃度、混合、後処理が関わる | 競合する経路の障壁を比べる |
| この分子は合成できるか | 経路が無数にある | 候補の段階ごとの熱力学と障壁 |
| 反応速度の絶対値 | 障壁の誤差が指数で効く | 似た反応との比 |
| 未知の反応経路をすべて挙げる | 調べた経路しか計算できない | 自動探索で範囲を広げる |
| 融点、溶解度 | 2 つの相の小さな差で決まる | 順序の予測、自由エネルギー計算 |
| 結晶形の予測 | 多形の差が 1 kcal/mol 以下のことが多い [8] | 候補を絞る |
| 秒単位の現象 | MD は長くても ms 程度 | 粗視化、拡張サンプリング、速度論モデル |
| 強く相関した電子（多核金属錯体など） | 1 つの配置で表せない | 多参照法、実験との併用 |

計算が答えるのは、与えた模型についての問いです。計算上もっとも低い経路が見つかっても、それは調べた経路の中での話です。

## 5. 適用範囲を決めるもの

どの方法にも、作られた前提があります。前提から外れると、計算は正常に終わっても結果が間違います。

| 方法 | 前提 | 外れる例 |
| :--- | :--- | :--- |
| 構造を固定した計算 | 原子核は古典的で、電子は 1 つの状態にいる | 水素のトンネル効果、光反応の失活 |
| DFT | 近似した汎関数が似た系で合う | 電荷移動、強い相関、分散力の補正なし |
| CCSD(T) | 1 つの電子配置が主になる | 結合の切断、ビラジカル |
| 遷移状態理論 | 障壁を一度越えたら戻らない | 障壁のない反応、溶媒が遅れて動く反応 |
| 古典力場 | 結合の種類が変わらない | 反応、プロトン移動 |
| 機械学習ポテンシャル | 学習データに似た構造 | 学習データにない元素や結合、結合の切断、高温高圧 |
| 連続体溶媒 | 溶媒は平均した誘電体 | 強い水素結合、イオン対 |

## 6. 結果を信じる前に

1. 計算は収束しているか。最適化、SCF、振動数、サンプリング
2. 設定を変えても結論は同じか。汎関数、基底関数、*k* 点、初期構造
3. 似た系の実験値を再現できるか
4. 結論に要る精度と、方法の誤差はどちらが大きいか

4 番目がとくに大切です。2 つの経路の差が 1 kcal/mol で、方法の誤差が 3 kcal/mol なら、どちらが有利かは決められません。

論文に書くときは、プログラムとその版、方法、基底関数、溶媒モデル、温度と標準状態、座標を残すと、ほかの人が同じ計算をできます。

## 7. MoleditPy のプラグイン

| 目的 | プラグイン |
| :--- | :--- |
| 量子化学の入力 | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro)、[Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro)、[GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro)、[Q-Chem Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Q-Chem%20Input%20Generator)、[Psi4 Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Psi4%20Input%20Generator) |
| MoleditPy の中で計算 | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator)、[Tblite Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Tblite%20Calculator) |
| 反応のエネルギー図 | [Reaction Energy Diagram](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Reaction%20Energy%20Diagram) |
| MD の準備と解析 | [MD System Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20System%20Builder)、[Trajectory Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Trajectory%20Analysis) |
| 結晶と表面 | [CIF Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CIF%20Viewer)、[Slab Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Slab%20Builder) |

## 参考文献

1. F. Tran, J. Stelzl, P. Blaha, *J. Chem. Phys.* **2016**, *144*, 204120. [doi:10.1063/1.4948636](https://doi.org/10.1063/1.4948636)
2. A. P. Scott, L. Radom, *J. Phys. Chem.* **1996**, *100*, 16502–16513. [doi:10.1021/jp960976r](https://doi.org/10.1021/jp960976r)
3. A. D. Kaplan, C. Shahi, P. Bhetwal, R. K. Sah, J. P. Perdew, *J. Chem. Theory Comput.* **2023**, *19*, 532–543. [doi:10.1021/acs.jctc.2c00953](https://doi.org/10.1021/acs.jctc.2c00953)
4. R. D. Cohen, J. S. Wood, Y.-H. Lam, A. V. Buevich, E. C. Sherer, M. Reibarkh, R. T. Williamson, G. E. Martin, *Molecules* **2023**, *28*, 2449. [doi:10.3390/molecules28062449](https://doi.org/10.3390/molecules28062449)
5. J. Liang, X. Feng, D. Hait, M. Head-Gordon, *J. Chem. Theory Comput.* **2022**, *18*, 3460–3473. [doi:10.1021/acs.jctc.2c00160](https://doi.org/10.1021/acs.jctc.2c00160)
6. A. V. Marenich, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2009**, *113*, 6378–6396. [doi:10.1021/jp810292n](https://doi.org/10.1021/jp810292n)
7. G. A. Ross, C. Lu, G. Scarabelli, S. K. Albanese, E. Houang, R. Abel, E. D. Harder, L. Wang, *Commun. Chem.* **2023**, *6*, 222. [doi:10.1038/s42004-023-01019-9](https://doi.org/10.1038/s42004-023-01019-9)
8. J. Nyman, G. M. Day, *CrystEngComm* **2015**, *17*, 5154–5165. [doi:10.1039/C5CE00045A](https://doi.org/10.1039/C5CE00045A)
