---
uid: MK-FPEG9W
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-30
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۳۰ رودین — قضیهٔ رستهٔ بئر در R^k
title_en: Rudin Ex. 30 — Baire Category Theorem in R^k
aliases: []
slogan_fa: اثبات قضیهٔ رستهٔ بئر در R^k برای هر دو صورت‌بندی هم‌ارز (اجتماع شمارای مجموعه‌های بسته با درون تهی و اشتراک شمارای مجموعه‌های باز و چگال) با تقلید از برهان قضیهٔ ۲.۴۳
slogan_en: Baire Category Theorem in R^k proved via nested closed balls and compactness, together with the full equivalence of closed-union and dense-open statements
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
  - rudin-pma-3e#Ex2.30:p45-46
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - proof-uncountability-of-perfect-sets
  - theorem-heine-borel
  - cantor-intersection-theorem-compact
  - open-closed-duality-and-arbitrary-unions
  - neighborhoods-limit-points-and-open-closed-sets
rel_applies_theorem:
  - theorem-heine-borel
  - cantor-intersection-theorem-compact
  - open-closed-duality-and-arbitrary-unions
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - recursion-theorem
tags:
  - baire-category-theorem
  - dense-open-sets
  - interior
  - compactness
  - heine-borel
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.30 — Baire Category Theorem in $\mathbb{R}^k$]{#problem}
Imitate the proof of Theorem 2.43 ([[proof-uncountability-of-perfect-sets]]) to obtain the following result:

If $\mathbb{R}^k = \bigcup_{n=1}^\infty F_n$, where each $F_n$ is a closed subset of $\mathbb{R}^k$, then at least one $F_n$ has a nonempty interior.

*Equivalent statement:* If $G_n$ is a dense open subset of $\mathbb{R}^k$, for $n = 1, 2, 3, \dots$, then $\bigcap_{n=1}^\infty G_n$ is not empty (in fact, it is dense in $\mathbb{R}^k$).

*(This is a special case of Baire's theorem; see Exercise 22, Chap. 3, for the general case.)*
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
First show the equivalence between the closed-union and dense-open statements via complements $G_n = F_n^c$: a closed set $F$ has empty interior iff $G = F^c$ is dense and open. Then prove the dense-open statement by finding a point of $\bigcap_{n=1}^\infty G_n$ inside an *arbitrary* nonempty open ball $V_0 \subseteq \mathbb{R}^k$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Imitate [[proof-uncountability-of-perfect-sets|Theorem 2.43]]: because each $G_n$ is open and dense, if $B_{n-1}$ is a nonempty open ball (with $B_0 = V_0$), the intersection $B_{n-1} \cap G_n$ is nonempty and open. Pick $x_n \in B_{n-1} \cap G_n$ and choose a sufficiently small radius $r_n > 0$ so that the closed ball $\overline{B_n} \subseteq \{y \in \mathbb{R}^k : |y - x_n| \le r_n\}$ lies completely inside $B_{n-1} \cap G_n$. Then apply Heine–Borel ([[theorem-heine-borel]]) and the nested compact intersection theorem ([[cantor-intersection-theorem-compact]]).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Prove the equivalence of the closed-union and dense-open statements (using $G_n = F_n^c$ and covering $\mathbb{R}^k$ by rational translates $\mathbf{q} + V_0$ for density).

2. Fix an arbitrary nonempty open ball $V_0 \subseteq \mathbb{R}^k$, and set $B_0 = V_0$.

3. Recursively construct open balls $B_n = N_{r_n}(x_n)$ ($n \ge 1$) with $r_n > 0$ such that $K_n = \{y \in \mathbb{R}^k : |y - x_n| \le r_n\} \subseteq B_{n-1} \cap G_n$.

4. Note each $K_n$ is closed, bounded, and nonempty, hence compact by [[theorem-heine-borel]], with $K_1 \supseteq K_2 \supseteq \dots$. By [[cantor-intersection-theorem-compact]], pick $x \in \bigcap_{n=1}^\infty K_n$ to get $x \in V_0 \cap \bigcap_{n=1}^\infty G_n$, proving $\bigcap_{n=1}^\infty G_n$ is nonempty and dense.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Because every $G_n$ is open and dense, each step traps a smaller closed ball $K_n$ inside the previous open ball $B_{n-1}$ and inside $G_n$. Compactness of closed bounded balls in $\mathbb{R}^k$ then forces $\bigcap_{n=1}^\infty K_n \ne \emptyset$ inside any starting ball $V_0$.
:::

We first prove the dense-open statement directly (obtaining both nonemptiness and density of $\bigcap_{n=1}^\infty G_n$), and then prove the full equivalence with the closed-union statement.

:::::proof[Direct Proof of the Dense-Open Statement via Nested Closed Balls]{#proof-baire-dense-open}

::::step[Step 1: Reduction to Intersecting an Arbitrary Nonempty Open Ball]{#step-1 cites="neighborhoods-limit-points-and-open-closed-sets"}
Let $\{G_n\}_{n=1}^\infty$ be a sequence of dense open subsets of $\mathbb{R}^k$. To prove simultaneously that $\bigcap_{n=1}^\infty G_n \ne \emptyset$ and that $\bigcap_{n=1}^\infty G_n$ is dense in $\mathbb{R}^k$, let $V_0 = N_{r_0}(x_0)$ be an arbitrary nonempty open neighborhood in $\mathbb{R}^k$ (around an arbitrary point $x_0 \in \mathbb{R}^k$ with radius $r_0 > 0$). It suffices to prove that $V_0 \cap \bigcap_{n=1}^\infty G_n \ne \emptyset$.
::::

::::step[Step 2: Recursive Construction of Nested Closed Balls]{#step-2 uses="step-1" cites="proof-uncountability-of-perfect-sets,recursion-theorem"}
Set $B_0 = V_0$. We construct recursively a sequence of open balls $B_n = N_{r_n}(x_n)$ ($n \ge 1$) and closed balls
$$
K_n = \{y \in \mathbb{R}^k : |y - x_n| \le r_n\} \qquad (n \ge 1)
$$
satisfying $K_n \subseteq B_{n-1} \cap G_n$ for every $n \ge 1$:

* **Base step ($n = 1$):** Because $G_1$ is dense in $\mathbb{R}^k$ and $B_0$ is a nonempty open ball, $B_0 \cap G_1 \ne \emptyset$. Moreover, as the intersection of two open sets, $B_0 \cap G_1$ is open. Pick $x_1 \in B_0 \cap G_1$. By openness of $B_0 \cap G_1$, there exists $\delta_1 > 0$ such that $N_{\delta_1}(x_1) \subseteq B_0 \cap G_1$. Set $r_1 = \delta_1 / 2 > 0$ and $B_1 = N_{r_1}(x_1)$. Then
  $$
  \begin{aligned}
  B_1 \subseteq K_1 &= \{y \in \mathbb{R}^k : |y - x_1| \le r_1\} \\
                     &\subseteq N_{\delta_1}(x_1) \subseteq B_0 \cap G_1.
  \end{aligned}
  $$

* **Inductive step:** Suppose $B_n = N_{r_n}(x_n)$ ($r_n > 0$) has been constructed. Since $B_n$ is nonempty and open and $G_{n+1}$ is dense and open, $B_n \cap G_{n+1}$ is nonempty and open. Choose $x_{n+1} \in B_n \cap G_{n+1}$ and $\delta_{n+1} > 0$ such that $N_{\delta_{n+1}}(x_{n+1}) \subseteq B_n \cap G_{n+1}$. Put $r_{n+1} = \delta_{n+1} / 2 > 0$ and $B_{n+1} = N_{r_{n+1}}(x_{n+1})$. Then
  $$
  \begin{aligned}
  B_{n+1} \subseteq K_{n+1} &= \{y \in \mathbb{R}^k : |y - x_{n+1}| \le r_{n+1}\} \\
                            &\subseteq N_{\delta_{n+1}}(x_{n+1}) \subseteq B_n \cap G_{n+1}.
  \end{aligned}
  $$

:::warrant[Closedness, Boundedness, and Nesting of K_n]{#warrant-kn-compact}
For each $n \ge 1$, the complement $K_n^c = \{y \in \mathbb{R}^k : |y - x_n| > r_n\}$ is open (by the triangle inequality, if $|y - x_n| > r_n$ and $\eta = |y - x_n| - r_n > 0$, then $N_\eta(y) \subseteq K_n^c$). Hence $K_n$ is closed. Because $|x_n - x_n| = 0 \le r_n$, we have $x_n \in K_n \ne \emptyset$, and $K_n$ is bounded (contained in $N_{2r_n}(x_n)$). Furthermore, $K_{n+1} \subseteq B_n \subseteq K_n$, so $K_1 \supseteq K_2 \supseteq K_3 \supseteq \dots$.
:::
::::

::::step[Step 3: Applying Heine–Borel and Cantor's Intersection Theorem]{#step-3 uses="step-2" cites="theorem-heine-borel,cantor-intersection-theorem-compact"}
Since each $K_n$ is closed and bounded in $\mathbb{R}^k$, the Heine–Borel theorem ([[theorem-heine-borel|Theorem 2.41]]) implies that every $K_n$ is compact. By the Corollary to Cantor's Intersection Theorem ([[cantor-intersection-theorem-compact|Theorem 2.36]]), the nested sequence of nonempty compact sets $\{K_n\}_{n=1}^\infty$ has nonempty intersection:
$$
\bigcap_{n=1}^\infty K_n \ne \emptyset.
$$

Pick $x \in \bigcap_{n=1}^\infty K_n$. For every $n \ge 1$, $x \in K_n \subseteq B_{n-1} \cap G_n \subseteq G_n$, and for $n = 1$ in particular, $x \in K_1 \subseteq B_0 = V_0$. Therefore
$$
x \in V_0 \cap \bigcap_{n=1}^\infty G_n.
$$
Because $V_0 = N_{r_0}(x_0)$ was an arbitrary neighborhood of an arbitrary $x_0 \in \mathbb{R}^k$, every point of $\mathbb{R}^k$ is either in $\bigcap_{n=1}^\infty G_n$ or a limit point of it. Hence $\bigcap_{n=1}^\infty G_n$ is nonempty and dense in $\mathbb{R}^k$.

:::example[Concrete Nested Check on $K = [0, 1]$ vs. $(0, 1/n)$]
Inside the compact set $K = [0, 1] \subseteq \mathbb{R}^1$, nested nonempty closed subsets $F_n = [0, 1/n]$ are compact and satisfy $\bigcap_{n=1}^\infty [0, 1/n] = \{0\} \ne \emptyset$ (similarly, $K_n = [1/2 - 1/2^{n+1},\, 1/2 + 1/2^{n+1}]$ intersect at $\{1/2\}$). By contrast, dropping closedness (and compactness) yields nested nonempty open sets $U_n = (0, 1/n) \subseteq [0, 1]$ whose intersection $\bigcap_{n=1}^\infty (0, 1/n) = \emptyset$ is empty because $0 \notin U_n$. Thus Step 3 genuinely requires each $K_n$ to be closed and bounded.
:::
::::

:::::

:::::proof[Equivalence Between the Closed-Union and Dense-Open Statements]{#proof-baire-equivalence}

::::step[Step 4: Verifying Both Directions of the Equivalence]{#step-4 cites="open-closed-duality-and-arbitrary-unions,strategy-reexpressing-negations-and-contradiction,rudin-ch2-ex-22"}
First note a basic duality for any subset $F \subseteq \mathbb{R}^k$ and its complement $G = F^c$:
$$
\begin{aligned}
F \text{ has empty interior } (F^\circ = \emptyset)
&\iff \text{no } N_r(x) \text{ lies in } F \\
&\iff \forall x \in \mathbb{R}^k,\, \forall r > 0,\, N_r(x) \cap G \ne \emptyset \\
&\iff G \text{ is dense in } \mathbb{R}^k.
\end{aligned}
$$
Moreover, $F$ is closed if and only if $G = F^c$ is open ([[open-closed-duality-and-arbitrary-unions|Theorem 2.23]]).

* **Dense-open statement $\implies$ closed-union statement:**
  Suppose $\mathbb{R}^k = \bigcup_{n=1}^\infty F_n$ with each $F_n$ closed. Assume for the sake of contradiction that $F_n^\circ = \emptyset$ for every $n \ge 1$. Then $G_n = F_n^c$ is open and dense in $\mathbb{R}^k$ for each $n \ge 1$. By the dense-open statement, $\bigcap_{n=1}^\infty G_n \ne \emptyset$. Yet by De Morgan's law,
  $$
  \begin{aligned}
  \bigcap_{n=1}^\infty G_n &= \bigcap_{n=1}^\infty F_n^c \\
                          &= \mathbb{R}^k \setminus \bigcup_{n=1}^\infty F_n = \emptyset,
  \end{aligned}
  $$
  a contradiction. Thus at least one $F_n$ has nonempty interior.

* **Closed-union statement $\implies$ dense-open statement (nonemptiness and density):**
  Suppose $\{G_n\}_{n=1}^\infty$ are dense open subsets of $\mathbb{R}^k$, and put $F_n = G_n^c$. Each $F_n$ is closed and has $F_n^\circ = \emptyset$. By the closed-union statement, $\bigcup_{n=1}^\infty F_n \ne \mathbb{R}^k$, so taking complements yields $\bigcap_{n=1}^\infty G_n = \mathbb{R}^k \setminus \bigcup_{n=1}^\infty F_n \ne \emptyset$.

  To deduce *density* from the closed-union statement as well, suppose for contradiction that $\bigcap_{n=1}^\infty G_n$ is not dense in $\mathbb{R}^k$. Then there exists an open ball $B = N_r(x_0)$ ($r > 0$) disjoint from $\bigcap_{n=1}^\infty G_n$. Consequently,
  $$
  B \subseteq \mathbb{R}^k \setminus \bigcap_{n=1}^\infty G_n = \bigcup_{n=1}^\infty F_n.
  $$
  Since $\mathbb{Q}^k$ is countable and dense in $\mathbb{R}^k$ ([[rudin-ch2-ex-22]]), every $y \in \mathbb{R}^k$ lies within distance $r$ of some $x_0 + \mathbf{v}$ with $\mathbf{v} \in \mathbb{Q}^k$, so $y \in B + \mathbf{v}$.

  Hence $\mathbb{R}^k = \bigcup_{\mathbf{v} \in \mathbb{Q}^k} (B + \mathbf{v})$, and
  $$
  \mathbb{R}^k = \bigcup_{\mathbf{v} \in \mathbb{Q}^k} \bigcup_{n=1}^\infty (F_n + \mathbf{v}).
  $$
  Because translation $y \mapsto y + \mathbf{v}$ is an isometry, each $F_n + \mathbf{v}$ is closed with empty interior, and $\{F_n + \mathbf{v} : n \in \mathbb{N}, \mathbf{v} \in \mathbb{Q}^k\}$ is countable. This contradicts the closed-union statement, so $\bigcap_{n=1}^\infty G_n$ is dense in $\mathbb{R}^k$.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Dropping "open" from "dense open subsets":** If the sets $G_n$ are dense but *not* open, their countable intersection can be empty! For example, in $\mathbb{R}^1$, $G_1 = \mathbb{Q}$ and $G_2 = \mathbb{R}^1 \setminus \mathbb{Q}$ are both dense, yet $G_1 \cap G_2 = \emptyset$.

2. **Dropping "closed" from "closed subsets with empty interior":** The identity $\mathbb{R}^1 = \mathbb{Q} \cup (\mathbb{R}^1 \setminus \mathbb{Q})$ writes $\mathbb{R}^1$ as a countable union of sets with empty interior ($\mathbb{Q}$ is a countable union of singletons $\{q\}$). This does not violate Baire's theorem because $\mathbb{R}^1 \setminus \mathbb{Q}$ is *not* closed.

3. **Confusing $K_n = \{y : |y - x_n| \le r_n\}$ with $\overline{N_{r_n}(x_n)}$ in general spaces:** In $\mathbb{R}^k$, $\overline{N_{r_n}(x_n)}$ equals $K_n$, but in general metric spaces $\overline{N_r(x)}$ can be strictly smaller than $\{y : d(x, y) \le r\}$ (see [[pitfall-open-closed-and-ball-closure]]). Defining $r_n = \delta_n / 2$ gives $\{y : d(x_n, y) \le r_n\} \subseteq N_{\delta_n}(x_n)$ directly.
:::

:::remark[Big-Picture Insight & Connections]
Exercise 2.30 is the Euclidean case of the **Baire Category Theorem**. Notice that Theorem 2.43 ([[theorem-uncountability-of-perfect-sets]])—the uncountability of $\mathbb{R}^k$ and of every nonempty perfect set—follows immediately from Baire's theorem: if $\mathbb{R}^k = \{x_1, x_2, \dots\}$ were countable, each singleton $\{x_n\}$ would be closed with empty interior.

In Rudin Chapter 3 (Exercise 3.22), the same nested-ball strategy—with $r_n \to 0$ and Cauchy completeness replacing Heine–Borel—proves Baire's theorem for **every complete metric space**. This forms a cornerstone of functional analysis, powering the Uniform Boundedness Principle and Open Mapping Theorem.
:::
