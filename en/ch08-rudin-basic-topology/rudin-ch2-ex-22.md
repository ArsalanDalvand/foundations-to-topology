---
uid: MK-J99MFM
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-22
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۲۲ رودین — جدایی‌پذیری فضای اقلیدسی R^k با استفاده از Q^k
title_en: Rudin Ex. 2.22 — Separability of Euclidean Space R^k via Rational Tuples Q^k
aliases: []
slogan_fa: اثبات شمارا بودن و چگال بودن مجموعهٔ نقطه‌های با مختصات گویا برای نشان دادن جدایی‌پذیری فضای R^k
slogan_en: Proving that R^k is separable by showing Q^k is both countable and dense in R^k
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Ex2.22:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
  - neighborhoods-limit-points-and-open-closed-sets
  - euclidean-space-inner-product-and-norm
rel_applies_theorem:
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-conjunction-and-biconditional-proofs
tags:
  - separable-space
  - dense-set
  - countability
  - euclidean-space
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.22 — Separability of $\mathbb{R}^k$]{#problem}
A metric space is called *separable* if it contains a countable dense subset. Show that $\mathbb{R}^k$ is separable.

*Hint:* Consider the set of points which have only rational coordinates.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Define $\mathbb{Q}^k = \{\mathbf{q} = (q_1, \dots, q_k) \in \mathbb{R}^k : q_1, \dots, q_k \in \mathbb{Q}\}$. You need to verify two independent properties of $\mathbb{Q}^k$: (1) it is countable, and (2) it is dense in $\mathbb{R}^k$ in the sense of [[neighborhoods-limit-points-and-open-closed-sets|Rudin Definition 2.18(j)]].
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Countability of $\mathbb{Q}^k$ follows directly from Rudin Theorem 2.13 and its Corollary ([[countable-union-and-countability-of-q]]). For density, given $\mathbf{x} = (x_1, \dots, x_k) \in \mathbb{R}^k$ and $r > 0$, apply the density of $\mathbb{Q}$ in $\mathbb{R}$ ([[archimedean-property-and-density-of-q|Rudin Theorem 1.20(b)]]) coordinatewise on intervals of width $r/k$ (or $r/\sqrt{k}$) so that $|\mathbf{x} - \mathbf{q}| < r$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Show $\mathbb{Q}^k$ is countable (countably infinite) by applying Rudin Theorem 2.13 to the countable set $\mathbb{Q}$.
2. Fix arbitrary $\mathbf{x} = (x_1, \dots, x_k) \in \mathbb{R}^k$ and $r > 0$; choose $q_i \in \mathbb{Q}$ with $x_i < q_i < x_i + r/k$ for each $i = 1, \dots, k$.
3. Bound the Euclidean distance $|\mathbf{x} - \mathbf{q}| = \bigl(\sum_{i=1}^k |x_i - q_i|^2\bigr)^{1/2} < \bigl(k \cdot (r/k)^2\bigr)^{1/2} \le r$ with $\mathbf{q} \neq \mathbf{x}$, showing every $\mathbf{x} \in \mathbb{R}^k$ is a limit point of $\mathbb{Q}^k$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
By scaling the coordinatewise tolerance to $r/k$ instead of $r$, the $k$ squared errors sum to at most $k \cdot (r/k)^2 = r^2/k \le r^2$. Thus the countable lattice $\mathbb{Q}^k$ approximates every point of $\mathbb{R}^k$ arbitrarily closely in Euclidean distance.
:::

:::::proof[Countability and Density of $\mathbb{Q}^k$ in $\mathbb{R}^k$]{#proof-ex22}

::::step[Step 1: $\mathbb{Q}^k$ Is Countable]{#step-1 cites="countable-union-and-countability-of-q,rudin-countability-bridge"}
Let

$$
\begin{aligned}
\mathbb{Q}^k = \{ \mathbf{q} &= (q_1, \dots, q_k) \in \mathbb{R}^k : \\
                             &q_i \in \mathbb{Q} \text{ for } i = 1, \dots, k \}
\end{aligned}
$$

be the set of all points in $\mathbb{R}^k$ whose coordinates are all rational. By [[countable-union-and-countability-of-q|Rudin Theorem 2.13 Corollary]], $\mathbb{Q}$ is countable (countably infinite). By Rudin Theorem 2.13 (proved by induction on $k$ via Theorem 2.12), the set of all $k$-tuples whose entries belong to a countable set $A$ is countable. Taking $A = \mathbb{Q}$ shows that $\mathbb{Q}^k$ is countable.
::::

::::step[Step 2: $\mathbb{Q}^k$ Is Dense in $\mathbb{R}^k$]{#step-2 cites="archimedean-property-and-density-of-q,neighborhoods-limit-points-and-open-closed-sets,euclidean-space-inner-product-and-norm"}
Recall from [[neighborhoods-limit-points-and-open-closed-sets|Rudin Definition 2.18(j)]] that $\mathbb{Q}^k$ is dense in $\mathbb{R}^k$ if every point $\mathbf{x} \in \mathbb{R}^k$ is a limit point of $\mathbb{Q}^k$ or a point of $\mathbb{Q}^k$ (or both).

Let $\mathbf{x} = (x_1, \dots, x_k) \in \mathbb{R}^k$ and let $r > 0$ be arbitrary. Because $k \ge 1$ is a positive integer, $r/k > 0$, so $x_i < x_i + \frac{r}{k}$ for each $i \in \{1, \dots, k\}$. By the density of $\mathbb{Q}$ in $\mathbb{R}$ ([[archimedean-property-and-density-of-q|Rudin Theorem 1.20(b)]]), for each $i \in \{1, \dots, k\}$ there exists a rational number $q_i \in \mathbb{Q}$ such that

$$
x_i < q_i < x_i + \frac{r}{k}.
$$

Define $\mathbf{q} = (q_1, \dots, q_k) \in \mathbb{Q}^k$. Then for every $i \in \{1, \dots, k\}$ we have $0 < q_i - x_i < r/k$, so $\mathbf{q} \neq \mathbf{x}$ and $|x_i - q_i|^2 < r^2 / k^2$. Summing over $i = 1, \dots, k$ yields

$$
\begin{aligned}
|\mathbf{x} - \mathbf{q}|^2 &= \sum_{i=1}^k |x_i - q_i|^2 \\
                              &< \sum_{i=1}^k \frac{r^2}{k^2} = \frac{r^2}{k} \le r^2,
\end{aligned}
$$

because $k \ge 1$. Since $|\mathbf{x} - \mathbf{q}| \ge 0$ and $r > 0$, taking positive square roots gives

$$
d(\mathbf{x}, \mathbf{q}) = |\mathbf{x} - \mathbf{q}| < r.
$$

Thus every neighborhood $N_r(\mathbf{x})$ contains a point $\mathbf{q} \in \mathbb{Q}^k$ with $\mathbf{q} \neq \mathbf{x}$. Hence every point $\mathbf{x} \in \mathbb{R}^k$ is a limit point of $\mathbb{Q}^k$, so in particular $\mathbb{Q}^k$ is dense in $\mathbb{R}^k$.

:::example[Concrete Numerical Check ($k = 2$, $r = 0.01$)]
Take $\mathbf{x} = (\pi/10,\, e) = (0.314\dots,\, 2.718\dots) \in \mathbb{R}^2$ and $r = 0.01$. Two-decimal rounding yields $\mathbf{q} = (0.31,\, 2.72) \in \mathbb{Q}^2$, with
$$
|\mathbf{x} - \mathbf{q}| \approx \sqrt{(0.00416)^2 + (-0.00172)^2} \approx 0.00450 < 0.01 = r.
$$
To satisfy the strict one-sided interval $(x_i, x_i + r/2)$ of Step 2 (with $r/2 = 0.005$), pick $\mathbf{q}' = (0.315,\, 2.72) \in \mathbb{Q}^2$; then $x_1 < 0.315 < x_1 + 0.005$ and $x_2 < 2.72 < x_2 + 0.005$, giving $|\mathbf{x} - \mathbf{q}'| < 0.005\sqrt{2} < 0.01 = r$.
:::
::::

::::step[Step 3: Conclusion]{#step-3 uses="step-1,step-2"}
Since $\mathbb{Q}^k \subseteq \mathbb{R}^k$ is both countable and dense in $\mathbb{R}^k$, the Euclidean space $\mathbb{R}^k$ is separable.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Forgetting the dimension factor $k$ (or $\sqrt{k}$) in the coordinate bound:** Picking $|x_i - q_i| < r$ in each coordinate only guarantees $|\mathbf{x} - \mathbf{q}| < \sqrt{k}\,r$, which exceeds $r$ when $k \ge 2$. Scaling the tolerance to $r/k$ (or $r/\sqrt{k}$) ensures $|\mathbf{x} - \mathbf{q}| < r$.

2. **Checking only $q \in N_r(x)$ without addressing limit point vs. membership:** Choosing $(x_i, x_i + r/k)$ guarantees $q_i \neq x_i$, so $\mathbf{q} \neq \mathbf{x}$ automatically. Hence every $\mathbf{x} \in \mathbb{R}^k$ is strictly a limit point of $\mathbb{Q}^k$.

3. **Conflating "dense" with "every point is isolated" or "uncountable":** $\mathbb{Q}^k$ is countable yet dense in the uncountable space $\mathbb{R}^k$. Separability captures this approximation of a continuous space by a countable skeleton.
:::

:::remark[Big-Picture Insight & Connections]
The separability of $\mathbb{R}^k$ is the engine behind second-countability in Euclidean spaces. Combining this exercise with [[rudin-ch2-ex-23]] gives a countable base of rational-radius balls centered at $\mathbb{Q}^k$. That base in turn underpins the Lindelöf property, Rudin Exercises 2.27–2.29, and separable approximation arguments throughout analysis.
:::
