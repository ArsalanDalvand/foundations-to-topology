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
  - silvia-companion-1999#Sec3.3.6:p114-115
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T10:45:00Z'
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
A perfect set is closed and has no isolated points ([[neighborhoods-limit-points-and-open-closed-sets]]). Rudin Theorem 2.43 proves that this purely topological condition forces uncountability in $\mathbb{R}^k$. No countable list can exhaust a nonempty perfect set, because nested compact neighborhoods can dodge every listed point one by one.
:::

**In plain terms:** If a nonempty subset of $\mathbb{R}^k$ traps all its limit points and lets no point stand alone, it must be uncountable. Every nondegenerate closed interval $[a, b]$ meets this test, so $\mathbb{R}$ is uncountable without touching decimal digits.:sidenote[Silvia (§3.3.6, p. 114) notes that any nonempty perfect set in ANY metric space is infinite by Theorem 2.20, whereas upgrading infinite to uncountable uses Heine–Borel in Euclidean space.]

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
Since $a < b$, the interval $[a, b] \subseteq \mathbb{R}^1$ is nonempty and closed. For any $x \in [a, b]$ and any $r > 0$, the neighborhood $(x - r, x + r)$ meets $[a, b]$ away from $x$. Specifically, take $x + \min(r, b - x)/2$ when $x < b$, or $b - \min(r, b - a)/2$ when $x = b$.

Thus every point of $[a, b]$ is a limit point of $[a, b]$, so $[a, b]$ is perfect. By Theorem 2.43, $[a, b]$ is uncountable, and since $[a, b] \subseteq \mathbb{R}$, $\mathbb{R}$ is also uncountable. $\blacksquare$
:::

---

## 2. Converse Check and Hypothesis Stress Test

* **Converse status (False):** An uncountable closed subset of $\mathbb{R}^k$ need not be perfect. For example, $E = [0, 1] \cup \{2\}$ is uncountable and closed in $\mathbb{R}^1$, yet it fails to be perfect because $2$ is an isolated point. Likewise, $(0, 1)$ is uncountable and has no isolated points, yet fails to be perfect because it is not closed.:sidenote[Notice the symmetry: removing closedness leaves $(0, 1)$ uncountable but non-perfect, while attaching a single isolated point $\{2\}$ keeps $[0, 1] \cup \{2\}$ closed and uncountable yet breaks perfection.]

| Hypothesis Tested | What Breaks If Dropped | Concrete Counterexample |
| :--- | :--- | :--- |
| Nonemptiness ($H1$: $P \neq \emptyset$) | Empty set is vacuously perfect yet finite | $P = \emptyset$ is closed, has no isolated points, and is countable |
| Closedness ($H2$: $P' \subseteq P$) | No isolated points alone allows countability | $P = \mathbb{Q} \subseteq \mathbb{R}^1$ has $P' = \mathbb{R}^1 \supseteq \mathbb{Q}$ yet is countable |
| No isolated points ($H2$: $P \subseteq P'$) | Closedness alone allows countability | $P = \mathbb{Z} \subseteq \mathbb{R}^1$ is closed yet countable (every point is isolated) |
| Ambient space $\mathbb{R}^k$ (completeness) | Compactness of $\overline{V}_n$ can fail elsewhere | In $X = \mathbb{Q}$, $P = \mathbb{Q}$ is nonempty, closed, has no isolated points, yet is countable |

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-uncountability-of-perfect-sets]]
:::

:::tip[30-Second Takeaway]
In $\mathbb{R}^k$, "closed plus no isolated points" forces uncountability: nested compact neighborhoods can dodge each point of any putative enumeration one by one. An uncountable closed set like $[0, 1] \cup \{2\}$ still need not be perfect, and $\mathbb{Q}$ shows why completeness of the ambient space matters.
:::
