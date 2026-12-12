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
  - cummings-real-analysis#Sec5.4:p147-148
  - su-real-analysis-lectures#Lec12
  - alcock-think-analysis#Sec2.10:p27-30
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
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
Every compact subset of a metric space is automatically closed. Compactness blocks a set from leaving behind any limit point outside itself: every outsider $p \notin K$ gets separated from each $q \in K$ by disjoint open balls, and a finite subcover merges those separations into a single buffer ball around $p$ inside $K^c$.
:::

**In plain terms:** A compact set cannot have an "exposed missing edge" like $(0, 1)$ does at $0$ and $1$. Pick any point $p$ outside $K$: compactness lets you build one open bubble around $p$ that avoids all of $K$, proving $K^c$ is open and $K$ is closed.:sidenote[Combined with [[intrinsic-nature-of-compactness]], this means a compact set $K$ is closed in *every* metric space $X$ that contains it!]

---

## 1. Formal Statement (Rudin Theorem 2.34)

:::theorem[Compact Subsets of Metric Spaces Are Closed]{#statement}
Let :hyp[$X$ be a metric space]{#H1} and let :hyp[$K \subseteq X$ be a compact subset of $X$]{#H2}. Then :goal[$K$ is closed in $X$]{#G} (Rudin Theorem 2.34, p. 37).
:::

**Immediate application (Francis Su, Lecture 12):** Theorem 2.34 gives a one-line proof that $(0, 1)$ is not compact in $\mathbb{R}$: $(0, 1)$ is not closed (it misses limit points $0$ and $1$), so by contraposition it cannot be compact!

---

## 2. Converse Check (Alcock §2.10) and Hypothesis Stress Test

Lara Alcock (§2.10) warns against confusing a one-way implication ($\implies$) with a biconditional ($\iff$). Theorem 2.34 proves $\text{compact} \implies \text{closed}$, **not** the converse:

* **Converse status ($\text{closed} \not\Rightarrow \text{compact}$):** False in general. Both $\mathbb{R}$ and $[0, \infty)$ are closed in $\mathbb{R}$, yet neither is compact because $\{(-n, n) \mid n \in \mathbb{N}\}$ has no finite subcover.
* **Even closed + bounded is not enough:** An infinite discrete metric space $\mathbb{N}$ (with $d(m, n) = 1$ for $m \neq n$) is closed in itself and bounded ($\operatorname{diam} = 1$), yet not compact because $\{\{n\} \mid n \in \mathbb{N}\}$ has no finite subcover (see [[pitfall-closed-bounded-not-compact]]).
* **Valid partial converses:** Inside $\mathbb{R}^k$, adding boundedness makes the converse true ([[theorem-heine-borel]]). Inside any compact set $K$, every closed subset is compact ([[closed-subsets-of-compact-sets]]).:sidenote[Notice the logical difference: Theorem 2.34 says "compact implies closed," while Theorem 2.35 says "closed *inside compact* implies compact"—they are not converses!]

| Hypothesis | What Fails If Dropped | Concrete Counterexample / Witness |
| :--- | :--- | :--- |
| $K$ is compact | Set can miss limit points outside itself | $K = (0, 1)$ in $\mathbb{R}$ is bounded, yet not closed ($0$ is an outside limit point) |
| $X$ is a metric (Hausdorff) space | Compact sets need not be closed | $X = \{a, b\}$ with topology $\{\emptyset, X\}$: $\{a\}$ is finite hence compact, yet $\{b\}$ is not open |
| Closedness of $K$ in $X$ (converse test) | Closedness alone fails to give compactness | $\mathbb{R}$, $\mathbb{Z}$, or infinite discrete $\mathbb{N}$ are closed yet not compact |

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-compact-sets-are-closed]]
:::

:::tip[30-Second Takeaway]
In any metric space, **compact $\implies$ closed** because compactness compresses infinitely many point-to-point separations into one open ball around any exterior point $p \notin K$. The converse fails ($\mathbb{R}$ and infinite discrete spaces are closed yet not compact), and Hausdorff separation from the metric is essential.
:::
