---
uid: MK-6R68BG
kind: assertion
subtype: theorem
slug: theorem-uncountability-of-perfect-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۳ — قضیهٔ ناشمارا بودن مجموعه‌های کامل ناتهی در فضای اقلیدسی
title_en: 2.43 — Theorem Nonempty Perfect Sets in R^k Are Uncountable (Theorem 2.43)
aliases: []
slogan_fa: هر مجموعهٔ کامل ناتهی در فضای اقلیدسی ناشمارا است و در نتیجه هر بازهٔ ناتباهیده ناشمارا است
slogan_en: Every nonempty perfect set in R^k is uncountable, implying every interval [a, b] is uncountable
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
  - rudin-pma-3e#Sec2.43:p41
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - cantor-intersection-theorem-compact
  - theorem-heine-borel
tags:
  - perfect-sets
  - uncountability
  - compactness
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
A perfect set is closed and has no isolated points ([[neighborhoods-limit-points-and-open-closed-sets]]). Rudin Theorem 2.43 proves that this purely topological condition forces uncountability in $\mathbb{R}^k$: no countable list can exhaust a nonempty perfect set, because nested compact neighborhoods can dodge every listed point one by one.
:::

---

## 1. Formal Statement (Rudin Theorem 2.43)

:::theorem[Uncountability of Nonempty Perfect Sets in Euclidean Space]{#statement}
Let $P$ be a :hyp[nonempty]{#H1} :hyp[perfect set in $\mathbb{R}^k$]{#H2}. Then :goal[$P$ is uncountable]{#G} (Rudin Theorem 2.43, p. 41).
:::

As an immediate consequence, Rudin deduces the uncountability of every nondegenerate closed interval and of the real line itself without invoking decimal or binary expansions:

:::corollary[Uncountability of Closed Intervals and the Real Line]{#cor-intervals-uncountable}
Every interval $[a, b]$ ($a < b$) is uncountable. In particular, the set of all real numbers $\mathbb{R}$ is uncountable (Rudin Corollary to Theorem 2.43, p. 41).
:::

:::proof[Proof of Corollary]{foldable}
Since $a < b$, the interval $[a, b] \subseteq \mathbb{R}^1$ is nonempty and closed. For any $x \in [a, b]$ and any $r > 0$, the open neighborhood $(x - r, x + r)$ meets $[a, b]$ at a point other than $x$ (for instance, $x + \min(r, b - x)/2$ if $x < b$, or $b - \min(r, b - a)/2$ if $x = b$).

Thus every point of $[a, b]$ is a limit point of $[a, b]$, so $[a, b]$ is perfect. By Theorem 2.43, $[a, b]$ is uncountable, and since $[a, b] \subseteq \mathbb{R}$, $\mathbb{R}$ is also uncountable. $\blacksquare$
:::

---

## 2. Converse and Boundary Conditions

* **Converse status:** False. An uncountable subset of $\mathbb{R}^k$ need not be perfect. For example, $(0, 1)$ is uncountable but not closed, and $[0, 1] \cup \{2\}$ is uncountable and closed but has an isolated point at $2$.
* **Necessity of nonemptiness ($H1$):** The empty set $\emptyset$ is vacuously closed and has no isolated points, so it is perfect, yet it is finite and therefore countable.
* **Necessity of being perfect ($H2$):** Neither condition alone suffices. The set $\mathbb{Q} \subseteq \mathbb{R}^1$ has no isolated points yet is countable because it is not closed; conversely, $\mathbb{Z} \subseteq \mathbb{R}^1$ is closed yet countable because every integer is isolated.

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-uncountability-of-perfect-sets]]
:::
