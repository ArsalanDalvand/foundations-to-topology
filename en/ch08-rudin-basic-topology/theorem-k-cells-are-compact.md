---
uid: MK-P3KJCS
kind: assertion
subtype: theorem
slug: theorem-k-cells-are-compact
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۰ — قضیهٔ فشرده بودن هر k-سلول در فضای اقلیدسی
title_en: 2.40 — Every k-Cell Is Compact (Theorem 2.40)
aliases:
  - Rudin Theorem 2.40
  - Compactness of k-Cells
slogan_fa: هر k-سلول بسته در فضای اقلیدسی یک مجموعهٔ فشرده است
slogan_en: Every closed k-cell in R^k is compact
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.40:p39-40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - open-covers-and-compact-sets
  - nested-intervals-and-k-cells
tags:
  - k-cells
  - compactness
  - heine-borel
  - euclidean-space
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Every finite set is trivially compact ([[open-covers-and-compact-sets]]), yet proving that a single infinite subset of $\mathbb{R}^k$ is compact requires a real completeness argument. Rudin Theorem 2.40 delivers that breakthrough: every closed $k$-cell $I = \prod_{j=1}^{k} [a_j, b_j]$ is compact, directly unlocking [[theorem-heine-borel]] and [[theorem-weierstrass-bolzano]].
:::

---

## 1. Formal Statement (Rudin Theorem 2.40)

:::theorem[Every k-Cell Is Compact]{#statement}
Let :hyp[$k$ be a positive integer and let $I \subseteq \mathbb{R}^k$ be a $k$-cell consisting of all points $\mathbf{x} = (x_1, \dots, x_k)$ such that $a_j \le x_j \le b_j$ ($1 \le j \le k$)]{#H1}. Then :goal[$I$ is compact]{#G} (Rudin Theorem 2.40, p. 39).
:::

---

## 2. Converse and Boundary Conditions

* **Status of the converse:** False. A compact subset of $\mathbb{R}^k$ need not be a $k$-cell (examples include finite sets, closed Euclidean balls, and the Cantor set). However, by [[theorem-heine-borel]], every compact subset of $\mathbb{R}^k$ is a closed subset of some $k$-cell.
* **Why closedness of the cell is essential:** An open $k$-cell $\prod_{j=1}^{k} (a_j, b_j)$ with $a_j < b_j$ is not closed in $\mathbb{R}^k$, and therefore cannot be compact by [[theorem-compact-sets-are-closed]] (Rudin Theorem 2.34).
* **Role in the theory:** Because every bounded subset of $\mathbb{R}^k$ can be enclosed in a sufficiently large $k$-cell, Theorem 2.40 converts closed-and-bounded sets into closed subsets of a compact set, immediately powering [[theorem-heine-borel]].

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-k-cells-are-compact]]
:::
