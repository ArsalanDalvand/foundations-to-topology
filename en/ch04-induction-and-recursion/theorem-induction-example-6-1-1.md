---
uid: MK-RHZGYB
kind: assertion
subtype: theorem
slug: theorem-induction-example-6-1-1
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قضیه مجموع توان‌های دو
title_en: Theorem Sum of Powers of Two (Example 6.1.1)
aliases: []
slogan_fa: مجموع توان‌های متوالی دو از صفر تا n برابر با توان بعدی منهای یک است
slogan_en: Sum of powers of two from 0 to n equals 2^(n+1) - 1
msc_primary: '11A05'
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
- velleman-3e#Sec6.1:p274-276
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
- principle-of-mathematical-induction
tags:
- mathematical-induction
- powers-of-two
- geometric-sum
- stage1-english
---

:::abstract[Core Message and Intuition]
This identity from Velleman §6.1 (Example 6.1.1, pp. 274–275) is the canonical first illustration of [[principle-of-mathematical-induction]]. Adding consecutive powers of $2$ from $2^0$ up to $2^n$ always falls exactly $1$ short of the next power $2^{n+1}$, turning a growing sum into a closed-form expression.
:::

---

## 1. Formal Statement

:::theorem[Sum of Powers of Two Theorem]{#statement}
Suppose :hyp[$n \in \mathbb{N}_0 = \{0, 1, 2, \dots\}$]{#H1}. Then :goal[the sum of powers of two from $2^0$ to $2^n$ equals $2^{n+1} - 1$]{#G}:

$$
2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1
$$

(Velleman §6.1, Example 6.1.1, pp. 274–275).
:::

---

## 2. Numerical Pattern and Domain Convention

Computing the first four cases suggests the closed form immediately (Velleman §6.1, p. 274):

* $n = 0$: $2^0 = 1 = 2^1 - 1$
* $n = 1$: $2^0 + 2^1 = 1 + 2 = 3 = 2^2 - 1$
* $n = 2$: $2^0 + 2^1 + 2^2 = 1 + 2 + 4 = 7 = 2^3 - 1$
* $n = 3$: $2^0 + 2^1 + 2^2 + 2^3 = 1 + 2 + 4 + 8 = 15 = 2^4 - 1$

**Domain note (positive-integers convention):** While our course reserves $\mathbb{N} = \{1, 2, 3, \dots\}$ for positive integers, Velleman includes $0$ in the natural numbers. Stating the hypothesis as $n \in \mathbb{N}_0 = \{0, 1, 2, \dots\}$ matches Velleman verbatim and automatically covers all $n \in \mathbb{N}$.

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-induction-example-6-1-1]]
:::
