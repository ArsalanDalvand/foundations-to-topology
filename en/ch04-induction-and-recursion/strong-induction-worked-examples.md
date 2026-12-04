---
uid: MK-VZS2N2
kind: example
subtype: worked
slug: strong-induction-worked-examples
status: canonical
schema_version: 2.0.0
lang: en
title_fa: مثال‌های حل‌شده استقرای قوی و خوش‌ترتیبی
title_en: Worked Examples of Strong Induction and Well-Ordering
aliases: []
slogan_fa: کاربرد استقرای قوی و اصل خوش‌ترتیبی در تجزیه به عوامل اول و تقسیم
slogan_en: Applying strong induction and well-ordering to prime factorization and division
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 3
sources:
  - velleman-3e#Sec6.4:p305-311
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_illustrates:
  - strategy-strong-induction
  - well-ordering-principle
rel_requires:
  - strategy-strong-induction
tags:
  - strong-induction
  - well-ordering
  - worked-example
  - stage1-english
---

:::abstract[Learning Objective]
These four canonical textbook theorems from Velleman §6.4 (pp. 305–311) demonstrate [[strategy-strong-induction]] and [[well-ordering-principle]] in action: stepping back by $m$ in the Division Algorithm, factoring into arbitrary smaller divisors for prime factorization, handling two initial cases for the Fibonacci closed form, and choosing a minimal denominator to prove $\sqrt{2}$ is irrational.
:::

---

## 1. Division Algorithm (Velleman Theorem 6.4.1, pp. 305–306)

:::example[Theorem 6.4.1 — Division Algorithm]
For all $n \in \mathbb{N}_0$ and $m \in \mathbb{N}$ ($m > 0$), there exist $q, r \in \mathbb{N}_0$ such that $n = qm + r$ and $r < m$.
:::

1. **Setup:** Let $m \in \mathbb{N}$ be arbitrary and proceed by strong induction on $n \in \mathbb{N}_0$. Assume that for every $k \in \mathbb{N}_0$ with $k < n$, there exist $q', r' \in \mathbb{N}_0$ with $k = q'm + r'$ and $r' < m$.
2. **Case 1 ($n < m$):** Let $q = 0$ and $r = n$. Then $n = 0 \cdot m + n = qm + r$ and $r < m$.
3. **Case 2 ($n \ge m$):** Let $k = n - m$. Since $m > 0$ and $n \ge m$, we have $k \in \mathbb{N}_0$ and $k < n$. By the inductive hypothesis, choose $q', r' \in \mathbb{N}_0$ such that $n - m = q'm + r'$ and $r' < m$. Then $n = (q' + 1)m + r'$, so $q = q' + 1$ and $r = r'$ satisfy the goal.

Because Case 2 steps back to $n - m$ rather than $n - 1$, strong induction is essential.

---

## 2. Existence of Prime Factorization (Velleman Theorem 6.4.2, p. 306)

:::example[Theorem 6.4.2 — Prime Factorization]
Every integer $n > 1$ is either prime or a product of two or more primes.
:::

1. **Setup:** Use strong induction on $n \in \mathbb{N}_0$. Suppose $n > 1$ and every integer $k$ with $1 < k < n$ is either prime or a product of primes.
2. **Split on primality:** If $n$ is prime, we are done. Otherwise, $n$ is composite, so there exist positive integers $a, b$ with $n = ab$, $a < n$, and $b < n$.
3. **Apply inductive hypothesis:** Since $a < n = ab$, we have $b > 1$; similarly $a > 1$. Hence $1 < a < n$ and $1 < b < n$, so by the inductive hypothesis each of $a$ and $b$ is either prime or a product of primes. Therefore $n = ab$ is a product of two or more primes.

---

## 3. Closed Form for Fibonacci Numbers (Velleman Theorem 6.4.3, pp. 307–309)

The Fibonacci numbers are defined by strong recursion: $F_0 = 0$, $F_1 = 1$, and $F_n = F_{n-2} + F_{n-1}$ for every $n \ge 2$ (yielding $0, 1, 1, 2, 3, 5, 8, 13, 21, \dots$).

:::example[Theorem 6.4.3 — Fibonacci Closed-Form Formula]
For every $n \in \mathbb{N}_0$, the $n$th Fibonacci number satisfies

$$
F_n = \frac{\left(\frac{1 + \sqrt{5}}{2}\right)^n - \left(\frac{1 - \sqrt{5}}{2}\right)^n}{\sqrt{5}}.
$$
:::

Let $\alpha = \frac{1 + \sqrt{5}}{2}$ and $\beta = \frac{1 - \sqrt{5}}{2}$, and assume by strong induction that $F_k = (\alpha^k - \beta^k)/\sqrt{5}$ for all $k < n$.

1. **Case 1 ($n = 0$):** $(\alpha^0 - \beta^0)/\sqrt{5} = (1 - 1)/\sqrt{5} = 0 = F_0$.
2. **Case 2 ($n = 1$):** $(\alpha^1 - \beta^1)/\sqrt{5} = \sqrt{5}/\sqrt{5} = 1 = F_1$.

:::fade-step[Case 3: Completing the Step for n >= 2 (Backward Fading)]{level=2}
Apply the inductive hypothesis to $n - 2$ and $n - 1$, then factor out $\alpha^{n-2}$ and $\beta^{n-2}$:

$$
\begin{aligned}
F_n &= F_{n-2} + F_{n-1} = \frac{\alpha^{n-2}(1 + \alpha) - \beta^{n-2}(1 + \beta)}{\sqrt{5}}.
\end{aligned}
$$

Direct expansion verifies $\alpha^2 = (6 + 2\sqrt{5})/4 = (3 + \sqrt{5})/2 = 1 + \alpha$ and similarly $\beta^2 = 1 + \beta$. Substituting $1 + \alpha = \alpha^2$ and $1 + \beta = \beta^2$ gives $F_n = (\alpha^n - \beta^n)/\sqrt{5}$.
:::

---

## 4. Irrationality of Square Root of 2 via Well-Ordering (Velleman Theorem 6.4.5, pp. 309–311)

:::example[Theorem 6.4.5 — Irrationality of Square Root of 2]
$\sqrt{2}$ is irrational.
:::

1. **Contradiction setup:** Suppose $\sqrt{2}$ is rational. Since $\sqrt{2} > 0$, the set $S = \{q \in \mathbb{N} \mid \exists p \in \mathbb{N}\,(p/q = \sqrt{2})\}$ is nonempty.
2. **Apply [[well-ordering-principle]]:** Let $q$ be the smallest element of $S$, and choose $p \in \mathbb{N}$ such that $p/q = \sqrt{2}$. Then $p^2 = 2q^2$, so $p^2$ is even.
3. **Construct a smaller denominator:** Since an integer $x$ is even iff $x^2$ is even, $p$ is even: $p = 2p'$ for some $p' \in \mathbb{N}$. Substituting gives $4(p')^2 = 2q^2$, so $q^2 = 2(p')^2$ is even, hence $q = 2q'$ for some $q' \in \mathbb{N}$.
4. **Contradiction:** Now $\sqrt{2} = p/q = (2p')/(2q') = p'/q'$, so $q' \in S$ with $q' < q$, contradicting the minimality of $q$. Thus $\sqrt{2}$ is irrational.

---

## 5. Self-Explanation Check

:::quick-check[True or False: Even though strong induction requires no separate base case in its logical schema, Case 3 of Theorem 6.4.3 invokes $F_{n-2}$ and $F_{n-1}$, which are only nonnegative indices when $n \ge 2$, forcing $n = 0$ and $n = 1$ to be checked separately.]{answer="true"}
True. The Fibonacci recurrence $F_n = F_{n-1} + F_{n-2}$ is only defined for $n \ge 2$, so the initial terms $n = 0$ and $n = 1$ must be verified directly before invoking earlier terms $0 \le n-2 < n-1 < n$.
:::
