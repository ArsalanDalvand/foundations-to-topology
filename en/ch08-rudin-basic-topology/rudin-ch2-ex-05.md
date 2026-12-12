---
uid: MK-XB3FZJ
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-05
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۲.۵ رودین — ساخت مجموعهٔ کران‌دار با دقیقاً سه نقطهٔ حدی'
title_en: 'Rudin Exercise 2.5 — Bounded Set of Real Numbers with Exactly Three Limit Points'
aliases:
  - Rudin Chapter 2 Exercise 5
slogan_fa: 'اجتماع سه دنبالهٔ منتقل‌شدهٔ 1 + 1/n، 2 + 1/n و 3 + 1/n مجموعه‌ای کران‌دار در [1, 4] با مجموعهٔ نقاط حدی {1, 2, 3} می‌سازد'
slogan_en: 'Shifting {1/n} to 1, 2, and 3 yields a bounded subset of [1, 4] whose set of limit points is {1, 2, 3}.'
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: create
bloom_knowledge: procedural
dok: 3
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch2.Ex5:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-existential-goals
  - strategy-disjunction-and-proof-by-cases
tags:
  - limit-points
  - bounded-set
  - neighborhoods
  - metric-topology
  - rudin
  - stage1-english
---

:::question[Exercise 2.5 — Bounded Set of Real Numbers with Exactly Three Limit Points]{#problem}
:goal[Construct a bounded set of real numbers with exactly three limit points]{#G}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Recall the prototype set $\{1/n : n \in \mathbb{Z}^+\}$ in $\mathbb{R}$, which is bounded in $(0, 1]$ and has $0$ as its unique limit point ([[neighborhoods-limit-points-and-open-closed-sets]]). How can you replicate this single-limit-point building block at three distinct locations?
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Define $E_k = \{k + 1/n : n \in \mathbb{Z}^+\}$ for $k \in \{1, 2, 3\}$ and put $E = E_1 \cup E_2 \cup E_3$. Prove two things directly from neighborhoods and the Archimedean property ([[archimedean-property-and-density-of-q]]): first, that each $E_k$ has $E_k' = \{k\}$, and second, that $(E_1 \cup E_2 \cup E_3)' = E_1' \cup E_2' \cup E_3'$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Exhibit $E = \{1 + 1/n : n \in \mathbb{Z}^+\} \cup \{2 + 1/n : n \in \mathbb{Z}^+\} \cup \{3 + 1/n : n \in \mathbb{Z}^+\}$.
2. Verify $E \subseteq (1, 4]$, so $|x| < 5$ for all $x \in E$, proving $E$ is bounded.
3. For each $k \in \{1, 2, 3\}$, use the Archimedean property to show $k \in E_k'$, and split $p \neq k$ into cases ($p < k$, $p > k + 1$, and $k < p \le k + 1$) to construct a neighborhood $N_r(p)$ disjoint from $E_k \setminus \{p\}$.
4. Show $(E_1 \cup E_2 \cup E_3)' = E_1' \cup E_2' \cup E_3' = \{1, 2, 3\}$.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Translate the prototype sequence $\{1/n : n \in \mathbb{Z}^+\}$ to the three centers $1, 2, 3$ so each piece contributes exactly one limit point. Taking their finite union keeps the set bounded and preserves its limit points additively.
:::

**Construction:** Let $\mathbb{Z}^+ = \{1, 2, 3, \dots\}$. For each $k \in \{1, 2, 3\}$, define
$$
E_k = \left\{k + \frac{1}{n} : n \in \mathbb{Z}^+\right\},
$$
and set
$$
\begin{aligned}
E &= E_1 \cup E_2 \cup E_3 \\
  &= \left\{1 + \frac{1}{n} : n \in \mathbb{Z}^+\right\} \cup \left\{2 + \frac{1}{n} : n \in \mathbb{Z}^+\right\} \cup \left\{3 + \frac{1}{n} : n \in \mathbb{Z}^+\right\} \subseteq \mathbb{R}.
\end{aligned}
$$

::::proof[Verification That E Is Bounded and E' = {1, 2, 3}]

:::step[Step 1: Verify Boundedness of E]{cites="neighborhoods-limit-points-and-open-closed-sets"}
For every $n \in \mathbb{Z}^+$, we have $0 < 1/n \le 1$, so $k < k + 1/n \le k + 1$ for $k \in \{1, 2, 3\}$. Thus every $x \in E$ satisfies $1 < x \le 4$, and hence
$$
d(x, 0) = |x - 0| = x < 5 \qquad (\forall x \in E).
$$
By Rudin Definition 2.18(i) ([[neighborhoods-limit-points-and-open-closed-sets]]), $E$ is bounded in $\mathbb{R}$.
:::

:::step[Step 2: Prove That k Is a Limit Point of E_k for k in {1, 2, 3}]{cites="archimedean-property-and-density-of-q,neighborhoods-limit-points-and-open-closed-sets"}
Fix $k \in \{1, 2, 3\}$ and let $r > 0$ be arbitrary. By the Archimedean property of $\mathbb{R}$ ([[archimedean-property-and-density-of-q]]), there exists $n \in \mathbb{Z}^+$ such that $n > 1/r$, hence $0 < 1/n < r$. Put $q = k + 1/n \in E_k$. Because $1/n > 0$, we have $q \neq k$, and
$$
|q - k| = \frac{1}{n} < r,
$$
so $q \in N_r(k) \cap (E_k \setminus \{k\})$. Since $r > 0$ was arbitrary, $k \in E_k'$.
:::

:::step[Step 3: Prove That No Other Real Number Is in E_k']{cites="archimedean-property-and-density-of-q,strategy-disjunction-and-proof-by-cases"}
Fix $k \in \{1, 2, 3\}$ and let $p \in \mathbb{R} \setminus \{k\}$. We construct $r > 0$ such that $N_r(p) \cap (E_k \setminus \{p\}) = \emptyset$:

1. **Case 1 ($p < k$):** Put $r = k - p > 0$. Every $x \in E_k$ satisfies $x > k$, so $|x - p| = x - p > k - p = r$. Hence $N_r(p) \cap E_k = \emptyset$.
2. **Case 2 ($p > k + 1$):** Put $r = p - (k + 1) > 0$. Every $x \in E_k$ satisfies $x \le k + 1$, so $|x - p| = p - x \ge p - (k + 1) = r$. Hence $N_r(p) \cap E_k = \emptyset$.
3. **Case 3 ($k < p \le k + 1$):** Let $\delta = p - k > 0$. By the Archimedean property, choose $N \in \mathbb{Z}^+$ with $N > 1/\delta$, so $1/N < \delta$ and $k + 1/N < p$. For every $n \ge N$, we have $k + 1/n \le k + 1/N < p$, so $|p - (k + 1/n)| \ge p - (k + 1/N) > 0$. Define
   $$
   \begin{aligned}
   r = \min\Biggl(&\left\{p - k - \frac{1}{N}\right\} \\
                &\cup \left\{\left|p - \left(k + \frac{1}{n}\right)\right| : 1 \le n \le N - 1,\; k + \frac{1}{n} \neq p\right\}\Biggr).
   \end{aligned}
   $$
   Because this is the minimum of a nonempty finite set of strictly positive real numbers, $r > 0$. By construction, every $x \in E_k \setminus \{p\}$ satisfies $|p - x| \ge r$, so $N_r(p) \cap (E_k \setminus \{p\}) = \emptyset$.

In all three cases $p \notin E_k'$. Combining Steps 2 and 3 gives $E_k' = \{k\}$ for each $k \in \{1, 2, 3\}$.
:::

:::step[Step 4: Compute E' Using Finite Additivity of Limit Points]{proves="G"}
We show that $E' = E_1' \cup E_2' \cup E_3'$:
1. If $p \in E_k'$ for some $k \in \{1, 2, 3\}$, then every neighborhood $N_r(p)$ contains a point $q \in E_k \setminus \{p\} \subseteq E \setminus \{p\}$, so $p \in E'$. Thus $E_1' \cup E_2' \cup E_3' \subseteq E'$.
2. Conversely, suppose $p \notin E_1' \cup E_2' \cup E_3'$. Then for each $k \in \{1, 2, 3\}$ there exists $r_k > 0$ such that $N_{r_k}(p) \cap (E_k \setminus \{p\}) = \emptyset$. Setting $r = \min(r_1, r_2, r_3) > 0$, we obtain
   $$
   N_r(p) \cap (E \setminus \{p\}) = \bigcup_{k=1}^{3} \Big(N_r(p) \cap (E_k \setminus \{p\})\Big) = \emptyset,
   $$
   because $N_r(p) \subseteq N_{r_k}(p)$ for each $k$. Hence $p \notin E'$.

Therefore $E' = E_1' \cup E_2' \cup E_3' = \{1, 2, 3\}$, so $E$ is a bounded subset of $\mathbb{R}$ with exactly three limit points, establishing ($G$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Confusing limit points with elements of $E$:** Every element $k + 1/n \in E$ is an *isolated point* of $E$ (not a limit point), while the three limit points $1, 2, 3$ do not belong to $E$ at all. Limit points of $E$ need not lie in $E$ ([[neighborhoods-limit-points-and-open-closed-sets]]).
2. **Choosing an open interval with three endpoints, or failing to check Case 3 ($k < p \le k + 1$):** Any open interval $(a, b)$ with $a < b$ has *uncountably many* limit points ($[a, b]$), not finitely many. Conversely, when analyzing $E_k$, do not overlook points $p \in E_k$ (such as $p = k + 1/2$). A neighborhood argument breaks down unless you take the minimum distance over the finitely many terms with $1 \le n < N$.
3. **Leaving $E$ unbounded:** For instance, taking $\{1/n : n \in \mathbb{Z}^+\} \cup \mathbb{Z}$ fails boundedness, even though its limit point set $\{0\}$ is finite. Adding a finite set $\{1, 2, 3\}$ to $\{1, 2, 3\}$ yields no limit points at all (Theorem 2.20, [[neighborhoods-open-and-infinite-limit-points]]).
:::

:::remark[Big-Picture Insight & Connections]
This construction scales immediately to **any** finite set $F = \{c_1, \dots, c_m\} \subseteq \mathbb{R}$: choose $\varepsilon > 0$ smaller than $\min_{i \neq j} |c_i - c_j|$ (or simply translate $1/n$) and set $E = \bigcup_{i=1}^m \{c_i + 1/n : n \in \mathbb{Z}^+\}$; then $E$ is bounded and $E' = F$. Even more remarkably, in Rudin Exercise 2.13 one pushes this idea to construct a compact set whose limit points form a *countably infinite* set! Notice also that Step 4 proves the general metric-space identity $(A \cup B)' = A' \cup B'$.
:::
