---
uid: MK-Z9CK4S
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-06
status: canonical
schema_version: 2.0.0
lang: en
title_fa: "تمرین ۲.۶ رودین — بسته بودن E'، برابری نقاط حدی E و بستار آن، و مثال نقض برای E' و E''"
title_en: "Rudin Exercise 2.6 — Closedness of Derived Sets and Limit Points of Closures"
aliases:
  - Rudin Chapter 2 Exercise 6
slogan_fa: "مجموعهٔ نقاط حدی E' همواره بسته است و E و بستار آن نقاط حدی یکسانی دارند، ولی E و E' لزوماً نقاط حدی یکسانی ندارند"
slogan_en: "E' is always closed and (closure(E))' = E', yet E and E' need not share the same limit points."
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch2.Ex6:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
  - open-closed-duality-and-arbitrary-unions
  - closure-of-a-set-and-supremum-membership
rel_applies_theorem:
  - open-closed-duality-and-arbitrary-unions
  - closure-of-a-set-and-supremum-membership
rel_uses_technique:
  - strategy-proving-universal-goals
tags:
  - derived-set
  - limit-points
  - closure
  - closed-set
  - counterexample
  - rudin
  - stage1-english
---

:::question[Exercise 2.6 — Closedness of Derived Sets and Limit Points of Closures]{#problem}
Let :hyp[$E'$ be the set of all limit points of a set $E$ in a metric space $X$]{#H1}.
1. Prove that :goal[$E'$ is closed]{#G1}.
2. Prove that :goal[$E$ and $\overline{E}$ have the same limit points, i.e., $(\overline{E})' = E'$]{#G2}. *(Recall that $\overline{E} = E \cup E'$.)*
3. :goal[Do $E$ and $E'$ always have the same limit points?]{#G3}
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
For Part 1, show $(E')^c$ is open by Rudin Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]). If $p \notin E'$, there is a radius $r > 0$ such that $N_r(p) \cap (E \setminus \{p\}) = \emptyset$. Beware: $p$ itself might belong to $E$!
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
When $q \in N_r(p)$ and $q \neq p$, shrink the radius around $q$ to $\delta = \min(r - d(p, q),\, d(p, q)) > 0$. This ensures $N_\delta(q) \subseteq N_r(p) \setminus \{p\}$, so $N_\delta(q)$ misses $E$ entirely! The exact same radius-shrinking trick also proves $(\overline{E})' \subseteq E'$ in Part 2. For Part 3, test $E = \{1/n : n \in \mathbb{Z}^+\}$ in $\mathbb{R}$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Show $(E')^c$ is open: if $p \notin E'$, pick $N_r(p)$ avoiding $E \setminus \{p\}$; for any $q \in N_r(p)$ with $q \neq p$, use $\delta = \min(r - d(p, q),\, d(p, q))$ to prove $q \notin E'$.
2. Show $E' \subseteq (\overline{E})'$ directly from $E \subseteq \overline{E}$, and show $(\overline{E})' \subseteq E'$ by replacing a nearby $q \in E' \cap N_r(p)$ with a point $y \in E \cap N_\delta(q) \subseteq N_r(p) \setminus \{p\}$.
3. Answer **No** to Part 3 using $E = \{1/n : n \in \mathbb{Z}^+\} \subseteq \mathbb{R}$, where $E' = \{0\}$ and $(E')' = \varnothing$.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
To show $(E')^c$ is open and $(\overline{E})' \subseteq E'$, shrink any neighborhood around a nearby point $q \neq p$ to radius $\delta = \min(r - d(p,q),\, d(p,q))$ so it avoids $p$. Passing to $E'$ can still lose limit points by discarding isolated points of $E$.
:::

::::proof[Closedness of E', Equality (closure(E))' = E', and Counterexample for E'']

:::step[Step 1: Prove That E' Is Closed]{uses="H1" proves="G1" cites="open-closed-duality-and-arbitrary-unions,neighborhoods-limit-points-and-open-closed-sets"}
By Rudin Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]), $E'$ is closed in $X$ if and only if its complement $(E')^c = X \setminus E'$ is open.

Let $p \in (E')^c$, so $p$ is not a limit point of $E$. By definition ([[neighborhoods-limit-points-and-open-closed-sets]]), there exists $r > 0$ such that the neighborhood $N_r(p)$ contains no point of $E$ other than possibly $p$ itself; that is,
$$
N_r(p) \cap (E \setminus \{p\}) = \emptyset.
$$
We claim that $N_r(p) \subseteq (E')^c$. Take any $q \in N_r(p)$:
1. If $q = p$, then $q \notin E'$ by hypothesis.
2. If $q \neq p$, then $0 < d(p, q) < r$. Put
   $$
   \delta = \min\big(r - d(p, q),\, d(p, q)\big) > 0.
   $$
   For every $x \in N_\delta(q)$, the triangle inequality gives
   $$
   d(p, x) \le d(p, q) + d(q, x) < d(p, q) + \big(r - d(p, q)\big) = r,
   $$
   so $x \in N_r(p)$. Moreover, $x \neq p$, because if $x = p$ then $d(q, x) = d(p, q) \ge \delta$, contradicting $x \in N_\delta(q)$. Hence $N_\delta(q) \subseteq N_r(p) \setminus \{p\}$, which implies
   $$
   N_\delta(q) \cap E \subseteq \big(N_r(p) \setminus \{p\}\big) \cap E = \emptyset.
   $$
   Thus $N_\delta(q)$ contains no point of $E$ at all, so $q \notin E'$.

Therefore $N_r(p) \subseteq (E')^c$, showing $p$ is an interior point of $(E')^c$. Since $p \in (E')^c$ was arbitrary, $(E')^c$ is open, and hence $E'$ is closed, proving ($G1$).
:::

:::step[Step 2: Prove That E and closure(E) Have the Same Limit Points]{uses="H1" proves="G2" cites="closure-of-a-set-and-supremum-membership"}
Recall from Rudin Definition 2.26 ([[closure-of-a-set-and-supremum-membership]]) that $\overline{E} = E \cup E'$. We prove $(\overline{E})' = E'$ by double inclusion:

1. **$E' \subseteq (\overline{E})'$:** Let $p \in E'$. For every $r > 0$, there exists $q \in E$ with $q \neq p$ and $d(p, q) < r$. Because $E \subseteq \overline{E}$, we also have $q \in \overline{E}$ with $q \neq p$ and $q \in N_r(p)$. Hence $p \in (\overline{E})'$.
2. **$(\overline{E})' \subseteq E'$:** Let $p \in (\overline{E})'$ and let $r > 0$ be arbitrary. Since $p$ is a limit point of $\overline{E}$, there exists $q \in \overline{E}$ such that $q \neq p$ and $d(p, q) < r$. Because $\overline{E} = E \cup E'$, there are two cases:
   * If $q \in E$, then $q \in N_r(p) \cap (E \setminus \{p\})$ immediately.
   * If $q \in E'$, put $\delta = \min\big(r - d(p, q),\, d(p, q)\big) > 0$. Since $q$ is a limit point of $E$, there exists $y \in E$ such that $y \neq q$ and $d(q, y) < \delta$. By the triangle inequality,
     $$
     d(p, y) \le d(p, q) + d(q, y) < d(p, q) + \big(r - d(p, q)\big) = r,
     $$
     and $y \neq p$ because $d(p, y) \ge d(p, q) - d(q, y) > d(p, q) - d(p, q) = 0$. Hence $y \in N_r(p) \cap (E \setminus \{p\})$.

In either case, $N_r(p)$ contains a point of $E \setminus \{p\}$. Since $r > 0$ was arbitrary, $p \in E'$. Thus $(\overline{E})' = E'$, proving ($G2$).
:::

:::step[Step 3: Disprove E' = E'' by Explicit Counterexample]{proves="G3" cites="neighborhoods-open-and-infinite-limit-points,archimedean-property-and-density-of-q"}
**Answer to Part 3:** **No**, $E$ and $E'$ do not always have the same limit points.

Let $X = \mathbb{R}$ with the Euclidean metric $d(x, y) = |x - y|$, and consider
$$
E = \left\{\frac{1}{n} : n \in \mathbb{Z}^+\right\}.
$$
First we verify $E' = \{0\}$:
* For every $r > 0$, the Archimedean property ([[archimedean-property-and-density-of-q]]) gives $n \in \mathbb{Z}^+$ with $n > 1/r$, so $1/n \in E$, $1/n \neq 0$, and $|1/n - 0| = 1/n < r$; thus $0 \in E'$.
* For any $p \in \mathbb{R} \setminus \{0\}$, if $p < 0$ then $N_{-p}(p) \cap E = \emptyset$; if $p > 1$ then $N_{p-1}(p) \cap E = \emptyset$; and if $0 < p \le 1$, choosing $N \in \mathbb{Z}^+$ with $1/N < p$ and setting
  $$
  \begin{aligned}
  r = \min\Biggl(&\left\{p - \frac{1}{N}\right\} \\
               &\cup \left\{\left|p - \frac{1}{n}\right| : 1 \le n \le N - 1,\; \frac{1}{n} \neq p\right\}\Biggr) > 0
  \end{aligned}
  $$
  yields $N_r(p) \cap (E \setminus \{p\}) = \emptyset$. Thus $E' = \{0\}$.

However, $E' = \{0\}$ is a finite set (with one element), and by Rudin Theorem 2.20 ([[neighborhoods-open-and-infinite-limit-points]]), a finite set has no limit points. Hence
$$
E'' = (E')' = \{0\}' = \varnothing.
$$
Since $E' = \{0\} \neq \varnothing = (E')'$, $E$ and $E'$ do not have the same limit points, answering ($G3$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Assuming $N_r(p) \cap E = \emptyset$ when $p \notin E'$:** If $p \in E$ is an *isolated point* of $E$, then $p \notin E'$ even though $p \in N_r(p) \cap E$ for every $r > 0$! One only gets $N_r(p) \cap (E \setminus \{p\}) = \emptyset$. That is precisely why Step 1 excludes $p$ from $N_\delta(q)$ by taking $\delta = \min(r - d(p, q),\, d(p, q))$.
2. **Assuming $E'' = E'$ holds in general because $(\overline{E})' = E'$:** Adding $E'$ to $E$ does not create new limit points ($(\overline{E})' = E'$), which makes $\overline{E}$ closed. By contrast, *discarding* $E \setminus E'$ and passing to $E'$ can destroy limit points. For $E = \{1/n : n \in \mathbb{Z}^+\}$, $0$ was a limit point of $E$ only because of the points $1/n \in E$; once discarded, $0$ stands isolated in $E'$.
3. **Note on general $T_0$ vs. metric spaces:** Step 1 uses the Hausdorff/metric separation property ($d(p, q) > 0$ for $q \neq p$) to dodge $p$ inside $N_\delta(q)$. In a non-$T_1$ topological space, derived sets need not be closed, whereas in every metric space $E'$ is always closed.
:::

:::remark[Big-Picture Insight & Connections]
Combining Part 1 with Rudin Theorem 2.27 ([[closure-of-a-set-and-supremum-membership]]) reveals why topological closure is **idempotent** ($\overline{\overline{E}} = \overline{E}$): since $E'$ is closed, $(E')' \subseteq E'$ always holds (though inclusion can be strict, as in Part 3). Hence $\overline{\overline{E}} = \overline{E} \cup (\overline{E})' = (E \cup E') \cup E' = E \cup E' = \overline{E}$.
:::
