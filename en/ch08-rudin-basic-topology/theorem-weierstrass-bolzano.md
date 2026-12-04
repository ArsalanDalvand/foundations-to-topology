---
uid: MK-YA1PVQ
kind: assertion
subtype: theorem
slug: theorem-weierstrass-bolzano
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۲ — قضیهٔ وایرشتراس بولزانو
title_en: 2.42 — Weierstrass-Bolzano Theorem (Theorem 2.42)
aliases:
  - Rudin Theorem 2.42
  - Bolzano-Weierstrass Theorem
  - Weierstrass Theorem
slogan_fa: هر زیرمجموعهٔ کراندار و نامتناهی از فضای اقلیدسی حداقل یک نقطهٔ حدی در فضای اقلیدسی دارد
slogan_en: Every bounded infinite subset of R^k has a limit point in R^k
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.42:p40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - theorem-k-cells-are-compact
  - infinite-subsets-of-compact-sets
tags:
  - weierstrass-bolzano
  - limit-points
  - compactness
  - euclidean-space
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
An infinite set trapped inside a bounded region of $\mathbb{R}^k$ cannot keep its points separated forever: they must pile up near at least one point of $\mathbb{R}^k$. Rudin Theorem 2.42 proves this in two lines by enclosing the set in a compact $k$-cell and invoking [[infinite-subsets-of-compact-sets]].
:::

---

## 1. Formal Statement (Rudin Theorem 2.42)

:::theorem[Weierstrass-Bolzano Theorem]{#statement}
Every :hyp[bounded]{#H1} :hyp[infinite subset $E$ of $\mathbb{R}^k$]{#H2} :goal[has a limit point in $\mathbb{R}^k$]{#G} (Rudin Theorem 2.42, p. 40).
:::

---

## 2. Sharpness of Hypotheses and Where the Limit Point Lives

* **The limit point need not lie in $E$:** Theorem 2.42 guarantees a limit point in the ambient space $\mathbb{R}^k$, not inside $E$ itself. For example, $E = \{1/n \mid n \in \mathbb{N}\} \subseteq \mathbb{R}$ is bounded and infinite, and its sole limit point $0$ lies outside $E$. If $E$ is also *closed*, then the limit point automatically belongs to $E$ (matching condition (c) of [[theorem-heine-borel]]).
* **Boundedness is essential:** The integers $\mathbb{Z} \subseteq \mathbb{R}$ form an infinite set with no limit point in $\mathbb{R}$.
* **Infiniteness is essential:** By the Corollary to Rudin Theorem 2.20 ([[neighborhoods-open-and-infinite-limit-points]]), every finite point set has no limit points.

---

## 3. Formal Proof (Rudin Theorem 2.42)

:::::proof[Verbatim Proof of Rudin Theorem 2.42]{foldable}

::::step[Step 1: Enclose E Inside a k-Cell]{uses="H1"}
Being bounded ($H1$), the set $E \subseteq \mathbb{R}^k$ is a subset of some $k$-cell $I \subseteq \mathbb{R}^k$.
::::

::::step[Step 2: Apply Compactness of k-Cells and Limit-Point Existence]{uses="H1,H2" cites="theorem-k-cells-are-compact,infinite-subsets-of-compact-sets" proves="G"}
By [[theorem-k-cells-are-compact]] (Rudin Theorem 2.40), $I$ is compact. Since $E$ is an infinite subset of the compact set $I$ ($H2$), [[infinite-subsets-of-compact-sets]] (Rudin Theorem 2.37) implies that $E$ has a limit point in $I \subseteq \mathbb{R}^k$, establishing ($G$). $\blacksquare$
::::

:::::
