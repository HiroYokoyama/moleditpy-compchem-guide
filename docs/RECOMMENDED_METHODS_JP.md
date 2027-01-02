# 目的別のおすすめ手法

[English](RECOMMENDED_METHODS.md) ・ [トップ](../index_JP.html)

目的ごとに、最初に選ぶ計算手法をまとめます。分子の DFT は、Bursch らの総説 [1] をもとにしています。スペクトルと励起状態は、このサイトで計算して実測や高精度の値と比べた結果も使っています。

## 目次

- [1. 表の見方](#1-表の見方)
- [2. 分子：構造とエネルギー](#2-分子構造とエネルギー)
- [3. 分子：スペクトルと励起状態](#3-分子スペクトルと励起状態)
- [4. 金属錯体](#4-金属錯体)
- [5. 結晶と表面](#5-結晶と表面)
- [6. 分子動力学](#6-分子動力学)
- [7. 避けたい組み合わせ](#7-避けたい組み合わせ)
- [8. ORCA の入力](#8-orca-の入力)
- [参考文献](#参考文献)

## 1. 表の見方

- 標準：精度と計算時間の釣り合いがよく、最初に試すもの
- 軽い方法：大きい系や、候補が多いとき
- 精度を上げる：結論が小さなエネルギー差で決まるとき、標準の結果を確かめるとき

「A//B」は、B で最適化した構造を使い、A でエネルギーを計算することを表します。比べる分子は、すべて同じ方法で計算します。

表の手法は出発点です。似た系の実験値や高精度の計算値があれば、先にそれを再現できるか確かめます。

## 2. 分子：構造とエネルギー

電子配置が 1 つで足りる、閉殻の有機分子を想定しています。

| 目的 | 標準 | 軽い方法 | 精度を上げる |
| :--- | :--- | :--- | :--- |
| 構造、振動数 | r²SCAN-3c [2] | B97-3c [3]、GFN2-xTB [4] | PBE0-D4/def2-TZVP |
| [配座](MOLECULE_JP.md#2-配座) | CREST [5] で探し、r²SCAN-3c で最適化して並べ直す | CREST と GFN2-xTB だけ | *ω*B97X-D4/def2-TZVPP//r²SCAN-3c |
| 反応エネルギー | *ω*B97X-D4/def2-TZVPP//r²SCAN-3c | r²SCAN-3c | *ω*B97M-V/def2-QZVPP、DLPNO-CCSD(T)/CBS |
| [反応障壁](REACTION_DETAILS_JP.md) | *ω*B97X-D4/def2-TZVPP//r²SCAN-3c（または //PBEh-3c） | PBEh-3c（遷移状態の候補を作るまで） | *ω*B97M-V/def2-QZVPP、DLPNO-CCSD(T)/CBS |
| [分子間の相互作用エネルギー](INTERMOLECULAR_JP.md#3-相互作用エネルギーと会合エネルギー) | *ω*B97X-D4/def2-TZVPP//r²SCAN-3c | r²SCAN-3c | *ω*B97M-V/def2-QZVPP、DLPNO-CCSD(T)/CBS |
| 溶液中の自由エネルギー | 上のエネルギーに、振動の補正（quasi-RRHO）と SMD [6] を加える | r²SCAN-3c と SMD | 溶媒分子を数個加える、AIMD |
| p*K*<sub>a</sub>、酸化還元電位 | 溶液中の自由エネルギー。似た化合物の実測値を基準にする | | 溶媒分子を数個加える |
| 結合の切断、ジラジカル | [CASSCF と NEVPT2](WAVEFUNCTION_JP.md#7-多参照法) | 非制限の DFT で目安をつける | 活性空間を広げる |

- エネルギーには、トリプルゼータ以上の基底関数を使う。陰イオンや分子間相互作用では ma-def2-TZVPP や def2-TZVPPD のように diffuse 関数を加える
- 分散力補正（D3、D4、VV10）は必ず付ける。*ω*B97X-D4 と r²SCAN-3c は D4 を、*ω*B97M-V は VV10 をすでに含むので、さらに加えない
- *ω*B97X-D4 が使えないときは、ORCA では *ω*B97X-D3、Gaussian 16 では *ω*B97X-D（`wB97XD`）を使う。反応エネルギーには PW6B95-D4（Gaussian 16 では PW6B95-D3）も候補になる。VV10 は構造最適化や振動計算で重いため、*ω*B97M-V や *ω*B97X-V は一点計算だけに使う
- DLPNO-CCSD(T) は、大きい分子では NormalPNO とトリプルゼータでも使える。非共有結合や配座、金属錯体で精度を詰めるときは、TightPNO と基底関数極限（CBS）への外挿（または F12 法）を使う
- イオンの溶媒和エネルギーは誤差が大きい。電荷の数が変わらない反応に組み直すと、誤差の一部が打ち消し合う

## 3. 分子：スペクトルと励起状態

| 目的 | 標準 | 精度を上げる | 注意する点 |
| :--- | :--- | :--- | :--- |
| [赤外、ラマン](SPECTRA_DETAILS_JP.md#2-赤外スペクトル) | r²SCAN-3c、B97-3c、B3LYP-D3(BJ)/def2-TZVP | VPT2（小さい分子） | スケーリング係数を掛ける。ラマン強度には diffuse 関数を加える |
| [¹H、¹³C NMR](SPECTRA_DETAILS_JP.md#4-nmr-の化学シフト) | PBE0/pcSseg-2、CPCM | 配座の平均 | 直線で補正する。塩素、臭素、ヨウ素の付いた炭素は大きくずれる |
| [スピン結合](SPECTRA_DETAILS_JP.md#5-スピン結合) | PBE0/pcJ-2 | 配座の平均 | |
| [EPR](SPECTRA_DETAILS_JP.md#6-epr) | B3LYP/EPR-III（H、B〜F）。それ以外の元素には pcH-2 や短縮を外した def2-TZVP | 振動の平均 | def2-SVP では ¹³C の値が大きく外れる |
| [XPS](SPECTRA_DETAILS_JP.md#8-xps) | ΔSCF の PBE0/def2-TZVP（短縮を外す） | 相対論効果を含める | 同じ試料の中での差を比べる |
| [吸収波長](EXCITED_DETAILS_JP.md#11-方法による違い) | *ω*B97X-D3 か CAM-B3LYP の TD-DFT/def2-TZVP、CPCM | ADC(2)、EOM-CCSD | 似た色素の実測値で、汎関数を選ぶ |
| [電荷移動励起](EXCITED_DETAILS_JP.md#4-原子価状態リュードベリ状態電荷移動状態) | *ω*B97X-D3 か CAM-B3LYP の TD-DFT | ADC(2)、EOM-CCSD | GGA では低く出すぎる |
| 状態の交差、2 電子励起 | CASSCF と NEVPT2 | 活性空間を広げる | TD-DFT では扱えない |

中小分子、振動子強度、電荷移動状態では、ma-def2-TZVP や def2-TZVPD のように diffuse 関数を加えます（大きい色素の可視吸収では def2-TZVP でも実用的です）。リュードベリ状態や陰イオンでは、def2-TZVPD や aug-cc-pVTZ を使います。Gaussian 16 で *ω*B97X-D3 が使えないときは、*ω*B97X-D（`wB97XD`）か CAM-B3LYP を使います。

## 4. 金属錯体

スピン状態と酸化還元電位の計算例は、[金属錯体の計算](METAL_COMPLEXES_JP.md)にあります。

| 目的 | 標準 | 確かめ方 |
| :--- | :--- | :--- |
| 構造 | r²SCAN-3c | PBE0-D4/def2-TZVP と比べる |
| 反応エネルギー（閉殻） | PBE0-D4/def2-TZVPP | r²SCAN-D4 と比べる。精度を詰めるときは def2-QZVPP |
| スピン状態の順序 | HF 交換の割合が違う汎関数を 2 つ以上使う | DLPNO-CCSD(T)、CASSCF と NEVPT2 |

閉殻の金属錯体の反応 41 個では、平均絶対誤差は PBE0-D4 が 2.3 kcal/mol、r²SCAN-D4 が 3.3 kcal/mol です [7]。遷移金属に適した HF 交換の割合は、有機分子の半分ほどです [1]。M06-2X のように割合が大きい汎関数は使いません。長距離補正の汎関数も、慎重に使います。

スピン多重度は、可能なものをすべて計算し、⟨*S*²⟩ が期待値から外れていないか確かめます。第 5 周期以降の元素には、def2 系の基底関数と有効内殻ポテンシャルを使います。

## 5. 結晶と表面

| 目的 | 標準 | 精度を上げる | 注意する点 |
| :--- | :--- | :--- | :--- |
| 格子定数 | PBEsol [8] | ほかの汎関数、実測値と比べる | PBE は少し大きく出ることが多い |
| 層状物質、分子結晶 | PBE-D3(BJ) | vdW-DF、多体の分散力 | 分散力がないと層が離れる |
| [バンド構造](INPUT_PERIODIC_JP.md#6-バンド構造) | PBE | HSE06、*GW* | 形は PBE でもわかる。ギャップは小さく出る |
| バンドギャップ | HSE06、mBJ | *GW* | 重い元素では、スピン軌道相互作用を入れる |
| 遷移金属酸化物、磁性 | PBE+*U*、スピン分極 | HSE06 | 磁気秩序をいくつか試す。*U* の出典を示す |
| [表面、吸着](PERIODIC_SYSTEMS_JP.md#7-表面) | PBE-D3(BJ) のスラブモデル | RPBE-D3(BJ)、BEEF-vdW などほかの汎関数と比べる | 層の数、真空、双極子補正。金属表面の化学吸着では過結合になりやすい |
| [フォノン](PERIODIC_DETAILS_JP.md#7-フォノン) | PBEsol または PBE、線形応答 | | 力をよく収束させてから計算する |

472 種類の固体のバンドギャップでは、平均絶対誤差は PBE が 1.1 eV、mBJ と HSE06 が 0.5 eV です [9]。mBJ はポテンシャルだけの近似なので、エネルギーや構造の最適化には使えません。

擬ポテンシャルは、推奨のカットオフが付いた SSSP [10] などから選びます。カットオフと *k* 点は、求めたい量そのものが変わらなくなるまで増やします。

## 6. 分子動力学

| 対象 | 標準 | 注意する点 |
| :--- | :--- | :--- |
| [タンパク質](BIOMOLECULES_JP.md)と水 | ff19SB と OPC [11] | ff14SB には TIP3P を使う |
| 有機分子、薬の分子 | GAFF2 または OpenFF | 電荷は、力場が指定する方法で決める |
| 核酸、脂質 | AMBER の OL21 または OL15（DNA）、OL3（RNA）、Lipid21 | 組み合わせは [AMBER の推奨](https://ambermd.org/AmberModels.php)に従う |
| 液体の水 | TIP4P/2005 | TIP3P は拡散が速すぎる |
| [結合の自由エネルギー](MOLECULAR_DYNAMICS_JP.md#7-自由エネルギーとまれな現象) | アルケミカル自由エネルギー計算（FEP）と MBAR | 独立な計算を 3 回以上行い、ばらつきを見る |
| 反応、電荷の移動 | [AIMD](AIMD_JP.md)（GGA と D3） | 時間は数十 ps まで。障壁のある反応では拡張サンプリングと併用する。GGA は障壁を低く見積もる |
| 酵素の反応 | [QM/MM](QMMM_JP.md) | QM 領域を広げて、結果が変わらないか確かめる |
| DFT に近い精度で長い時間 | [機械学習ポテンシャル](ML_POTENTIALS_JP.md) | 対象の系の DFT の値と比べてから使う |

力場、水のモデル、イオンのパラメータは、一緒に調整された組み合わせを使います。別の力場のものを混ぜません。表のタンパク質、核酸、脂質は AMBER の組み合わせです。CHARMM を使うときの組み合わせは、[生体分子のページ](BIOMOLECULES_JP.md#4-力場と水)にあります。

## 7. 避けたい組み合わせ

| 避けたいもの | 理由 | 代わり |
| :--- | :--- | :--- |
| 分散力補正のない B3LYP/6-31G\* | よく使われてきたが、現代の複合法より遅く精度も低い（分散力がなく基底関数も小さい）。誤差の偶然の打ち消しで合うように見えることがあり、総説でも非推奨とされている [1] | r²SCAN-3c |
| ダブルゼータのエネルギー | 基底関数の誤差が大きい | トリプルゼータ以上、または複合法 |
| GGA、meta-GGA での反応障壁 | 自己相互作用誤差で低く出る | *ω*B97X-D4、*ω*B97X-D3 |
| 遷移金属に M06-2X | HF 交換が多すぎる | PBE0-D4、r²SCAN-D4 |
| ダブルゼータの CCSD(T) | DFT より悪くなることがある | DLPNO-CCSD(T)/CBS |
| GGA の TD-DFT で電荷移動、リュードベリ状態 | 励起エネルギーが低く出すぎる | *ω*B97X-D3、CAM-B3LYP |
| 複合法の基底関数を変える、D3 や D4 を加える | 補正の調整が崩れる | 名前だけを指定する |
| 柔らかい分子を 1 つの配座だけで計算する | 最も安定な構造とは限らない | 配座探索 |
| 方法の違う全エネルギーの差をとる | 意味のある値にならない | 全部を同じ方法で計算する |

## 8. ORCA の入力

1 行目に書くキーワードの例です。溶媒は水（NMR のみクロロホルム）にしてあります。

| 目的 | キーワード |
| :--- | :--- |
| 構造、振動数 | `! r2SCAN-3c TightOpt Freq SMD(water)` |
| 反応エネルギー、障壁 | `! wB97X-D4 def2-TZVPP TightSCF SMD(water)` |
| 遷移状態 | `! PBEh-3c OptTS Freq` |
| 高精度のエネルギー | `! DLPNO-CCSD(T) Extrapolate(3/4,cc) AutoAux TightPNO TightSCF` |
| 吸収波長 | `! wB97X-D3 def2-TZVP TightSCF CPCM(water)` |
| NMR のシフト | `! PBE0 pcSseg-2 AutoAux TightSCF NMR CPCM(chloroform)` |
| 金属錯体の反応 | `! PBE0 D4 def2-TZVPP TightSCF` |

`Extrapolate(3/4,cc)` は、cc-pVTZ と cc-pVQZ から基底関数極限へ外挿します。`OptTS` には初期ヘシアンを計算する `%geom Calc_Hess true end` を、TD-DFT には `%tddft nroots 10 tda false end` も書きます。

入力の全体と結果の見方は、[ORCA、Gaussian、xTB の使い方](INPUT_MOLECULE_JP.md)にあります。結晶は [Quantum ESPRESSO と VASP の使い方](INPUT_PERIODIC_JP.md)、分子動力学は [GROMACS、LAMMPS、OpenMM の使い方](INPUT_MD_JP.md)を見てください。

## 参考文献

1. M. Bursch, J.-M. Mewes, A. Hansen, S. Grimme, *Angew. Chem. Int. Ed.* **2022**, *61*, e202205735. [doi:10.1002/anie.202205735](https://doi.org/10.1002/anie.202205735)
2. S. Grimme, A. Hansen, S. Ehlert, J.-M. Mewes, *J. Chem. Phys.* **2021**, *154*, 064103. [doi:10.1063/5.0040021](https://doi.org/10.1063/5.0040021)
3. J. G. Brandenburg, C. Bannwarth, A. Hansen, S. Grimme, *J. Chem. Phys.* **2018**, *148*, 064104. [doi:10.1063/1.5012601](https://doi.org/10.1063/1.5012601)
4. C. Bannwarth, S. Ehlert, S. Grimme, *J. Chem. Theory Comput.* **2019**, *15*, 1652–1671. [doi:10.1021/acs.jctc.8b01176](https://doi.org/10.1021/acs.jctc.8b01176)
5. P. Pracht, F. Bohle, S. Grimme, *Phys. Chem. Chem. Phys.* **2020**, *22*, 7169–7192. [doi:10.1039/C9CP06869D](https://doi.org/10.1039/C9CP06869D)
6. A. V. Marenich, C. J. Cramer, D. G. Truhlar, *J. Phys. Chem. B* **2009**, *113*, 6378–6396. [doi:10.1021/jp810292n](https://doi.org/10.1021/jp810292n)
7. S. Ehlert, U. Huniar, J. Ning, J. W. Furness, J. Sun, A. D. Kaplan, J. P. Perdew, J. G. Brandenburg, *J. Chem. Phys.* **2021**, *154*, 061101. [doi:10.1063/5.0041008](https://doi.org/10.1063/5.0041008)
8. J. P. Perdew, A. Ruzsinszky, G. I. Csonka, O. A. Vydrov, G. E. Scuseria, L. A. Constantin, X. Zhou, K. Burke, *Phys. Rev. Lett.* **2008**, *100*, 136406. [doi:10.1103/PhysRevLett.100.136406](https://doi.org/10.1103/PhysRevLett.100.136406)
9. P. Borlido, T. Aull, A. W. Huran, F. Tran, M. A. L. Marques, S. Botti, *J. Chem. Theory Comput.* **2019**, *15*, 5069–5079. [doi:10.1021/acs.jctc.9b00322](https://doi.org/10.1021/acs.jctc.9b00322)
10. G. Prandini, A. Marrazzo, I. E. Castelli, N. Mounet, N. Marzari, *npj Comput. Mater.* **2018**, *4*, 72. [doi:10.1038/s41524-018-0127-2](https://doi.org/10.1038/s41524-018-0127-2)
11. C. Tian, K. Kasavajhala, K. A. A. Belfon, L. Raguette, H. Huang, A. N. Migues, J. Bickel, Y. Wang, J. Pincay, Q. Wu, C. Simmerling, *J. Chem. Theory Comput.* **2020**, *16*, 528–552. [doi:10.1021/acs.jctc.9b00591](https://doi.org/10.1021/acs.jctc.9b00591)
