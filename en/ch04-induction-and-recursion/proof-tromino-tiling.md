---
uid: MK-C6AXRS
kind: proof
subtype: rigorous
slug: proof-tromino-tiling
status: canonical
schema_version: 2.0.0
lang: en
title_fa: برهان کاشی‌کاری با ترومینو
title_en: Proof of the Tromino Tiling Theorem
aliases: []
slogan_fa: اثبات سازنده کاشی‌کاری با ترومینو با تقسیم به چهار ربع و استقرا
slogan_en: Constructive inductive proof of tromino tiling via quadrant subdivision
msc_primary: '05B45'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
verification_tier: L0_schema
proof_methods:
- induction
is_constructive: true
sources:
- velleman-3e#Sec6.2:p285-288
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_proves:
- theorem-tromino-tiling
rel_uses_technique:
- principle-of-mathematical-induction
tags:
- mathematical-induction
- tromino-tiling
- constructive-proof
- divide-and-conquer
- stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Constructive mathematical induction ([[principle-of-mathematical-induction]]).
* **Three-line roadmap:** Tile the $2 \times 2$ base grid with one L-shaped tile $\leftarrow$ split a $2^{n+1} \times 2^{n+1}$ grid into four $2^n \times 2^n$ subgrids $\leftarrow$ place one central tile covering one square in each of the three intact subgrids, then apply the inductive hypothesis to all four subgrids.
* **Motivation:** Because $2^{n+1} = 2 \cdot 2^n$, bisecting both dimensions reduces one large problem to four half-sized subproblems (Velleman §6.2, pp. 285–287).
:::

---

## 1. Givens–Goal Scratch Work (Velleman pp. 285–286)

The key obstacle in the induction step is that the removed square lies in only *one* of the four $2^n \times 2^n$ subgrids, leaving the other three subgrids intact:

::::split{ratio="50:50"}
:::pane[Givens for Induction Step]
* $n \in \mathbb{N}$ (positive integer)
* Any $2^n \times 2^n$ grid with one square removed can be covered with L-shaped tiles
* A $2^{n+1} \times 2^{n+1}$ grid with one square removed
:::

:::pane[Goal for Induction Step]
* Cover the $2^{n+1} \times 2^{n+1}$ grid (minus its removed square) with L-shaped tiles
:::
::::

Placing a single L-shaped tile at the center of the $2^{n+1} \times 2^{n+1}$ grid removes one corner square from each of the three intact subgrids simultaneously, making the inductive hypothesis apply to all four quadrants.

---

## 2. Interactive Formal Proof

:::::proof[Constructive Inductive Proof]

::::step[Step 1: Verify the Base Case for a 2 by 2 Grid]{uses="H1" cites="principle-of-mathematical-induction"}
We use [[principle-of-mathematical-induction]] on the positive integer $n \in \mathbb{N}$ ($H1$). Suppose $n = 1$. Then the grid is a $2 \times 2$ square grid with one square removed, which leaves three squares in an L-shape and can clearly be covered with one L-shaped tile.

:::warrant[Why does induction begin at n = 1 here?]
By hypothesis $H1$, $n \in \mathbb{N} = \{1, 2, 3, \dots\}$ is a positive integer, so $n = 1$ is the smallest grid size covered by the theorem.
:::
::::

::::step[Step 2: Subdivide the Grid into Four Half-Sized Subgrids]{uses="H1" cites="strategy-proving-universal-goals"}
For the induction step, let $n \in \mathbb{N}$ be an arbitrary positive integer ($H1$), and suppose that any $2^n \times 2^n$ grid with one square removed can be covered with L-shaped tiles. Now consider a $2^{n+1} \times 2^{n+1}$ grid with one square removed.

Cut the grid in half both vertically and horizontally, splitting it into four $2^n \times 2^n$ subgrids. The one removed square lies in one of these four subgrids, so by the inductive hypothesis the rest of that subgrid can be covered with L-shaped tiles.

:::warrant[Why can the inductive hypothesis not be applied immediately to the other three subgrids?]
The inductive hypothesis applies only to a $2^n \times 2^n$ grid with one square removed, whereas the other three subgrids initially have all $2^{2n}$ squares uncovered.
:::
::::

::::step[Step 3: Place One Central Tile and Tile All Four Subgrids]{uses="H1" cites="principle-of-mathematical-induction" proves="G"}
To cover the remaining three subgrids, place one L-shaped tile at the center of the $2^{n+1} \times 2^{n+1}$ grid so that it covers one square from each of those three subgrids (Velleman Fig. 6.5, p. 287).

The remaining uncovered area now consists of four $2^n \times 2^n$ subgrids, each missing exactly one square. Applying the inductive hypothesis to each subgrid covers the entire grid with L-shaped tiles. By [[principle-of-mathematical-induction]], the claim holds for every positive integer $n \in \mathbb{N}$ ($H1$). $\blacksquare$

:::warrant[Why must the inductive hypothesis allow ANY square to be removed?]
In the three subgrids touched by the central tile, a corner square is covered, but in the fourth subgrid the original removed square can occupy any position. Quantifying over arbitrary removed squares makes the induction step go through.
:::
::::

::::step[Distractor: Restrict the Inductive Hypothesis to Corner Squares Only]{distractor reason="Assuming only that grids missing a corner square can be tiled fails in the induction step whenever the removed square lies in the interior of one quadrant."}
Assume by induction that every $2^n \times 2^n$ grid with a corner square removed can be tiled, and apply this directly to all four quadrants of the $2^{n+1} \times 2^{n+1}$ grid.
::::

:::::

---

## 3. Recursive Tiling Algorithm on an 8 by 8 Grid (Velleman Figs. 6.6–6.9, pp. 287–288)

This proof immediately defines a recursive procedure for tiling any concrete grid (see also [[recursive-definitions-and-summations]] and [[tromino-tiling-visual-lab]]):

1. **First split ($8 \times 8 \to$ four $4 \times 4$ subgrids):** Bisect the $8 \times 8$ grid (Velleman Fig. 6.6) and place $1$ central tile covering one corner square of each $4 \times 4$ subgrid that does not contain the removed square (Fig. 6.7).
2. **Second split ($4 \times 4 \to$ four $2 \times 2$ subgrids):** Apply the exact same rule to each of the four $4 \times 4$ subgrids, placing $1$ central tile in each (Fig. 6.8).
3. **Base tiling ($2 \times 2$):** Each of the resulting sixteen $2 \times 2$ subgrids has one square already removed or covered and takes $1$ final L-shaped tile (Fig. 6.9), using $1 + 4 + 16 = 21$ tiles in total.

---

* **Nature of proof:** Constructive (the inductive step directly yields a recursive divide-and-conquer algorithm for placing every L-shaped tile).
