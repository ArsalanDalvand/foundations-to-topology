---
uid: MK-SFA40G
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-26
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۲۶ رودین — هم‌ارزی فشردگی نقطه‌حدی و فشردگی در فضاهای متری
title_en: Rudin Ex. 2.26 — Limit-Point Compactness Implies Compactness in Metric Spaces
aliases: []
slogan_fa: اثبات فشردگی هر فضای متری با خاصیت وجود نقطهٔ حدی برای هر زیرمجموعهٔ نامتناهی از راه پایهٔ شمارا، خاصیت لیندلف و برهان خلف
slogan_en: Every metric space in which every infinite subset has a limit point is compact, proved via a countable base, countable subcovers, and contradiction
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
  - rudin-pma-3e#Ex2.26:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - infinite-subsets-of-compact-sets
  - neighborhoods-open-and-infinite-limit-points
  - rudin-ch2-ex-23
  - rudin-ch2-ex-24
rel_applies_theorem:
  - open-covers-and-compact-sets
  - neighborhoods-open-and-infinite-limit-points
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-disjunction-and-proof-by-cases
tags:
  - compactness
  - limit-point-compactness
  - countable-base
  - lindelof-property
  - metric-spaces
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.26 — Limit-Point Compactness Implies Compactness]{#problem}
Let $X$ be a metric space in which every infinite subset has a limit point. Prove that $X$ is compact.

*Hint:* By Exercises 23 and 24 ([[rudin-ch2-ex-23]] and [[rudin-ch2-ex-24]]), $X$ has a countable base. It follows that every open cover of $X$ has a countable subcover $\{G_n\}$, $n = 1, 2, 3, \dots$. If no finite subcollection of $\{G_n\}$ covers $X$, then the complement $F_n$ of $G_1 \cup \dots \cup G_n$ is nonempty for each $n$, but $\bigcap F_n$ is empty. If $E$ is a set which contains a point from each $F_n$, consider a limit point of $E$, and obtain a contradiction.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Start by chaining [[rudin-ch2-ex-24]] and [[rudin-ch2-ex-23]]: the hypothesis that every infinite subset has a limit point forces $X$ to be separable, and separability gives $X$ a countable base $\{V_m\}_{m=1}^\infty$. Use this base to reduce an arbitrary open cover $\{U_\alpha\}_{\alpha \in A}$ of $X$ to an at most countable subcover.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Given a countable subcover $\{G_n\}_{n=1}^\infty$ with no finite subcover, define the decreasing closed sets $F_n = X \setminus (G_1 \cup \dots \cup G_n)$. Pick $x_n \in F_n$ for each $n \ge 1$ and put $E = \{x_n : n \ge 1\}$. Be careful: you must rule out the possibility that $E$ is finite before applying the infinite-subset hypothesis to $E$!
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Deduce from [[rudin-ch2-ex-24]] and [[rudin-ch2-ex-23]] that $X$ has a countable base $\{V_m\}_{m=1}^\infty$.

2. Show that any open cover $\{U_\alpha\}_{\alpha \in A}$ of $X$ admits a countable subcover $\{G_n\}_{n=1}^\infty$ by picking one $U_\alpha$ for each $V_m$ contained in some member of the cover.

3. Assuming no finite subcollection covers $X$, set $F_n = X \setminus (G_1 \cup \dots \cup G_n) \ne \varnothing$, note $\bigcap_{n=1}^\infty F_n = \varnothing$, and choose $x_n \in F_n$.

4. Split into two cases for $E = \{x_n : n \ge 1\}$. If $E$ is finite, some point repeats infinitely often and lies in $\bigcap_{n=1}^\infty F_n$. If $E$ is infinite, a limit point $p \in G_N$ forces $G_N \cap E$ to be infinite via [[neighborhoods-open-and-infinite-limit-points|Theorem 2.20]], contradicting $x_n \notin G_N$ for $n \ge N$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
A countable base reduces any open cover of $X$ to a countable subcover $\{G_n\}$. If no finite subcollection covers $X$, picking $x_n \notin G_1 \cup \dots \cup G_n$ forces either a repeated point (contradicting $\bigcap F_n = \emptyset$) or a limit point inside some $G_N$ (contradicting $x_n \notin G_N$ for $n \ge N$).
:::

If $X = \emptyset$, then the empty subcollection of any open cover covers $X$, so $X$ is compact. Assume henceforth that $X \ne \emptyset$.

:::::proof[Countable Base, Lindelöf Reduction, and Contradiction via Limit Points]{#proof-limit-pt-compact}

::::step[Step 1: Existence of a Countable Base]{#step-1 cites="rudin-ch2-ex-24,rudin-ch2-ex-23"}
By assumption, every infinite subset of $X$ has a limit point in $X$. By [[rudin-ch2-ex-24]], $X$ is separable. By [[rudin-ch2-ex-23]], every separable metric space possesses a countable base $\{V_m\}_{m=1}^\infty$ of open subsets: for every $x \in X$ and every open set $U \subseteq X$ with $x \in U$, there exists an index $m$ such that $x \in V_m \subseteq U$.
::::

::::step[Step 2: Extracting a Countable Subcover]{#step-2 uses="step-1" cites="open-covers-and-compact-sets"}
Let $\{U_\alpha\}_{\alpha \in A}$ be an arbitrary open cover of $X$, so that $X = \bigcup_{\alpha \in A} U_\alpha$. Define the subcollection of base elements
$$
\mathcal{B}' = \{V_m : m \ge 1 \text{ and } \exists \alpha \in A \text{ such that } V_m \subseteq U_\alpha\}.
$$
Because $\mathcal{B}' \subseteq \{V_m\}_{m=1}^\infty$, the collection $\mathcal{B}'$ is at most countable. Moreover, $\mathcal{B}'$ covers $X$: for every $x \in X$, there exists $\alpha \in A$ with $x \in U_\alpha$, and since $U_\alpha$ is open and $\{V_m\}$ is a base, there exists $m \ge 1$ such that $x \in V_m \subseteq U_\alpha$, which places $V_m \in \mathcal{B}'$.

Since $X \ne \emptyset$, $\mathcal{B}'$ is nonempty. If $\mathcal{B}' = \{W_1, \dots, W_k\}$ is finite, choosing $\alpha_j \in A$ with $W_j \subseteq U_{\alpha_j}$ already yields a finite subcover. Otherwise $\mathcal{B}' = \{W_1, W_2, \dots\}$ is countably infinite.

In either case, enumerate $\mathcal{B}'$ as a sequence $\{W_n\}_{n=1}^\infty$ (repeating $W_k$ if $\mathcal{B}'$ is finite). For each $n \ge 1$, pick $\alpha_n \in A$ with $W_n \subseteq U_{\alpha_n}$ and set $G_n = U_{\alpha_n}$. Then $\{G_n\}_{n=1}^\infty$ is a countable subcover of $\{U_\alpha\}_{\alpha \in A}$ because
$$
X = \bigcup_{n=1}^\infty W_n \subseteq \bigcup_{n=1}^\infty G_n \subseteq X.
$$
::::

::::step[Step 3: Constructing the Decreasing Complements $F_n$]{#step-3 uses="step-2" cites="strategy-reexpressing-negations-and-contradiction"}
Suppose, for the sake of contradiction, that no finite subcollection of $\{G_n\}_{n=1}^\infty$ covers $X$. For each $n \ge 1$, define
$$
F_n = X \setminus (G_1 \cup G_2 \cup \dots \cup G_n).
$$
Then $F_n \ne \emptyset$ for every $n \ge 1$ because $G_1 \cup \dots \cup G_n \ne X$. Moreover, the sets $F_n$ are nested downward:
$$
F_1 \supseteq F_2 \supseteq F_3 \supseteq \dots
$$
Because $\{G_n\}_{n=1}^\infty$ covers $X$, De Morgan's law yields
$$
\begin{aligned}
\bigcap_{n=1}^\infty F_n &= \bigcap_{n=1}^\infty \left(X \setminus \bigcup_{k=1}^n G_k\right) \\
                        &= X \setminus \bigcup_{n=1}^\infty G_n = X \setminus X = \emptyset.
\end{aligned}
$$
For each $n \ge 1$, select a point $x_n \in F_n$, and define the subset
$$
E = \{x_n : n \ge 1\} \subseteq X.
$$
::::

::::step[Step 4: Case Analysis on $E$ — Finite vs. Infinite]{#step-4 uses="step-3" cites="neighborhoods-open-and-infinite-limit-points,strategy-disjunction-and-proof-by-cases,finite-sets-and-pigeonhole"}
We analyze both possibilities for the cardinality of $E$:

* **Case 1: $E$ is finite.**
  Because there are infinitely many indices $n \ge 1$ and $E$ is finite, the pigeonhole principle gives some $x \in E$ with $x_n = x$ for infinitely many $n$. For any $m \ge 1$, we can pick $n \ge m$ with $x_n = x$. Since $n \ge m$ implies $F_n \subseteq F_m$, we obtain
  $$
  x = x_n \in F_n \subseteq F_m.
  $$
  Because $m \ge 1$ was arbitrary, $x \in \bigcap_{m=1}^\infty F_m$, contradicting $\bigcap_{m=1}^\infty F_m = \emptyset$.

* **Case 2: $E$ is infinite.**
  By hypothesis, the infinite subset $E \subseteq X$ has a limit point $p \in X$. Because $\{G_n\}_{n=1}^\infty$ covers $X$, there exists an index $N \ge 1$ such that $p \in G_N$. Since $G_N$ is open, there exists $r > 0$ such that $N_r(p) \subseteq G_N$. By Theorem 2.20 ([[neighborhoods-open-and-infinite-limit-points]]), every neighborhood of $p$ contains infinitely many points of $E$, so $G_N \cap E$ is infinite.

  On the other hand, for every $n \ge N$, we have $x_n \in F_n = X \setminus (G_1 \cup \dots \cup G_n)$, which implies $x_n \notin G_N$ (since $N \le n$). Therefore,
  $$
  G_N \cap E \subseteq \{x_1, x_2, \dots, x_{N-1}\},
  $$
  which is a finite set of at most $N - 1$ elements. This contradicts the fact that $G_N \cap E$ is infinite.

:::warrant[Completing the Contradiction]{#warrant-both-cases}
Both Case 1 and Case 2 produce a contradiction. Thus some finite subcollection of $\{G_n\}_{n=1}^\infty$—and hence of the original open cover $\{U_\alpha\}_{\alpha \in A}$—covers $X$. Therefore $X$ is compact.
:::
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Assuming $E = \{x_n : n \ge 1\}$ is automatically infinite:** Picking one point $x_n \in F_n$ for each $n$ does not force the points $x_1, x_2, \dots$ to be distinct. If $E$ is finite, the infinite-subset hypothesis cannot apply to $E$, so Case 1 must be ruled out explicitly via $F_1 \supseteq F_2 \supseteq \dots$.

2. **Assuming the limit point $p$ lies in $E$:** A limit point $p$ of $E$ belongs to $X$ and need not belong to $E$ itself. All we need is $p \in X = \bigcup_{n=1}^\infty G_n$, so $p \in G_N$ for some $N$.

3. **Confusing metric spaces with general topological spaces:** In general non-metrizable topological spaces, limit-point compactness does *not* imply compactness. Here the existence of a countable base via [[rudin-ch2-ex-24]] and [[rudin-ch2-ex-23]] depends heavily on the metric structure.
:::

:::remark[Big-Picture Insight & Connections]
Combined with Theorem 2.37 ([[infinite-subsets-of-compact-sets]]), Exercise 2.26 completes a core equivalence for **all metric spaces**. A metric space $X$ is compact if and only if every infinite subset has a limit point in $X$ (and, in Chapter 3, if and only if every sequence has a convergent subsequence).

In [[theorem-heine-borel|Theorem 2.41]], Rudin proves this equivalence specifically for subsets of $\mathbb{R}^k$. Exercises 2.22–2.26 generalize it to *all* metric spaces, showing how countable bases bridge local limit points to global finite subcovers.
:::
