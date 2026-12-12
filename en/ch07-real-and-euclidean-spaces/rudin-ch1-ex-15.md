---
uid: MK-5X9F38
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-15
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۱.۱۵ رودین — شرط تساوی در نامساوی کوشی–شوارتز
title_en: Rudin Ex. 1.15 — Equality Condition in the Cauchy–Schwarz Inequality
aliases: []
slogan_fa: مشخص‌سازی کامل تساوی در نامساوی شوارتز با چندجمله‌ای مجموع مربعات قضیهٔ ۱.۳۵ و هم‌ارزی آن با وابستگی خطی
slogan_en: Complete characterization of equality in Schwarz's inequality via Theorem 1.35's sum-of-squares identity and linear dependence
msc_primary: '26D15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex1.15:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - complex-field-and-modulus
  - theorem-complex-schwarz-inequality
  - proof-complex-schwarz-inequality
rel_applies_theorem:
  - theorem-complex-schwarz-inequality
  - theorem-cauchy-schwarz-and-triangle-inequality
rel_uses_technique:
  - strategy-conjunction-and-biconditional-proofs
  - strategy-disjunction-and-proof-by-cases
tags:
  - cauchy-schwarz
  - complex-numbers
  - linear-dependence
  - inequality
  - rudin-ch1
  - stage1-english
---

:::question[Exercise 1.15 — Equality in the Schwarz Inequality]{#problem}
Under what conditions does equality hold in the Schwarz inequality ([[theorem-complex-schwarz-inequality|Theorem 1.35]])? That is, for complex numbers $a_1, \dots, a_n$ and $b_1, \dots, b_n$, characterize completely when

$$
\begin{aligned}
\left| \sum_{j=1}^n a_j \overline{b_j} \right|^2
= \left( \sum_{j=1}^n |a_j|^2 \right) \left( \sum_{j=1}^n |b_j|^2 \right).
\end{aligned}
$$
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Revisit [[proof-complex-schwarz-inequality|Theorem 1.35]] and inspect where the inequality $\ge 0$ enters. Define $A = \sum_{j=1}^n |a_j|^2$, $B = \sum_{j=1}^n |b_j|^2$, and $C = \sum_{j=1}^n a_j \overline{b_j}$. Separate the edge case $B = 0$ from the main case $B > 0$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
When $B > 0$, Rudin's algebraic identity states that $\sum_{j=1}^n |B a_j - C b_j|^2 = B(AB - |C|^2)$. A finite sum of nonnegative real numbers vanishes if and only if each summand vanishes individually.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Assume $|C|^2 = AB$. If $B = 0$, deduce $b_j = 0$ for every $j$. If $B > 0$, conclude $B a_j - C b_j = 0$ for every $j$, giving $a_j = \lambda b_j$ with $\lambda = C/B$.
2. Conversely, assume either all $b_j = 0$ or $a_j = \lambda b_j$ for some $\lambda \in \mathbb{C}$, and compute $A$, $B$, and $|C|^2$ directly.
3. Show that this disjunction is equivalent to $\mathbb{C}$-linear dependence of the vectors $\mathbf{a} = (a_1, \dots, a_n)$ and $\mathbf{b} = (b_1, \dots, b_n)$ in $\mathbb{C}^n$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

**Characterization:** Equality holds in the complex Schwarz inequality if and only if the $n$-tuples $\mathbf{a} = (a_1, \dots, a_n)$ and $\mathbf{b} = (b_1, \dots, b_n)$ are linearly dependent over $\mathbb{C}$; explicitly, if and only if either:

1. $b_j = 0$ for all $j \in \{1, \dots, n\}$, or
2. there exists $\lambda \in \mathbb{C}$ such that $a_j = \lambda b_j$ for all $j \in \{1, \dots, n\}$.

(Equivalently, either $a_j = 0$ for all $j$, or $b_j = 0$ for all $j$, or $\mathbf{a} = \lambda \mathbf{b}$ for some nonzero $\lambda \in \mathbb{C}$.)

:::tip[Key Insight]
Rudin's identity $\sum_{j=1}^n |Ba_j - Cb_j|^2 = B(AB - |C|^2)$ packs the entire Cauchy–Schwarz gap into a sum of squares, so equality forces every term $Ba_j - Cb_j$ to vanish whenever $B > 0$.
:::

:::::proof[Proof of Necessary and Sufficient Conditions]{#proof-schwarz-eq}

::::step[Step 1: Recall Rudin's Theorem 1.35 Sum-of-Squares Identity]{#step-1 cites="theorem-complex-schwarz-inequality,proof-complex-schwarz-inequality,complex-field-and-modulus"}
Set
$$
A = \sum_{j=1}^n |a_j|^2, \qquad B = \sum_{j=1}^n |b_j|^2, \qquad C = \sum_{j=1}^n a_j \overline{b_j}.
$$
Since $|z|^2 = z\overline{z}$ and conjugation distributes over sums and products, expanding $|B a_j - C b_j|^2$ for any $B \in \mathbb{R}$ and $C \in \mathbb{C}$ gives

$$
\begin{aligned}
\sum_{j=1}^n |B a_j - C b_j|^2
&= \sum_{j=1}^n (B a_j - C b_j)\bigl(B \overline{a_j} - \overline{C} \, \overline{b_j}\bigr) \\
&= B^2 \sum_{j=1}^n |a_j|^2 - B \overline{C} \sum_{j=1}^n a_j \overline{b_j} - B C \sum_{j=1}^n \overline{a_j} b_j + |C|^2 \sum_{j=1}^n |b_j|^2 \\
&= B^2 A - B|C|^2 - B|C|^2 + |C|^2 B \\
&= B\bigl(AB - |C|^2\bigr),
\end{aligned}
$$

where we used $\sum_{j=1}^n \overline{a_j} b_j = \overline{\sum_{j=1}^n a_j \overline{b_j}} = \overline{C}$.
::::

::::step[Step 2: Necessity — Equality Implies Either All b_j = 0 or a_j = lambda b_j]{#step-2 uses="step-1" cites="field-axioms-and-arithmetic-props"}
Assume $|C|^2 = AB$. Since $B = \sum_{j=1}^n |b_j|^2 \ge 0$, there are two exhaustive cases:

* **Case 1 ($B = 0$):** Each term $|b_j|^2$ is nonnegative. If any $|b_{j_0}|^2 > 0$, then $\sum_{j=1}^n |b_j|^2 \ge |b_{j_0}|^2 > 0$, contradicting $B = 0$. Hence $|b_j|^2 = 0$, so $b_j = 0$ for all $j \in \{1, \dots, n\}$.
* **Case 2 ($B > 0$):** Since $AB - |C|^2 = 0$, Step 1 yields $\sum_{j=1}^n |B a_j - C b_j|^2 = 0$.

:::warrant[Zero Sum of Nonnegative Reals]{#warrant-zero-sum}
For nonnegative real numbers $u_1, \dots, u_n \ge 0$, $\sum_{j=1}^n u_j = 0$ forces $u_j = 0$ for every $j$. Applying this to $u_j = |B a_j - C b_j|^2$ gives $B a_j - C b_j = 0$ for all $j \in \{1, \dots, n\}$.
:::

Because $B \ne 0$, dividing by $B$ and setting $\lambda = C/B \in \mathbb{C}$ gives $a_j = \lambda b_j$ for all $j \in \{1, \dots, n\}$.
::::

::::step[Step 3: Sufficiency — Each Condition Implies Equality]{#step-3 cites="complex-field-and-modulus"}
Conversely, verify both cases of the characterization:

* **Case 1 ($b_j = 0$ for all $j$):** Then $B = \sum_{j=1}^n 0 = 0$ and $C = \sum_{j=1}^n a_j \cdot 0 = 0$, so $|C|^2 = 0 = A \cdot 0 = AB$.
* **Case 2 ($a_j = \lambda b_j$ for all $j$, with $\lambda \in \mathbb{C}$):** Direct substitution into $C$ and $A$ gives

$$
C = \sum_{j=1}^n (\lambda b_j)\overline{b_j} = \lambda \sum_{j=1}^n |b_j|^2 = \lambda B,
\qquad
A = \sum_{j=1}^n |\lambda b_j|^2 = |\lambda|^2 \sum_{j=1}^n |b_j|^2 = |\lambda|^2 B.
$$

Therefore, $|C|^2 = |\lambda B|^2 = |\lambda|^2 B^2 = (|\lambda|^2 B)B = AB$. Taking nonnegative square roots gives $|C| = A^{1/2} B^{1/2}$.
::::

::::step[Step 4: Equivalence with Linear Dependence in C^n]{#step-4 uses="step-2,step-3"}
The two vectors $\mathbf{a}, \mathbf{b} \in \mathbb{C}^n$ are linearly dependent over $\mathbb{C}$ iff there exist scalars $\alpha, \beta \in \mathbb{C}$, not both $0$, such that $\alpha \mathbf{a} + \beta \mathbf{b} = \mathbf{0}$.

* If $\mathbf{b} = \mathbf{0}$, take $(\alpha, \beta) = (0, 1)$; if $\mathbf{a} = \lambda \mathbf{b}$, take $(\alpha, \beta) = (1, -\lambda) \ne (0,0)$.
* Conversely, if $\alpha \mathbf{a} + \beta \mathbf{b} = \mathbf{0}$ with $(\alpha, \beta) \ne (0, 0)$: when $\alpha \ne 0$, $\mathbf{a} = (-\beta/\alpha)\mathbf{b}$; when $\alpha = 0$, we must have $\beta \ne 0$, which forces $\mathbf{b} = \mathbf{0}$.

Thus equality holds in Theorem 1.35 if and only if $\mathbf{a}$ and $\mathbf{b}$ are $\mathbb{C}$-linearly dependent.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Forgetting the zero vector ($\mathbf{b} = \mathbf{0}$ or $\mathbf{a} = \mathbf{0}$):** Saying "equality holds iff $a_j = \lambda b_j$" misses the case $\mathbf{b} = \mathbf{0}$ with $\mathbf{a} \ne \mathbf{0}$! Notice that $\mathbf{a} = \mathbf{0}$ is already covered by $a_j = \lambda b_j$ with $\lambda = 0$, whereas $\mathbf{b} = \mathbf{0}$ with $\mathbf{a} \ne \mathbf{0}$ cannot be written as $\mathbf{a} = \lambda \mathbf{b}$.
2. **Real inner product without absolute value:** In [[theorem-cauchy-schwarz-and-triangle-inequality|Theorem 1.37(d)]] for $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$, $|\mathbf{x}\cdot\mathbf{y}| = |\mathbf{x}||\mathbf{y}|$ holds iff $\mathbf{x}$ and $\mathbf{y}$ are $\mathbb{R}$-linearly dependent. By contrast, $\mathbf{x}\cdot\mathbf{y} = |\mathbf{x}||\mathbf{y}|$ (without absolute value) requires the stronger condition that $\mathbf{x}=\mathbf{0}$, $\mathbf{y}=\mathbf{0}$, or $\mathbf{x} = \lambda \mathbf{y}$ with $\lambda > 0$.
:::

:::remark[Big-Picture Insight & Connections]
From the geometric viewpoint in $\mathbb{C}^n$ (or $\mathbb{R}^k$), $\mathbf{v} = \mathbf{a} - \frac{C}{B}\mathbf{b}$ is the orthogonal projection error of $\mathbf{a}$ onto the subspace spanned by $\mathbf{b}$ whenever $B > 0$. Rudin's identity expresses $B^2 |\mathbf{v}|^2 = B(AB - |C|^2)$, so equality holds precisely when the orthogonal residual $\mathbf{v}$ vanishes.

This condition also characterizes equality in the complex and Euclidean triangle inequalities (Ex. 1.12 and Theorem 1.33(e)), where $|z_1 + z_2| = |z_1| + |z_2|$ iff $z_1\overline{z_2} \ge 0$ (a nonnegative real ratio).
:::
