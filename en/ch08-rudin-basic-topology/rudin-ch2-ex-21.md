---
uid: MK-75AT18
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-21
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۲۱ رودین — مجموعه‌های جداشده، پارهٔ خط و همبندی مجموعه‌های محدب در R^k
title_en: Rudin Ex. 2.21 — Separated Sets, Line Segments, and Connectedness of Convex Sets
aliases: []
slogan_fa: پیش‌تصویر دو مجموعهٔ جداشده در R^k روی یک خط در R^1 جداشده می‌ماند و در نتیجه هر مجموعهٔ محدب در R^k همبند است
slogan_en: Preimages of separated sets along a line segment remain separated in R^1, forcing every convex subset of R^k to be connected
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
  - rudin-pma-3e#Ex2.21:p44-45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - separated-sets-and-connectedness
  - theorem-connected-subsets-of-r
  - metric-spaces-and-standard-examples
  - closure-of-a-set-and-supremum-membership
rel_applies_theorem:
  - theorem-connected-subsets-of-r
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-proving-existential-goals
tags:
  - separated-sets
  - connectedness
  - convex-set
  - euclidean-space
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.21 — Separated Sets along a Line and Connectedness of Convex Sets]{#problem}
Let $A$ and $B$ be separated subsets of some $\mathbb{R}^k$, suppose $\mathbf{a} \in A$, $\mathbf{b} \in B$, and define

$$
\mathbf{p}(t) = (1 - t)\mathbf{a} + t\mathbf{b}
$$

for $t \in \mathbb{R}^1$. Put $A_0 = \mathbf{p}^{-1}(A)$ and $B_0 = \mathbf{p}^{-1}(B)$. [Thus $t \in A_0$ if and only if $\mathbf{p}(t) \in A$.]

**(a)** Prove that $A_0$ and $B_0$ are separated subsets of $\mathbb{R}^1$.

**(b)** Prove that there exists $t_0 \in (0, 1)$ such that $\mathbf{p}(t_0) \notin A \cup B$.

**(c)** Prove that every convex subset of $\mathbb{R}^k$ is connected.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
First observe that $\mathbf{a} \in A$ and $\mathbf{b} \in B$ with $A, B$ separated implies $A \cap B = \emptyset$, so $\mathbf{a} \neq \mathbf{b}$ and $d = |\mathbf{b} - \mathbf{a}| > 0$. Moreover, for any $s, t \in \mathbb{R}^1$, the affine map $\mathbf{p}$ scales distances by the constant factor $d$: $|\mathbf{p}(s) - \mathbf{p}(t)| = |s - t|\,|\mathbf{b} - \mathbf{a}|$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
For **(a)**, show directly from the definition of closure and limit points that $\mathbf{p}(\overline{A_0}) \subseteq \overline{A}$ and $\mathbf{p}(\overline{B_0}) \subseteq \overline{B}$ (without needing Chapter 4 continuity theorems). For **(b)**, note that $0 \in A_0$ and $1 \in B_0$; if $[0, 1] \subseteq A_0 \cup B_0$, then $A_0 \cap [0, 1]$ and $B_0 \cap [0, 1]$ would separate $[0, 1]$, contradicting [[theorem-connected-subsets-of-r]]. For **(c)**, argue by contradiction: if a convex set $E$ splits into nonempty separated sets $A$ and $B$, pick $\mathbf{a} \in A$ and $\mathbf{b} \in B$ and apply **(b)**.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Compute $|\mathbf{p}(s) - \mathbf{p}(t)| = d|s - t|$ with $d = |\mathbf{b} - \mathbf{a}| > 0$, and deduce that $t \in \overline{B_0} \implies \mathbf{p}(t) \in \overline{B}$ (and symmetrically for $A_0, A$), yielding $A_0 \cap \overline{B_0} = \emptyset$ and $\overline{A_0} \cap B_0 = \emptyset$.
2. For (b), assume $\mathbf{p}(t) \in A \cup B$ for all $t \in (0, 1)$, so $[0, 1] = (A_0 \cap [0, 1]) \cup (B_0 \cap [0, 1])$, contradicting that $[0, 1]$ is connected by Rudin Theorem 2.47.
3. For (c), assume a convex set $E \subseteq \mathbb{R}^k$ satisfies $E = A \cup B$ with $A, B$ nonempty and separated; pick $\mathbf{a} \in A, \mathbf{b} \in B$ and obtain $\mathbf{p}(t_0) \in E \setminus (A \cup B)$ from (b), a contradiction.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
The affine map $\mathbf{p}(t) = (1 - t)\mathbf{a} + t\mathbf{b}$ scales distances by the positive constant $d = |\mathbf{b} - \mathbf{a}|$, pulling separated sets in $\mathbb{R}^k$ back to separated sets in $\mathbb{R}^1$. Because $[0, 1]$ is connected, no segment joining $A$ and $B$ can stay inside $A \cup B$.
:::

:::::proof[Complete Proof of Parts (a), (b), and (c)]{#proof-ex21}

::::step[Step 1: Distance Scaling Along the Line Map]{#step-1 cites="euclidean-space-inner-product-and-norm,separated-sets-and-connectedness"}
Because $A$ and $B$ are separated subsets of $\mathbb{R}^k$, we have $A \cap \overline{B} = \emptyset$ and $\overline{A} \cap B = \emptyset$. Since $A \subseteq \overline{A}$ ([[closure-of-a-set-and-supremum-membership]]), it follows that $A \cap B \subseteq \overline{A} \cap B = \emptyset$, so $A$ and $B$ are disjoint. In particular, $\mathbf{a} \in A$ and $\mathbf{b} \in B$ imply $\mathbf{a} \neq \mathbf{b}$, so

$$
d = |\mathbf{b} - \mathbf{a}| > 0.
$$

For any $s, t \in \mathbb{R}^1$, we compute

$$
|\mathbf{p}(s) - \mathbf{p}(t)|
= \bigl|((1 - s)\mathbf{a} + s\mathbf{b}) - ((1 - t)\mathbf{a} + t\mathbf{b})\bigr|
= |(s - t)(\mathbf{b} - \mathbf{a})|
= d\,|s - t|.
$$
::::

::::step[Step 2: Proof of (a) — $A_0$ and $B_0$ Are Separated in $\mathbb{R}^1$]{#step-2 uses="step-1" cites="neighborhoods-limit-points-and-open-closed-sets,closure-of-a-set-and-supremum-membership"}
We first prove that if $t \in \overline{B_0}$, then $\mathbf{p}(t) \in \overline{B}$ (i.e., $\mathbf{p}(\overline{B_0}) \subseteq \overline{B}$). Let $t \in \overline{B_0} = B_0 \cup B_0'$.

* If $t \in B_0$, then $\mathbf{p}(t) \in B \subseteq \overline{B}$ by definition of $B_0 = \mathbf{p}^{-1}(B)$.
* If $t \in B_0'$, let $r > 0$ be arbitrary. Since $d > 0$, the radius $\delta = r/d$ is positive. Because $t$ is a limit point of $B_0$, the neighborhood $N_\delta(t) = (t - \delta, t + \delta)$ in $\mathbb{R}^1$ contains a point $s \in B_0$ with $s \neq t$. Then $0 < |s - t| < \delta$, and by Step 1,

$$
0 < |\mathbf{p}(s) - \mathbf{p}(t)| = d\,|s - t| < d \cdot \frac{r}{d} = r.
$$

Because $s \in B_0$, we have $\mathbf{p}(s) \in B$, and the strict lower bound $|\mathbf{p}(s) - \mathbf{p}(t)| > 0$ ensures $\mathbf{p}(s) \neq \mathbf{p}(t)$. Since $r > 0$ was arbitrary, every neighborhood $N_r(\mathbf{p}(t))$ in $\mathbb{R}^k$ contains a point of $B$ distinct from $\mathbf{p}(t)$; hence $\mathbf{p}(t) \in B' \subseteq \overline{B}$.

Thus $\mathbf{p}(\overline{B_0}) \subseteq \overline{B}$ in all cases. Now suppose for contradiction that $t \in A_0 \cap \overline{B_0}$. Then $\mathbf{p}(t) \in A$ (since $t \in A_0$) and $\mathbf{p}(t) \in \overline{B}$ (since $t \in \overline{B_0}$), whence $\mathbf{p}(t) \in A \cap \overline{B}$, contradicting $A \cap \overline{B} = \emptyset$. Therefore

$$
A_0 \cap \overline{B_0} = \emptyset.
$$

Interchanging the roles of $A$ and $B$ (and $A_0$ and $B_0$) gives $\mathbf{p}(\overline{A_0}) \subseteq \overline{A}$ by the exact same argument, whence $\overline{A_0} \cap B_0 = \emptyset$ because $\overline{A} \cap B = \emptyset$. Thus $A_0$ and $B_0$ are separated subsets of $\mathbb{R}^1$.
::::

::::step[Step 3: Proof of (b) — Existence of a Point Outside $A \cup B$ on the Segment]{#step-3 uses="step-2" cites="theorem-connected-subsets-of-r,separated-sets-and-connectedness"}
Note that $\mathbf{p}(0) = \mathbf{a} \in A$ and $\mathbf{p}(1) = \mathbf{b} \in B$, so $0 \in A_0$ and $1 \in B_0$.

Suppose for the sake of contradiction that $\mathbf{p}(t) \in A \cup B$ for every $t \in (0, 1)$. Together with $0 \in A_0$ and $1 \in B_0$, this means $\mathbf{p}(t) \in A \cup B$ for every $t \in [0, 1]$, i.e., $[0, 1] \subseteq A_0 \cup B_0$. Set

$$
A_1 = A_0 \cap [0, 1], \qquad B_1 = B_0 \cap [0, 1].
$$

Then:
1. $0 \in A_1$ and $1 \in B_1$, so $A_1$ and $B_1$ are nonempty.
2. $[0, 1] = [0, 1] \cap (A_0 \cup B_0) = A_1 \cup B_1$.
3. Because $A_1 \subseteq A_0$ and $B_1 \subseteq B_0$, we have $\overline{A_1} \subseteq \overline{A_0}$ and $\overline{B_1} \subseteq \overline{B_0}$, so

$$
\begin{aligned}
A_1 \cap \overline{B_1} &\subseteq A_0 \cap \overline{B_0} = \emptyset, \\
\overline{A_1} \cap B_1 &\subseteq \overline{A_0} \cap B_0 = \emptyset.
\end{aligned}
$$

Thus $[0, 1]$ is the union of two nonempty separated subsets $A_1$ and $B_1$, meaning $[0, 1]$ is not connected. However, $[0, 1]$ is an interval (if $x, y \in [0, 1]$ and $x < z < y$, then $0 \le x < z < y \le 1$, so $z \in [0, 1]$), which is connected by [[theorem-connected-subsets-of-r|Rudin Theorem 2.47]]. This contradiction proves that there exists $t_0 \in (0, 1)$ such that $\mathbf{p}(t_0) \notin A \cup B$.
::::

::::step[Step 4: Proof of (c) — Every Convex Subset of $\mathbb{R}^k$ Is Connected]{#step-4 uses="step-3" cites="metric-spaces-and-standard-examples,separated-sets-and-connectedness"}
Let $E \subseteq \mathbb{R}^k$ be convex: by [[metric-spaces-and-standard-examples|Rudin Definition 2.17]], whenever $\mathbf{a}, \mathbf{b} \in E$ and $0 < t < 1$, the point $(1 - t)\mathbf{a} + t\mathbf{b}$ lies in $E$.

Suppose for the sake of contradiction that $E$ is not connected. By [[separated-sets-and-connectedness|Rudin Definition 2.45]], there exist nonempty separated subsets $A, B \subseteq \mathbb{R}^k$ such that $E = A \cup B$. Choose $\mathbf{a} \in A$ and $\mathbf{b} \in B$. Since $A \subseteq E$ and $B \subseteq E$, we have $\mathbf{a}, \mathbf{b} \in E$.

Applying part (b) to the separated sets $A, B$ and points $\mathbf{a} \in A, \mathbf{b} \in B$, we obtain $t_0 \in (0, 1)$ such that

$$
\mathbf{p}(t_0) = (1 - t_0)\mathbf{a} + t_0\mathbf{b} \notin A \cup B = E.
$$

On the other hand, because $E$ is convex, $\mathbf{a}, \mathbf{b} \in E$, and $0 < t_0 < 1$, we must have $\mathbf{p}(t_0) \in E$, a contradiction. Therefore $E$ is connected.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Using continuity theorems prematurely:** In Rudin Chapter 2, continuous functions have not yet been defined (that happens in Chapter 4). Using $|\mathbf{p}(s) - \mathbf{p}(t)| = |\mathbf{b} - \mathbf{a}|\,|s - t|$ keeps the proof of (a) strictly inside Chapter 2 metric topology.

2. **Forgetting $\mathbf{a} \neq \mathbf{b}$ before dividing by $|\mathbf{b} - \mathbf{a}|$:** Choosing $\delta = r / |\mathbf{b} - \mathbf{a}|$ requires $|\mathbf{b} - \mathbf{a}| > 0$. This holds because $A$ and $B$ are separated (hence disjoint), so $\mathbf{a} \in A$ and $\mathbf{b} \in B$ cannot coincide.

3. **Confusing closures in $[0, 1]$ vs. $\mathbb{R}^1$:** Because $[0, 1]$ is closed, closures of $A_1, B_1$ in $\mathbb{R}^1$ lie inside $[0, 1]$. Even better, monotonicity of closure ($A_1 \subseteq A_0 \implies \overline{A_1} \subseteq \overline{A_0}$) directly transfers separation from $A_0, B_0$ to $A_1, B_1$.
:::

:::remark[Big-Picture Insight & Connections]
This exercise gives the metric-space mechanism behind path-connectedness implying connectedness in $\mathbb{R}^k$: a segment $\mathbf{p}([0, 1])$ behaves topologically like $[0, 1]$, so it cannot jump across a separation $A \cup B$.

In particular, every open ball, closed ball, $k$-cell, and $\mathbb{R}^k$ itself—all shown convex in [[metric-spaces-and-standard-examples]]—is automatically connected.
:::
