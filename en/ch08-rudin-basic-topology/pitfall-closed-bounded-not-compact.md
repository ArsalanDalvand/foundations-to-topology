---
uid: MK-ZPBSDM
kind: pitfall
subtype: misconception
slug: pitfall-closed-bounded-not-compact
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۱ — دام بسته و کراندار بودن بدون فشردگی در فضاهای متری عمومی
title_en: 2.41 — Pitfall Closed and Bounded Does Not Imply Compact in General Metric Spaces
aliases:
  - Heine-Borel Pitfall
  - Closed and Bounded Not Compact
slogan_fa: قضیهٔ هاینه بورل ویژهٔ فضای اقلیدسی است و در فضای گسستهٔ نامتناهی یا اعداد گویا برقرار نیست
slogan_en: Heine-Borel is specific to R^k and fails in infinite discrete spaces or the rationals
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: metacognitive
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.41:p40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - theorem-heine-borel
  - open-covers-and-compact-sets
  - metric-spaces-and-standard-examples
tags:
  - heine-borel
  - compactness
  - counterexamples
  - metric-spaces
  - pitfalls
  - rudin
  - stage1-english
---

:::pitfall[Treating Closed and Bounded as Equivalent to Compact Everywhere]{#pitfall}
* **Common misconception:** Memorizing "compact $\iff$ closed and bounded" from [[theorem-heine-borel]] and applying it inside arbitrary metric spaces $(X, d)$.
* **Root cause:** In [[theorem-heine-borel]] (Rudin Theorem 2.41), the implication "closed and bounded $\implies$ compact" depends critically on enclosing $E$ in a compact $k$-cell of $\mathbb{R}^k$ ([[theorem-k-cells-are-compact]]), which relies on both completeness of $\mathbb{R}$ and finite dimensionality.
* **Rudin's Remark (after Theorem 2.41, p. 40):** In any metric space, compactness still implies closed and bounded, and compactness remains equivalent to limit-point compactness; however, closed and bounded does **not** in general imply compact.
:::

---

## 1. Concrete Counterexamples (Supplementary: Olmsted, Pugh, Abbott)

The following two standard counterexamples (supplementary to Rudin's Remark after Theorem 2.41, drawn from Olmsted, Pugh, and Abbott) show two distinct ways "closed and bounded $\implies$ compact" breaks down outside $\mathbb{R}^k$.

### Counterexample A: Infinite Discrete Metric Space

Let $X$ be any infinite set equipped with the discrete metric $d(x, y) = 1$ for $x \neq y$ and $d(x, x) = 0$ ([[metric-spaces-and-standard-examples]]), and take $E = X$.

* **Closed:** Every metric space is closed in itself, so $X$ is closed in $X$.
* **Bounded:** For all $x, y \in X$, $d(x, y) \le 1$, so $X$ is bounded.
* **Not compact:** Each singleton $\{x\} = N_{1/2}(x)$ is open in $X$. Thus $\{\{x\} \mid x \in X\}$ is an open cover of $X$ with pairwise disjoint members, so no finite subcollection can cover the infinite set $X$.

### Counterexample B: A Closed Bounded Subset of the Rationals

Let $X = \mathbb{Q}$ with the usual Euclidean metric $d(p, q) = |p - q|$, and consider

$$
E = \{p \in \mathbb{Q} \mid 2 < p^2 < 3\}.
$$

* **Bounded:** Every $p \in E$ satisfies $|p| < 2$.
* **Closed in $\mathbb{Q}$:** Because $\pm\sqrt{2}$ and $\pm\sqrt{3}$ are irrational, $E = \{p \in \mathbb{Q} \mid 2 \le p^2 \le 3\}$. Its complement in $\mathbb{Q}$ is $\{p \in \mathbb{Q} \mid p^2 < 2\} \cup \{p \in \mathbb{Q} \mid p^2 > 3\}$, which is open in $\mathbb{Q}$, so $E$ is closed in $\mathbb{Q}$.
* **Not compact:** For each integer $n \ge 3$, the set $G_n = \{p \in \mathbb{Q} \mid 2 + 1/n < p^2 < 3 - 1/n\}$ is open in $\mathbb{Q}$, and $\{G_n\}_{n \ge 3}$ is an increasing open cover of $E$. By density of $\mathbb{Q}$ in $\mathbb{R}$ ([[archimedean-property-and-density-of-q]]), for any finite index $N$ there exist rationals $p \in E$ with $2 < p^2 < 2 + 1/N$, so $G_N$ never covers $E$.

| Metric Space $X$ | Subset $E$ | Closed in $X$? | Bounded? | Compact? | Why Compactness Fails |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Infinite discrete $(X, d)$ | $E = X$ | Yes | Yes ($d \le 1$) | No | Open cover $\{\{x\} \mid x \in X\}$ has no finite subcover |
| $(\mathbb{Q}, \lvert\cdot\rvert)$ | $\{p \in \mathbb{Q} \mid 2 < p^2 < 3\}$ | Yes | Yes ($\lvert p \rvert < 2$) | No | Missing irrational endpoints $\pm\sqrt{2}, \pm\sqrt{3}$ prevent finite subcovers |

---

## 2. Exam and Proof Prevention Checklist

1. **Check the ambient metric space first:** Only invoke "closed and bounded $\implies$ compact" when $E$ is a subset of $\mathbb{R}^k$ with the standard Euclidean metric ([[theorem-heine-borel]]).
2. **Remember which direction is universal:** In *every* metric space $(X, d)$, compact $\implies$ closed and bounded (via [[theorem-compact-sets-are-closed]] and a finite subcover of unit balls).
3. **Watch for missing limit points or infinite-dimensional geometry:** Incomplete spaces (like $\mathbb{Q}$) and spaces with non-Euclidean or infinite-dimensional metrics (like infinite discrete spaces or $\mathcal{L}^2$) routinely contain closed, bounded, non-compact sets.

---

## 3. Quick Verification Checks

:::quick-check[In an arbitrary metric space, is every closed and bounded subset necessarily compact?]{answer="false"}
False. Any infinite set with the discrete metric is closed and bounded (diameter $1$) yet fails to be compact because its open cover by singletons has no finite subcover.
:::

:::quick-check[In an arbitrary metric space, is every compact subset necessarily closed and bounded?]{answer="true"}
True. Every compact subset of a metric space is closed (Rudin Theorem 2.34) and bounded (extract a finite subcover from the open cover by balls of radius $1$ centered at each point).
:::
