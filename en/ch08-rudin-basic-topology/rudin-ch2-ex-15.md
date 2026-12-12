---
uid: MK-9V62JD
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-15
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۱۵ رودین — شکست قضیهٔ اشتراک کانتور بدون فشردگی
title_en: Rudin Ex. 2.15 — Failure of Theorem 2.36 and Corollary Without Compactness
aliases: []
slogan_fa: ارائهٔ مثال‌های نقض صریح در R^1 برای نشان دادن اینکه جایگزینی «فشرده» با «بسته» یا «کران‌دار» در قضیهٔ ۲.۳۶ و نتیجهٔ آن نادرست است
slogan_en: Explicit counterexamples in R^1 showing Theorem 2.36 and its Corollary fail when compact is replaced by closed or by bounded
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.15:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - cantor-intersection-theorem-compact
  - archimedean-property-and-density-of-q
  - open-closed-duality-and-arbitrary-unions
rel_applies_theorem:
  - cantor-intersection-theorem-compact
  - theorem-heine-borel
rel_uses_technique:
  - strategy-proving-existential-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - compactness
  - cantor-intersection
  - counterexamples
  - finite-intersection-property
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.15 — Failure of Theorem 2.36 Without Compactness]{#problem}
Show that Theorem 2.36 and its Corollary ([[cantor-intersection-theorem-compact]]) become false (in $\mathbb{R}^1$, for example) if the word "compact" is replaced by "closed" or by "bounded."
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Recall that Theorem 2.36 concerns collections with the finite intersection property (FIP), while its Corollary concerns decreasing nested sequences $K_1 \supseteq K_2 \supseteq K_3 \supseteq \cdots$ of nonempty sets. Any nested decreasing sequence of nonempty sets automatically satisfies FIP, so a single nested counterexample refutes both the Corollary and Theorem 2.36 simultaneously.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
By the Heine–Borel theorem ([[theorem-heine-borel|Theorem 2.41]]), compact subsets of $\mathbb{R}^1$ are precisely the sets that are both closed and bounded. To break compactness while keeping closedness, let the sets escape to $+\infty$; to break compactness while keeping boundedness, omit a common limit point at the boundary.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. For "closed" in place of "compact," test $F_n = [n, \infty)$ for $n = 1, 2, 3, \dots$ in $\mathbb{R}^1$: show each $F_n$ is nonempty and closed, $F_n \supseteq F_{n+1}$, and use the Archimedean property ([[archimedean-property-and-density-of-q|Theorem 1.20(a)]]) to prove $\bigcap_{n=1}^\infty F_n = \emptyset$.
2. For "bounded" in place of "compact," test $K_n = (0, 1/n)$ for $n = 1, 2, 3, \dots$ in $\mathbb{R}^1$: show each $K_n$ is nonempty and bounded, $K_n \supseteq K_{n+1}$, and use the Archimedean property to prove $\bigcap_{n=1}^\infty K_n = \emptyset$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

We construct two explicit nested decreasing sequences of nonempty subsets of $X = \mathbb{R}^1$ (with the standard Euclidean metric $d(x, y) = |x - y|$). Note first that for any nested decreasing sequence $S_1 \supseteq S_2 \supseteq S_3 \supseteq \cdots$ of nonempty sets, every finite subcollection $\{S_{n_1}, \dots, S_{n_m}\}$ satisfies

$$
S_{n_1} \cap \dots \cap S_{n_m} = S_N \neq \emptyset, \qquad N = \max\{n_1, \dots, n_m\},
$$

so refuting the modified Corollary immediately refutes the modified Theorem 2.36 as well.

:::tip[Key Insight]
In $\mathbb{R}^1$, compactness requires both closedness and boundedness, so dropping either property lets a nested sequence escape to an empty intersection. Closed rays $[n, \infty)$ escape to $+\infty$, while bounded open intervals $(0, 1/n)$ leak out through the missing limit point $0$.
:::

:::::proof[Part 1: Replacing "Compact" by "Closed"]{#proof-closed}

::::step[Step 1: Define the Sequence and Verify Nonemptiness and Closedness]{#step-closed-1 cites="neighborhoods-limit-points-and-open-closed-sets,open-closed-duality-and-arbitrary-unions"}
For each $n \in \{1, 2, 3, \dots\}$, define

$$
F_n = [n, \infty) = \{x \in \mathbb{R} : x \ge n\}.
$$

Each $F_n$ is nonempty because $n \in F_n$. To show that $F_n$ is closed in $\mathbb{R}^1$, we verify that its complement $F_n^c = (-\infty, n)$ is open. Let $x \in F_n^c$, so $x < n$, and set $r = n - x > 0$. For any $y \in N_r(x)$, we have $|y - x| < r = n - x$, whence $y < x + (n - x) = n$, so $y \in F_n^c$. Thus $N_r(x) \subseteq F_n^c$, proving $F_n^c$ is open and hence $F_n$ is closed (Theorem 2.23).
::::

::::step[Step 2: Verify Nesting and Empty Total Intersection]{#step-closed-2 uses="step-closed-1" cites="archimedean-property-and-density-of-q"}
If $x \in F_{n+1}$, then $x \ge n + 1 > n$, so $x \in F_n$. Hence $F_n \supseteq F_{n+1}$ for all $n \ge 1$, and every finite subcollection of $\{F_n\}_{n=1}^\infty$ has nonempty intersection.

Suppose for contradiction that there exists $x \in \bigcap_{n=1}^\infty F_n$. Then $x \ge n$ for every positive integer $n$. However, by the Archimedean property of $\mathbb{R}$ ([[archimedean-property-and-density-of-q|Theorem 1.20(a)]]), taking $1 > 0$ and $x \in \mathbb{R}$ yields a positive integer $n$ such that $n \cdot 1 > x$, contradicting $x \ge n$. Therefore $\bigcap_{n=1}^\infty F_n = \emptyset$. Both Theorem 2.36 and its Corollary fail when "compact" is replaced by "closed."
::::

:::::

:::::proof[Part 2: Replacing "Compact" by "Bounded"]{#proof-bounded}

::::step[Step 1: Define the Sequence and Verify Nonemptiness and Boundedness]{#step-bounded-1 cites="neighborhoods-limit-points-and-open-closed-sets"}
For each $n \in \{1, 2, 3, \dots\}$, define

$$
K_n = \left(0, \frac{1}{n}\right) = \left\{x \in \mathbb{R} : 0 < x < \frac{1}{n}\right\}.
$$

Each $K_n$ is nonempty because $\frac{1}{2n} \in K_n$. Furthermore, each $K_n$ is bounded in $\mathbb{R}^1$: for every $x \in K_n$, we have $0 < x < \frac{1}{n} \le 1$, so $d(x, 0) = |x| < 1$, meaning $K_n \subseteq N_1(0)$.
::::

::::step[Step 2: Verify Nesting and Empty Total Intersection]{#step-bounded-2 uses="step-bounded-1" cites="archimedean-property-and-density-of-q"}
Because $0 < \frac{1}{n+1} < \frac{1}{n}$ for every $n \ge 1$, we have $K_n \supseteq K_{n+1}$, and hence every finite subcollection of $\{K_n\}_{n=1}^\infty$ has nonempty intersection.

Suppose for contradiction that there exists $x \in \bigcap_{n=1}^\infty K_n$. Then $0 < x < \frac{1}{n}$ for all $n \ge 1$. Since $x > 0$, the Archimedean property ([[archimedean-property-and-density-of-q|Theorem 1.20(a)]]) provides a positive integer $n$ such that $nx > 1$, so $\frac{1}{n} < x$, contradicting $x < \frac{1}{n}$. Thus $\bigcap_{n=1}^\infty K_n = \emptyset$. Both Theorem 2.36 and its Corollary fail when "compact" is replaced by "bounded."
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Using a non-nested family with empty finite intersections:** Any counterexample to Theorem 2.36 must satisfy the finite intersection property (every finite subcollection has nonempty intersection); for instance, $F_1 = [0, 1]$ and $F_2 = [2, 3]$ does not qualify because $F_1 \cap F_2 = \emptyset$.
2. **Choosing $[0, 1/n]$ instead of $(0, 1/n)$ in Part 2:** The intervals $[0, 1/n]$ are both closed and bounded (hence compact in $\mathbb{R}^1$), and their intersection is $\{0\} \neq \emptyset$. You must leave out the common limit point $0$ so that the sets are bounded without being closed.
:::

:::remark[Big-Picture Insight & Connections]
By the Heine–Borel theorem ([[theorem-heine-borel|Theorem 2.41]]), compactness in $\mathbb{R}^k$ splits cleanly into two halves: **closedness** and **boundedness**. This exercise demonstrates that neither half alone suffices for Cantor's intersection property: $F_n = [n, \infty)$ keeps closedness while failing boundedness ("mass escapes to infinity"), whereas $K_n = (0, 1/n)$ keeps boundedness while failing closedness ("mass escapes through a missing boundary point"). In incomplete metric spaces such as $\mathbb{Q}$, even closedness and boundedness together fail to ensure compactness or Cantor's intersection property (see [[rudin-ch2-ex-16|Exercise 2.16]] and [[pitfall-closed-bounded-not-compact]]).
:::
