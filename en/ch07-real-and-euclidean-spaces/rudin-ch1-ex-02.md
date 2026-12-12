---
uid: MK-K98AKS
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-02
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۱.۲ رودین — وجود نداشتن عدد گویا با مربع ۱۲'
title_en: 'Rudin Exercise 1.2 — No Rational Number Has Square 12'
aliases:
  - Rudin Chapter 1 Exercise 2
slogan_fa: 'هیچ عدد گویایی در معادلهٔ p^2 = 12 صدق نمی‌کند و بخش‌پذیری بر ۳ تناقض می‌سازد'
slogan_en: 'No rational p satisfies p^2 = 12, proved via divisibility by 3 and prime-exponent parity.'
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex2:p22'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - theorem-irrationality-of-sqrt2
  - proof-irrationality-of-sqrt2
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - irrationality
  - divisibility
  - proof-by-contradiction
  - rational-numbers
  - rudin
  - stage1-english
---

:::question[Exercise 1.2 — No Rational Number Has Square 12]{#problem}
Prove that :goal[there is no rational number whose square is $12$]{#G}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Model the argument on Rudin's proof for $p^2 = 2$ ([[proof-irrationality-of-sqrt2]]), assuming a rational $p = m/n$ in lowest terms satisfies $p^2 = 12$ and seeking a contradiction via [[strategy-reexpressing-negations-and-contradiction]].
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Notice the prime factorization $12 = 2^2 \cdot 3$. Checking divisibility by $2$ does not force $2$ to divide $n$, because $4 = 2^2$ cancels the factor of $2^2$. Instead, track divisibility by $3$ (whose exponent in $12$ is odd).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Suppose $p = m/n \in \mathbb{Q}$ with $m, n \in \mathbb{Z}$, $n \neq 0$, and $m, n$ not both divisible by $3$, satisfies $p^2 = 12$.
2. Deduce $m^2 = 12n^2 = 3(4n^2)$, so $3 \mid m^2$. Prove by remainder cases modulo $3$ that $3 \mid m$, say $m = 3k$.
3. Substitute $m = 3k$ to obtain $3k^2 = 4n^2$, and prove by remainder cases modulo $3$ that $3 \mid n$, contradicting the reduced choice of $m$ and $n$.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Because $12 = 2^2 \cdot 3$, divisibility by $2$ stalls after one cancellation, whereas tracking the prime $3$ (whose exponent in $12$ is odd) forces $3$ to divide both numerator and denominator.
:::

::::proof[Divisibility-by-3 Proof by Contradiction]

:::step[Step 1: Write p in Reduced Form With Respect to 3]{cites="strategy-reexpressing-negations-and-contradiction,proof-irrationality-of-sqrt2"}
Assume for the sake of contradiction that there exists a rational number $p \in \mathbb{Q}$ such that $p^2 = 12$. Write $p = m/n$, where $m, n \in \mathbb{Z}$ and $n \neq 0$. Dividing out any common powers of $3$ from $m$ and $n$ (or taking $p$ in lowest terms with $\gcd(m, n) = 1$), we may ensure that $m$ and $n$ are not both divisible by $3$. Squaring $p = m/n$ and multiplying by $n^2$ yields
$$
m^2 = 12n^2.
$$
:::

:::step[Step 2: Deduce That 3 Divides m]{}
From $m^2 = 3(4n^2)$, the integer $m^2$ is divisible by $3$. We show that $3$ must divide $m$ by testing the three possible remainders of $m$ upon division by $3$:
1. If $m = 3k + 1$ for some $k \in \mathbb{Z}$, then $m^2 = 9k^2 + 6k + 1 = 3(3k^2 + 2k) + 1$, which leaves remainder $1$ modulo $3$.
2. If $m = 3k + 2$ for some $k \in \mathbb{Z}$, then $m^2 = 9k^2 + 12k + 4 = 3(3k^2 + 4k + 1) + 1$, which also leaves remainder $1$ modulo $3$.

Therefore, $m$ cannot have remainder $1$ or $2$, so $m = 3k$ for some $k \in \mathbb{Z}$.
:::

:::step[Step 3: Deduce That 3 Divides n and Reach a Contradiction]{proves="G"}
Substituting $m = 3k$ into $m^2 = 12n^2$ gives
$$
9k^2 = 12n^2 \implies 3k^2 = 4n^2.
$$
Thus $3$ divides $4n^2$. Checking the non-multiples of $3$ for $n$ gives:
1. If $n = 3j + 1$ for some $j \in \mathbb{Z}$, then $4n^2 = 4(9j^2 + 6j + 1) = 3(12j^2 + 8j + 1) + 1$, which is not divisible by $3$.
2. If $n = 3j + 2$ for some $j \in \mathbb{Z}$, then $4n^2 = 4(9j^2 + 12j + 4) = 3(12j^2 + 16j + 5) + 1$, which is not divisible by $3$.

Hence $3$ must divide $n$. Thus both $m$ and $n$ are divisible by $3$, contradicting our choice that $m$ and $n$ are not both divisible by $3$. Consequently no rational number has square $12$, establishing ($G$). $\blacksquare$
:::

::::

### Alternative Proof via Prime Factorization

If $m^2 = 12n^2 = 2^2 \cdot 3^1 \cdot n^2$ with $m, n \in \mathbb{Z} \setminus \{0\}$, let $v_3(a)$ denote the exponent of the prime $3$ in the unique prime factorization of a nonzero integer $a$. Then
$$
v_3(m^2) = 2 v_3(m), \qquad v_3(12n^2) = 1 + 2 v_3(n).
$$
Equating exponents of $3$ gives $2 v_3(m) = 1 + 2 v_3(n)$, which is impossible because the left-hand side is even while the right-hand side is odd.

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Using parity (divisibility by $2$) instead of divisibility by $3$:** From $m^2 = 12n^2$, one indeed gets $2 \mid m$. However, writing $m = 2k$ gives $4k^2 = 12n^2$, hence $k^2 = 3n^2$, which does not force $2 \mid n$ (for instance, $k = 3$ and $n = 1$ give $2 \nmid n$ if the factor $3$ were absent). The prime $2$ fails because $2$ appears to the *even* power $2^2$ in $12 = 2^2 \cdot 3$.
2. **Assuming $p^2 = 12$ implies $3 \mid n$ without checking the factor $4$:** In $3k^2 = 4n^2$, one must explain why $3 \mid 4n^2$ implies $3 \mid n$ (either by cases modulo $3$ as above, or using $\gcd(3, 4) = 1$ via Euclid's lemma).
:::

:::remark[Big-Picture Insight & Connections]
The prime-exponent parity argument generalizes immediately to every positive integer $N$: $\sqrt{N}$ is rational if and only if every prime $q$ divides $N$ to an even power, i.e., $N$ is a perfect square. Notice that [[theorem-irrationality-of-sqrt2]] is the $N = 2$ case, while $N = 12 = 2^2 \cdot 3$ shows that removing the square factor $2^2$ leaves $\sqrt{12} = 2\sqrt{3}$ (in $\mathbb{R}$, once roots exist via [[theorem-existence-of-nth-roots]]), linking this exercise directly to [[rudin-ch1-ex-01]].
:::
