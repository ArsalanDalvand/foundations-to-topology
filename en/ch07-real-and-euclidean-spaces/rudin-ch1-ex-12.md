---
uid: MK-3T9X7K
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-12
status: canonical
schema_version: 2.0.0
lang: en
title_fa: «تمرین ۱.۱۲ رودین — تعمیم نامساوی مثلثی به مجموع n جمله در C»
title_en: "Rudin Ex. 1.12 — Generalized Triangle Inequality in C"
slogan_fa: اثبات نامساوی مثلثی تعمیم‌یافته برای مجموع متناهی n عدد مختلط به کمک استقرای ریاضی از پایه n = 1 و نامساوی دوجمله‌ای
slogan_en: Proving the n-term triangle inequality in C by induction from the n = 2 base inequality.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
sources:
  - rudin-pma-3e#Ch1.Ex12:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
  - principle-of-mathematical-induction
rel_applies_theorem:
  - complex-field-and-modulus
rel_uses_technique:
  - principle-of-mathematical-induction
tags:
  - complex-numbers
  - triangle-inequality
  - mathematical-induction
  - rudin
  - stage1-english
---

:::question[Exercise 1.12 — Generalized Triangle Inequality]{#problem}
If :hyp[$z_1, \dots, z_n$ are complex numbers ($n \in \mathbb{N}$)]{#H1}, prove that
$$
|z_1 + z_2 + \cdots + z_n| \le |z_1| + |z_2| + \cdots + |z_n|.
$$
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Formulate the claim as a universally quantified predicate $P(n)$ over positive integers $n \ge 1$ (remembering that $P(n)$ quantifies over *all* $n$-tuples $(z_1, \dots, z_n) \in \mathbb{C}^n$).
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Group the sum of $n + 1$ complex numbers as $(z_1 + \cdots + z_n) + z_{n+1}$ by associativity of addition, then apply the two-term triangle inequality (Rudin Theorem 1.33(e) in [[complex-field-and-modulus]]) once.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Verify the base case $n = 1$ (and note $n = 2$ is Theorem 1.33(e)).
2. Assume $P(n)$ holds for all $z_1, \dots, z_n \in \mathbb{C}$.
3. For arbitrary $z_1, \dots, z_{n+1} \in \mathbb{C}$, write $u = z_1 + \cdots + z_n$, apply $|u + z_{n+1}| \le |u| + |z_{n+1}|$, and apply the induction hypothesis to $|u|$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Treat $\sum_{k=1}^n z_k$ as a single complex number $u$; then each inductive step needs only one application of the two-term triangle inequality to $u + z_{n+1}$.
:::

:::::proof[Proof by Mathematical Induction from the Two-Term Case]

::::step[Step 1: Formulate the Inductive Predicate P(n) and Verify the Base Case]{uses="H1" cites="principle-of-mathematical-induction,complex-field-and-modulus"}
For each positive integer $n \ge 1$, let $P(n)$ denote the statement:
$$
\forall z_1, \dots, z_n \in \mathbb{C}, \qquad \left|\sum_{k=1}^n z_k\right| \le \sum_{k=1}^n |z_k|.
$$

* **Base case ($n = 1$):** For any $z_1 \in \mathbb{C}$, the left-hand side is $|z_1|$ and the right-hand side is $|z_1|$, so $|z_1| \le |z_1|$ holds with equality.
* *(Two-term foundation, $n = 2$):* By Rudin Theorem 1.33(e) in [[complex-field-and-modulus]], $|z_1 + z_2| \le |z_1| + |z_2|$ holds for all $z_1, z_2 \in \mathbb{C}$.
::::

::::step[Step 2: Execute the Inductive Step from n to n + 1]{uses="H1" cites="complex-field-and-modulus,field-axioms-and-arithmetic-props,ordered-field-and-order-props"}
Fix $n \ge 1$ and assume $P(n)$ holds (the induction hypothesis). Let $z_1, \dots, z_n, z_{n+1} \in \mathbb{C}$ be arbitrary. By associativity of addition in the field $\mathbb{C}$ ([[field-axioms-and-arithmetic-props]]), set
$$
u = \sum_{k=1}^n z_k \in \mathbb{C}, \qquad \text{so that} \qquad \sum_{k=1}^{n+1} z_k = u + z_{n+1}.
$$
Applying the two-term triangle inequality (Theorem 1.33(e) in [[complex-field-and-modulus]]) to the pair $u, z_{n+1} \in \mathbb{C}$ gives
$$
\begin{aligned}
\left|\sum_{k=1}^{n+1} z_k\right| &= |u + z_{n+1}| \\
&\le |u| + |z_{n+1}| = \left|\sum_{k=1}^n z_k\right| + |z_{n+1}|.
\end{aligned}
$$

By the induction hypothesis $P(n)$, we have $\left|\sum_{k=1}^n z_k\right| \le \sum_{k=1}^n |z_k|$. Adding $|z_{n+1}|$ to both sides (translation invariance in $\mathbb{R}$, Definition 1.17(i) in [[ordered-field-and-order-props]]) and using transitivity of $\le$ yields
$$
\left|\sum_{k=1}^{n+1} z_k\right| \le \sum_{k=1}^n |z_k| + |z_{n+1}| = \sum_{k=1}^{n+1} |z_k|.
$$
Hence $P(n+1)$ holds.

:::warrant[Why is the n = 2 case needed inside the inductive step rather than only as a second base case?]
Going from $n = 1$ to $n = 2$ is not an arithmetic consequence of $P(1)$; it is Theorem 1.33(e). In fact, *every* inductive transition $P(n) \implies P(n+1)$ invokes the $n = 2$ inequality once on the two-term sum $u + z_{n+1}$.
:::
::::

::::step[Step 3: Conclude by Mathematical Induction]{cites="principle-of-mathematical-induction"}
Since both the base case $P(1)$ and the implication $P(n) \implies P(n+1)$ for all $n \ge 1$ hold, the principle of mathematical induction ([[principle-of-mathematical-induction]]) implies that $P(n)$ is true for all positive integers $n \ge 1$. $\blacksquare$
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Using a fixed tuple in the induction hypothesis:** $P(n)$ must quantify over *all* $z_1, \dots, z_n \in \mathbb{C}$ before passing to $n + 1$, although here $z_1, \dots, z_n$ remain unchanged in $u = \sum_{k=1}^n z_k$ (see [[pitfall-induction-base-and-step-errors]]).
2. **Omitting the appeal to Theorem 1.33(e):** One cannot prove $P(n+1)$ from $P(n)$ without invoking the $n = 2$ triangle inequality on $\left(\sum_{k=1}^n z_k\right) + z_{n+1}$.
3. **Squaring the $n$-term sum directly:** Squaring $\left|\sum_{k=1}^n z_k\right|^2$ generates $n(n-1)/2$ cross terms $2\operatorname{Re}(z_j\overline{z_k})$, which works via Theorem 1.33(d) but is needlessly cumbersome compared with induction from $n = 2$.
:::

:::remark[Big-Picture Insight & Connections]
Geometrically in $\mathbb{C} \cong \mathbb{R}^2$, the inequality states that the direct displacement from $0$ to $\sum_{k=1}^n z_k$ has length at most the total length of the $n$-step polygonal path formed by $z_1, \dots, z_n$. The same inductive proof works verbatim in every normed space (including $\mathbb{R}^k$ via Rudin Theorem 1.37(e)), and forms the finite-sum backbone of absolute convergence tests for infinite series and integral bounds in later chapters.
:::
