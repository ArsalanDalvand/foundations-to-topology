---
uid: MK-Z6XVAH
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-24
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۲۴ رودین — جدایی‌پذیری فضای متری با خاصیت وجود نقطهٔ حدی برای هر زیرمجموعهٔ نامتناهی
title_en: Rudin Ex. 2.24 — Limit-Point Compactness Implies Separability in Metric Spaces
aliases: []
slogan_fa: اثبات جدایی‌پذیری هر فضای متری که هر زیرمجموعهٔ نامتناهی آن نقطهٔ حدی دارد، با پوشش متناهی گوی‌های ۱/n
slogan_en: Proving that a metric space in which every infinite subset has a limit point is separable via finite 1/n-nets
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.24:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - metric-spaces-and-standard-examples
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_applies_theorem:
  - neighborhoods-open-and-infinite-limit-points
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-proving-existential-goals
tags:
  - separable-space
  - limit-point
  - compactness
  - metric-spaces
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.24 — Limit-Point Compact Metric Spaces Are Separable]{#problem}
Let $X$ be a metric space in which every infinite subset has a limit point. Prove that $X$ is separable.

*Hint:* Fix $\delta > 0$, and pick $x_1 \in X$. Having chosen $x_1, \dots, x_j \in X$, choose $x_{j+1} \in X$, if possible, so that $d(x_i, x_{j+1}) \ge \delta$ for $i = 1, \dots, j$. Show that this process must stop after a finite number of steps, and that $X$ can therefore be covered by finitely many neighborhoods of radius $\delta$. Take $\delta = 1/n$ ($n = 1, 2, 3, \dots$), and consider the centers of the corresponding neighborhoods.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Fix any $\delta > 0$ and build a greedy $\delta$-separated set $\{x_1, x_2, \dots\}$. At step $j+1$, pick $x_{j+1}$ at distance at least $\delta$ from all previously chosen points $x_1, \dots, x_j$, as long as such a point exists.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
If the greedy choice never terminated, $\{x_1, x_2, \dots\}$ would be an infinite subset of $X$ whose points are pairwise at distance $\ge \delta$. By hypothesis it would have a limit point $p \in X$, and then $N_{\delta/2}(p)$ would contain at least two distinct points $x_m, x_n$ ([[neighborhoods-open-and-infinite-limit-points|Rudin Theorem 2.20]]), violating the triangle inequality $d(x_m, x_n) \le d(x_m, p) + d(p, x_n) < \delta$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Prove by contradiction that for every $\delta > 0$, the greedy $\delta$-separated selection stops after finitely many points $x_1, \dots, x_m$.

2. Deduce from termination that $X = \bigcup_{i=1}^m N_\delta(x_i)$. (Any point $x$ outside all these balls would satisfy $d(x_i, x) \ge \delta$ for all $i$, so the process would continue.)

3. Apply this with $\delta = 1/n$ ($n \ge 1$) to get finite sets $F_n \subseteq X$ with $X = \bigcup_{p \in F_n} N_{1/n}(p)$, and prove $D = \bigcup_{n=1}^\infty F_n$ is countable and dense.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Any infinite $\delta$-separated set would force a limit point whose $\delta/2$-ball traps two distinct points closer than $\delta$. Thus greedy $\delta$-packing must halt in finitely many steps, yielding finite $1/n$-nets whose union is countable and dense.
:::

:::::proof[Separability of Limit-Point Compact Metric Spaces]{#proof-ex24}

::::step[Step 1: Greedy $\delta$-Separated Selection Terminates in Finitely Many Steps]{#step-1 cites="neighborhoods-open-and-infinite-limit-points,metric-spaces-and-standard-examples"}
If $X = \emptyset$, then $D = \emptyset$ is vacuously an at most countable dense subset; henceforth assume $X \neq \emptyset$.

Fix an arbitrary $\delta > 0$, and pick $x_1 \in X$. Recursively, having chosen $x_1, \dots, x_j \in X$, if there exists $x \in X$ such that

$$
d(x_i, x) \ge \delta \qquad (i = 1, \dots, j),
$$

choose one such point and set $x_{j+1} = x$; otherwise stop.

We prove by contradiction that this process must stop after a finite number of steps. Suppose the process continues indefinitely, producing an infinite sequence $x_1, x_2, x_3, \dots$ in $X$ satisfying $d(x_i, x_j) \ge \delta$ whenever $i < j$. By symmetry of $d$, we have

$$
d(x_i, x_j) \ge \delta \qquad \text{for all } i \neq j.
$$

In particular, since $\delta > 0$, the points $x_1, x_2, x_3, \dots$ are pairwise distinct, so $E = \{x_1, x_2, x_3, \dots\}$ is an infinite subset of $X$. By hypothesis, $E$ has a limit point $p \in X$.

Consider the neighborhood $N_{\delta/2}(p)$. By [[neighborhoods-open-and-infinite-limit-points|Rudin Theorem 2.20]], every neighborhood of a limit point of $E$ contains infinitely many points of $E$. In particular, $N_{\delta/2}(p)$ contains at least two distinct points $x_m, x_n \in E$ ($m \neq n$). Then $d(p, x_m) < \delta / 2$ and $d(p, x_n) < \delta / 2$, so by the triangle inequality and symmetry of $d$,

$$
d(x_m, x_n) \le d(x_m, p) + d(p, x_n) < \frac{\delta}{2} + \frac{\delta}{2} = \delta,
$$

contradicting $d(x_m, x_n) \ge \delta$. Therefore, the process must terminate after finitely many steps, yielding a finite subset $F_\delta = \{x_1, \dots, x_m\} \subseteq X$.
::::

::::step[Step 2: Finite Cover by Neighborhoods of Radius $\delta$]{#step-2 uses="step-1"}
Because the selection terminated at step $m$, there is no $x \in X$ satisfying $d(x_i, x) \ge \delta$ for every $i \in \{1, \dots, m\}$. Negating this condition, for every $x \in X$ there exists at least one index $i \in \{1, \dots, m\}$ such that $d(x_i, x) < \delta$, i.e., $x \in N_\delta(x_i)$. Consequently,

$$
X = \bigcup_{i=1}^m N_\delta(x_i) = \bigcup_{p \in F_\delta} N_\delta(p).
$$
::::

::::step[Step 3: Take $\delta = 1/n$ and Verify Countability of the Union of Centers]{#step-3 uses="step-2" cites="countable-union-and-countability-of-q,archimedean-property-and-density-of-q,rudin-countability-bridge"}
For each positive integer $n \in \mathbb{N}$ ($n = 1, 2, 3, \dots$), apply Steps 1 and 2 with $\delta = 1/n$ to obtain a finite nonempty set $F_n \subseteq X$ such that

$$
X = \bigcup_{p \in F_n} N_{1/n}(p).
$$

Define

$$
D = \bigcup_{n=1}^\infty F_n \subseteq X.
$$

Each $F_n$ is finite (hence at most countable), and $D$ is a countable union of finite sets, so by [[countable-union-and-countability-of-q|Rudin Theorem 2.12 Corollary]], $D$ is at most countable.

Furthermore, whenever $X$ is infinite, $D$ is genuinely countably infinite (matching Rudin Definition 2.4). Indeed, if $D$ were finite and $X$ were infinite, we could pick $x \in X \setminus D$, set $\eta = \min_{y \in D} d(x, y) > 0$, and choose $n \in \mathbb{N}$ with $1/n < \eta$ ([[archimedean-property-and-density-of-q|Rudin Theorem 1.20(a)]]). Then $x \in N_{1/n}(p)$ for some $p \in F_n \subseteq D$, giving $d(x, p) < 1/n < \eta \le d(x, p)$, a contradiction.
::::

::::step[Step 4: Verify Density of $D$ in $X$]{#step-4 uses="step-3" cites="archimedean-property-and-density-of-q,neighborhoods-limit-points-and-open-closed-sets"}
Let $x \in X$ and let $r > 0$ be any radius. By the Archimedean property ([[archimedean-property-and-density-of-q|Rudin Theorem 1.20(a)]]), there exists a positive integer $n \in \mathbb{N}$ such that $n > 1/r$, i.e., $1/n < r$.

Because $X = \bigcup_{p \in F_n} N_{1/n}(p)$, there exists $p \in F_n \subseteq D$ such that $x \in N_{1/n}(p)$, which means

$$
d(x, p) < \frac{1}{n} < r,
$$

so $p \in N_r(x) \cap D$. Either $x \in D$, or $x \notin D$; if $x \notin D$, then $p \neq x$ holds for every $r > 0$, so $x$ is a limit point of $D$. Thus every $x \in X$ is either in $D$ or a limit point of $D$, proving $D$ is dense in $X$ by [[neighborhoods-limit-points-and-open-closed-sets|Rudin Definition 2.18(j)]].

Therefore $X$ contains a countable dense subset $D$, so $X$ is separable.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Using strict inequality $d(x_i, x_{j+1}) > \delta$ vs. non-strict $d(x_i, x_{j+1}) \ge \delta$:** If the selection condition were $d(x_i, x_{j+1}) > \delta$, stopping would only guarantee $d(x_i, x) \le \delta$ (closed balls), not $x \in N_\delta(x_i)$. Using $d(x_i, x_{j+1}) \ge \delta$ makes the negation exact: $d(x_i, x) < \delta$, so open balls cover $X$.

2. **Assuming $N_\delta(p)$ instead of $N_{\delta/2}(p)$ in Step 1:** Around a limit point $p$ of $E$, $N_\delta(p)$ only bounds distances between $x_m, x_n \in E$ by $d(x_m, x_n) < 2\delta$, which does *not* contradict $d(x_m, x_n) \ge \delta$. You must halve the radius to $\delta/2$.

3. **Forgetting to check why $E$ is infinite in Step 1:** If the points $x_1, x_2, \dots$ were not shown pairwise distinct, $\{x_1, x_2, \dots\}$ might be finite. The condition $d(x_i, x_j) \ge \delta > 0$ for $i \neq j$ ensures all terms are distinct, so $E$ is genuinely infinite.
:::

:::remark[Big-Picture Insight & Connections]
This exercise proves the key topological step toward the equivalence of **limit-point compactness** and **compactness** in metric spaces. Together with [[rudin-ch2-ex-23]], it gives a countable base for $X$, which Rudin Exercise 2.26 uses to extract a countable subcover and then a finite subcover. Notice also that Step 2 establishes **total boundedness**: for every $\delta > 0$, $X$ can be covered by finitely many balls of radius $\delta$.
:::
