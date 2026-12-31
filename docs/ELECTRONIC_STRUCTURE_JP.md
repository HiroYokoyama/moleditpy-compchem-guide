# 電子状態の理論

[English](ELECTRONIC_STRUCTURE.md) ・ [トップ](../index_JP.md)

波動関数法と DFT が何を解き、どこで近似しているかを説明します。式は原子単位で書きます。

## 目次

- [1. 出発点：シュレーディンガー方程式](#1-出発点シュレーディンガー方程式)
- [2. ハートリー・フォック法](#2-ハートリーフォック法)
- [3. 基底関数](#3-基底関数)
- [4. 電子相関を入れる方法](#4-電子相関を入れる方法)
- [5. 密度汎関数理論（DFT）](#5-密度汎関数理論dft)
- [6. 半経験的方法](#6-半経験的方法)
- [7. 力と励起状態](#7-力と励起状態)
- [8. 方法の選び方](#8-方法の選び方)
- [9. MoleditPy のプラグイン](#9-moleditpy-のプラグイン)
- [参考文献](#参考文献)

## 1. 出発点：シュレーディンガー方程式

原子核は電子よりずっと重いので、原子核を止めて電子だけを解きます（ボルン・オッペンハイマー近似）。電子のハミルトニアンは次のとおりです。

$$
\hat{H} = -\frac{1}{2}\sum_i \nabla_i^2 - \sum_i \sum_A \frac{Z_A}{|\mathbf{r}_i - \mathbf{R}_A|} + \sum_{i<j} \frac{1}{|\mathbf{r}_i - \mathbf{r}_j|}
$$

順に、電子の運動エネルギー、原子核からの引力、電子どうしの反発です。得られたエネルギーに原子核どうしの反発を足すと、原子核の位置の関数になります。これがポテンシャルエネルギー面で、最適化も MD もこの面の上で行います。

難しいのは 3 番目の項です。すべての電子の動きが互いに関係するため、厳密には解けません。以下の方法は、この項の扱い方が違います。

## 2. ハートリー・フォック法

電子を 1 個ずつ軌道に入れ、ほかの電子がつくる平均の場の中で動くとみなします。波動関数は 1 つのスレーター行列式で、電子を入れ替えると符号が変わる性質（パウリの原理）を満たします。軌道は次の式で決まります。

$$
\hat{f}\,\phi_i = \varepsilon_i \phi_i, \qquad \hat{f} = -\frac{1}{2}\nabla^2 - \sum_A \frac{Z_A}{|\mathbf{r} - \mathbf{R}_A|} + \hat{J} - \hat{K}
$$

*J* は電子の雲どうしの静電反発、*K* は交換相互作用です。*J* と *K* は軌道そのものから決まるので、軌道が変わらなくなるまで繰り返します。これが SCF 計算です。

HF 法は全エネルギーの 99 % 程度を再現しますが、残りの約 1 % が化学で問題になる大きさです。この残りを相関エネルギーと呼びます。

$$
E_{\mathrm{corr}} = E_{\mathrm{exact}} - E_{\mathrm{HF}}
$$

相関は 2 種類に分けて考えます。

- 動的相関：電子が互いに避け合う効果。どの分子にもあり、分散力もここから生まれる
- 静的相関：複数の電子配置のエネルギーが近いときの効果。結合の切断やビラジカルで現れる

## 3. 基底関数

軌道は、原子を中心とする関数の和で表します。係数を求める問題は行列の固有値問題になります。

$$
\phi_i = \sum_\mu C_{\mu i}\,\chi_\mu, \qquad \mathbf{F}\mathbf{C} = \mathbf{S}\mathbf{C}\boldsymbol{\varepsilon}
$$

分子の計算ではガウス型関数、結晶の計算では平面波がよく使われます。ガウス型の基底関数は、次の要素を加えて大きくします。

| 要素 | 役割 | 例 |
| :--- | :--- | :--- |
| 価電子の分割 | 軌道の広がりを調整する | ダブルゼータ、トリプルゼータ |
| 分極関数 | 結合方向への変形、相関 | 6-31G(d) の d |
| diffuse 関数 | 遠くの電子 | aug-cc-pVTZ の aug |

相関エネルギーは基底関数を大きくしてもゆっくりしか収束しません。cc-pV*X*Z のように系統的な組では、*X* の 3 乗に反比例することを使って極限値を外挿します [1]。

$$
E_X = E_{\mathrm{CBS}} + A X^{-3}
$$

基底関数が小さいと、2 つの分子が近づいたとき互いの関数を借りて、結合が強く見えすぎます。この基底関数重なり誤差（BSSE）は、[分子間力のページ](INTERMOLECULAR_JP.md)で扱います。

## 4. 電子相関を入れる方法

### 摂動論（MP2）

相関を小さな補正とみなします [2]。閉殻の MP2 エネルギーは次の式です。

$$
E^{(2)} = \sum_{ij}^{\mathrm{occ}} \sum_{ab}^{\mathrm{vir}} \frac{\langle ij|ab\rangle \left( 2\langle ij|ab\rangle - \langle ij|ba\rangle \right)}{\varepsilon_i + \varepsilon_j - \varepsilon_a - \varepsilon_b}
$$

分母は占有軌道と空軌道のエネルギー差です。差が小さい系（金属、共役の長い分子）では補正が大きくなりすぎます。

### 結合クラスター法（CCSD(T)）

1 電子励起、2 電子励起などを、指数関数の形で取り込みます。

$$
|\Psi\rangle = e^{\hat{T}} |\Phi_{\mathrm{HF}}\rangle, \qquad \hat{T} = \hat{T}_1 + \hat{T}_2 + \cdots
$$

指数の形のおかげで、2 つの分子を離して一緒に計算したエネルギーが、別々に計算した和と一致します（大きさについての無矛盾性）。CCSD(T) は 1 電子と 2 電子の励起を解き、3 電子励起を摂動で加えます [3]。1 つの配置でよく表せる分子では、標準の参照値として使われます。

### 計算量

| 方法 | 大きさ *N* への依存 | 2 倍の系で |
| :--- | :--- | ---: |
| HF | *N*⁴（形式上） | 16 倍 |
| MP2 | *N*⁵ | 32 倍 |
| CCSD | *N*⁶ | 64 倍 |
| CCSD(T) | *N*⁷ | 128 倍 |
| 完全配置間相互作用（FCI） | 階乗的 | 小分子だけ |

相関は離れた電子対の間では小さくなります。これを利用した DLPNO 法 [4] は、大きい系で計算量がほぼ *N* に比例します。

### 多参照法

静的相関が大きいときは、重要な軌道（活性空間）の中のすべての配置を考える CASSCF を使い、動的相関を CASPT2 や NEVPT2 で加えます。活性空間の選び方で結果が変わるので、化学的な判断が要ります。

## 5. 密度汎関数理論（DFT）

ホーエンベルグとコーンは、基底状態のエネルギーが電子密度 *ρ* だけで決まることを示しました [5]。電子が何個あっても、密度は 3 次元の関数です。コーンとシャムは、同じ密度をもつ、相互作用しない電子の系に置き換えて計算する方法を作りました [6]。

$$
E[\rho] = T_{\mathrm{s}}[\rho] + \int v_{\mathrm{ext}}(\mathbf{r})\,\rho(\mathbf{r})\,d\mathbf{r} + \frac{1}{2}\iint \frac{\rho(\mathbf{r})\rho(\mathbf{r}')}{|\mathbf{r}-\mathbf{r}'|}\,d\mathbf{r}\,d\mathbf{r}' + E_{\mathrm{xc}}[\rho]
$$

わからないものはすべて交換相関項 *E*<sub>xc</sub> に入れます。理論そのものは厳密で、近似は *E*<sub>xc</sub> の形だけにあります。

### ヤコブのはしご

汎関数は、使う情報の多さで段に分けられます [7]。

| 段 | 加わる情報 | 例 |
| :--- | :--- | :--- |
| LDA | その点の密度 | SVWN |
| GGA | 密度の勾配 | PBE [8]、BP86 |
| meta-GGA | 運動エネルギー密度 | TPSS、r²SCAN |
| ハイブリッド | HF 交換 | B3LYP [9]、PBE0 |
| 二重ハイブリッド | 空軌道（MP2 型の相関） | B2PLYP |

段が上がると平均では精度が上がりますが、個々の系で必ず良くなるわけではありません。波動関数法と違い、系統的に厳密解へ近づける手順はありません。各段の詳しい説明は [DFT の成り立ちと汎関数](DFT_JP.md)にあります。

### よく知られた誤差

| 誤差 | 原因 | 現れ方 | 対策 |
| :--- | :--- | :--- | :--- |
| 自己相互作用 | 電子が自分の密度と反発する | 電子が広がりすぎる。障壁とギャップが小さい | HF 交換を混ぜる |
| 分散力の欠落 | 離れた場所の相関が入らない | スタッキングや吸着が弱い | D3、D4、VV10 |
| 静的相関 | 1 つの行列式から出発する | 結合の切断、一部の金属錯体 | 多参照法 |

これらの背景は総説 [10] に詳しくまとまっています。長距離補正汎関数は、電子どうしの距離が遠いほど HF 交換の割合を増やし、電荷移動の誤差を減らします。

## 6. 半経験的方法

積分の多くを省略するか、簡単な式に置き換え、パラメータを実験値や高精度の計算に合わせます。価電子だけを最小の基底関数で扱うので、DFT より 2〜3 桁速くなります。GFN2-xTB [11] は、構造、振動、非共有結合相互作用に合わせて作られています。反応エネルギーは目安として使い、DFT で確かめます。

## 7. 力と励起状態

最適化や MD には、エネルギーの微分である力が要ります。

$$
\mathbf{F}_A = -\frac{\partial E}{\partial \mathbf{R}_A}
$$

HF、DFT では、エネルギーとあまり変わらない時間で解析的に求められます。基底関数が原子と一緒に動くために必要な補正（Pulay 力）も含まれます。

励起状態には、基底状態の密度が振動する電場にどう応答するかを解く TD-DFT がよく使われます。1 電子励起には実用的ですが、2 電子励起は通常の近似では現れません。

## 8. 方法の選び方

| 状況 | 方法 |
| :--- | :--- |
| 100 原子までの有機分子 | 分散力補正したハイブリッド DFT |
| 数十原子で 1 kcal/mol の精度が要る | DLPNO-CCSD(T) と外挿 |
| 数百原子の構造 | GGA か meta-GGA、または GFN2-xTB |
| 遷移金属錯体のスピン状態 | 複数の汎関数で比べる。必要なら多参照法 |
| 電荷移動励起 | 長距離補正汎関数の TD-DFT |

実際の手順は[分子のページ](MOLECULE_JP.md)、結晶への応用は[周期系のページ](PERIODIC_SYSTEMS_JP.md)で説明しています。

## 9. MoleditPy のプラグイン

| 目的 | プラグイン |
| :--- | :--- |
| MoleditPy の中で計算 | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator)、[Tblite Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Tblite%20Calculator) |
| 量子化学の入力 | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro)、[Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro)、[GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro)、[Q-Chem Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Q-Chem%20Input%20Generator)、[Psi4 Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Psi4%20Input%20Generator) |
| 多参照法、結合クラスターの入力 | [OpenMolcas Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMolcas%20Input%20Generator)、[Molpro Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molpro%20Input%20Generator)、[CFOUR Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CFOUR%20Input%20Generator) |
| 軌道とエネルギーの表示 | [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer)、[Gaussian Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Result%20Analyzer)、[GAMESS Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Result%20Analyzer)、[Molden Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molden%20Analyzer) |
| 軌道の比較 | [Orbital Comparator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Orbital%20Comparator) |

## 参考文献

1. T. Helgaker, W. Klopper, H. Koch, J. Noga, *J. Chem. Phys.* **1997**, *106*, 9639–9646. [doi:10.1063/1.473863](https://doi.org/10.1063/1.473863)
2. C. Møller, M. S. Plesset, *Phys. Rev.* **1934**, *46*, 618–622. [doi:10.1103/PhysRev.46.618](https://doi.org/10.1103/PhysRev.46.618)
3. K. Raghavachari, G. W. Trucks, J. A. Pople, M. Head-Gordon, *Chem. Phys. Lett.* **1989**, *157*, 479–483. [doi:10.1016/S0009-2614(89)87395-6](https://doi.org/10.1016/S0009-2614%2889%2987395-6)
4. C. Riplinger, B. Sandhoefer, A. Hansen, F. Neese, *J. Chem. Phys.* **2013**, *139*, 134101. [doi:10.1063/1.4821834](https://doi.org/10.1063/1.4821834)
5. P. Hohenberg, W. Kohn, *Phys. Rev.* **1964**, *136*, B864–B871. [doi:10.1103/PhysRev.136.B864](https://doi.org/10.1103/PhysRev.136.B864)
6. W. Kohn, L. J. Sham, *Phys. Rev.* **1965**, *140*, A1133–A1138. [doi:10.1103/PhysRev.140.A1133](https://doi.org/10.1103/PhysRev.140.A1133)
7. J. P. Perdew, K. Schmidt, *AIP Conf. Proc.* **2001**, *577*, 1–20. [doi:10.1063/1.1390175](https://doi.org/10.1063/1.1390175)
8. J. P. Perdew, K. Burke, M. Ernzerhof, *Phys. Rev. Lett.* **1996**, *77*, 3865–3868. [doi:10.1103/PhysRevLett.77.3865](https://doi.org/10.1103/PhysRevLett.77.3865)
9. A. D. Becke, *J. Chem. Phys.* **1993**, *98*, 5648–5652. [doi:10.1063/1.464913](https://doi.org/10.1063/1.464913)
10. A. J. Cohen, P. Mori-Sánchez, W. Yang, *Chem. Rev.* **2012**, *112*, 289–320. [doi:10.1021/cr200107z](https://doi.org/10.1021/cr200107z)
11. C. Bannwarth, S. Ehlert, S. Grimme, *J. Chem. Theory Comput.* **2019**, *15*, 1652–1671. [doi:10.1021/acs.jctc.8b01176](https://doi.org/10.1021/acs.jctc.8b01176)
