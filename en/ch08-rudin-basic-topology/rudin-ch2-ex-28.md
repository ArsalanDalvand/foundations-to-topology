---
uid: MK-8D0AQT
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-28
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۲۸ رودین — قضیهٔ کانتور–بندیکسون در فضاهای متری جدایی‌پذیر
title_en: Rudin Ex. 2.28 — Cantor–Bendixson Theorem in Separable Metric Spaces
aliases: []
slogan_fa: اثبات تجزیهٔ هر مجموعهٔ بسته در فضای متری جدایی‌پذیر به اجتماع یک مجموعهٔ کامل (شاید تهی) و یک مجموعهٔ حداکثر شمارا همراه با نتیجه برای مجموعه‌های بستهٔ شمارا در R^k
slogan_en: Every closed set in a separable metric space is the union of a (possibly empty) perfect set and an at most countable set, with Corollary for countable closed sets in R^k
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 4
sources:
  - rudin-pma-3e#Ex2.28:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
  - theorem-uncountability-of-perfect-sets
  - rudin-ch2-ex-23
  - rudin-ch2-ex-27
rel_applies_theorem:
  - theorem-uncountability-of-perfect-sets
  - open-closed-duality-and-arbitrary-unions
  - countable-union-and-countability-of-q
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-reexpressing-negations-and-contradiction
tags:
  - cantor-bendixson
  - perfect-sets
  - condensation-points
  - separable-spaces
  - isolated-points
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.28 — Cantor–Bendixson Theorem]{#problem}
Prove that every closed set in a separable metric space is the union of a (possibly empty) perfect set and a set which is at most countable.

(*Corollary:* Every countable closed set in $\mathbb{R}^k$ has isolated points.)

*Hint:* Use Exercise 27 ([[rudin-ch2-ex-27]]).
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Let $X$ be a separable metric space and $F \subseteq X$ be closed. If $F$ is at most countable, take $P = \emptyset$ and $C = F$. If $F$ is uncountable, apply the method of [[rudin-ch2-ex-27]] to the set $P$ of condensation points of $F$ in $X$ using a countable base $\{V_n\}_{n=1}^\infty$ of $X$ guaranteed by [[rudin-ch2-ex-23]].
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Check two crucial facts when transferring [[rudin-ch2-ex-27]] from $\mathbb{R}^k$ to $X$: first, the argument in Exercise 2.27 used only the existence of a countable base, not the Euclidean structure of $\mathbb{R}^k$; second, because $F$ is closed in $X$, every condensation point of $F$ belongs to $\overline{F} = F$, so $P \subseteq F$. For the Corollary, combine perfectness with Theorem 2.43 ([[theorem-uncountability-of-perfect-sets]]).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Handle the at most countable case via $F = \emptyset \cup F$.
2. For uncountable $F$, obtain a countable base $\{V_n\}_{n=1}^\infty$ of $X$ from [[rudin-ch2-ex-23]], set $W = \bigcup_{F \cap V_n \text{ at most countable}} V_n$, and prove that the set $P$ of condensation points of $F$ equals $W^c$ (closed) and is perfect, while $P^c \cap F$ is at most countable.
3. Deduce $P \subseteq F$ from closedness of $F$, giving $F = P \cup (F \setminus P)$.
4. For the Corollary: if a nonempty countable closed set $F \subseteq \mathbb{R}^k$ had no isolated points, every point of $F$ would be a limit point of $F$, making $F$ a nonempty perfect set in $\mathbb{R}^k$, contradicting [[theorem-uncountability-of-perfect-sets|Theorem 2.43]].
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

Let $X$ be a separable metric space, and let $F \subseteq X$ be a closed subset of $X$.

:::::proof[Cantor–Bendixson Decomposition in Separable Metric Spaces]{#proof-cantor-bendixson}

::::step[Step 1: The Case Where F Is at Most Countable]{#step-1 cites="neighborhoods-limit-points-and-open-closed-sets,strategy-disjunction-and-proof-by-cases"}
If $F$ is at most countable (finite or countably infinite), set $P = \emptyset$ and $C = F$. Then $F = P \cup C$, where $C$ is at most countable and $P = \emptyset$ is closed and vacuously has no isolated points (every element of $\emptyset$ is vacuously a limit point of $\emptyset$), hence $P$ is a (empty) perfect set.
::::

::::step[Step 2: Condensation Points of an Uncountable Closed Set F]{#step-2 cites="rudin-ch2-ex-23,rudin-ch2-ex-27,open-closed-duality-and-arbitrary-unions,countable-union-and-countability-of-q"}
Assume now that $F$ is uncountable. Because $X$ is separable, [[rudin-ch2-ex-23]] guarantees that $X$ has a countable base $\{V_n\}_{n=1}^\infty$ of open subsets of $X$. Let $P$ be the set of all condensation points of $F$ in $X$ (points $p \in X$ such that $F \cap N_r(p)$ is uncountable for every $r > 0$).

Following [[rudin-ch2-ex-27]], define
$$
I = \{n \in \mathbb{N} : F \cap V_n \text{ is at most countable}\}, \qquad W = \bigcup_{n \in I} V_n.
$$
Since each $V_n$ is open, $W$ is open in $X$. We verify $P = W^c$ (equivalently $P^c = W$):

* If $p \in W$, then $p \in V_n$ for some $n \in I$; openness of $V_n$ yields $r > 0$ with $N_r(p) \subseteq V_n$, so $F \cap N_r(p) \subseteq F \cap V_n$ is at most countable and $p \notin P$.
* Conversely, if $p \notin P$, there exists $r > 0$ such that $F \cap N_r(p)$ is at most countable; since $N_r(p)$ is open and $\{V_n\}_{n=1}^\infty$ is a base for $X$, there exists $n \in \mathbb{N}$ with $p \in V_n \subseteq N_r(p)$, forcing $F \cap V_n$ to be at most countable, hence $n \in I$ and $p \in W$.

Thus $P = W^c$ is **closed** in $X$. Moreover,
$$
F \cap P^c = F \cap W = \bigcup_{n \in I} (F \cap V_n)
$$
is an at most countable union of at most countable sets, hence at most countable ([[countable-union-and-countability-of-q|Theorem 2.12]]). Since $F$ is uncountable and $F = (F \cap P) \cup (F \cap P^c)$, the set $F \cap P$ is uncountable, so $P \ne \emptyset$.

For any $p \in P$ and any $r > 0$, we have $F \cap N_r(p) = (F \cap P \cap N_r(p)) \cup (F \cap P^c \cap N_r(p))$. Because $F \cap N_r(p)$ is uncountable and $F \cap P^c \cap N_r(p)$ is at most countable, $F \cap P \cap N_r(p)$ is uncountable; hence $P \cap N_r(p)$ contains infinitely many points distinct from $p$. Thus every $p \in P$ is a limit point of $P$, so $P$ is **perfect**.
::::

::::step[Step 3: Inclusion P ⊆ F from Closedness of F]{#step-3 uses="step-2" cites="neighborhoods-limit-points-and-open-closed-sets"}
We next show that $P \subseteq F$. Let $p \in P$. For every $r > 0$, the neighborhood $N_r(p)$ contains uncountably many points of $F$; in particular, $N_r(p) \cap F \ne \emptyset$. If $p$ did not belong to $F$, then because $F$ is closed, $F^c$ would be an open set containing $p$, so there would exist $r > 0$ with $N_r(p) \subseteq F^c$, i.e., $N_r(p) \cap F = \emptyset$, a contradiction. Therefore $P \subseteq F$.

Setting $C = F \setminus P = F \cap P^c$, we obtain the disjoint decomposition
$$
F = P \cup C,
$$
where $P$ is perfect and $C$ is at most countable.
::::

:::::

:::::proof[Corollary: Countable Closed Sets in R^k Have Isolated Points]{#proof-corollary-isolated}

::::step[Step 4: Proof of the Corollary]{#step-4 cites="theorem-uncountability-of-perfect-sets,neighborhoods-limit-points-and-open-closed-sets,strategy-reexpressing-negations-and-contradiction"}
Let $F \subseteq \mathbb{R}^k$ be a countable closed set (in Rudin's Definition 2.4, *countable* means countably infinite; if $F$ is nonempty and finite, every point of $F$ is isolated anyway because finite sets have no limit points by Theorem 2.20). Thus $F \ne \emptyset$ and $F$ is at most countable.

Suppose, for the sake of contradiction, that $F$ has no isolated points. Then every point $p \in F$ is a limit point of $F$. Since $F$ is closed in $\mathbb{R}^k$, every limit point of $F$ also belongs to $F$. Hence $F$ is a nonempty perfect subset of $\mathbb{R}^k$. By Theorem 2.43 ([[theorem-uncountability-of-perfect-sets]]), every nonempty perfect set in $\mathbb{R}^k$ is uncountable, which contradicts the countability of $F$. Therefore $F$ must contain at least one isolated point.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Forgetting to prove $P \subseteq F$:** In [[rudin-ch2-ex-27]], an arbitrary uncountable set $E$ can have condensation points outside $E$ (e.g., $E = (0, 1)$ has $P = [0, 1]$). Here $F$ is *closed*, which is precisely what forces $P \subseteq \overline{F} = F$ and makes $F = P \cup (F \setminus P)$ valid!
2. **Extending the Corollary to arbitrary separable metric spaces:** The Corollary holds in $\mathbb{R}^k$ because Theorem 2.43 ([[theorem-uncountability-of-perfect-sets]]) holds in $\mathbb{R}^k$. In an arbitrary separable metric space, a countable nonempty closed set need *not* have isolated points! For example, in $X = \mathbb{Q}$ with $d(p, q) = |p - q|$, $X$ is separable and $F = \mathbb{Q}$ is closed, countably infinite, and nonempty, yet every point of $\mathbb{Q}$ is a limit point of $\mathbb{Q}$, so $\mathbb{Q}$ has *no* isolated points.
3. **Empty set edge case:** The empty set $\emptyset$ is countable and closed in $\mathbb{R}^k$, and vacuously has no isolated points; Rudin's convention in Definition 2.4 uses *countable* to mean *countably infinite* (so $F$ is automatically nonempty).
:::

:::remark[Big-Picture Insight & Connections]
This exercise is the celebrated **Cantor–Bendixson theorem** (1883/1884) for separable metric spaces, historically motivated by Georg Cantor's investigation of uniqueness sets for trigonometric series.

In complete separable metric spaces (Polish spaces, including $\mathbb{R}^k$), every nonempty perfect set is uncountable of cardinality $\mathfrak{c}$, so any closed set $F \subseteq \mathbb{R}^k$ is either at most countable or has cardinality $\mathfrak{c}$—providing a positive resolution of the Continuum Hypothesis for all closed subsets of $\mathbb{R}^k$. Note also that if the decomposition $F = P \cup C$ is unique (requiring $P$ to be the largest perfect subset of $F$), $P$ is called the *perfect kernel* of $F$ and $C$ its *scattered* part.
:::
