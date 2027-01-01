# 計算ツール

[English](CALCULATOR.md) ・ [トップ](../index_JP.html)

[よく使う計算式と定数](FORMULAS_JP.md)の式を、その場で計算できます。1e-3 のような書き方も使えます。入力した値は、どこにも送られません。

## 目次

- [1. 単位の換算](#1-単位の換算)
- [2. 平衡定数](#2-平衡定数)
- [3. 速度定数と半減期](#3-速度定数と半減期)
- [4. 選択性](#4-選択性)
- [5. 配座の存在比](#5-配座の存在比)
- [6. 1 原子のイオンとプロトン](#6-1-原子のイオンとプロトン)

## 1. 単位の換算

選んだ単位の値を、ほかの単位に換算します。nm は光の波長です。kcal/mol と kJ/mol は 1 mol あたり、ほかのエネルギーは 1 個あたりの値です。式は[こちら](FORMULAS_JP.md#単位の換算)。

<div id="calc-units"><p>JavaScript を有効にすると表示されます。</p></div>

## 2. 平衡定数

Δ*G*° と平衡定数 *K* を相互に変換します。式は[こちら](FORMULAS_JP.md#平衡定数)。

<div id="calc-equilibrium"><p>JavaScript を有効にすると表示されます。</p></div>

## 3. 速度定数と半減期

1 次反応の障壁、速度定数、半減期を相互に変換します（アイリングの式、*κ* = 1）。式は[こちら](FORMULAS_JP.md#速度定数と半減期)。

<div id="calc-rate"><p>JavaScript を有効にすると表示されます。</p></div>

## 4. 選択性

ΔΔ*G*<sup>‡</sup> = Δ*G*<sup>‡</sup><sub>B</sub> − Δ*G*<sup>‡</sup><sub>A</sub> から、生成物の比と鏡像体過剰率を求めます。式は[こちら](FORMULAS_JP.md#選択性)。

<div id="calc-selectivity"><p>JavaScript を有効にすると表示されます。</p></div>

## 5. 配座の存在比

各配座の自由エネルギーから、存在比と全体の自由エネルギーを求めます。鏡像の関係にある配座は、2 つとも入れます。式は[こちら](FORMULAS_JP.md#3-配座の平均)。

<div id="calc-conformers"><p>JavaScript を有効にすると表示されます。</p></div>

## 6. 1 原子のイオンとプロトン

並進による自由エネルギーです。初めに入っている値はプロトンで、*E* = 0 なので、そのまま *G* になります。式は[反応と遷移状態の詳しい説明](REACTION_DETAILS_JP.md#プロトンと-1-原子のイオン)にあります。

<div id="calc-atom"><p>JavaScript を有効にすると表示されます。</p></div>

<script src="{{ '/assets/js/calculator.js' | relative_url }}"></script>
