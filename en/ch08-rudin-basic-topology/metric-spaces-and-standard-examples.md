---
uid: MK-AS59GX
kind: concept
subtype: structure
slug: metric-spaces-and-standard-examples
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۱۵–۲.۱۷ — فضای متری و مثال‌های استاندارد
title_en: 2.15–2.17 — Metric Spaces and Standard Examples
aliases: []
slogan_fa: تعریف تابع فاصله، اصول نامنفی بودن، تقارن و نامساوی مثلثی همراه با متریک‌های اقلیدسی، گسسته و lp
slogan_en: Definition of metric space axioms with Euclidean, discrete, and lp metric examples
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.15-2.17:p30-31
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - rudin-countability-bridge
  - euclidean-space-inner-product-and-norm
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - metric-space
  - distance-function
  - euclidean-metric
  - k-cell
  - convex-set
  - rudin
  - stage1-english
---

:::abstract[Motivation and Mental Picture]
Real analysis needs a unified notion of closeness that works on the real line $\mathbb{R}$, in $\mathbb{R}^k$, on subsets such as $\mathbb{Q}$, and even on spaces of functions. A metric space strips distance down to three axioms—positivity, symmetry, and the triangle inequality—which suffice to define balls, limits, open sets, and compactness in complete generality.
:::

---

## 1. Formal Definitions (Rudin 2.15–2.17)

:::definition[Metric Space and Distance Function]{#definition}
(Rudin 2.15, p. 30.) A set $X$, whose elements we shall call **points**, is said to be a :cloze[metric space]{hint="set equipped with a distance function"} if with any two points $p$ and $q$ of $X$ there is associated a real number $d(p, q)$, called the **distance** from $p$ to $q$, such that:

1. **(a) Positivity:** $d(p, q) > 0$ if $p \neq q$; $d(p, p) = 0$;
2. **(b) Symmetry:** $d(p, q) = d(q, p)$;
3. **(c) Triangle inequality:** $d(p, q) \le d(p, r) + d(r, q)$, for any $r \in X$.

Any function with these three properties is called a **distance function**, or a **metric**.
:::

:::definition[Segments, Intervals, k-Cells, Balls, and Convex Sets]{#euclidean-building-blocks}
(Rudin 2.17, p. 31.) In $\mathbb{R}$ and $\mathbb{R}^k$:

* The **segment** $(a, b)$ is the set of all real numbers $x$ such that $a < x < b$.
* The **interval** $[a, b]$ is the set of all real numbers $x$ such that $a \le x \le b$.
* The **half-open intervals** $[a, b)$ and $(a, b]$ consist of all $x \in \mathbb{R}$ with $a \le x < b$ and $a < x \le b$, respectively.
* If $a_i < b_i$ for $i = 1, \dots, k$, the set of all points $\mathbf{x} = (x_1, \dots, x_k) \in \mathbb{R}^k$ with $a_i \le x_i \le b_i$ ($1 \le i \le k$) is called a **$k$-cell** (a $1$-cell is an interval; a $2$-cell is a rectangle).
* If $\mathbf{x} \in \mathbb{R}^k$ and $r > 0$, the **open ball** (or **closed ball**) $B$ with center $\mathbf{x}$ and radius $r$ is the set of all $\mathbf{y} \in \mathbb{R}^k$ such that $|\mathbf{y} - \mathbf{x}| < r$ (or $|\mathbf{y} - \mathbf{x}| \le r$).
* A set $E \subseteq \mathbb{R}^k$ is **convex** if whenever $\mathbf{x} \in E$, $\mathbf{y} \in E$, and $0 < \lambda < 1$,
$$
\lambda \mathbf{x} + (1 - \lambda)\mathbf{y} \in E.
$$
:::

:::remark[Bergman Note on Endpoints]{foldable}
*Supplementary clarification (Bergman, Errata to p. 31):* For segments $(a, b)$ one assumes $a < b$ so that segments are nonempty, whereas for closed intervals $[a, b]$ allowing $a \le b$ accommodates degenerate single-point intervals $[a, a] = \{a\}$.
:::

---

## 2. Rudin Standard Examples and Convexity of Balls (Rudin 2.16–2.17)

1. **Euclidean spaces $\mathbb{R}^k$ (Rudin 2.16, Eq. 19):** The distance in $\mathbb{R}^k$ is defined by
$$
d(\mathbf{x}, \mathbf{y}) = |\mathbf{x} - \mathbf{y}| \qquad (\mathbf{x}, \mathbf{y} \in \mathbb{R}^k).
$$
By [[theorem-cauchy-schwarz-and-triangle-inequality]] (Rudin 1.37), this satisfies axioms (a)–(c) of Definition 2.15. In particular, $\mathbb{R}^1$ is the real line and $\mathbb{R}^2$ is the complex plane.
2. **Metric subspaces (Rudin 2.16):** Every subset $Y$ of a metric space $X$ is a metric space in its own right with the same distance function $d$, since axioms (a)–(c) on $X$ remain valid when restricted to $p, q, r \in Y$. Thus every subset of $\mathbb{R}^k$ (such as $\mathbb{Q} \subseteq \mathbb{R}$) is a metric space.
3. **Function spaces (Rudin 2.16):** Rudin notes $\mathcal{C}(K)$ and $\mathcal{L}^2(\mu)$ as later infinite-dimensional examples.

:::proof[Convexity of Open and Closed Balls in Euclidean Space]{foldable}
(Rudin 2.17, p. 31.) If $|\mathbf{y} - \mathbf{x}| < r$, $|\mathbf{z} - \mathbf{x}| < r$, and $0 < \lambda < 1$, then
$$
\begin{aligned}
|\lambda \mathbf{y} + (1 - \lambda)\mathbf{z} - \mathbf{x}|
&= |\lambda(\mathbf{y} - \mathbf{x}) + (1 - \lambda)(\mathbf{z} - \mathbf{x})| \\
&\le \lambda|\mathbf{y} - \mathbf{x}| + (1 - \lambda)|\mathbf{z} - \mathbf{x}| \\
&< \lambda r + (1 - \lambda)r = r.
\end{aligned}
$$
Replacing $<$ by $\le$ gives the same proof for closed balls. Similarly, $k$-cells are convex.
:::

---

## 3. Supplementary Zoo of Metrics (Pugh Ch. 2 / Standard Companion Examples)

*Supplementary examples (beyond Rudin 2.16) illustrating how differently metrics can behave:*

| Space and Metric | Formula for $d(p, q)$ | Geometric Character |
| :--- | :--- | :--- |
| Taxicab metric on $\mathbb{R}^k$ | $d_1(\mathbf{x}, \mathbf{y}) = \sum_{i=1}^k \lvert x_i - y_i \rvert$ | Unit ball in $\mathbb{R}^2$ is a tilted diamond |
| Supremum metric on $\mathbb{R}^k$ | $d_\infty(\mathbf{x}, \mathbf{y}) = \max_{1 \le i \le k} \lvert x_i - y_i \rvert$ | Unit ball in $\mathbb{R}^2$ is an axis-aligned square |
| Discrete metric on any set $X$ | $d(p, q) = 0$ if $p = q$, and $1$ if $p \neq q$ | Every pair of distinct points is distance $1$ apart |
| Rational subspace $\mathbb{Q} \subseteq \mathbb{R}$ | $d(p, q) = \lvert p - q \rvert$ | Inherits Euclidean distance; lacks completeness |
| Continuous functions $C([0, 1])$ | $d_\infty(f, g) = \sup_{t \in [0, 1]} \lvert f(t) - g(t) \rvert$ | Measures maximum vertical gap between graphs |

Explore the geometry of $d_1$, $d_2$, and $d_\infty$ interactively in [[lp-unit-balls-visual-lab]].

---

## 4. Quick Litmus Test and Non-Examples

1. Does $d(p, q) = 0$ hold **only** when $p = q$ (not merely $d(p, p) = 0$)?
2. Is $d(p, q) = d(q, p)$ symmetric in both arguments?
3. Does the triangle inequality $d(p, q) \le d(p, r) + d(r, q)$ hold for every intermediate point $r$?

* **Non-example (triangle inequality failure):** On $\mathbb{R}$, $D(x, y) = (x - y)^2$ satisfies (a) and (b), yet $D(0, 2) = 4 > 1 + 1 = D(0, 1) + D(1, 2)$.
* **Non-example (positivity failure):** On $\mathbb{R}^2$, $D((x_1, x_2), (y_1, y_2)) = |x_1 - y_1|$ satisfies (b) and (c), yet $D((0, 0), (0, 1)) = 0$ for distinct points.

:::question[Learner-Generated Example]
Construct a function $D \colon \mathbb{R} \times \mathbb{R} \to \mathbb{R}$ that satisfies positivity (a) and the triangle inequality (c) for all $x, y, z \in \mathbb{R}$, yet violates symmetry (b).
:::

:::tip[Exercises Solvable Up to This Point]
With the metric space axioms and discrete/function-space examples in place, try Rudin Exercises 10–11 right away: [[rudin-ch2-ex-10]] and [[rudin-ch2-ex-11]].
:::
