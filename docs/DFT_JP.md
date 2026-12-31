# DFT の成り立ちと汎関数

[English](DFT.md) ・ [トップ](../index_JP.html)

密度汎関数理論がどのような考えでできたか、汎関数にはどんな種類があり、何が違うかを説明します。電子状態の計算全体の中での位置づけは、[電子状態の理論](ELECTRONIC_STRUCTURE_JP.md)を見てください。

## 目次

- [1. 波動関数ではなく密度を使う](#1-波動関数ではなく密度を使う)
- [2. 歴史](#2-歴史)
- [3. ホーエンベルグ・コーンの定理](#3-ホーエンベルグコーンの定理)
- [4. コーン・シャム法](#4-コーンシャム法)
- [5. 汎関数の種類](#5-汎関数の種類)
- [6. 名前の読み方](#6-名前の読み方)
- [7. 選び方](#7-選び方)
- [8. MoleditPy のプラグイン](#8-moleditpy-のプラグイン)
- [参考文献](#参考文献)

## 1. 波動関数ではなく密度を使う

*N* 個の電子の波動関数は、3*N* 個の座標の関数です。電子が 10 個の水でも 30 次元になり、そのまま扱うことはできません。電子密度 *ρ*(***r***) は、電子が何個あっても 3 次元の関数です。エネルギーを密度だけから求められれば、問題はずっと小さくなります。

## 2. 歴史

| 年 | 出来事 | 意味 |
| :--- | :--- | :--- |
| 1927 | トーマス・フェルミ模型 | 運動エネルギーまで密度で表した最初の試み。分子の結合を再現できない |
| 1964 | ホーエンベルグ・コーンの定理 [1] | 密度だけでよいことの証明 |
| 1965 | コーン・シャム方程式 [2] | 軌道を使う実用的な計算法 |
| 1980 | 一様電子ガスの精密計算 [3] | LDA の相関の基礎 |
| 1988 | B88 交換 [4]、LYP 相関 [5] | GGA が化学で使える精度になる |
| 1993〜1994 | HF 交換の混合 [6]、B3LYP [7] | 化学で広く普及する |
| 1996 | PBE [8] | 固体計算の標準になる |
| 1998 | ノーベル化学賞（コーン、ポープル） | |
| 2010 | D3 分散力補正 [9] | 弱い相互作用を日常的に扱えるようになる |
| 2015 | SCAN [10] | meta-GGA が満たせる既知の厳密な条件 17 個をすべて満たす |

トーマス・フェルミ模型の失敗は、運動エネルギーを密度から直接求めるのが難しいことを示しました。コーン・シャム法は、この部分だけ軌道に戻ることで解決しました。

## 3. ホーエンベルグ・コーンの定理

定理は 2 つあります。

1. 基底状態の密度は、外部ポテンシャル（原子核の配置）をただ 1 通りに決める。したがって、エネルギーを含むすべての性質が密度で決まる
2. 正しい密度は、エネルギーを最小にする

1 番目は直感的にも理解できます。密度のとがった場所が原子核の位置を、とがり方が原子番号を、全体の積分が電子の数を与えるので、密度からハミルトニアンを組み立てられます。

定理は、密度からエネルギーを与える汎関数があることを示しますが、その形は教えてくれません。

## 4. コーン・シャム法

相互作用しない電子の系を考え、その密度が実際の系と同じになるようにします。

$$
\left[ -\frac{1}{2}\nabla^2 + v_{\mathrm{ext}}(\mathbf{r}) + \int \frac{\rho(\mathbf{r}')}{|\mathbf{r}-\mathbf{r}'|}\,d\mathbf{r}' + v_{\mathrm{xc}}(\mathbf{r}) \right] \phi_i = \varepsilon_i \phi_i, \qquad \rho(\mathbf{r}) = \sum_i^{\mathrm{occ}} |\phi_i(\mathbf{r})|^2
$$

和は、電子が入ったスピン軌道についてとります。

形は HF 方程式とよく似ていて、交換の項が交換相関ポテンシャル *v*<sub>xc</sub> に置き換わっています。

$$
v_{\mathrm{xc}}(\mathbf{r}) = \frac{\delta E_{\mathrm{xc}}[\rho]}{\delta \rho(\mathbf{r})}
$$

軌道を使うと、運動エネルギーの大部分を正確に計算できます。残りの小さい部分と、交換と相関のすべてを *E*<sub>xc</sub> にまとめます。

コーン・シャム軌道は、密度を作るための道具です。軌道の形は化学の議論に役立ちますが、軌道エネルギーの差は励起エネルギーそのものではありません。厳密な汎関数では、最高占有軌道のエネルギーだけがイオン化エネルギーの符号を変えたものに一致します。

## 5. 汎関数の種類

汎関数は、使う情報の多さで段に分けられます。Perdew はこれを、地上から天へ届くヤコブのはしごにたとえました [11]。下はハートリー近似の世界、上は化学的精度です。

![汎関数のヤコブのはしご](../img/jacobs_ladder.png)

図 1. 汎関数のヤコブのはしご。段を上がるごとに、使う情報が 1 つ増えます。右は汎関数の例です。

段が上がると、平均では精度が上がり、計算は重くなります。個々の系で必ず良くなるわけではありません。用途に合えば、下の段が最適なこともあります。

### LDA

各点の密度と同じ密度をもつ一様電子ガスの値を使います。

$$
E_{\mathrm{xc}}^{\mathrm{LDA}} = \int \rho(\mathbf{r})\,\varepsilon_{\mathrm{xc}}(\rho(\mathbf{r}))\,d\mathbf{r}
$$

密度の変化が激しい分子では、結合が強く出すぎます。

### GGA

密度の勾配を加え、変化の激しさを取り入れます。PBE は物理的な条件から決めた汎関数、BLYP の B88 は希ガス原子に合わせた 1 個のパラメータをもつ汎関数です。

### meta-GGA

運動エネルギー密度 *τ* を加えます。*τ* によって、共有結合、金属結合、弱い相互作用の領域を区別できます。r²SCAN [12] は SCAN の数値的な不安定さを直したもので、分子にも固体にも使えます。

### ハイブリッド

HF 交換の一部を混ぜます。

$$
E_{\mathrm{xc}} = a E_{\mathrm{x}}^{\mathrm{HF}} + (1-a) E_{\mathrm{x}}^{\mathrm{DFT}} + E_{\mathrm{c}}^{\mathrm{DFT}}
$$

PBE0 はこの形です。B3LYP はパラメータを 3 個使い、交換と相関の GGA の割合も調整しています。

| 汎関数 | HF 交換 | 備考 |
| :--- | ---: | :--- |
| TPSSh | 10 % | 遷移金属錯体によく使う |
| B3LYP | 20 % | 有機分子での実績が多い |
| PBE0 [13] | 25 % | 割合を理論から決めた |
| M06-2X | 54 % | 典型元素の熱化学と障壁。遷移金属では誤差が大きくなりやすい |

HF 交換が多いほど自己相互作用の誤差は減りますが、静的相関のある系では悪くなります。遷移金属のスピン状態は、この割合に敏感です。HF 交換は高スピンを、GGA は低スピンを有利にする傾向があります。

### 長距離補正

電子間の距離で、汎関数を切り替えます。

$$
\frac{1}{r_{12}} = \frac{\operatorname{erfc}(\omega r_{12})}{r_{12}} + \frac{\operatorname{erf}(\omega r_{12})}{r_{12}}
$$

第 1 項が短距離、第 2 項が長距離です。CAM-B3LYP や *ω*B97X-D は長距離で HF 交換を増やし、電荷移動を改善します。固体で使う HSE は逆に、短距離だけに HF 交換を入れて計算を軽くします。

### 二重ハイブリッド

HF 交換に加えて、MP2 型の相関を混ぜます [14]。精度は高い一方、計算量と基底関数への依存は MP2 に近くなります。

## 6. 名前の読み方

| 部分 | 意味 | 例 |
| :--- | :--- | :--- |
| 前半が交換、後半が相関 | B（B88）＋ LYP | BLYP |
| 数字の 3 | 混合パラメータが 3 個 | B3LYP |
| 末尾の 0 | HF 交換 25 % のハイブリッド | PBE0 |
| 末尾の h | ハイブリッド | TPSSh |
| CAM-、LC-、*ω* | 長距離補正 | CAM-B3LYP |
| -D3(BJ)、-D4 | 分散力の補正 | PBE0-D3(BJ) |
| -V | VV10 の非局所相関 | *ω*B97M-V [15] |
| B2、(2) | 二重ハイブリッド | B2PLYP |

同じ名前でも、プログラムによって中身が違うことがあります。B3LYP は、局所相関に VWN の式のどれを使うかで、エネルギーが変わります。別のプログラムの値と比べるときは確かめます。

## 7. 選び方

1. 自分と似た系で比較した論文を探す。一般的な分子なら GMTKN55 [16] が役立つ
2. 分散力補正を付ける
3. 段の違う汎関数を 2〜3 個使い、結論が変わらないかを見る
4. 結論が変わるなら、CCSD(T) や実験値で確かめる

合う結果が出るまで汎関数を変えるのは、予測ではなく当てはめです。汎関数は、答えを見る前に決めます。

## 8. MoleditPy のプラグイン

| 目的 | プラグイン |
| :--- | :--- |
| MoleditPy の中で計算 | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator)、[Tblite Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Tblite%20Calculator) |
| 量子化学の入力 | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro)、[Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro)、[GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro)、[Q-Chem Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Q-Chem%20Input%20Generator)、[Psi4 Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Psi4%20Input%20Generator) |
| 周期系の入力 | [VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator)、[Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator)、[CP2K Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CP2K%20Input%20Generator) |
| 軌道とエネルギーの表示 | [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer)、[Gaussian Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Result%20Analyzer)、[GAMESS Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Result%20Analyzer)、[Molden Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molden%20Analyzer) |

## 参考文献

1. P. Hohenberg, W. Kohn, *Phys. Rev.* **1964**, *136*, B864–B871. [doi:10.1103/PhysRev.136.B864](https://doi.org/10.1103/PhysRev.136.B864)
2. W. Kohn, L. J. Sham, *Phys. Rev.* **1965**, *140*, A1133–A1138. [doi:10.1103/PhysRev.140.A1133](https://doi.org/10.1103/PhysRev.140.A1133)
3. D. M. Ceperley, B. J. Alder, *Phys. Rev. Lett.* **1980**, *45*, 566–569. [doi:10.1103/PhysRevLett.45.566](https://doi.org/10.1103/PhysRevLett.45.566)
4. A. D. Becke, *Phys. Rev. A* **1988**, *38*, 3098–3100. [doi:10.1103/PhysRevA.38.3098](https://doi.org/10.1103/PhysRevA.38.3098)
5. C. Lee, W. Yang, R. G. Parr, *Phys. Rev. B* **1988**, *37*, 785–789. [doi:10.1103/PhysRevB.37.785](https://doi.org/10.1103/PhysRevB.37.785)
6. A. D. Becke, *J. Chem. Phys.* **1993**, *98*, 5648–5652. [doi:10.1063/1.464913](https://doi.org/10.1063/1.464913)
7. P. J. Stephens, F. J. Devlin, C. F. Chabalowski, M. J. Frisch, *J. Phys. Chem.* **1994**, *98*, 11623–11627. [doi:10.1021/j100096a001](https://doi.org/10.1021/j100096a001)
8. J. P. Perdew, K. Burke, M. Ernzerhof, *Phys. Rev. Lett.* **1996**, *77*, 3865–3868. [doi:10.1103/PhysRevLett.77.3865](https://doi.org/10.1103/PhysRevLett.77.3865)
9. S. Grimme, J. Antony, S. Ehrlich, H. Krieg, *J. Chem. Phys.* **2010**, *132*, 154104. [doi:10.1063/1.3382344](https://doi.org/10.1063/1.3382344)
10. J. Sun, A. Ruzsinszky, J. P. Perdew, *Phys. Rev. Lett.* **2015**, *115*, 036402. [doi:10.1103/PhysRevLett.115.036402](https://doi.org/10.1103/PhysRevLett.115.036402)
11. J. P. Perdew, K. Schmidt, *AIP Conf. Proc.* **2001**, *577*, 1–20. [doi:10.1063/1.1390175](https://doi.org/10.1063/1.1390175)
12. J. W. Furness, A. D. Kaplan, J. Ning, J. P. Perdew, J. Sun, *J. Phys. Chem. Lett.* **2020**, *11*, 8208–8215. [doi:10.1021/acs.jpclett.0c02405](https://doi.org/10.1021/acs.jpclett.0c02405)
13. C. Adamo, V. Barone, *J. Chem. Phys.* **1999**, *110*, 6158–6170. [doi:10.1063/1.478522](https://doi.org/10.1063/1.478522)
14. S. Grimme, *J. Chem. Phys.* **2006**, *124*, 034108. [doi:10.1063/1.2148954](https://doi.org/10.1063/1.2148954)
15. N. Mardirossian, M. Head-Gordon, *J. Chem. Phys.* **2016**, *144*, 214110. [doi:10.1063/1.4952647](https://doi.org/10.1063/1.4952647)
16. L. Goerigk, A. Hansen, C. Bauer, S. Ehrlich, A. Najibi, S. Grimme, *Phys. Chem. Chem. Phys.* **2017**, *19*, 32184–32215. [doi:10.1039/C7CP04913G](https://doi.org/10.1039/C7CP04913G)
