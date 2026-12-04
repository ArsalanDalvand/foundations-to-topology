---
uid: MK-3V7NMZ
kind: assertion
subtype: theorem
slug: theorem-tromino-tiling
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قضیه کاشی‌کاری با ترومینو
title_en: Tromino Tiling Theorem
aliases: []
slogan_fa: هر جدول مربع به ابعاد توان دو با یک خانه حذف‌شده با ترومینو کاشی‌کاری می‌شود
slogan_en: Every 2^n x 2^n grid with one square removed can be tiled by L-trominoes
msc_primary: '05B45'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
- velleman-3e#Sec6.2:p285-287
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
- principle-of-mathematical-induction
tags:
- mathematical-induction
- tromino-tiling
- combinatorics
- stage1-english
---

:::abstract[Core Message and Intuition]
This geometric-combinatorial theorem from Velleman §6.2 (Example 6.2.4, pp. 285–287) shows that [[principle-of-mathematical-induction]] extends far beyond algebraic formulas. Removing any single unit square from a $2^n \times 2^n$ grid leaves a region that can always be tiled without overlap by three-square L-shaped tiles (trominoes).
:::

---

## 1. Formal Statement

:::theorem[Tromino Tiling Theorem]{#statement}
Suppose :hyp[$n \in \mathbb{N}$ is a positive integer]{#H1}. Then :goal[any $2^n \times 2^n$ square grid with one square removed can be covered with L-shaped tiles]{#G} (Velleman §6.2, Example 6.2.4, pp. 285–287).
:::

---

## 2. Tile Count, Domain Convention, and Visual Exploration

* **Necessary divisibility check:** Each L-shaped tile covers $3$ unit squares. Removing one square from a $2^n \times 2^n$ grid leaves $2^{2n} - 1 = 4^n - 1$ squares, which is always divisible by $3$, requiring $(4^n - 1)/3$ tiles ($1$ tile for $n = 1$, $5$ tiles for $n = 2$, and $21$ tiles for $n = 3$).
* **Domain convention (positive-integers convention):** Here $\mathbb{N} = \{1, 2, 3, \dots\}$ matches Velleman's exact condition "any positive integer $n$", placing the base case at $n = 1$ (a $2 \times 2$ grid).
* **Interactive geometry:** To explore quadrant subdivision and the central tile placement interactively before reading the proof, open [[tromino-tiling-visual-lab]].

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-tromino-tiling]]
:::
