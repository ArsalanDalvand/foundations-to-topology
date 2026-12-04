---
uid: MK-ZESJM9
kind: concept
subtype: structure
slug: decimals-and-extended-real-system
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۲۲–۱.۲۳ — بسط‌های اعشاری و دستگاه گسترش‌یافتهٔ اعداد حقیقی
title_en: 1.22–1.23 — Decimal Expansions and the Extended Real Number System
aliases:
  - Decimal Expansions
  - Extended Real Number System
  - Rudin 1.22 and 1.23
slogan_fa: نمایش اعشاری اعداد حقیقی مثبت با سوپریمم مجموعه‌های کران‌دار و دستگاه گسترش‌یافتهٔ اعداد حقیقی با دو نماد بی‌نهایت
slogan_en: Representing positive real numbers via suprema of decimal approximations and adjoining positive and negative infinity to form the extended real system
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.22-1.23:p11-12
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - real-field-existence-theorem
  - archimedean-property-and-density-of-q
  - ordered-set-and-least-upper-bound-property
tags:
  - decimal-expansion
  - extended-reals
  - supremum
  - real-numbers
  - rudin
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
Although real analysis relies on the least-upper-bound property rather than digit expansions, Rudin 1.22 shows precisely how every positive real number arises as the supremum of finite decimal approximations. Rudin 1.23 then adjoins $+\infty$ and $-\infty$ to $\mathbb{R}$ so that *every* nonempty subset—even an unbounded one—has a supremum and an infimum, at the deliberate cost of giving up the field axioms.
:::

---

## 1. Decimal Expansions via Suprema (Rudin 1.22)

:::definition[Decimal Expansion of a Positive Real Number (Rudin 1.22)]{#def-decimals}
Let $x > 0$ be a real number. Let $n_0$ be the largest integer such that $n_0 \le x$ (the existence of $n_0$ depends on the Archimedean property of $\mathbb{R}$, [[archimedean-property-and-density-of-q]]). Having chosen $n_0, n_1, \dots, n_{k-1}$, let $n_k$ be the largest integer such that
$$
n_0 + \frac{n_1}{10} + \dots + \frac{n_k}{10^k} \le x.
$$
Let $E$ be the set of these partial rational approximations
$$
s_k = n_0 + \frac{n_1}{10} + \dots + \frac{n_k}{10^k} \qquad (k = 0, 1, 2, \dots).
$$
Then $x = \sup E$, and the **decimal expansion** of $x$ is written
$$
n_0.n_1 n_2 n_3 \dots
$$
Conversely, for any infinite decimal $n_0.n_1 n_2 \dots$ (with $n_0 \in \mathbb{Z}_{\ge 0}$ and $0 \le n_k \le 9$ for $k \ge 1$), the set $E$ of numbers $s_k$ is bounded above, and $n_0.n_1 n_2 \dots$ is the decimal expansion of $\sup E$.
:::

Two structural facts clarify this construction:

1. **Digit bounds ($0 \le n_k \le 9$ for $k \ge 1$):** By definition of $n_{k-1}$ as the largest integer satisfying $s_{k-1} \le x$, we have $s_{k-1} + 10^{-(k-1)} > x$. If $n_k \ge 10$, then $s_k \ge s_{k-1} + 10 \cdot 10^{-k} = s_{k-1} + 10^{-(k-1)} > x$, contradicting $s_k \le x$. Since $s_{k-1} \le x$, we also have $n_k \ge 0$, so $0 \le n_k \le 9$.
2. **Proof that $x = \sup E$:** Every $s_k \in E$ satisfies $s_k \le x$, so $x$ is an upper bound of $E$ and $\sup E \le x$. Suppose for contradiction that $\sup E < x$, so $x - \sup E > 0$. By [[archimedean-property-and-density-of-q]], there exists a positive integer $k$ such that $10^k(x - \sup E) > 1$ (since $10^k > k$ for all $k \ge 1$), giving $10^{-k} < x - \sup E$. Because $s_k \le \sup E$, it follows that
   $$
   s_k + \frac{1}{10^k} < \sup E + (x - \sup E) = x,
   $$
   which means replacing $n_k$ by $n_k + 1$ still leaves the sum below $x$, contradicting the maximality of $n_k$. Therefore $x = \sup E$.

:::remark[Non-Uniqueness of Infinite Decimals]
Although Rudin's greedy rule assigns a unique decimal to each $x > 0$, two distinct formal decimal strings can share the same supremum $\sup E$. For instance, $1.000\dots$ and $0.999\dots$ both yield $\sup E = 1$ because $1 - 10^{-k} \le 1$ and $\sup_{k \ge 1}(1 - 10^{-k}) = 1$. Rudin's greedy selection picks $1.000\dots$ for $x = 1$.
:::

---

## 2. The Extended Real Number System (Rudin 1.23)

:::definition[The Extended Real Number System (Rudin 1.23)]{#definition}
The :cloze[extended real number system]{hint="real field R together with the two symbols +infinity and -infinity"} consists of the real field $\mathbb{R}$ ([[real-field-existence-theorem]]) and two symbols, $+\infty$ and $-\infty$. We preserve the original order in $\mathbb{R}$, and define
$$
-\infty < x < +\infty
$$
for every $x \in \mathbb{R}$. Members of $\mathbb{R}$ are called **finite** when it is desired to distinguish them explicitly from $+\infty$ and $-\infty$.
:::

With this order, $+\infty$ is an upper bound of every subset of the extended real number system, and $-\infty$ is a lower bound of every subset. Consequently, **every nonempty subset** $E$ has both a least upper bound ($\sup E$) and a greatest lower bound ($\inf E$) in $[-\infty, +\infty]$:

* If $E \subseteq \mathbb{R}$ is nonempty and not bounded above in $\mathbb{R}$, then $\sup E = +\infty$ in the extended real number system.
* If $E \subseteq \mathbb{R}$ is nonempty and not bounded below in $\mathbb{R}$, then $\inf E = -\infty$ in the extended real number system.
* By the standard boundary convention for the empty set $\emptyset$, every extended real is both an upper bound and a lower bound of $\emptyset$, so $\sup \emptyset = -\infty$ and $\inf \emptyset = +\infty$.

The extended real number system **does not form a field**, because $+\infty$ and $-\infty$ lack additive and multiplicative inverses. Instead, Rudin specifies the following arithmetic conventions for finite $x \in \mathbb{R}$:

1. **(a) Addition and division by $\pm\infty$:** For every $x \in \mathbb{R}$,
   $$
   x + (+\infty) = +\infty, \qquad x - \infty = -\infty, \qquad \frac{x}{+\infty} = \frac{x}{-\infty} = 0.
   $$
2. **(b) Multiplication by a positive finite number:** If $x > 0$, then
   $$
   x \cdot (+\infty) = +\infty, \qquad x \cdot (-\infty) = -\infty.
   $$
3. **(c) Multiplication by a negative finite number:** If $x < 0$, then
   $$
   x \cdot (+\infty) = -\infty, \qquad x \cdot (-\infty) = +\infty.
   $$

:::pitfall[Indeterminate Forms Left Undefined]
Rudin deliberately avoids assigning values to $+\infty - \infty$ (or $(+\infty) + (-\infty)$), $0 \cdot (\pm\infty)$, $\frac{\pm\infty}{\pm\infty}$, and $\frac{x}{0}$. Treating $+\infty$ as a field element and cancelling $\infty - \infty = 0$ destroys associativity and produces contradictions such as $1 + (+\infty - \infty) = (1 + \infty) - \infty \implies 1 = 0$.
:::

---

## 3. Quick Litmus Test and Comparison Table

1. **Field check:** Does $[-\infty, +\infty]$ satisfy the field axioms of [[field-axioms-and-arithmetic-props]]? No; neither $+\infty$ nor $-\infty$ has an additive inverse, and $(+\infty) + (-\infty)$ is undefined.
2. **Completeness check:** Does every nonempty subset of $[-\infty, +\infty]$ have a supremum and an infimum? Yes; unbounded-above sets attain $\sup E = +\infty$, and unbounded-below sets attain $\inf E = -\infty$.
3. **Decimal check:** In Rudin 1.22, is $x = \sup E$ valid without assuming decimal arithmetic first? Yes; $E$ is a set of rational sums, and $\sup E$ exists in $\mathbb{R}$ by the least-upper-bound property.

| Expression / Property | Value in $[-\infty, +\infty]$ | Justification / Status |
| :--- | :--- | :--- |
| $x + \infty$ ($x \in \mathbb{R}$) | $+\infty$ | Convention 1.23(a) |
| $x / (-\infty)$ ($x \in \mathbb{R}$) | $0$ | Convention 1.23(a) |
| $(-3) \cdot (-\infty)$ | $+\infty$ | Convention 1.23(c), since $-3 < 0$ |
| $\sup \mathbb{N}$ in $\mathbb{R}$ vs. $[-\infty, +\infty]$ | Does not exist in $\mathbb{R}$; $+\infty$ in $[-\infty, +\infty]$ | Unbounded above in $\mathbb{R}$ |
| $+\infty + (-\infty)$, $0 \cdot (+\infty)$ | Undefined | Indeterminate forms avoided in Rudin 1.23 |

:::question[Learner-Generated Example Challenge]
Give an example of two nonempty subsets $A, B \subseteq \mathbb{R}$ such that $\sup A = +\infty$ and $\inf B = -\infty$, yet the sum set $A + B = \{a + b : a \in A, b \in B\}$ is bounded, and explain how this reflects the undefined nature of $+\infty + (-\infty)$.
:::
