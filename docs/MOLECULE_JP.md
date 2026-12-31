# 分子の計算

[English](MOLECULE.md) ・ [トップ](../index_JP.html)

1 つの分子の構造、反応、性質を量子化学計算で調べるときの進め方です。手法の選び方と、結果の誤差がどれくらい効くかをまとめます。

![ベンゼンの静電ポテンシャル](../img/esp_benzene.png)

図 1. 計算からわかる性質の例。ベンゼンの電子密度の面に、静電ポテンシャルを色で示しました。環の上下は負（赤）、水素の側は正（青）です。MoleditPy の ESP Analyzer で描画。

## 目次

- [1. 計算の流れ](#1-計算の流れ)
- [2. 配座](#2-配座)
- [3. 方法の選び方](#3-方法の選び方)
- [4. 停留点と反応](#4-停留点と反応)
- [5. エネルギーの種類](#5-エネルギーの種類)
- [6. 性質の計算](#6-性質の計算)
- [7. 分子 1 つでは足りないとき](#7-分子-1-つでは足りないとき)
- [8. MoleditPy のプラグイン](#8-moleditpy-のプラグイン)
- [参考文献](#参考文献)

## 1. 計算の流れ

| 段階 | よく使う方法 | 得るもの |
| :--- | :--- | :--- |
| 1. 配座を探す | GFN2-xTB、力場 | 候補の構造 |
| 2. 最適化する | DFT、中くらいの基底関数（def2-SVP など） | 安定構造、遷移状態 |
| 3. 振動を計算する | 2 と同じ方法 | 停留点の確認、熱力学補正 |
| 4. エネルギーを計算し直す | 大きい基底関数の DFT、DLPNO-CCSD(T) | 電子エネルギー |
| 5. 溶媒を入れる | CPCM、SMD | 溶媒和の効果 |
| 6. 性質を計算する | 目的による（6 節） | スペクトル、電荷など |

構造は比較的低いレベルでもよく決まりますが、エネルギーは方法の影響を強く受けます。そのため、2 と 4 で方法を変えるのが一般的です。振動計算は、最適化と同じ方法で行わないと意味をもちません。

## 2. 配座

回転できる結合が増えると、配座の数は急に増えます。1 つの構造だけを最適化すると、近くの極小に落ちるだけで、最も安定な構造とは限りません。CREST [1] のような自動探索で候補を集め、エネルギーの低いものを DFT で計算し直します。

2 つの配座の存在比は、自由エネルギーの差 Δ*G* = *G*₂ − *G*₁ で決まります。

> *p*₁ / *p*₂ = exp(Δ*G* / *RT*)

| Δ*G* / kcal/mol | 存在比（298 K） | 安定な方の割合 |
| ---: | ---: | ---: |
| 0.5 | 2.3 | 70 % |
| 1 | 5.4 | 84 % |
| 2 | 29 | 97 % |
| 3 | 158 | 99.4 % |

差が 2 kcal/mol 以内の配座がいくつもあれば、性質は 1 つの構造の値ではなく、存在比で重みを付けた平均で比べます。

## 3. 方法の選び方

### 汎関数

| 種類 | 例 | 特徴 |
| :--- | :--- | :--- |
| GGA | PBE、BP86 | 速い。構造の最適化に使える。反応障壁を低く見積もりやすい |
| meta-GGA | TPSS、r²SCAN | GGA に近い速さで、精度が上がることが多い |
| ハイブリッド | B3LYP、PBE0、M06-2X | 有機分子の反応エネルギーと障壁の標準 |
| 長距離補正 | ωB97X-D、CAM-B3LYP | 電荷移動励起、広がった電子 |
| 二重ハイブリッド | B2PLYP、ωB97M(2) | DFT の中では高精度。MP2 と同程度の計算量 |

分散力補正（D3、D4、または VV10）は、小さい分子でも付けるのが標準です。B3LYP/6-31G(d) を補正なしで使う組み合わせは、誤差が偶然打ち消し合って合うことがあり、今は勧められていません [2]。汎関数どうしの比較は GMTKN55 [3] にまとまっています。

### 基底関数

| 大きさ | 例 | 用途 |
| :--- | :--- | :--- |
| ダブルゼータ | def2-SVP、6-31G(d) | 最適化、振動計算 |
| トリプルゼータ | def2-TZVP、cc-pVTZ | DFT のエネルギー |
| クアドラプルゼータ以上 | def2-QZVPP、cc-pVQZ | 波動関数法、基底関数極限への外挿 |

ダブルゼータは、分散力補正と組み合わせた構造最適化の下限です。余裕があれば、構造もトリプルゼータで求めます [2]。陰イオンと弱い相互作用には、広がった関数（diffuse 関数）を加えます。波動関数法は DFT より基底関数への依存が大きく、CCSD(T) をダブルゼータで使っても精度は出ません。

### 1 つの電子配置で足りないとき

結合が切れかけた構造、ビラジカル、多くの遷移金属錯体では、複数の電子配置が同じくらい重要になることがあります。DFT も CCSD(T) も 1 つの配置を出発点にするので、信頼性が下がります。T1 診断値が大きい、汎関数によって結果が大きく変わる、⟨*S*²⟩ が期待値から外れる、といったときは CASSCF や NEVPT2 を検討します。

## 4. 停留点と反応

最適化で得た構造は、振動計算で種類を確かめます。

| 虚振動の数 | 構造 |
| ---: | :--- |
| 0 | 極小（安定構造） |
| 1 | 遷移状態 |
| 2 以上 | どちらでもない。対称性を外して最適化し直す |

遷移状態は、虚振動の向きが目的の反応と合うかを見て、固有反応座標（IRC）でどの反応物と生成物につながるかを確かめます。50〜100 cm⁻¹ より小さい虚振動は、積分格子や収束条件が粗いために出ることがあります。

反応速度は、活性化自由エネルギー Δ*G*<sup>‡</sup> からアイリングの式 [4] で見積もれます。

> *k* = (*k*<sub>B</sub>*T* / *h*) exp(−Δ*G*<sup>‡</sup> / *RT*)

| Δ*G*<sup>‡</sup> / kcal/mol | *k* / s⁻¹（298 K） | 半減期 |
| ---: | ---: | :--- |
| 15 | 63 | 11 ms |
| 20 | 1.4 × 10⁻² | 51 s |
| 25 | 2.9 × 10⁻⁶ | 2.7 日 |
| 30 | 6.4 × 10⁻¹⁰ | 35 年 |

1 kcal/mol の誤差は、室温で 5.4 倍の速度の違いになります。絶対的な速度より、似た反応どうしの差の方が、誤差が打ち消し合うため信頼できます。

## 5. エネルギーの種類

出力には何種類ものエネルギーが並びます。比べるときは種類をそろえます。

| 記号 | 内容 | 比べる相手 |
| :--- | :--- | :--- |
| *E* | 電子エネルギー（原子核は止まっている） | 計算どうし |
| *E* + ZPE | ゼロ点振動を加えたもの | 0 K の結合エネルギー |
| *H* | 熱エネルギーと *pV* を加えたもの | 反応熱 |
| *G* | *H* − *TS* | 平衡定数、反応速度 |

高いレベルで計算し直したときの自由エネルギーは、次のように組み立てます。

> *G* = *E*（高レベル） + [*G* − *E*]（最適化のレベル） + Δ*G*<sub>solv</sub>

間違えやすい点が 2 つあります。

- 標準状態：気相の計算は 1 atm が基準です。溶液の 1 mol/L に直すには、298 K で 1 分子あたり +1.89 kcal/mol を加えます。2 分子が 1 つになる反応では、差し引き 1.89 kcal/mol 有利になります。
- 低い振動数：100 cm⁻¹ 以下の振動は調和近似から外れ、エントロピーの誤差が大きくなります。低い振動を自由回転に近づけて扱う補正（quasi-RRHO [5]）がよく使われます。

## 6. 性質の計算

| 性質 | 計算 | 注意する点 |
| :--- | :--- | :--- |
| 赤外・ラマン | 振動計算 | 調和近似で高めに出るので、方法ごとの係数を掛ける |
| NMR | 遮蔽定数（GIAO） | 基準物質も同じ方法で計算する。配座の平均が要る |
| 紫外・可視 | TD-DFT | GGA は電荷移動励起を低く出しすぎる |
| 酸化還元電位、p*K*<sub>a</sub> | 溶媒中の自由エネルギー差 | 溶媒和の誤差が大きい。似た化合物の実験値で補正する |
| 電荷、結合の性質 | 波動関数解析 | 分け方で値が変わる |

波動関数解析は、別のサイトの[波動関数の読み方](https://hiroyokoyama.github.io/moleditpy_qtaim_analyzer/docs/WAVEFUNCTION_ANALYSIS_JP.html)で説明しています。

## 7. 分子 1 つでは足りないとき

- 溶媒が反応に加わる：溶媒分子を数個含める、または AIMD や QM/MM を使う
- 会合体や結晶で性質が変わる：クラスター模型か、周期境界条件の計算に移る
- 配座が多すぎる、温度の効果が大きい：MD で平均をとる

どの方法に移るかは、[計算化学の地図](MAP_JP.md)の 6 節にまとめています。

## 8. MoleditPy のプラグイン

| 段階 | プラグイン |
| :--- | :--- |
| 配座 | [Conformational Search](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Conformational%20Search)、[xTB Optimizer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=xTB%20Optimizer) |
| 計算の入力 | [ORCA Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Input%20Generator%20Pro)、[Gaussian Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Input%20Generator%20Pro)、[GAMESS Input Generator Pro](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Input%20Generator%20Pro)、[PySCF Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Input%20Generator)、[Psi4 Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Psi4%20Input%20Generator) |
| MoleditPy の中で計算 | [PySCF Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=PySCF%20Calculator)、[Tblite Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Tblite%20Calculator)、[AIMNet2 Calculator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=AIMNet2%20Calculator) |
| 結果の表示（軌道、振動、スペクトル） | [ORCA Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ORCA%20Result%20Analyzer)、[Gaussian Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Gaussian%20Result%20Analyzer)、[GAMESS Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GAMESS%20Result%20Analyzer)、[Molden Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Molden%20Analyzer) |
| 反応のエネルギー図 | [Reaction Energy Diagram](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Reaction%20Energy%20Diagram) |
| NMR の予測 | [NMR Predictor (nmrshiftdb2)](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NMR%20Predictor%20%28nmrshiftdb2%29)、[NMR Predictor (CASCADE)](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NMR%20Predictor%20%28CASCADE%29)、[NMR 2D Predictor (nmrshiftdb2)](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NMR%202D%20Predictor%20%28nmrshiftdb2%29) |
| 芳香族性 | [NICS Placer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NICS%20Placer)、[HOMA Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=HOMA%20Analyzer) |
| 波動関数解析 | [QTAIM Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=QTAIM%20Analyzer)、[NCI Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=NCI%20Analyzer)、[IGMH Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=IGMH%20Analyzer)、[ESP Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ESP%20Analyzer)、[ELF Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=ELF%20Analyzer)、[Fukui Function Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Fukui%20Function%20Analyzer) |

## 参考文献

1. P. Pracht, F. Bohle, S. Grimme, *Phys. Chem. Chem. Phys.* **2020**, *22*, 7169–7192. [doi:10.1039/C9CP06869D](https://doi.org/10.1039/C9CP06869D)
2. M. Bursch, J.-M. Mewes, A. Hansen, S. Grimme, *Angew. Chem. Int. Ed.* **2022**, *61*, e202205735. [doi:10.1002/anie.202205735](https://doi.org/10.1002/anie.202205735)
3. L. Goerigk, A. Hansen, C. Bauer, S. Ehrlich, A. Najibi, S. Grimme, *Phys. Chem. Chem. Phys.* **2017**, *19*, 32184–32215. [doi:10.1039/C7CP04913G](https://doi.org/10.1039/C7CP04913G)
4. H. Eyring, *J. Chem. Phys.* **1935**, *3*, 107–115. [doi:10.1063/1.1749604](https://doi.org/10.1063/1.1749604)
5. S. Grimme, *Chem. Eur. J.* **2012**, *18*, 9955–9964. [doi:10.1002/chem.201200497](https://doi.org/10.1002/chem.201200497)
