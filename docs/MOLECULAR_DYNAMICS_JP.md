# 分子動力学と統計力学

[English](MOLECULAR_DYNAMICS.md) ・ [トップ](../index_JP.html)

原子の動きを追って、温度のある状態の性質を求める方法です。古典 MD、AIMD、MLIP-MD に共通する理論と、設定の考え方を説明します。

## 目次

- [1. 運動方程式を解く](#1-運動方程式を解く)
- [2. 古典力場](#2-古典力場)
- [3. 周期境界と長距離力](#3-周期境界と長距離力)
- [4. なぜ平均が物性になるか](#4-なぜ平均が物性になるか)
- [5. 計算の手順](#5-計算の手順)
- [6. 何が求まるか](#6-何が求まるか)
- [7. 自由エネルギーとまれな現象](#7-自由エネルギーとまれな現象)
- [8. AIMD](#8-aimd)
- [9. QM/MM](#9-qmmm)
- [10. MoleditPy のプラグイン](#10-moleditpy-のプラグイン)
- [参考文献](#参考文献)

## 1. 運動方程式を解く

原子核をニュートンの運動方程式に従う粒子として動かします。

$$
m_A \frac{d^2 \mathbf{R}_A}{dt^2} = \mathbf{F}_A = -\frac{\partial U}{\partial \mathbf{R}_A}
$$

力 ***F*** の出どころが力場なら古典 MD、DFT なら AIMD、機械学習ポテンシャルなら MLIP-MD です。時間は短い刻み Δ*t* で区切って進めます。標準的なのは、Verlet 法 [1] の一種である速度 Verlet 法です。

$$
\mathbf{R}(t+\Delta t) = \mathbf{R}(t) + \mathbf{v}(t)\,\Delta t + \frac{\mathbf{F}(t)}{2m}\,\Delta t^2
$$

$$
\mathbf{v}(t+\Delta t) = \mathbf{v}(t) + \frac{\mathbf{F}(t)+\mathbf{F}(t+\Delta t)}{2m}\,\Delta t
$$

この方法は時間を逆にたどれ、長く計算してもエネルギーがずれにくいのが長所です。

### 時間刻み

刻みは、最も速い振動の周期の 1/10 程度にします。O–H 伸縮（3600 cm⁻¹）の周期は約 9 fs です。

| 条件 | Δ*t* |
| :--- | :--- |
| 水素を含む結合が自由に振動する | 0.5〜1 fs |
| 水素を含む結合の長さを固定する（SHAKE、LINCS） | 2 fs |
| 粗視化模型（Martini など） | 20〜30 fs |

1 µs の計算には、2 fs 刻みで 5 億ステップが要ります。MD の時間が限られるのはこのためです。

## 2. 古典力場

力場はエネルギーを簡単な式の和で表します。代表的な形は次のとおりです。

$$
U = \sum_{\mathrm{bonds}} k_b (b-b_0)^2 + \sum_{\mathrm{angles}} k_\theta (\theta-\theta_0)^2 + \sum_{\mathrm{dihedrals}} \frac{V_n}{2}\left[1+\cos(n\varphi-\gamma)\right] + \sum_{i<j} \left[ 4\epsilon_{ij}\left(\frac{\sigma_{ij}^{12}}{r_{ij}^{12}} - \frac{\sigma_{ij}^6}{r_{ij}^6}\right) + \frac{q_i q_j}{4\pi\varepsilon_0 r_{ij}} \right]
$$

結合は調和ばねなので切れません。電荷は固定で、周りに応じた分極は平均としてだけ入っています。

| 対象 | 力場の例 |
| :--- | :--- |
| タンパク質 | AMBER ff14SB、CHARMM36m |
| 有機分子 | GAFF、OpenFF、OPLS-AA |
| 水 | TIP3P、TIP4P/2005、SPC/E |
| 反応を扱う | ReaxFF |

力場と水モデルは、組で作られています。違う系列の力場を混ぜると、相互作用の釣り合いが崩れます。

## 3. 周期境界と長距離力

小さい箱では、表面にいる分子の割合が大きくなりすぎます。箱を周りに無限に繰り返し、出ていった分子が反対側から入るようにすると、表面のない液体を表せます。

- 箱の一辺は、カットオフの 2 倍より長くする。短いと、分子が自分の写しと相互作用する
- ファンデルワールス力は 10〜12 Å で切る。切った先の寄与は平均として補正することが多いが、力場の指定に従う
- 静電力はゆっくり減るので切らない。粒子メッシュ Ewald 法（PME） [2] で、近くは直接、遠くは逆空間で計算する

![水の箱](../img/water_box.png)

図 1. イブプロフェン 1 分子を水 784 分子に入れた周期的な箱（2385 原子）。MD の出発点になります。MoleditPy の MD System Builder で作成し、Large System Viewer で描画。

## 4. なぜ平均が物性になるか

温度 *T* で平衡にある系では、構造 ***R*** が現れる確率はボルツマン分布に従います。

$$
P(\mathbf{R}) \propto e^{-U(\mathbf{R})/k_{\mathrm{B}}T}, \qquad \langle A \rangle = \frac{\int A(\mathbf{R})\,e^{-U(\mathbf{R})/k_{\mathrm{B}}T}\,d\mathbf{R}}{\int e^{-U(\mathbf{R})/k_{\mathrm{B}}T}\,d\mathbf{R}}
$$

実験で測るのはこの平均 ⟨*A*⟩ です。MD が十分に長く、すべての重要な構造を通るなら、時間平均がこれに一致します（エルゴード仮説）。通らなければ、平均はその範囲だけのものになります。

### アンサンブル

| 名前 | 一定にするもの | 用途 |
| :--- | :--- | :--- |
| NVE | 粒子数、体積、エネルギー | 動的な性質、計算の検証 |
| NVT | 粒子数、体積、温度 | 密度が決まった系 |
| NPT | 粒子数、圧力、温度 | 実験と同じ条件、密度を求める |

温度を保つには熱浴を使います。Nosé–Hoover 法 [3, 4] と速度スケーリング法 [5] は正しい分布を与えます。Berendsen 法は、ゆらぎが小さくなりすぎるので平衡化だけに使います。

### モンテカルロ法

原子をでたらめに動かし、次の確率で受け入れます [6]。

$$
P_{\mathrm{acc}} = \min\left(1,\; e^{-\Delta U/k_{\mathrm{B}}T}\right)
$$

力が要らず、分子の出し入れのような現実にはない動きも使えます。時間の情報はありません。

## 5. 計算の手順

1. 箱に分子を詰める。タンパク質なら溶媒とイオンを加える
2. エネルギーを最小化し、原子の重なりを除く
3. NVT で目的の温度まで上げる
4. NPT で密度が落ち着くまで待つ
5. 本計算を行い、一定間隔で構造を保存する
6. 解析する。4 までの部分は平均に入れない

### 統計誤差

続いた構造はよく似ているので、保存した数がそのまま独立なデータの数にはなりません。相関時間を *τ*、長さを *t* とすると、平均の誤差は次の程度です。

$$
\mathrm{SE} \approx \sigma \sqrt{\frac{2\tau}{t}}
$$

誤差を半分にするには、4 倍の長さが要ります。初期配置を変えた計算を 3 本以上行うと、サンプリングの不足に気づけます。

## 6. 何が求まるか

| 量 | 求め方 |
| :--- | :--- |
| 動径分布関数 *g*(*r*) | ある距離に分子がいる確率を、均一な場合と比べる |
| 拡散係数 *D* | 平均二乗変位の傾き |
| 粘度、熱伝導率 | 圧力や熱流の時間相関（Green–Kubo） |
| 赤外スペクトル | 双極子の時間相関のフーリエ変換 |
| 自由エネルギー | 7 節の方法 |

拡散係数はアインシュタインの式で求めます。

$$
D = \lim_{t\to\infty} \frac{1}{6t} \left\langle |\mathbf{r}(t) - \mathbf{r}(0)|^2 \right\rangle
$$

箱が小さいと *D* は小さく出ます。立方体の箱では、一辺 *L* と粘度 *η* から補正できます [7]。

$$
D_\infty = D_{\mathrm{PBC}} + \frac{2.837\,k_{\mathrm{B}}T}{6\pi\eta L}
$$

## 7. 自由エネルギーとまれな現象

自由エネルギーは、1 つの構造の平均ではなく、分布全体で決まります。2 つの状態の差は、摂動の式で求められます [8]。

$$
\Delta G = -k_{\mathrm{B}}T \ln \left\langle e^{-(U_1-U_0)/k_{\mathrm{B}}T} \right\rangle_0
$$

2 つの状態の重なりが小さいと収束しないので、間に中間の状態を並べ、MBAR [9] などでまとめて解析します。

障壁を越える現象は、普通の MD では起こるまで待てません。障壁が 10 kcal/mol なら、室温で 1 回越えるのに µs の時間がかかります。

| 方法 | 考え方 |
| :--- | :--- |
| アンブレラサンプリング | 経路に沿ってばねで引きとめ、区間ごとに調べる |
| メタダイナミクス [10] | 通った場所に山を積み、外へ押し出す |
| レプリカ交換 | 違う温度の計算を並べ、構造を交換する |

最初の 2 つは、変化を表す座標（反応座標）を選ぶ必要があります。選び方が悪いと、自由エネルギーも正しくなりません。

## 8. AIMD

力を DFT で求める MD です。Car と Parrinello は、電子の軌道も仮想的な質量をもつ粒子として一緒に動かす方法を示しました [11]。現在は、毎ステップ SCF を解くボルン・オッペンハイマー MD もよく使われます。

- 長所：結合の組み替え、分極、電荷移動が自然に入る。力場がない系も扱える
- 短所：数百原子で数十 ps 程度に限られる。汎関数の誤差がそのまま残る

どの MD でも、原子核は古典的に動きます。水素のゼロ点振動やトンネル効果を入れるには、経路積分 MD を使います。

## 9. QM/MM

酵素反応のように、反応する部分が小さく周りが大きい系では、反応部分を量子化学、周りを力場で扱います [12]。

$$
E = E_{\mathrm{QM}} + E_{\mathrm{MM}} + E_{\mathrm{QM/MM}}
$$

最後の項が両者の相互作用です。境界で共有結合を切る場合は、水素などでふさぎます。結果は QM 領域の大きさに依存するので、広げて確かめます。

## 10. MoleditPy のプラグイン

| 目的 | プラグイン |
| :--- | :--- |
| 力場 | [Force Field Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Force%20Field%20Builder) |
| 系の作成 | [MD System Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20System%20Builder)、[Bilayer Builder](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Bilayer%20Builder%20%28Packmol-GUI%20for%20MoleditPy%29) |
| 入力の作成 | [GROMACS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=GROMACS%20Input%20Generator)、[LAMMPS Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=LAMMPS%20Input%20Generator)、[OpenMM Script Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=OpenMM%20Script%20Generator) |
| 表示 | [MD Trajectory Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=MD%20Trajectory%20Viewer)、[Large System Viewer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Large%20System%20Viewer) |
| 解析 | [Trajectory Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Trajectory%20Analysis)、[Membrane Analysis](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=Membrane%20Analysis) |
| AIMD | [CP2K Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=CP2K%20Input%20Generator)、[VASP Input Generator](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/?n=VASP%20Input%20Generator) |

## 参考文献

1. L. Verlet, *Phys. Rev.* **1967**, *159*, 98–103. [doi:10.1103/PhysRev.159.98](https://doi.org/10.1103/PhysRev.159.98)
2. T. Darden, D. York, L. Pedersen, *J. Chem. Phys.* **1993**, *98*, 10089–10092. [doi:10.1063/1.464397](https://doi.org/10.1063/1.464397)
3. S. Nosé, *J. Chem. Phys.* **1984**, *81*, 511–519. [doi:10.1063/1.447334](https://doi.org/10.1063/1.447334)
4. W. G. Hoover, *Phys. Rev. A* **1985**, *31*, 1695–1697. [doi:10.1103/PhysRevA.31.1695](https://doi.org/10.1103/PhysRevA.31.1695)
5. G. Bussi, D. Donadio, M. Parrinello, *J. Chem. Phys.* **2007**, *126*, 014101. [doi:10.1063/1.2408420](https://doi.org/10.1063/1.2408420)
6. N. Metropolis, A. W. Rosenbluth, M. N. Rosenbluth, A. H. Teller, E. Teller, *J. Chem. Phys.* **1953**, *21*, 1087–1092. [doi:10.1063/1.1699114](https://doi.org/10.1063/1.1699114)
7. I.-C. Yeh, G. Hummer, *J. Phys. Chem. B* **2004**, *108*, 15873–15879. [doi:10.1021/jp0477147](https://doi.org/10.1021/jp0477147)
8. R. W. Zwanzig, *J. Chem. Phys.* **1954**, *22*, 1420–1426. [doi:10.1063/1.1740409](https://doi.org/10.1063/1.1740409)
9. M. R. Shirts, J. D. Chodera, *J. Chem. Phys.* **2008**, *129*, 124105. [doi:10.1063/1.2978177](https://doi.org/10.1063/1.2978177)
10. A. Laio, M. Parrinello, *Proc. Natl. Acad. Sci. USA* **2002**, *99*, 12562–12566. [doi:10.1073/pnas.202427399](https://doi.org/10.1073/pnas.202427399)
11. R. Car, M. Parrinello, *Phys. Rev. Lett.* **1985**, *55*, 2471–2474. [doi:10.1103/PhysRevLett.55.2471](https://doi.org/10.1103/PhysRevLett.55.2471)
12. A. Warshel, M. Levitt, *J. Mol. Biol.* **1976**, *103*, 227–249. [doi:10.1016/0022-2836(76)90311-9](https://doi.org/10.1016/0022-2836%2876%2990311-9)
