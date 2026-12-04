---
uid: MK-40TPQK
kind: assertion
subtype: theorem
slug: theorem-existence-of-nth-roots
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۲۱ — قضیهٔ وجود و یکتایی ریشهٔ nام اعداد حقیقی مثبت
title_en: 1.21 — Existence and Uniqueness of Positive nth Roots
aliases: []
slogan_fa: برای هر عدد حقیقی مثبت و هر عدد طبیعی n، دقیقاً یک عدد حقیقی مثبت با توان n برابر آن وجود دارد
slogan_en: Every positive real number has a unique positive nth root for every positive integer n
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.21:p10-11
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - archimedean-property-and-density-of-q
tags:
  - nth-roots
  - completeness
  - least-upper-bound
  - real-numbers
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
In $\mathbb{Q}$, the equation $y^2 = 2$ has no solution ([[theorem-irrationality-of-sqrt2]]). Rudin Theorem 1.21 shows how the least-upper-bound property of $\mathbb{R}$ ([[real-field-existence-theorem]]) completely resolves this obstruction: every positive real number possesses a unique positive $n$-th root for every positive integer $n$.
:::

---

## 1. Formal Statement (Rudin Theorem 1.21)

:::theorem[Existence and Uniqueness of Positive nth Roots]{#statement}
For every :hyp[real number $x > 0$]{#H1} and every :hyp[positive integer $n > 0$]{#H2}, :goal[there is one and only one positive real number $y$ such that $y^n = x$]{#G} (Rudin Theorem 1.21, p. 10, incorporating Bergman's errata specifying positive $y$).
:::

This unique positive real number $y$ is written $\sqrt[n]{x}$ or $x^{1/n}$. In particular, setting $x = 2$ and $n = 2$ produces $\sqrt{2} \in \mathbb{R}$, which by [[theorem-irrationality-of-sqrt2]] is an irrational real number.

---

## 2. Multiplicativity Corollary and Boundary Conditions

:::corollary[Multiplicativity of Positive nth Roots]{#cor-nth-root-product}
If $a$ and $b$ are positive real numbers and $n$ is a positive integer, then
$$
(ab)^{1/n} = a^{1/n} b^{1/n}.
$$
(Rudin Corollary to Theorem 1.21, p. 11.)
:::

:::proof[Proof of Multiplicativity Corollary]{foldable}
Put $\alpha = a^{1/n}$ and $\beta = b^{1/n}$. Because $\alpha > 0$ and $\beta > 0$, we have $\alpha\beta > 0$. By commutativity of multiplication (Axiom (M2) in [[field-axioms-and-arithmetic-props]]),
$$
ab = \alpha^n \beta^n = (\alpha\beta)^n.
$$
The uniqueness assertion of Theorem 1.21 therefore shows that $(ab)^{1/n} = \alpha\beta = a^{1/n} b^{1/n}$. $\blacksquare$
:::

* **Why $y > 0$ is required for uniqueness:** For even $n$ (such as $n = 2$ and $x = 4$), both $y = 2$ and $-y = -2$ satisfy $y^2 = 4$; uniqueness holds only among *positive* real numbers (as noted in Bergman's errata to p. 10).
* **Why $x > 0$ is required:** In any ordered field ([[ordered-field-and-order-props]]), $y^2 \ge 0$ for all $y$, so negative real numbers have no real even-order roots.

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-existence-of-nth-roots]]
:::
