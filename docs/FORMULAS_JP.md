# よく使う計算式と定数

[English](FORMULAS.md) ・ [トップ](../index_JP.html)

計算の出力から、実験と比べる量を求めるときに使う式をまとめます。数値の例は、とくに書かないかぎり 298.15 K、kcal/mol です。式の意味と注意点は、リンク先にあります。主な式は、[計算ツール](CALCULATOR_JP.md)でその場で計算できます。

## 目次

- [1. 定数と単位](#1-定数と単位)
- [2. 自由エネルギー](#2-自由エネルギー)
- [3. 配座の平均](#3-配座の平均)
- [4. 反応の速度と選択性](#4-反応の速度と選択性)
- [5. 溶液中の性質](#5-溶液中の性質)
- [6. エネルギーの差](#6-エネルギーの差)
- [7. スペクトル](#7-スペクトル)
- [8. 結晶、表面、MD](#8-結晶表面md)

## 1. 定数と単位

### 定数

| 記号 | 名前 | 値 |
| :--- | :--- | :--- |
| *c* | 光の速さ | 2.99792458 × 10⁸ m/s（定義値） |
| *h* | プランク定数 | 6.62607015 × 10⁻³⁴ J s（定義値） |
| *ħ* | *h*/2π | 1.054571818 × 10⁻³⁴ J s |
| *e* | 電気素量 | 1.602176634 × 10⁻¹⁹ C（定義値） |
| *k*<sub>B</sub> | ボルツマン定数 | 1.380649 × 10⁻²³ J/K（定義値）、8.617333 × 10⁻⁵ eV/K |
| *N*<sub>A</sub> | アボガドロ定数 | 6.02214076 × 10²³ mol⁻¹（定義値） |
| *R* = *N*<sub>A</sub>*k*<sub>B</sub> | 気体定数 | 8.314463 J/(mol K)、1.987204 cal/(mol K) |
| *F* = *N*<sub>A</sub>*e* | ファラデー定数 | 96485.33 C/mol、23.0605 kcal/(mol V) |
| *m*<sub>e</sub> | 電子の質量 | 9.109384 × 10⁻³¹ kg |
| u | 原子質量単位 | 1.660539 × 10⁻²⁷ kg = 1822.89 *m*<sub>e</sub> |
| *ε*₀ | 真空の誘電率 | 8.854188 × 10⁻¹² F/m |

298.15 K でよく使う組み合わせは次のとおりです。

| 量 | 値 |
| :--- | :--- |
| *RT* | 0.5925 kcal/mol = 2.479 kJ/mol |
| *k*<sub>B</sub>*T* | 25.69 meV = 207.2 cm⁻¹ |
| *RT* ln 10 | 1.364 kcal/mol = 5.708 kJ/mol |
| *k*<sub>B</sub>*T*/*h* | 6.212 × 10¹² s⁻¹ |

### 原子単位（a.u.）

出力や論文の a.u. は原子単位（atomic units）です。電子の質量 *m*<sub>e</sub>、電荷 *e*、*ħ*、4π*ε*₀ をすべて 1 とする単位で、シュレーディンガー方程式から定数が消えます。どの量も同じ a.u. と書くので、大きさは量ごとに違います。

| 量 | 1 a.u. | 換算 |
| :--- | :--- | :--- |
| エネルギー | 1 Eh（hartree） | 27.2114 eV = 627.509 kcal/mol = 2625.50 kJ/mol |
| 長さ | 1 bohr（*a*₀） | 0.529177 Å |
| 力 | 1 Eh/bohr | 51.4221 eV/Å |
| 双極子モーメント | 1 *e* bohr | 2.54175 D |
| 分極率 | 1 bohr³ | 0.148185 Å³ |
| 電子密度 | 1 *e*/bohr³ | 6.74833 *e*/Å³ |
| 電場 | 1 Eh/(*e* bohr) | 51.4221 V/Å |
| 時間 | 1 *ħ*/Eh | 0.0241888 fs |
| 質量 | 1 *m*<sub>e</sub> | 1/1822.89 u |

水素原子のエネルギーは −0.5 Eh、電子と原子核の最も確からしい距離は 1 bohr です。

- Quantum ESPRESSO などは、エネルギーを Ry で出力します。1 Ry = 0.5 Eh なので、a.u. と書かれた値がどちらかを確かめます
- スペクトルの縦軸の a.u. は、任意単位（arbitrary units）のことです

### 単位の換算

数値を入れて換算するには、[計算ツール](CALCULATOR_JP.md)を使います。

| 1 単位 | kcal/mol | kJ/mol | eV | cm⁻¹ |
| :--- | ---: | ---: | ---: | ---: |
| 1 Eh（hartree） | 627.509 | 2625.50 | 27.2114 | 219474.6 |
| 1 eV | 23.0605 | 96.4853 | 1 | 8065.54 |
| 1 kcal/mol | 1 | 4.184 | 0.0433641 | 349.755 |
| 1 kJ/mol | 0.239006 | 1 | 0.0103643 | 83.5935 |

- 長さ：1 bohr = 0.529177 Å
- エネルギー：1 Ry = 0.5 Eh = 13.6057 eV
- 力：1 Eh/bohr = 51.4221 eV/Å、1 Ry/bohr = 25.7110 eV/Å
- 圧力：1 GPa = 10 kbar、1 atm = 101325 Pa、1 eV/Å³ = 160.218 GPa
- 双極子モーメント：1 *e* bohr = 2.54175 D

## 2. 自由エネルギー

### 組み立て方

構造最適化と振動計算を低いレベルで行い、エネルギーだけを高いレベルで計算し直すときの式です。

$$
G = E_{\mathrm{high}} + (G - E)_{\mathrm{low}} + \Delta G_{\mathrm{solv}} + \Delta G_{\mathrm{1\,atm \to 1\,mol/L}}
$$

高いレベルの計算に溶媒モデルを入れて、溶媒和のエネルギーを *E* に含めたときは、Δ*G*<sub>solv</sub> を足しません。最後の項は溶液で使い、1 分子あたり次の値です。

$$
\Delta G_{\mathrm{1\,atm \to 1\,mol/L}} = RT \ln 24.47 = 1.89\ \mathrm{kcal/mol}
$$

溶媒和自由エネルギーが、気相 1 atm から溶液 1 mol/L への値として出力されるときは、この項をすでに含んでいます。

詳しくは[反応と遷移状態の詳しい説明](REACTION_DETAILS_JP.md#標準状態)。1 原子のイオンとプロトンは、[並進だけの式](REACTION_DETAILS_JP.md#プロトンと-1-原子のイオン)で求めます。

### 平衡定数

$$
\Delta G^\circ = -RT\ln K, \qquad K = e^{-\Delta G^\circ/RT}
$$

| Δ*G*° | *K* |
| ---: | ---: |
| +1 | 0.18 |
| 0 | 1 |
| −1.364 | 10 |
| −3 | 158 |
| −5 | 4.6 × 10³ |

*K* は、Δ*G*° と同じ標準状態で表した値です。分子の数が変わる反応を溶液で扱うときは、1 mol/L を基準にします。

## 3. 配座の平均

配座 *i* の存在比 *p*<sub>*i*</sub> は、自由エネルギー *G*<sub>*i*</sub> から求めます。*g*<sub>*i*</sub> は同じエネルギーの配座の数で、鏡像の関係にある 2 つを 1 つだけ計算したときは 2 です。

$$
p_i = \frac{g_i\,e^{-G_i/RT}}{\sum_j g_j\,e^{-G_j/RT}}
$$

配座全体の自由エネルギーは、最も安定な配座の値より低くなります。

$$
G = -RT\ln\sum_i g_i\,e^{-G_i/RT}
$$

NMR の化学シフトのように、速い入れ替わりで平均される量 *A* は、存在比で重みを付けます。

$$
\langle A\rangle = \sum_i p_i A_i
$$

*G*<sub>*i*</sub> が 0、0.5、1.0 kcal/mol の 3 つの配座（*g* = 1）では、存在比は 62 %、27 %、11 % です。全体の *G* は、最も安定な配座より 0.28 kcal/mol 低くなります。同じ安定さの配座が 2 つなら 0.41、3 つなら 0.65 kcal/mol 低くなります。

反応物と遷移状態の両方に、この平均を使います。片方だけに使うと、障壁がずれます。

詳しくは[分子の計算](MOLECULE_JP.md#2-配座)。

## 4. 反応の速度と選択性

### 速度定数と半減期

1 次反応では、次の式を使います。

$$
k = \frac{k_{\mathrm{B}}T}{h}\,e^{-\Delta G^\ddagger/RT}, \qquad t_{1/2} = \frac{\ln 2}{k}
$$

実測の速度定数を障壁に直すには、逆に解きます。

$$
\Delta G^\ddagger = RT\ln\frac{k_{\mathrm{B}}T}{h\,k}
$$

| Δ*G*<sup>‡</sup> | *k*（s⁻¹） | 半減期 |
| ---: | ---: | :--- |
| 15 | 63 | 0.011 秒 |
| 20 | 1.4 × 10⁻² | 51 秒 |
| 22.5 | 2.0 × 10⁻⁴ | 約 1 時間 |
| 25 | 2.9 × 10⁻⁶ | 2.7 日 |

2 分子の反応では、1 mol/L を基準にした Δ*G*<sup>‡</sup> を使うと、*k* の単位は L/(mol s) になります。

詳しくは[反応と遷移状態の詳しい説明](REACTION_DETAILS_JP.md#4-自由エネルギーから速度へ)。

### 選択性

生成物 A と B の比と、鏡像体過剰率（ee）は、障壁の差 ΔΔ*G*<sup>‡</sup> = Δ*G*<sup>‡</sup><sub>B</sub> − Δ*G*<sup>‡</sup><sub>A</sub> だけで決まります。

$$
\frac{[\mathrm{A}]}{[\mathrm{B}]} = e^{\Delta\Delta G^\ddagger/RT}, \qquad \mathrm{ee} = \tanh\frac{\Delta\Delta G^\ddagger}{2RT}
$$

差が 1 kcal/mol なら 5.4 : 1（69 % ee）、2 kcal/mol なら 29 : 1（93 % ee）です。詳しくは[反応と遷移状態の詳しい説明](REACTION_DETAILS_JP.md#選択性と誤差)。同じ節のあとに、[触媒サイクル](REACTION_DETAILS_JP.md#触媒サイクル)と[トンネル効果、同位体効果](REACTION_DETAILS_JP.md#5-トンネル効果と同位体効果)の式もあります。

## 5. 溶液中の性質

### p*K*<sub>a</sub>

p*K*<sub>a</sub> がわかっている似た酸 HRef との間で、プロトンを交換する反応 HA + Ref⁻ → A⁻ + HRef を使います。

$$
\mathrm{p}K_{\mathrm{a}}(\mathrm{HA}) = \mathrm{p}K_{\mathrm{a}}(\mathrm{HRef}) + \frac{\Delta G_{\mathrm{exchange}}}{RT\ln 10}
$$

### 酸化還元電位

*n* 電子の還元の自由エネルギー Δ*G* から求めます。*E*<sub>abs</sub>(SHE) は標準水素電極の絶対電位です。

$$
E^\circ = -\frac{\Delta G}{nF} - E_{\mathrm{abs}}(\mathrm{SHE})
$$

1 電子の還元では、23.06 kcal/mol が 1 V にあたります。

詳しくは[分子間力と溶媒の詳しい説明](INTERMOLECULAR_DETAILS_JP.md#酸性度と酸化還元電位)。

### 分配係数

オクタノールと水の分配係数 *P* は、2 つの溶媒での溶媒和自由エネルギーの差から求めます。

$$
\log_{10}P = \frac{\Delta G_{\mathrm{solv}}(\mathrm{water}) - \Delta G_{\mathrm{solv}}(\mathrm{octanol})}{RT\ln 10}
$$

オクタノールのほうが 2.73 kcal/mol 安定なら、log *P* = 2 です。この式は、どちらの溶媒でも電荷をもたない分子に使います。溶媒によって配座が変わるときは、それぞれの溶媒で構造を最適化し、溶液中の *G* の差を使います。

### 解離定数と濃度

$$
\Delta G^\circ_{\mathrm{bind}} = RT\ln\frac{K_{\mathrm{d}}}{1\ \mathrm{mol/L}}, \qquad c = \frac{N}{N_{\mathrm{A}}V}
$$

*K*<sub>d</sub> = 1 µmol/L なら −8.2 kcal/mol です。第 2 式は、体積 *V* の箱にある *N* 分子の濃度で、1 nm³ に 1 分子なら 1.66 mol/L です。詳しくは[生体分子の計算](BIOMOLECULES_JP.md#7-結合の強さ)。

## 6. エネルギーの差

### 相互作用エネルギー

カウンターポイズ補正では、どの項も錯体 AB の構造と基底関数（上付きの AB）で計算します。

$$
\Delta E_{\mathrm{int}}^{\mathrm{CP}} = E_{\mathrm{AB}}^{\mathrm{AB}} - E_{\mathrm{A}}^{\mathrm{AB}} - E_{\mathrm{B}}^{\mathrm{AB}}
$$

会合エネルギーにするには、A と B が錯体の中での形に変わるためのエネルギーを加えます。詳しくは[分子間力、集合体、溶液](INTERMOLECULAR_JP.md#3-相互作用エネルギーと会合エネルギー)。

### 基底関数の極限

相関エネルギーを、基数 *X* と *Y*（3 と 4 など）の 2 つの計算から外挿します。

$$
E_{\mathrm{corr}}^{\mathrm{CBS}} = \frac{X^3E_{\mathrm{corr}}(X) - Y^3E_{\mathrm{corr}}(Y)}{X^3-Y^3}
$$

詳しくは[分子間力と溶媒の詳しい説明](INTERMOLECULAR_DETAILS_JP.md#外挿)。

### イオン化エネルギーと電子親和力

電子の数 *N* を変えた計算の差をとります。

$$
\mathrm{IE} = E(N-1) - E(N), \qquad \mathrm{EA} = E(N) - E(N+1)
$$

中性分子の構造のまま計算すると垂直の値、イオンも最適化すると断熱の値になります。

## 7. スペクトル

### 波長とエネルギー

$$
\lambda\,(\mathrm{nm}) = \frac{1239.84}{E\,(\mathrm{eV})} = \frac{10^7}{\tilde{\nu}\,(\mathrm{cm}^{-1})}
$$

4.0 eV は 310 nm です。0.3 eV 低くなると 335 nm になります。

### 振動子強度とモル吸光係数

吸収帯を、半値全幅 Δ*ν̃*（cm⁻¹）のガウス関数とします。極大でのモル吸光係数は次のようになります。

$$
\varepsilon_{\max} = 2.175\times 10^{8}\,\frac{f}{\Delta\tilde{\nu}}\quad (\mathrm{L\,mol^{-1}\,cm^{-1}})
$$

*f* = 0.1、幅 0.4 eV（3226 cm⁻¹）なら 6700 です。幅は計算の結果ではなく自分で決める値なので、*ε* の高さはその選び方で変わります。詳しくは[励起状態の詳しい説明](EXCITED_DETAILS_JP.md#スペクトルの描き方)。

### 化学シフトと振動数

$$
\delta = a\,(\sigma_{\mathrm{ref}} - \sigma) + b, \qquad \tilde{\nu}_{\mathrm{corrected}} = s\,\tilde{\nu}_{\mathrm{harmonic}}
$$

補正をしないときは *a* = 1、*b* = 0 です。*a*、*b*、*s* は、計算方法と基底関数の組み合わせごとに決めた値を使います。詳しくは[化学シフトの直線による補正](SPECTRA_DETAILS_JP.md#直線で補正する)と[スケーリング係数](SPECTRA_DETAILS_JP.md#スケーリング係数)。

## 8. 結晶、表面、MD

化合物の 1 原子あたりの生成エネルギー、表面エネルギー、吸着エネルギーは次のとおりです。

$$
\Delta E_{\mathrm{f}} = \frac{E_{\mathrm{compound}} - \sum_i n_i E_i}{\sum_i n_i}
$$

$$
\gamma = \frac{E_{\mathrm{slab}} - N E_{\mathrm{bulk}}}{2A}, \qquad E_{\mathrm{ads}} = E_{\mathrm{slab+mol}} - E_{\mathrm{slab}} - E_{\mathrm{mol}}
$$

*γ* の換算は 1 eV/Å² = 16.022 J/m² です。詳しくは[生成エネルギーと安定性](PERIODIC_DETAILS_JP.md#生成エネルギーと安定性)と[表面](PERIODIC_SYSTEMS_JP.md#7-表面)。

MD では、拡散係数 *D* を、平均二乗変位が時間に比例する範囲の傾きから求めます。

$$
D = \frac{1}{6}\,\frac{d}{dt}\left\langle |\mathbf{r}(t)-\mathbf{r}(0)|^2\right\rangle
$$

1 Å²/ps = 10⁻⁸ m²/s です。箱の大きさによる補正は[分子動力学の詳しい説明](MD_DETAILS_JP.md#拡散と箱の大きさ)にあります。
