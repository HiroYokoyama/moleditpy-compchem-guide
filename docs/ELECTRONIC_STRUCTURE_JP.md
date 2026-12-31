# 電子状態の理論

[English](ELECTRONIC_STRUCTURE.md) ・ [トップ](../index_JP.html)

波動関数法と DFT が何を解き、どこで近似しているかを説明します。式は原子単位で書きます。

## 目次

- [1. 出発点：シュレーディンガー方程式](#1-出発点シュレーディンガー方程式)
- [2. ハートリー・フォック法](#2-ハートリーフォック法)
- [3. LCAO 近似と基底関数](#3-lcao-近似と基底関数)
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

難しいのは 3 番目の項です。すべての電子の動きが互いに関係するため、電子が 2 個以上あると式の形では解けません。以下の方法は、この項の扱い方が違います。

### 方程式はわかっているが、解けない

1929 年にディラックは、化学の全体に必要な法則はすでに完全にわかっていて、難しいのは方程式が複雑すぎて解けないことだけだ、という趣旨のことを書きました [1]。そして、計算しすぎずに要点を説明できる近似法が必要だと続けています。今の計算化学は、この状況の上にあります。

数値的に厳密に解く方法はあります。選んだ基底関数の中で、電子の入れ方をすべて混ぜる完全配置間相互作用（FCI）です。ただし、入れ方の数が爆発します。cc-pVDZ 基底で全電子を扱うと、次のようになります（スピンの *z* 成分が 0 の場合）。

| 分子 | 電子 | 軌道 | 配置の数 |
| :--- | ---: | ---: | ---: |
| 水 | 10 | 24 | 2 × 10⁹ |
| エチレン | 16 | 48 | 1 × 10¹⁷ |
| ベンゼン | 42 | 114 | 2 × 10⁴⁵ |

ベンゼンでも、すべての配置を扱うことはできません。もっとも厳密な方法を目指すのではなく、求めたい内容に必要な精度と系の大きさから、適切な方法を選ぶことが重要です。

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

## 3. LCAO 近似と基底関数

分子軌道 *φ*<sub>*i*</sub> を、原子を中心とする関数 *χ*<sub>*μ*</sub> の線形結合で表します。これが LCAO 近似です。係数 *C* を求める問題は行列の固有値問題になります（ローターン・ホール方程式）。

$$
\phi_i = \sum_\mu C_{\mu i}\,\chi_\mu, \qquad \mathbf{F}\mathbf{C} = \mathbf{S}\mathbf{C}\boldsymbol{\varepsilon}
$$

***F*** はフォック行列、***S*** は関数どうしの重なりです。もっとも簡単な例は、同じ原子 2 個に関数を 1 つずつ置いた場合です。結合性軌道（+）と反結合性軌道（−）ができ、エネルギーは次のようになります。

$$
\varepsilon_{\pm} = \frac{\alpha \pm \beta}{1 \pm S}
$$

*α* は元の関数のエネルギー、*β* は 2 つの関数の間の行列要素、*S* は重なりです。重なりがあるので、反結合性軌道が上がる幅は、結合性軌道が下がる幅より大きくなります。両方に電子が入る He₂ で共有結合ができないのは、このためです。原子の種類が違うときは、エネルギーの近い軌道どうしほどよく混ざります。

今の計算で使う *χ* は、実際の原子の軌道そのものではなく、計算しやすい形の関数です。数を増やすほど軌道の形が自由になり、LCAO による誤差は小さくなります。この関数の組が基底関数です。

分子の計算ではガウス型関数、結晶の計算では平面波がよく使われます。平面波は原子を中心としないので、LCAO ではありません。

### STO と GTO

原子の軌道に似た形の関数は 2 種類あります。

$$
\chi^{\mathrm{STO}} \propto r^{n-1} e^{-\zeta r}\, Y_{lm}(\theta,\varphi), \qquad \chi^{\mathrm{GTO}} \propto x^i y^j z^k e^{-\alpha r^2}
$$

*n* は主量子数、*Y*<sub>*lm*</sub> は s、p、d などの角度の形です。GTO では、*x*、*y*、*z* のべきが角度の形を表します。指数 *ζ* と *α* が大きいほど、関数は原子核の近くに縮みます。

スレーター型軌道（STO）は、1930 年にスレーターが原子の軌道の近似として示した形です [2]。水素原子の厳密解と同じ減り方をするので、原子核の位置で尖り、遠くではゆっくり消えます。形は良いのですが、分子では 4 つの原子にまたがる電子反発の積分が必要で、STO ではこの計算に手間がかかります。

1950 年にボーイズが、ガウス型軌道（GTO）を使えばこの積分が簡単になることを示しました [3]。別々の原子 ***A*** と ***B*** にある 2 つのガウス関数の積は、間の点 ***P*** を中心とする 1 つのガウス関数になるからです。

$$
e^{-\alpha |\mathbf{r}-\mathbf{A}|^2}\, e^{-\beta |\mathbf{r}-\mathbf{B}|^2} = e^{-\frac{\alpha\beta}{\alpha+\beta}|\mathbf{A}-\mathbf{B}|^2}\, e^{-(\alpha+\beta)|\mathbf{r}-\mathbf{P}|^2}, \qquad \mathbf{P} = \frac{\alpha\mathbf{A}+\beta\mathbf{B}}{\alpha+\beta}
$$

*α* と *β* は、2 つのガウス関数の指数です。4 つの原子にまたがる積分も、2 つの中心の問題に減ります。その代わり、GTO は原子核の位置で平らになり、遠くで速く消えすぎます。

![STO と GTO の形](../img/sto_gto.png)

図 1. 原子核を通る直線上での、水素の 1s 軌道の形。STO は厳密解で、GTO 1 個では原子核の近くも遠くも合いません。GTO を 3 個足した STO-3G は、原子核のすぐ近くを除いてよく合います。

### GTO を束ねる

形の悪さは、GTO を何個か足して補います。係数 *d* を固定して束ねたものを短縮 GTO、もとの 1 個ずつを原始 GTO と呼びます。

$$
\chi = \sum_p d_p\, g_p(\alpha_p)
$$

水素原子で、GTO の指数 *α* と係数を最適化したときのエネルギーは次のとおりです。

| 関数 | エネルギー（hartree） |
| :--- | ---: |
| GTO 1 個 | −0.4244 |
| GTO 2 個 | −0.4858 |
| GTO 3 個 | −0.4970 |
| GTO 6 個 | −0.4999 |
| STO 1 個（厳密解） | −0.5000 |

主な基底関数の組は、この考えを広げてできました。

| 年 | 基底関数 | 考え方 |
| :--- | :--- | :--- |
| 1969 | STO-3G [4] | STO 1 個を GTO 3 個で近似する。最小基底 |
| 1972 | 6-31G [5] | 価電子の関数を 2 つに分ける |
| 1989 | cc-pV*X*Z [6] | 相関エネルギーが系統的に収束するように作る |
| 2005 | def2 系列 [7] | 水素からラドンまで同じ程度の精度にそろえる |

6-31G という名前は束ね方を表します。内殻は GTO 6 個を束ねた関数 1 つ、価電子は GTO 3 個を束ねた関数と、GTO 1 個の関数の 2 つです。STO も、積分を数値的に扱う AMS（ADF）などで使われています。

### 基底関数を大きくする

ガウス型の基底関数は、次の要素を加えて大きくします。

| 要素 | 役割 | 例 |
| :--- | :--- | :--- |
| 価電子の分割 | 軌道の広がりを調整する | ダブルゼータ、トリプルゼータ |
| 分極関数 | 結合方向への変形、相関 | 6-31G(d) の d |
| diffuse 関数 | 遠くの電子 | aug-cc-pVTZ の aug |

相関エネルギーは基底関数を大きくしてもゆっくりしか収束しません。cc-pV*X*Z のように系統的な組では、*X* の 3 乗に反比例することを使って極限値を外挿します [8]。

$$
E_X^{\mathrm{corr}} = E_{\mathrm{CBS}}^{\mathrm{corr}} + A X^{-3}
$$

HF のエネルギーはもっと速く収束するので、分けて扱います。

基底関数が小さいと、2 つの分子が近づいたとき互いの関数を借りて、結合が強く見えすぎます。この基底関数重なり誤差（BSSE）は、[分子間力のページ](INTERMOLECULAR_JP.md)で扱います。

## 4. 電子相関を入れる方法

### 摂動論（MP2）

相関を小さな補正とみなします [9]。閉殻の MP2 エネルギーは次の式です。

$$
E^{(2)} = \sum_{ij}^{\mathrm{occ}} \sum_{ab}^{\mathrm{vir}} \frac{\langle ij|ab\rangle \left( 2\langle ij|ab\rangle - \langle ij|ba\rangle \right)}{\varepsilon_i + \varepsilon_j - \varepsilon_a - \varepsilon_b}
$$

分母は占有軌道と空軌道のエネルギー差です。差が小さい系（金属、共役の長い分子）では補正が大きくなりすぎます。

### 結合クラスター法（CCSD(T)）

1 電子励起、2 電子励起などを、指数関数の形で取り込みます。

$$
|\Psi\rangle = e^{\hat{T}} |\Phi_{\mathrm{HF}}\rangle, \qquad \hat{T} = \hat{T}_1 + \hat{T}_2 + \cdots
$$

指数の形のおかげで、2 つの分子を離して一緒に計算したエネルギーが、別々に計算した和と一致します（大きさについての無矛盾性）。CCSD(T) は 1 電子と 2 電子の励起を解き、3 電子励起を摂動で加えます [10]。1 つの配置でよく表せる分子では、標準の参照値として使われます。

### 計算量

| 方法 | 大きさ *N* への依存 | 2 倍の系で |
| :--- | :--- | ---: |
| HF | *N*⁴（形式上） | 16 倍 |
| MP2 | *N*⁵ | 32 倍 |
| CCSD | *N*⁶ | 64 倍 |
| CCSD(T) | *N*⁷ | 128 倍 |
| 完全配置間相互作用（FCI） | 階乗的 | 小分子だけ |

相関は離れた電子対の間では小さくなります。これを利用した DLPNO 法 [11] は、大きい系で計算量がほぼ *N* に比例します。

### 多参照法

静的相関が大きいときは、重要な軌道（活性空間）の中のすべての配置を考える CASSCF を使い、動的相関を CASPT2 や NEVPT2 で加えます。活性空間の選び方で結果が変わるので、化学的な判断が要ります。

## 5. 密度汎関数理論（DFT）

ホーエンベルグとコーンは、基底状態のエネルギーが電子密度 *ρ* だけで決まることを示しました [12]。電子が何個あっても、密度は 3 次元の関数です。コーンとシャムは、同じ密度をもつ、相互作用しない電子の系に置き換えて計算する方法を作りました [13]。

$$
E[\rho] = T_{\mathrm{s}}[\rho] + \int v_{\mathrm{ext}}(\mathbf{r})\,\rho(\mathbf{r})\,d\mathbf{r} + \frac{1}{2}\iint \frac{\rho(\mathbf{r})\rho(\mathbf{r}')}{|\mathbf{r}-\mathbf{r}'|}\,d\mathbf{r}\,d\mathbf{r}' + E_{\mathrm{xc}}[\rho]
$$

わからないものはすべて交換相関項 *E*<sub>xc</sub> に入れます。理論そのものは厳密で、近似は *E*<sub>xc</sub> の形だけにあります。

### ヤコブのはしご

汎関数は、使う情報の多さで段に分けられます [14]。

| 段 | 加わる情報 | 例 |
| :--- | :--- | :--- |
| LDA | その点の密度 | SVWN |
| GGA | 密度の勾配 | PBE [15]、BP86 |
| meta-GGA | 運動エネルギー密度 | TPSS、r²SCAN |
| ハイブリッド | HF 交換 | B3LYP [16]、PBE0 |
| 二重ハイブリッド | 空軌道（MP2 型の相関） | B2PLYP |

段が上がると平均では精度が上がりますが、個々の系で必ず良くなるわけではありません。波動関数法と違い、系統的に厳密解へ近づける手順はありません。各段の詳しい説明は [DFT の成り立ちと汎関数](DFT_JP.md)にあります。

### よく知られた誤差

| 誤差 | 原因 | 現れ方 | 対策 |
| :--- | :--- | :--- | :--- |
| 自己相互作用 | 電子が自分の密度と反発する | 電子が広がりすぎる。障壁とギャップが小さい | HF 交換を混ぜる |
| 分散力の欠落 | 離れた場所の相関が入らない | スタッキングや吸着が弱い | D3、D4、VV10 |
| 静的相関 | 1 つの行列式から出発する | 結合の切断、一部の金属錯体 | 多参照法 |

これらの背景は総説 [17] に詳しくまとまっています。長距離補正汎関数は、電子どうしの距離が遠いほど HF 交換の割合を増やし、電荷移動の誤差を減らします。

## 6. 半経験的方法

積分の多くを省略するか、簡単な式に置き換え、パラメータを実験値や高精度の計算に合わせます。価電子だけを、最小またはそれに近い基底関数で扱うので、DFT より 2〜3 桁速くなります。GFN2-xTB [18] は、構造、振動、非共有結合相互作用に合わせて作られています。反応エネルギーは目安として使い、DFT で確かめます。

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

1. P. A. M. Dirac, *Proc. R. Soc. Lond. A* **1929**, *123*, 714–733. [doi:10.1098/rspa.1929.0094](https://doi.org/10.1098/rspa.1929.0094)
2. J. C. Slater, *Phys. Rev.* **1930**, *36*, 57–64. [doi:10.1103/PhysRev.36.57](https://doi.org/10.1103/PhysRev.36.57)
3. S. F. Boys, *Proc. R. Soc. Lond. A* **1950**, *200*, 542–554. [doi:10.1098/rspa.1950.0036](https://doi.org/10.1098/rspa.1950.0036)
4. W. J. Hehre, R. F. Stewart, J. A. Pople, *J. Chem. Phys.* **1969**, *51*, 2657–2664. [doi:10.1063/1.1672392](https://doi.org/10.1063/1.1672392)
5. W. J. Hehre, R. Ditchfield, J. A. Pople, *J. Chem. Phys.* **1972**, *56*, 2257–2261. [doi:10.1063/1.1677527](https://doi.org/10.1063/1.1677527)
6. T. H. Dunning Jr., *J. Chem. Phys.* **1989**, *90*, 1007–1023. [doi:10.1063/1.456153](https://doi.org/10.1063/1.456153)
7. F. Weigend, R. Ahlrichs, *Phys. Chem. Chem. Phys.* **2005**, *7*, 3297–3305. [doi:10.1039/B508541A](https://doi.org/10.1039/B508541A)
8. T. Helgaker, W. Klopper, H. Koch, J. Noga, *J. Chem. Phys.* **1997**, *106*, 9639–9646. [doi:10.1063/1.473863](https://doi.org/10.1063/1.473863)
9. C. Møller, M. S. Plesset, *Phys. Rev.* **1934**, *46*, 618–622. [doi:10.1103/PhysRev.46.618](https://doi.org/10.1103/PhysRev.46.618)
10. K. Raghavachari, G. W. Trucks, J. A. Pople, M. Head-Gordon, *Chem. Phys. Lett.* **1989**, *157*, 479–483. [doi:10.1016/S0009-2614(89)87395-6](https://doi.org/10.1016/S0009-2614%2889%2987395-6)
11. C. Riplinger, B. Sandhoefer, A. Hansen, F. Neese, *J. Chem. Phys.* **2013**, *139*, 134101. [doi:10.1063/1.4821834](https://doi.org/10.1063/1.4821834)
12. P. Hohenberg, W. Kohn, *Phys. Rev.* **1964**, *136*, B864–B871. [doi:10.1103/PhysRev.136.B864](https://doi.org/10.1103/PhysRev.136.B864)
13. W. Kohn, L. J. Sham, *Phys. Rev.* **1965**, *140*, A1133–A1138. [doi:10.1103/PhysRev.140.A1133](https://doi.org/10.1103/PhysRev.140.A1133)
14. J. P. Perdew, K. Schmidt, *AIP Conf. Proc.* **2001**, *577*, 1–20. [doi:10.1063/1.1390175](https://doi.org/10.1063/1.1390175)
15. J. P. Perdew, K. Burke, M. Ernzerhof, *Phys. Rev. Lett.* **1996**, *77*, 3865–3868. [doi:10.1103/PhysRevLett.77.3865](https://doi.org/10.1103/PhysRevLett.77.3865)
16. A. D. Becke, *J. Chem. Phys.* **1993**, *98*, 5648–5652. [doi:10.1063/1.464913](https://doi.org/10.1063/1.464913)
17. A. J. Cohen, P. Mori-Sánchez, W. Yang, *Chem. Rev.* **2012**, *112*, 289–320. [doi:10.1021/cr200107z](https://doi.org/10.1021/cr200107z)
18. C. Bannwarth, S. Ehlert, S. Grimme, *J. Chem. Theory Comput.* **2019**, *15*, 1652–1671. [doi:10.1021/acs.jctc.8b01176](https://doi.org/10.1021/acs.jctc.8b01176)
