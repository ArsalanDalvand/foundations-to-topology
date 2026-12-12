---
uid: MK-9AP1CB
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-02
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۲.۲ رودین — شمارا بودن مجموعهٔ اعداد جبری'
title_en: 'Rudin Exercise 2.2 — Countability of the Set of Algebraic Numbers'
aliases:
  - Rudin Chapter 2 Exercise 2
slogan_fa: 'مجموعهٔ همهٔ اعداد مختلط جبری شمارا است، زیرا اجتماع شمارایی از مجموعه‌های متناهی ریشه‌های چندجمله‌ای‌هاست'
slogan_en: 'The set of all algebraic complex numbers is countable, as a countable union of finite root sets.'
msc_primary: '03E10'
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
  - 'rudin-pma-3e#Ch2.Ex2:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - countable-union-and-countability-of-q
  - countable-sets-and-infinite-subsets
  - rudin-countability-bridge
  - complex-field-and-modulus
rel_uses_technique:
  - principle-of-mathematical-induction
tags:
  - algebraic-numbers
  - countable-sets
  - polynomials
  - countable-union
  - rudin
  - stage1-english
---

:::question[Exercise 2.2 — Countability of the Set of Algebraic Numbers]{#problem}
A complex number $z$ is said to be **algebraic** if :hyp[there are integers $a_0, \dots, a_n$, not all zero, such that]{#H1}
$$
a_0 z^n + a_1 z^{n-1} + \cdots + a_{n-1} z + a_n = 0.
$$
Prove that :goal[the set of all algebraic numbers is countable]{#G}.

*Hint:* For every positive integer $N$ there are only finitely many equations with
$$
n + |a_0| + |a_1| + \cdots + |a_n| = N.
$$
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
First eliminate trivial leading zeros: if $a_0 = 0$ in a nontrivial integer equation, shift to the first nonzero coefficient $a_k \neq 0$. What happens if $k = n$? What if $k < n$? This reduces every algebraic number to a root of a polynomial of degree $n \ge 1$ with integer coefficients and $a_0 \neq 0$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Group all nonzero-leading integer polynomials by their complexity weight $N = n + |a_0| + |a_1| + \cdots + |a_n|$. Show two facts: (1) only finitely many tuples $(n, a_0, \dots, a_n)$ have weight $N$, and (2) every nonzero polynomial of degree $n$ over $\mathbb{C}$ has at most $n$ roots. Then apply Rudin Theorem 2.12 ([[countable-union-and-countability-of-q]]).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Reduce to polynomials of degree $n \ge 1$ with $a_0 \neq 0$.
2. For each $N \in \mathbb{Z}^+$, bound $n \le N$ and $|a_i| \le N$ to prove the set $E_N$ of weight-$N$ tuples $(n, a_0, \dots, a_n)$ with $a_0 \neq 0$ is finite.
3. Prove by induction on $n \ge 1$ that any degree-$n$ polynomial over $\mathbb{C}$ has at most $n$ distinct roots in $\mathbb{C}$.
4. Conclude that the set $A_N$ of roots of polynomials in $E_N$ is finite, hence $\mathcal{A} = \bigcup_{N=1}^\infty A_N$ is at most countable; show $\mathbb{Z} \subseteq \mathcal{A}$ so $\mathcal{A}$ is countably infinite (countable in Rudin's sense).
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Grade integer polynomials by the finite complexity weight $N = n + |a_0| + \cdots + |a_n|$. Only finitely many polynomials have weight $N$ and each contributes at most $n$ roots, so the algebraic numbers form a countable union of finite sets.
:::

::::proof[Countable Union of Finite Root Sets]

:::step[Step 1: Reduce to Nonzero Leading Coefficient and Degree n >= 1]{uses="H1" cites="complex-field-and-modulus"}
Let $\mathcal{A} \subseteq \mathbb{C}$ denote the set of all algebraic numbers, and let $z \in \mathcal{A}$. By ($H1$), there exist $n \ge 0$ and integers $a_0, \dots, a_n$, not all zero, such that $a_0 z^n + a_1 z^{n-1} + \cdots + a_n = 0$.

Let $k \in \{0, \dots, n\}$ be the smallest index with $a_k \neq 0$. If $k = n$, the equation reads $a_n = 0$ with $a_n \neq 0$, which is impossible. Hence $k < n$, and setting $m = n - k \ge 1$ and $b_j = a_{k+j}$ ($0 \le j \le m$) gives
$$
b_0 z^m + b_1 z^{m-1} + \cdots + b_m = 0, \qquad b_0 \neq 0,\; m \ge 1.
$$
Thus every algebraic number $z \in \mathcal{A}$ is a root of a polynomial $P(z) = a_0 z^n + a_1 z^{n-1} + \cdots + a_n$ with $n \ge 1$, $a_0, \dots, a_n \in \mathbb{Z}$, and $a_0 \neq 0$.
:::

:::step[Step 2: Finitely Many Polynomials of Fixed Weight N]{}
For each integer $N \ge 1$, define $E_N$ to be the set of all $(n + 2)$-tuples $(n, a_0, a_1, \dots, a_n)$ with $n \in \mathbb{Z}^+$, $a_0, \dots, a_n \in \mathbb{Z}$, $a_0 \neq 0$, and
$$
n + |a_0| + |a_1| + \cdots + |a_n| = N.
$$

Since $n \ge 1$ and $|a_i| \ge 0$ for every $i$, any tuple in $E_N$ satisfies
$$
1 \le n \le N \qquad \text{and} \qquad |a_i| \le N - 1 < N \quad (0 \le i \le n).
$$
For each fixed $n \in \{1, \dots, N\}$, every coefficient $a_i$ lies in $\{-N, -N+1, \dots, N\}$, which has $2N + 1$ integers. Consequently, at most $(2N + 1)^{n+1}$ tuples in $E_N$ have first entry $n$, so
$$
|E_N| \le \sum_{n=1}^{N} (2N + 1)^{n+1} < \infty.
$$
Hence $E_N$ is finite for every $N \in \mathbb{Z}^+$. (In fact, $E_1 = \emptyset$ because $n \ge 1$ and $|a_0| \ge 1$ force $N \ge 2$.)
:::

:::step[Step 3: At Most n Roots per Degree-n Polynomial]{cites="principle-of-mathematical-induction,complex-field-and-modulus"}
We prove by induction on $n \ge 1$ that every polynomial $P(z) = c_0 z^n + c_1 z^{n-1} + \cdots + c_n$ with $c_j \in \mathbb{C}$ and $c_0 \neq 0$ has at most $n$ distinct roots in $\mathbb{C}$:

1. **Base case ($n = 1$):** The equation $c_0 z + c_1 = 0$ with $c_0 \neq 0$ has the unique solution $z = -c_1 / c_0 \in \mathbb{C}$, so it has at most $1$ root.
2. **Induction step:** Fix $n \ge 2$ and assume every degree-$(n-1)$ polynomial over $\mathbb{C}$ has at most $n - 1$ distinct roots. Let $P(z)$ have degree $n$. If $P$ has no roots in $\mathbb{C}$, it has $0 \le n$ roots.

   Otherwise, pick a root $z_0 \in \mathbb{C}$, so $P(z_0) = 0$. Using $z^k - z_0^k = (z - z_0)\sum_{j=0}^{k-1} z^{k-1-j} z_0^j$ for $k \ge 1$ gives
   $$
   P(z) = P(z) - P(z_0) = \sum_{k=1}^{n} c_{n-k}(z^k - z_0^k) = (z - z_0) Q(z),
   $$
   where $Q(z)$ has degree $n - 1$ and leading coefficient $c_0 \neq 0$. Because $\mathbb{C}$ is a field ([[complex-field-and-modulus]]), $P(z) = 0$ if and only if $z = z_0$ or $Q(z) = 0$. By the induction hypothesis, $Q$ has at most $n - 1$ roots, so $P$ has at most $n$ distinct roots.
:::

:::step[Step 4: Countable Union of Finite Sets and Infinite Cardinality]{proves="G" cites="countable-union-and-countability-of-q,countable-sets-and-infinite-subsets,rudin-countability-bridge"}
For each $N \in \mathbb{Z}^+$, let $A_N \subseteq \mathbb{C}$ be the set of all complex roots of polynomials corresponding to tuples in $E_N$. By Step 2, $E_N$ is finite; by Step 3, each tuple in $E_N$ contributes at most $n \le N$ roots. Hence $A_N$ is a finite union of finite sets, and therefore $A_N$ is finite (in particular, at most countable) for each $N \ge 1$.

By Step 1, every algebraic number belongs to at least one $A_N$, while every element of each $A_N$ is algebraic by definition. Thus
$$
\mathcal{A} = \bigcup_{N=1}^{\infty} A_N.
$$
By the Corollary to Rudin Theorem 2.12 ([[countable-union-and-countability-of-q]], [[rudin-countability-bridge]]), $\mathcal{A}$ is at most countable.

Finally, every integer $k \in \mathbb{Z}$ satisfies $1 \cdot z - k = 0$, so $\mathbb{Z} \subseteq \mathcal{A}$ and $\mathcal{A}$ is infinite. Since an infinite subset of an at most countable set is countable (Rudin Theorem 2.8, [[countable-sets-and-infinite-subsets]]), $\mathcal{A}$ is countable, establishing ($G$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Forgetting the $a_0 \neq 0$ reduction:** If $a_0 = 0$ were permitted without shifting to the first nonzero coefficient, then $0 \cdot z + 0 = 0$ (though excluded by "not all zero") or $0 \cdot z^n + 1 \cdot z - 1 = 0$ would need care when applying the degree-$n$ root bound. Shifting to the first nonzero coefficient $b_0 = a_k \neq 0$ ensures $m \ge 1$ and $b_0 \neq 0$.
2. **Omitting the proof that $\mathcal{A}$ is infinite:** In Rudin's convention (Definition 2.4, [[rudin-countability-bridge]]), "countable" means *countably infinite* ($A \sim \mathbb{Z}^+$), whereas finite sets are only *at most countable*. Noting $\mathbb{Z} \subseteq \mathcal{A}$ (or $\mathbb{Q} \subseteq \mathcal{A}$) rules out finiteness.
3. **Confusing "at most $n$ roots" with the Fundamental Theorem of Algebra:** Proving $\mathcal{A}$ is countable only needs an *upper bound* of at most $n$ roots per degree-$n$ polynomial. That bound follows from elementary polynomial division and field properties without needing existence of roots.
:::

:::remark[Big-Picture Insight & Connections]
This exercise generalizes the countability of $\mathbb{Q}$ (Rudin Corollary to 2.13, [[countable-union-and-countability-of-q]]). Rational numbers are precisely the algebraic numbers of degree $1$, whereas $\mathcal{A}$ includes algebraic numbers of all finite degrees (such as $\sqrt{2}$, $i$, and $(1+\sqrt{5})/2$). Cantor used this exact weight-grading argument in 1874—combined with the uncountability of $\mathbb{R}$—to give a non-constructive proof of the existence of transcendental numbers ([[rudin-ch2-ex-03]]).
:::
