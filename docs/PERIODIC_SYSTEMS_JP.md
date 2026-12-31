# 周期系の DFT：結晶と表面

[English](PERIODIC_SYSTEMS.md) ・ [トップ](../index_JP.html)

分子の DFT を結晶に広げるときに加わる考え方と、設定の決め方を説明します。DFT そのものは [DFT の成り立ち](DFT_JP.md)を見てください。

## 目次

- [1. 分子の DFT との違い](#1-分子の-dft-との違い)
- [2. ブロッホの定理と k 点](#2-ブロッホの定理と-k-点)
- [3. 平面波とカットオフ](#3-平面波とカットオフ)
- [4. 収束の確認](#4-収束の確認)
- [5. 汎関数の選び方](#5-汎関数の選び方)
- [6. 求められる量](#6-求められる量)
- [7. 表面](#7-表面)
- [8. 欠陥と乱れ](#8-欠陥と乱れ)
- [9. MoleditPy のプラグイン](#9-moleditpy-のプラグイン)
- [参考文献](#参考文献)

## 1. 分子の DFT との違い

| | 分子 | 周期系 |
| :--- | :--- | :--- |
| 系 | 有限個の原子 | 単位胞を無限に繰り返す |
| 基底関数 | ガウス型 | 平面波が多い |
| 内殻電子 | すべて解くことが多い | 擬ポテンシャル、PAW |
| 電子の状態 | 軌道エネルギー | バンド *ε*<sub>*n*</sub>(***k***) |
| 標準の汎関数 | ハイブリッド | GGA、meta-GGA |
| 収束を確かめるもの | 基底関数 | カットオフ、*k* 点 |

## 2. ブロッホの定理と *k* 点

周期的なポテンシャルの中の軌道は、平面波と、単位胞と同じ周期の関数の積になります。

$$
\psi_{n\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}}\,u_{n\mathbf{k}}(\mathbf{r})
$$

このおかげで、無限個の電子を解く代わりに、1 つの単位胞を多くの ***k*** について解けばよくなります。エネルギーなどはブリルアンゾーンの積分で、実際には格子状の *k* 点の和で求めます。格子の作り方は Monkhorst–Pack 法 [1] が標準です。

- 単位胞が大きいほど、必要な *k* 点は少ない
- 金属は、絶縁体より多くの *k* 点が要る
- スラブの真空方向や孤立分子は 1 点でよい

金属では、占有と空の境目（フェルミ面）で占有数が急に変わります。占有数を少しぼかすスメアリングを使うと収束しやすくなります。

![GaAs の結晶](../img/gaas.png)

図 1. GaAs の結晶。白と赤・緑・青の線が単位胞です。計算するのは単位胞だけで、残りは周期性から決まります。MoleditPy の CIF Viewer で描画。

## 3. 平面波とカットオフ

周期関数はフーリエ級数で表せます。運動エネルギーが上限以下の平面波だけを使います。

$$
\frac{1}{2}|\mathbf{k}+\mathbf{G}|^2 \le E_{\mathrm{cut}}
$$

カットオフ *E*<sub>cut</sub> を上げれば、系統的に精度が上がります。原子の位置に依存しないので、BSSE も Pulay 力もありません。ただし、単位胞の形を変えるときは平面波の数が変わるため、応力に誤差が出ます。格子定数の最適化ではカットオフを高めにします。

内殻の軌道は激しく振動するので、平面波では表せません。擬ポテンシャルで内殻の効果を置き換えるか、PAW 法 [2] で核の近くだけ別に扱います。VASP [3] は PAW を使います。擬ポテンシャルごとに推奨のカットオフがあります。

## 4. 収束の確認

系ごとに、次の順に確かめます。

1. カットオフを上げ、エネルギーの差が変わらなくなる値を選ぶ
2. *k* 点を細かくし、同じように選ぶ
3. 金属なら、スメアリングの幅を変えて影響を見る

比べる計算どうしは、カットオフと *k* 点の密度をそろえます。全エネルギーではなく、求めたい差が収束しているかを見ます。目安は 1 原子あたり 1 meV です。

## 5. 汎関数の選び方

| 目的 | 汎関数 |
| :--- | :--- |
| 構造、格子定数 | PBE [4]、固体用の PBEsol |
| 層状物質、分子結晶、吸着 | 分散力補正（D3）、vdW-DF |
| バンドギャップ | HSE [5]、*GW* |
| 遷移金属酸化物 | DFT+*U* [6]、ハイブリッド |

### バンドギャップが小さく出る理由

GGA のバンドギャップは、実験の半分近くになることがあります。原因は 2 つです。自己相互作用の誤差で占有軌道が高く出ることと、電子が 1 個増えたときの交換相関ポテンシャルの跳びが GGA にないことです。後者のため、コーン・シャム法のギャップは、厳密な汎関数でも実験のギャップと一致しません。

### DFT+*U*

GGA は、d 電子や f 電子を広がらせすぎます。同じ原子の上の電子どうしの反発を *U* で補います。

$$
E_{\mathrm{DFT}+U} = E_{\mathrm{DFT}} + \frac{U_{\mathrm{eff}}}{2} \sum_\sigma \mathrm{Tr}\left[\mathbf{n}^\sigma - \mathbf{n}^\sigma \mathbf{n}^\sigma\right]
$$

***n*** は d 軌道の占有数の行列です。*U*<sub>eff</sub> = *U* − *J* で、*J* は交換の大きさです。この項は、半端な占有を不利にします。*U* の値で結果が変わるので、論文の値を使うか線形応答で求め、*U* の違う計算のエネルギーは比べません。

## 6. 求められる量

| 量 | 計算 |
| :--- | :--- |
| 格子定数、体積弾性率 | 体積を変えたエネルギーを状態方程式に合わせる |
| バンド構造、状態密度 | SCF の密度を固定し、*k* 点を変えて解く |
| フォノン | 原子を少しずらした力、または線形応答 |
| 生成エネルギー | 元素の単体との差 |
| 相の安定性 | 他のすべての相への分解と比べる（凸包） |
| 誘電率、赤外強度 | 線形応答（DFPT） |

虚のフォノンがあれば、その構造は 0 K で不安定です。対称性を下げた構造を探します。温度の効果は、フォノンの自由エネルギーを加えて見積もります。

## 7. 表面

表面は、原子の層と真空を交互に並べたスラブ模型で計算します。

- 真空は 15 Å 程度。隣のスラブとの相互作用をなくす
- 層の数は、表面エネルギーが変わらなくなるまで増やす
- 下の数層は、結晶の位置に固定することが多い
- 片面だけに分子を吸着させると双極子ができるので、双極子補正を入れる
- 極性のある面は、そのままでは不安定。再構成や水酸基で安定になる

表面エネルギー *γ* は、同じ面を両側にもつスラブで求めます。

$$
\gamma = \frac{E_{\mathrm{slab}} - N E_{\mathrm{bulk}}}{2A}
$$

*N* はスラブに含まれる単位の数、*A* は片面の面積です。吸着エネルギーは次の差です。

$$
E_{\mathrm{ads}} = E_{\mathrm{slab+mol}} - E_{\mathrm{slab}} - E_{\mathrm{mol}}
$$

負なら吸着が有利です。符号を逆に定義する論文もあります。吸着量が多いと吸着分子どうしも影響し合うので、表面の単位胞の大きさをそろえて比べます。

### 触媒反応と電極

反応の遷移状態は、始状態と終状態を結ぶ経路を最適化する NEB 法で探します。電極反応では、H⁺ と電子の組を水素分子の半分の自由エネルギーで置き換える計算水素電極 [7] がよく使われます。これは標準水素電極に対して 0 V のときの値で、電位 *E* では電子 1 個につき −*eE* を加えます。

## 8. 欠陥と乱れ

不純物や空孔は、大きなスーパーセルに 1 個だけ入れて計算します。帯電した欠陥では、写しどうしの静電相互作用を補正します。固溶体や非晶質には 1 つの構造がないので、多数の配置を調べます。数が多いときは、[機械学習ポテンシャル](ML_POTENTIALS_JP.md)が役立ちます。

## 9. MoleditPy のプラグイン

| 目的 | プラグイン |
| :--- | :--- |
| 結晶構造 | [CIF Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CIF%20Viewer)、[Cell Editor](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Cell%20Editor) |
| 表面 | [Slab Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Slab%20Builder) |
| 入力の作成 | [VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator)、[Quantum ESPRESSO Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Input%20Generator)、[CP2K Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CP2K%20Input%20Generator) |
| 結果の表示 | [VASP Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Result%20Analyzer)、[Quantum ESPRESSO Result Analyzer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Quantum%20ESPRESSO%20Result%20Analyzer) |

## 参考文献

1. H. J. Monkhorst, J. D. Pack, *Phys. Rev. B* **1976**, *13*, 5188–5192. [doi:10.1103/PhysRevB.13.5188](https://doi.org/10.1103/PhysRevB.13.5188)
2. P. E. Blöchl, *Phys. Rev. B* **1994**, *50*, 17953–17979. [doi:10.1103/PhysRevB.50.17953](https://doi.org/10.1103/PhysRevB.50.17953)
3. G. Kresse, J. Furthmüller, *Phys. Rev. B* **1996**, *54*, 11169–11186. [doi:10.1103/PhysRevB.54.11169](https://doi.org/10.1103/PhysRevB.54.11169)
4. J. P. Perdew, K. Burke, M. Ernzerhof, *Phys. Rev. Lett.* **1996**, *77*, 3865–3868. [doi:10.1103/PhysRevLett.77.3865](https://doi.org/10.1103/PhysRevLett.77.3865)
5. J. Heyd, G. E. Scuseria, M. Ernzerhof, *J. Chem. Phys.* **2003**, *118*, 8207–8215. [doi:10.1063/1.1564060](https://doi.org/10.1063/1.1564060)
6. S. L. Dudarev, G. A. Botton, S. Y. Savrasov, C. J. Humphreys, A. P. Sutton, *Phys. Rev. B* **1998**, *57*, 1505–1509. [doi:10.1103/PhysRevB.57.1505](https://doi.org/10.1103/PhysRevB.57.1505)
7. J. K. Nørskov, J. Rossmeisl, A. Logadottir, L. Lindqvist, J. R. Kitchin, T. Bligaard, H. Jónsson, *J. Phys. Chem. B* **2004**, *108*, 17886–17892. [doi:10.1021/jp047349j](https://doi.org/10.1021/jp047349j)
