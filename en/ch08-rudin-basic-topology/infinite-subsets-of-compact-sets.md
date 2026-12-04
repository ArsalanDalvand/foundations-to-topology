---
uid: MK-SX0P00
kind: assertion
subtype: theorem
slug: infinite-subsets-of-compact-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۳۷ — وجود نقطهٔ حدی برای زیرمجموعه‌های نامتناهی در مجموعهٔ فشرده
title_en: 2.37 — Infinite Subsets of Compact Sets Have a Limit Point (Theorem 2.37)
aliases:
  - Rudin Theorem 2.37
  - Limit Point Compactness
slogan_fa: هر زیرمجموعهٔ نامتناهی از یک مجموعهٔ فشرده حداقل یک نقطهٔ حدی درون همان مجموعهٔ فشرده دارد
slogan_en: Every infinite subset of a compact set has at least one limit point in that compact set.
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
  - rudin-pma-3e#Sec2.37:p38
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
tags:
  - compactness
  - limit-points
  - infinite-sets
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
An infinite subset packed inside a compact set cannot spread its points out without accumulating somewhere inside the set. Rudin Theorem 2.37 proves that every infinite subset of a compact set $K$ has at least one limit point in $K$, forming a key link toward the Heine–Borel and Weierstrass theorems.
:::

---

## 1. Formal Statement (Rudin Theorem 2.37)

:::theorem[Infinite Subsets of Compact Sets Have a Limit Point]{#statement}
If :hyp[$K$ is a compact subset of a metric space $X$]{#H1} and :hyp[$E \subseteq K$ is an infinite subset of $K$]{#H2}, then :goal[$E$ has a limit point in $K$]{#G} (Rudin Theorem 2.37, p. 38).
:::

---

## 2. Converse and Necessity of Hypotheses

* **Status of the converse:** In any metric space, the converse holds (compactness is equivalent to every infinite subset having a limit point in $K$; Rudin proves this equivalence in $\mathbb{R}^k$ in [[theorem-heine-borel]] and notes the general metric-space case in his remark on p. 40).
* **Why compactness is essential:** In $\mathbb{R}$, the infinite set $\mathbb{N}$ has no limit point at all, and the infinite subset $E = \{1/n \mid n \in \mathbb{N}\}$ of $(0, 1)$ has limit point $0 \notin (0, 1)$.
* **Why infinitude is essential:** Every finite point set has no limit points (Corollary to Theorem 2.20, [[neighborhoods-open-and-infinite-limit-points]]).

---

## 3. Formal Proof (Rudin Theorem 2.37)

:::::proof[Verbatim Proof of Rudin Theorem 2.37]{foldable}

::::step[Step 1: Assume No Point of K Is a Limit Point of E]{uses="H1,H2" cites="neighborhoods-limit-points-and-open-closed-sets"}
Assume for contradiction that no point of $K$ is a limit point of $E$.

By Definition 2.18(b) ([[neighborhoods-limit-points-and-open-closed-sets]]), each $q \in K$ has a neighborhood $V_q$ which contains no point of $E$ distinct from $q$. Thus each $V_q$ contains at most one point of $E$ (namely, $q$, if $q \in E$).
::::

::::step[Step 2: Show No Finite Subcollection Can Cover E]{uses="H2"}
Consider any finite subcollection $V_{q_1}, \dots, V_{q_n}$ of $\{V_q \mid q \in K\}$. Since each $V_{q_i}$ contains at most one point of $E$, their union $V_{q_1} \cup \dots \cup V_{q_n}$ contains at most $n$ points of $E$.

Because $E$ is infinite ($H2$), it is clear that no finite subcollection of $\{V_q\}$ can cover $E$.
::::

::::step[Step 3: Derive a Contradiction with Compactness of K]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points" proves="G"}
Since $E \subseteq K$, no finite subcollection of $\{V_q\}$ can cover $K$ either.

On the other hand, each $V_q$ is open by Theorem 2.19 ([[neighborhoods-open-and-infinite-limit-points]]) and $q \in V_q$ for every $q \in K$, so $\{V_q \mid q \in K\}$ is an open cover of $K$. Having no finite subcover contradicts the compactness of $K$ ($H1$). Therefore $E$ has a limit point in $K$, establishing ($G$). $\blacksquare$
::::

:::::

:::tip[Exercises Solvable Up to This Point]
At this stage (`Sec 2.31–2.37` compactness foundations), Exercises 12–16 are ready to solve—especially compactness in $\mathbb{Q}$ (`2.16`): [[rudin-ch2-ex-12]], [[rudin-ch2-ex-13]], [[rudin-ch2-ex-14]], [[rudin-ch2-ex-15]], and [[rudin-ch2-ex-16]].
:::
