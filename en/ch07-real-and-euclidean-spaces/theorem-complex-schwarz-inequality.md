---
uid: MK-EXGB9C
kind: assertion
subtype: theorem
slug: theorem-complex-schwarz-inequality
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۳۵ — نامساوی شوارتز برای اعداد مختلط
title_en: 1.35 — Complex Schwarz Inequality
aliases:
  - Complex Cauchy-Schwarz Inequality
  - Rudin Theorem 1.35
slogan_fa: کران بالای قدر مطلق مجموع حاصل‌ضرب‌های هرمیتی اعداد مختلط با حاصل‌ضرب مجموع مربع اندازه‌ها
slogan_en: Bounding the squared modulus of a Hermitian inner sum of complex numbers by the product of their squared moduli sums
msc_primary: '26D15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.35:p15-16
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - complex-field-and-modulus
  - ordered-field-and-order-props
tags:
  - schwarz-inequality
  - cauchy-schwarz
  - complex-numbers
  - inequalities
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Before defining real inner products on $\mathbb{R}^k$ ([[theorem-cauchy-schwarz-and-triangle-inequality]]), Rudin proves the **Schwarz inequality** for arbitrary finite sequences of complex numbers. Conjugating the second sequence $b_1, \dots, b_n$ ensures that the Hermitian cross terms cancel cleanly when expanding the nonnegative sum $\sum_{j=1}^n |B a_j - C b_j|^2$.
:::

---

## 1. Formal Statement (Rudin Theorem 1.35)

:::theorem[Schwarz Inequality for Complex Numbers]{#statement}
If :hyp[$a_1, \dots, a_n$ and $b_1, \dots, b_n$ are complex numbers]{#H1}, then :goal[the complex Schwarz inequality holds]{#G}:
$$
\left|\sum_{j=1}^n a_j \overline{b_j}\right|^2 \le \sum_{j=1}^n |a_j|^2 \sum_{j=1}^n |b_j|^2.
$$

(Rudin Theorem 1.35, p. 15.)
:::

Taking nonnegative square roots via [[theorem-existence-of-nth-roots]] yields the equivalent form
$$
\begin{aligned}
\left|\sum_{j=1}^n a_j \overline{b_j}\right|
&\le \left(\sum_{j=1}^n |a_j|^2\right)^{1/2} \\
&\quad \cdot \left(\sum_{j=1}^n |b_j|^2\right)^{1/2}.
\end{aligned}
$$

---

## 2. Equality Conditions and Real Specialization

* **Equality criterion:** Equality holds in Rudin Theorem 1.35 if and only if the two $n$-tuples $(a_1, \dots, a_n)$ and $(b_1, \dots, b_n)$ are **complex linearly dependent**: either $b_1 = \dots = b_n = 0$, or there exists $\lambda \in \mathbb{C}$ (namely $\lambda = C/B$ in the proof) such that $a_j = \lambda b_j$ for every $j \in \{1, \dots, n\}$.
* **Specialization to real numbers:** When $a_j, b_j \in \mathbb{R}$, we have $\overline{b_j} = b_j$, so Theorem 1.35 immediately implies the real Cauchy–Schwarz inequality $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$ in [[theorem-cauchy-schwarz-and-triangle-inequality]].
* **Conjugate invariance:** Applying Theorem 1.35 to $\overline{b_j}$ in place of $b_j$ (and using $|\overline{b_j}| = |b_j|$ from [[complex-field-and-modulus]]) shows that $\left|\sum_{j=1}^n a_j b_j\right|^2 \le \sum_{j=1}^n |a_j|^2 \sum_{j=1}^n |b_j|^2$ also holds.

:::remark[Why Complex Conjugation Is Essential in the Proof]
If one replaces $\sum_{j=1}^n a_j \overline{b_j}$ by $\sum_{j=1}^n a_j b_j$ inside the vector $B a_j - C b_j$, the cross terms in $|B a_j - C b_j|^2$ fail to collapse into $-2B|C|^2$, and the identity $\sum_{j=1}^n |B a_j - C b_j|^2 = B(AB - |C|^2)$ breaks down.
:::

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-complex-schwarz-inequality]]
:::
