---
uid: MK-98MZER
kind: concept
subtype: type_concept
slug: recursive-definitions-and-summations
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تعاریف بازگشتی و نماد سیگما
title_en: Recursive Definitions and Summations
aliases: []
slogan_fa: تعریف دنباله‌ها و مجموع‌ها با شرط پایه و رابطه بازگشتی
slogan_en: Defining sequences and summations via base cases and recurrence relations
msc_primary: '03D20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Sec6.3:p293-299
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
  - principle-of-mathematical-induction
tags:
  - recursion
  - summation
  - induction
  - stage1-english
---

:::abstract[Motivation and Mental Picture]
Just as [[principle-of-mathematical-induction]] proves a universal statement over $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ by establishing a base case and a step from $n$ to $n+1$, a **recursive definition** defines a sequence or rule on $\mathbb{N}_0$ by specifying its starting value and a recurrence computing the $(n+1)$th value from the $n$th value. This replaces informal ellipses (`...`) with exact equations ready for inductive proofs (Velleman §6.3, pp. 293–296).
:::

---

## 1. Formal Definition

Following our course convention in [[theory-foundations-to-topology]], $\mathbb{N} = \{1, 2, 3, \dots\}$ and $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ (Velleman writes $\mathbb{N}$ for $\mathbb{N}_0$).

:::definition[Recursive Definition of a Sequence]{#definition}
To define a sequence $a_0, a_1, a_2, \dots$ (or rule $f(n)$ for $n \in \mathbb{N}_0$) by :cloze[recursion]{hint="step-by-step definition method"}, specify:

1. **Base equation:** The initial value $f(0)$ (or $f(m)$ for a shifted starting integer $m$).
2. **Recurrence equation:** For every $n \in \mathbb{N}_0$ (or every $n \ge m$), a rule expressing $f(n+1)$ in terms of $f(n)$ and $n$.

These two equations uniquely determine $f(n)$ for every $n \in \mathbb{N}_0$ (or $n \ge m$) by stepping forward from the base or unwinding backward to it.
:::

### Three Canonical Recursive Definitions (Velleman §6.3, pp. 293–296)

::::tabs
:::tab[Factorial]
For every $n \in \mathbb{N}_0$, the factorial $n!$ is defined recursively by

$$
0! = 1, \qquad (n+1)! = (n+1) \cdot n! \quad \text{for every } n \in \mathbb{N}_0.
$$

Unwinding backward evaluates $6! = 6 \cdot 5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 \cdot 0! = 720$.
:::

:::tab[Exponentiation]
For any real number $a$ and every $n \in \mathbb{N}_0$, the power $a^n$ is defined recursively by

$$
a^0 = 1, \qquad a^{n+1} = a^n \cdot a \quad \text{for every } n \in \mathbb{N}_0.
$$

For example, $a^4 = a^3 \cdot a = a^2 \cdot a \cdot a = a^1 \cdot a \cdot a \cdot a = 1 \cdot a \cdot a \cdot a \cdot a$.
:::

:::tab[Sigma Summation]
Let $m$ be an arbitrary integer and $a_m, a_{m+1}, \dots$ be numbers. For every $n \ge m$, $\sum_{i=m}^n a_i$ is defined recursively by

$$
\sum_{i=m}^{m} a_i = a_m, \qquad \sum_{i=m}^{n+1} a_i = \left(\sum_{i=m}^{n} a_i\right) + a_{n+1}.
$$

Here $i$ is a bound variable (see [[free-and-bound-variables]]) and may be renamed without changing the sum. For example, $\sum_{i=3}^{6} i^2 = 3^2 + 4^2 + 5^2 + 6^2 = 86$.
:::
::::

---

## 2. Proving Properties of Recursive Definitions by Induction

Because recursive definitions step from $n$ to $n+1$, proofs about recursively defined quantities naturally use [[principle-of-mathematical-induction]] (Velleman §6.3, pp. 296–299).

| Textbook Result | Statement | Key Inductive Move | Source |
| :--- | :--- | :--- | :--- |
| **Example 6.3.1** | $\forall n \ge 4\,(n! > 2^n)$ | Base $n=4$: $24 > 16$. Step: $(n+1)! = (n+1)n! > (n+1)2^n > 2 \cdot 2^n = 2^{n+1}$ | §6.3, pp. 296–297 |
| **Example 6.3.2** | $\forall a \in \mathbb{R}\,\forall m, n \in \mathbb{N}_0\,(a^{m+n} = a^m \cdot a^n)$ | Fix arbitrary $a, m$; induct on $n$ using $a^{(m+n)+1} = a^{m+n}\cdot a = a^m a^n a = a^m a^{n+1}$ | §6.3, p. 297 |
| **Example 6.3.3** | $a_0 = 0,\; a_{n+1} = 2a_n + 1 \implies a_n = 2^n - 1$ | Compute $0, 1, 3, 7, 15, 31, 63$ to conjecture $2^n - 1$; step gives $2(2^n - 1) + 1 = 2^{n+1} - 1$ | §6.3, p. 298 |
| **Theorem 6.3.4** | $\forall x > -1\,\forall n \in \mathbb{N}_0\,((1+x)^n > nx)$ | Direct induction stalls at $nx + nx^2$; prove the *stronger* goal $(1+x)^n \ge 1 + nx$ instead | §6.3, pp. 298–299 |

:::remark[Strengthening the Inductive Hypothesis (Theorem 6.3.4)]{foldable}
Trying to prove $(1+x)^n > nx$ directly yields $(1+x)^{n+1} > nx + nx^2$, which does not directly imply $(n+1)x$. Proving the stronger inequality $(1+x)^n \ge 1 + nx$ gives a stronger inductive hypothesis: multiplying by $1+x > 0$ yields $(1+x)^{n+1} \ge 1 + (n+1)x + nx^2 \ge 1 + (n+1)x > (n+1)x$ (Velleman, pp. 298–299).
:::

---

## 3. Quick Litmus Test and Examples

1. **Base check:** Is an explicit starting value given at $n = 0$ (or at the shifted base $n = m$)?
2. **Well-founded step:** Does the recurrence express term $n+1$ strictly using already-defined earlier terms?
3. **Bound-variable check:** In $\sum_{i=m}^{n} a_i$, is the index $i$ distinct from the outer bounds $m$ and $n$?

* **Canonical example:** The sum of powers of two $f(n) = \sum_{i=0}^{n} 2^i$ has recursive form $f(0) = 2^0 = 1$ and $f(n+1) = f(n) + 2^{n+1}$ (yielding $f(3) = 15$; see [[theorem-induction-example-6-1-1]]).
* **Non-example (missing base case):** Stating only $a_{n+1} = 2a_n + 1$ for $n \in \mathbb{N}_0$ does **not** define a unique sequence: $a_0 = 0$ gives $0, 1, 3, 7, \dots$, whereas $a_0 = 1$ gives $1, 3, 7, 15, \dots$.

:::question[Learner-Generated Example Challenge]
Write a recursive definition with base $n = 1$ for the product $\prod_{i=1}^{n} a_i = a_1 \cdot a_2 \cdots a_n$ without using any ellipsis (`...`).
:::
