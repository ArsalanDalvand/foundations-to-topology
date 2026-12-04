---
uid: MK-V7ZTP2
kind: assertion
subtype: theorem
slug: theorem-compact-sets-are-closed
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۳۴ — قضیهٔ بسته بودن مجموعه‌های فشرده
title_en: 2.34 — Theorem Compact Sets Are Closed (Theorem 2.34)
aliases:
  - Rudin Theorem 2.34
  - Compact Subsets Are Closed
slogan_fa: هر زیرمجموعهٔ فشرده از یک فضای متری لزوماً بسته است
slogan_en: Every compact subset of a metric space is closed.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.34:p37
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
tags:
  - compactness
  - closed-sets
  - metric-spaces
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Every compact subset of a metric space is automatically closed. Intuitively, compactness prevents a set from missing any of its boundary or limit points: any exterior point $p \notin K$ can be separated from each point of $K$ by disjoint neighborhoods, and a finite subcover allows those separations to be combined into a single neighborhood of $p$ disjoint from $K$.
:::

---

## 1. Formal Statement (Rudin Theorem 2.34)

:::theorem[Compact Subsets of Metric Spaces Are Closed]{#statement}
Let :hyp[$X$ be a metric space]{#H1} and let :hyp[$K \subseteq X$ be a compact subset of $X$]{#H2}. Then :goal[$K$ is closed in $X$]{#G} (Rudin Theorem 2.34, p. 37).
:::

---

## 2. Converse and Boundary of Validity

* **Status of the converse:** False in general. A closed subset of a metric space need not be compact.
* **Counterexamples:** Both $\mathbb{R}$ and $\mathbb{Z}$ are closed in $\mathbb{R}$, yet neither is compact because the open cover $\{(-n, n) \mid n \in \mathbb{N}\}$ has no finite subcover. Even closed and bounded subsets need not be compact in a general metric space (see [[pitfall-closed-bounded-not-compact]]).
* **Partial converses:** Inside $\mathbb{R}^k$, adding boundedness makes the converse true ([[theorem-heine-borel]]). Inside any compact set $K$, every closed subset is compact ([[closed-subsets-of-compact-sets]]).

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-compact-sets-are-closed]]
:::
