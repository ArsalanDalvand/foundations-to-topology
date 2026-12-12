---
uid: MK-0P0377
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-19
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۱۹ رودین — جداشدگی و ناشمارایی فضاهای متری همبند
title_en: Rudin Ex. 2.19 — Separation Criteria and Uncountability of Connected Metric Spaces
aliases: []
slogan_fa: اثبات جداشدگی مجموعه‌های بستهٔ مجزا، مجموعه‌های باز مجزا و گوی‌های هم‌مرکز، و نتیجه گرفتن ناشمارا بودن هر فضای متری همبند با دست‌کم دو نقطه
slogan_en: Proving disjoint closed sets, disjoint open sets, and inner/outer radial regions are separated, and deducing uncountability of connected metric spaces
msc_primary: '54D05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.19:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - separated-sets-and-connectedness
  - closure-of-a-set-and-supremum-membership
  - neighborhoods-limit-points-and-open-closed-sets
  - metric-spaces-and-standard-examples
rel_applies_theorem:
  - separated-sets-and-connectedness
  - closure-of-a-set-and-supremum-membership
  - theorem-uncountability-of-perfect-sets
  - countable-sets-and-infinite-subsets
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - separated-sets
  - connectedness
  - metric-spaces
  - uncountability
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.19 — Separated Sets and Connected Metric Spaces]{#problem}
1. **(a)** If $A$ and $B$ are disjoint closed sets in some metric space $X$, prove that they are separated.
2. **(b)** Prove the same for disjoint open sets.
3. **(c)** Fix $p \in X$, $\delta > 0$, define $A$ to be the set of all $q \in X$ for which $d(p, q) < \delta$, define $B$ similarly, with $>$ in place of $<$. Prove that $A$ and $B$ are separated.
4. **(d)** Prove that every connected metric space with at least two points is uncountable. *Hint:* Use (c).
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Recall Rudin Definition 2.45 ([[separated-sets-and-connectedness]]): $A$ and $B$ are separated if and only if $A \cap \overline{B} = \emptyset$ and $\overline{A} \cap B = \emptyset$. For (a), use the characterization of closed sets via closures ([[closure-of-a-set-and-supremum-membership|Theorem 2.27(b)]]); for (b), use neighborhoods or closed complements.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
In (c), show that both $A = \{q \in X : d(p, q) < \delta\}$ and $B = \{q \in X : d(p, q) > \delta\}$ are open using the triangle inequality, then apply (b). In (d), take two distinct points $p, q \in X$ with $D = d(p, q) > 0$; connectedness forces every sphere $\{x \in X : d(p, x) = \delta\}$ for $\delta \in (0, D)$ to be nonempty!
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **(a)** Since $A, B$ are closed, $\overline{A} = A$ and $\overline{B} = B$, so $A \cap \overline{B} = \overline{A} \cap B = A \cap B = \emptyset$.
2. **(b)** For $x \in A$, openness yields $N_r(x) \subseteq A$, hence $N_r(x) \cap B = \emptyset$, so $x \notin \overline{B}$; symmetry gives $\overline{A} \cap B = \emptyset$.
3. **(c)** Show $A \cap B = \emptyset$ by trichotomy and verify $A, B$ are open via the triangle inequality; apply (b).
4. **(d)** Let $g(x) = d(p, x)$. By (c), for every $\delta \in (0, d(p, q))$ there must exist $x \in X$ with $d(p, x) = \delta$ (otherwise $A_\delta, B_\delta$ disconnect $X$). Thus $(0, d(p, q)) \subseteq g(X)$, which forces $X$ to be uncountable.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Disjoint open sets are separated because no point of one can be a limit point of the other, which separates $d(p, q) < \delta$ from $d(p, q) > \delta$. In a connected space with $p \neq q$, every radius $\delta \in (0, d(p, q))$ must therefore be attained on $X$, forcing $X$ to be uncountable.
:::

:::::proof[Part (a): Disjoint Closed Sets Are Separated]{#proof-part-a}

::::step[Step 1: Apply Closure Characterization of Closed Sets]{#step-a-1 cites="closure-of-a-set-and-supremum-membership,separated-sets-and-connectedness"}
Assume $A$ and $B$ are closed subsets of $X$ with $A \cap B = \emptyset$. By [[closure-of-a-set-and-supremum-membership|Theorem 2.27(b)]], a set is closed if and only if it equals its closure, so $\overline{A} = A$ and $\overline{B} = B$. Therefore

$$
A \cap \overline{B} = A \cap B = \emptyset
\qquad \text{and} \qquad
\overline{A} \cap B = A \cap B = \emptyset.
$$

By Definition 2.45 ([[separated-sets-and-connectedness]]), $A$ and $B$ are separated.
::::

:::::

:::::proof[Part (b): Disjoint Open Sets Are Separated]{#proof-part-b}

::::step[Step 1: Show Neither Open Set Meets the Closure of the Other]{#step-b-1 cites="neighborhoods-limit-points-and-open-closed-sets,closure-of-a-set-and-supremum-membership,separated-sets-and-connectedness"}
Assume $A$ and $B$ are open subsets of $X$ with $A \cap B = \emptyset$. Take any $x \in A$. Since $A$ is open, there exists $r > 0$ such that $N_r(x) \subseteq A$. Because $A \cap B = \emptyset$, it follows that $N_r(x) \cap B = \emptyset$.

In particular, $x \notin B$ and $x$ is not a limit point of $B$ (since the neighborhood $N_r(x)$ contains no point of $B$). Thus $x \notin B \cup B' = \overline{B}$. Because $x \in A$ was arbitrary, $A \cap \overline{B} = \emptyset$.

Interchanging the roles of $A$ and $B$, for every $y \in B$ there exists $r' > 0$ such that $N_{r'}(y) \subseteq B$, giving $N_{r'}(y) \cap A = \emptyset$ and hence $y \notin \overline{A}$. Thus $\overline{A} \cap B = \emptyset$, so $A$ and $B$ are separated.
::::

:::::

:::::proof[Part (c): Radial Subsets d(p, q) < delta and d(p, q) > delta Are Separated]{#proof-part-c}

::::step[Step 1: Verify Disjointness and Openness of A and B]{#step-c-1 uses="step-b-1" cites="metric-spaces-and-standard-examples,neighborhoods-limit-points-and-open-closed-sets"}
Fix $p \in X$ and $\delta > 0$, and put

$$
A = \{q \in X : d(p, q) < \delta\} = N_\delta(p), \qquad B = \{q \in X : d(p, q) > \delta\}.
$$

By trichotomy of the real order, no $q \in X$ can satisfy both $d(p, q) < \delta$ and $d(p, q) > \delta$, so $A \cap B = \emptyset$.

Next, verify that both $A$ and $B$ are open in $X$:

1. **$A$ is open:** By Theorem 2.19 ([[neighborhoods-limit-points-and-open-closed-sets]]), every neighborhood $N_\delta(p)$ is open. Explicitly, if $q \in A$, put $r = \delta - d(p, q) > 0$; for any $x \in N_r(q)$, the triangle inequality gives $d(p, x) \le d(p, q) + d(q, x) < d(p, q) + r = \delta$, so $N_r(q) \subseteq A$.
2. **$B$ is open:** Let $q \in B$, so $d(p, q) > \delta$, and set $r = d(p, q) - \delta > 0$. For any $x \in N_r(q)$, the triangle inequality gives $d(p, q) \le d(p, x) + d(x, q) < d(p, x) + r$, whence

$$
d(p, x) > d(p, q) - r = \delta,
$$

so $x \in B$. Hence $N_r(q) \subseteq B$, proving $B$ is open.

Since $A$ and $B$ are disjoint open subsets of $X$, Part (b) implies that $A$ and $B$ are separated.
::::

:::::

:::::proof[Part (d): Every Connected Metric Space with Two or More Points Is Uncountable]{#proof-part-d}

::::step[Step 1: Show Every Sphere of Radius delta in (0, d(p, q)) Is Nonempty]{#step-d-1 uses="step-c-1" cites="separated-sets-and-connectedness,strategy-reexpressing-negations-and-contradiction"}
Let $X$ be a connected metric space containing at least two distinct points $p, q \in X$ ($p \neq q$). By positivity of the metric, $D = d(p, q) > 0$.

Fix any real number $\delta \in (0, D)$, and define

$$
A_\delta = \{x \in X : d(p, x) < \delta\}, \qquad B_\delta = \{x \in X : d(p, x) > \delta\}.
$$

By Part (c), $A_\delta$ and $B_\delta$ are separated. Furthermore, $p \in A_\delta$ because $d(p, p) = 0 < \delta$, and $q \in B_\delta$ because $d(p, q) = D > \delta$; hence both $A_\delta$ and $B_\delta$ are nonempty.

Suppose for contradiction that no point $x \in X$ satisfies $d(p, x) = \delta$. Then for every $x \in X$, either $d(p, x) < \delta$ or $d(p, x) > \delta$, so $X = A_\delta \cup B_\delta$. This expresses $X$ as the union of two nonempty separated sets, contradicting the connectedness of $X$. Therefore, for every $\delta \in (0, D)$, there exists at least one $x \in X$ with $d(p, x) = \delta$.
::::

::::step[Step 2: Deduce Uncountability of X from the Distance Image]{#step-d-2 uses="step-d-1" cites="theorem-uncountability-of-perfect-sets,countable-sets-and-infinite-subsets"}
Define $g : X \to \mathbb{R}$ by $g(x) = d(p, x)$. Step 1 shows that $(0, D) \subseteq g(X)$.

Now $[D/4, 3D/4] \subseteq (0, D)$ is a nonempty perfect subset of $\mathbb{R}^1$ (closed, bounded, and every point is a limit point), so $[D/4, 3D/4]$ is uncountable by [[theorem-uncountability-of-perfect-sets|Theorem 2.43]], and hence $(0, D)$ is uncountable by Theorem 2.8 ([[countable-sets-and-infinite-subsets]]).

If $X$ were finite or countable, then $g(X) = \{g(x) : x \in X\}$ would be at most countable (being either finite or a list $\{g(x_1), g(x_2), \dots\}$ indexed by $\mathbb{N}$). However, $(0, D) \subseteq g(X)$ would then force $(0, D)$ to be at most countable by Theorem 2.8, a contradiction. Therefore $X$ is uncountable.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Using a single $\delta$ vs. varying $\delta \in (0, D)$:** Part (c) shows $A_\delta$ and $B_\delta$ are separated for one fixed $\delta$. Part (d) requires applying Part (c) to **every** $\delta \in (0, D)$ to sweep out the uncountable interval $(0, D)$ in the range of $x \mapsto d(p, x)$.
2. **Omitting the "at least two points" hypothesis in (d):** A one-point metric space $X = \{p\}$ (and the empty space $\emptyset$) is vacuously connected, yet finite! The hypothesis $p \neq q$ is essential to guarantee $D = d(p, q) > 0$ so that $(0, D)$ is nonempty.
3. **Forgetting to check $A_\delta \neq \emptyset$ and $B_\delta \neq \emptyset$:** Disconnectedness requires $X = A_\delta \cup B_\delta$ with **nonempty** separated sets. Checking $p \in A_\delta$ and $q \in B_\delta$ is mandatory.
:::

:::remark[Big-Picture Insight & Connections]
Part (d) reveals a striking structural contrast between countable metric spaces and connected metric spaces: **no countable metric space with more than one point can ever be connected**. In particular, $\mathbb{Q}$, $\mathbb{Z}$, and every countable subset of $\mathbb{R}^k$ with at least two points is disconnected (in fact, totally disconnected).

Notice also that the proof of (d) secretly constructs a continuous real-valued function $g(x) = d(p, x)$ and establishes its Intermediate Value Property using only Chapter 2 topology, foreshadowing Theorem 4.22.
:::
