---
uid: MK-ZVVAG4
kind: assertion
subtype: theorem
slug: theorem-heine-borel
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۱ — قضیهٔ هاینه بورل در فضای اقلیدسی
title_en: 2.41 — Heine-Borel Theorem (Theorem 2.41)
aliases:
  - Rudin Theorem 2.41
  - Heine-Borel Theorem
slogan_fa: در فضای اقلیدسی، بسته و کراندار بودن، فشردگی و خاصیت نقطهٔ حدی برای زیرمجموعه‌های نامتناهی هم‌ارزند
slogan_en: In R^k, closed and bounded, compact, and limit-point compactness are equivalent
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
  - rudin-pma-3e#Sec2.41:p40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - theorem-k-cells-are-compact
  - theorem-compact-sets-are-closed
  - infinite-subsets-of-compact-sets
tags:
  - heine-borel
  - compactness
  - closed-and-bounded
  - limit-point-compactness
  - euclidean-space
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Verifying compactness directly from open covers is rarely practical. Rudin Theorem 2.41 (the Heine–Borel theorem) gives a complete geometric characterization inside Euclidean space $\mathbb{R}^k$: a subset $E \subseteq \mathbb{R}^k$ is compact if and only if it is closed and bounded, and equivalently if and only if every infinite subset of $E$ has a limit point in $E$.
:::

---

## 1. Formal Statement (Rudin Theorem 2.41)

:::theorem[Heine-Borel Characterization of Compactness in Euclidean Space]{#statement}
Suppose :hyp[$E$ is a subset of Euclidean space $\mathbb{R}^k$]{#H1}. Then :goal[if $E$ has one of the following three properties, it has the other two]{#G}:

* (a) $E$ is closed and bounded.
* (b) $E$ is compact.
* (c) Every infinite subset of $E$ has a limit point in $E$.

(Rudin Theorem 2.41, p. 40; the equivalence of (a) and (b) is known as the Heine–Borel theorem.)
:::

---

## 2. Scope and Behavior in General Metric Spaces

:::remark[Rudin Remark on General Metric Spaces]{foldable}
Immediately following Theorem 2.41 (p. 40), Rudin observes that properties (b) and (c) remain equivalent in *any* metric space, whereas property (a) does **not**, in general, imply (b) and (c).
:::

* **What still holds in every metric space:** Compactness (b) always implies closedness (by [[theorem-compact-sets-are-closed]]) and boundedness (covering $K$ by balls $N_1(p)$ for $p \in K$ yields a finite subcover), and (b) implies (c) by [[infinite-subsets-of-compact-sets]].
* **Where Euclidean structure is indispensable:** The implication $(a) \implies (b)$ relies on enclosing $E$ in a compact $k$-cell ([[theorem-k-cells-are-compact]]). See [[pitfall-closed-bounded-not-compact]] for concrete counterexamples where closed and bounded fails to imply compact in non-Euclidean metric spaces.

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-heine-borel]]
:::
