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
  - silvia-companion-1999#Sec1.4:p34-42
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-06T01:30:00Z'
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
Before defining inner products on $\mathbb{R}^k$ ([[theorem-cauchy-schwarz-and-triangle-inequality]]), Rudin proves the **Schwarz inequality** for arbitrary finite complex sequences. Conjugating $b_j$ mirrors the dot product while keeping squared lengths real and nonnegative: $|z|^2 = z\overline{z} \ge 0$.
:::

**In plain terms:** Treat $(a_1, \dots, a_n)$ and $(b_1, \dots, b_n)$ as complex vectors in $\mathbb{C}^n$. The modulus of their Hermitian dot product $\sum a_j \overline{b_j}$ can never exceed the product of their Euclidean lengths $(\sum |a_j|^2)^{1/2}$ and $(\sum |b_j|^2)^{1/2}$.:sidenote[In an adversarial game, your opponent picks any length $n$ and any complex lists $a_j, b_j \in \mathbb{C}$, yet the Hermitian sum stays trapped beneath the norm product.]

---

## 1. Formal Statement (Rudin Theorem 1.35)

:::theorem[Schwarz Inequality for Complex Numbers]{#statement}
If :hyp[$a_1, \dots, a_n$ and $b_1, \dots, b_n$ are complex numbers]{#H1}, then :goal[the complex Schwarz inequality holds]{#G}:
$$
\left|\sum_{j=1}^n a_j \overline{b_j}\right|^2 \le \sum_{j=1}^n |a_j|^2 \sum_{j=1}^n |b_j|^2.
$$

(Rudin Theorem 1.35, p. 15.)
:::

Taking nonnegative square roots via [[theorem-existence-of-nth-roots]] yields the equivalent modulus form
$$
\begin{aligned}
\left|\sum_{j=1}^n a_j \overline{b_j}\right|
&\le \left(\sum_{j=1}^n |a_j|^2\right)^{1/2} \\
&\quad \cdot \left(\sum_{j=1}^n |b_j|^2\right)^{1/2}.
\end{aligned}
$$

### Intuition: Connecting to Dot Product and Modulus

In $\mathbb{R}^k$, the dot product $\mathbf{x}\cdot\mathbf{y} = \sum x_j y_j$ satisfies $\mathbf{x}\cdot\mathbf{x} = |\mathbf{x}|^2 \ge 0$. In $\mathbb{C}$, squares like $i^2 = -1$ can turn negative, so $\sum a_j^2$ fails to measure length. Conjugating the second factor turns $\sum a_j \overline{a_j}$ into $\sum |a_j|^2 \ge 0$, restoring both positive length and the geometric meaning of $|\sum a_j \overline{b_j}|$ as a projected magnitude.:sidenote[Replacing $b_j$ by $\overline{b_j}$ in Theorem 1.35 (using $|\overline{b_j}| = |b_j|$) immediately gives the unconjugated bound $|\sum a_j b_j|^2 \le \sum |a_j|^2 \sum |b_j|^2$ too.]

---

## 2. Equality Conditions and Real Specialization

* **Equality criterion (see [[rudin-ch1-ex-15]]):** Equality holds in Rudin Theorem 1.35 if and only if $(a_1, \dots, a_n)$ and $(b_1, \dots, b_n)$ are **complex linearly dependent**: either $b_1 = \dots = b_n = 0$, or there exists $\lambda \in \mathbb{C}$ (explicitly $\lambda = C/B$ in the proof) such that $a_j = \lambda b_j$ for every $j \in \{1, \dots, n\}$.
* **Specialization to real numbers:** When $a_j, b_j \in \mathbb{R}$, we have $\overline{b_j} = b_j$, so Theorem 1.35 implies the real Cauchy–Schwarz inequality $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$ in [[theorem-cauchy-schwarz-and-triangle-inequality]].

:::remark[Why Complex Conjugation Is Essential in the Proof]{foldable}
If one replaces $\sum_{j=1}^n a_j \overline{b_j}$ by $\sum_{j=1}^n a_j b_j$ inside the combination $B a_j - C b_j$, the cross terms in $|B a_j - C b_j|^2$ fail to collapse into $-2B|C|^2$, and the identity $\sum_{j=1}^n |B a_j - C b_j|^2 = B(AB - |C|^2)$ breaks down.
:::

---

## 3. Triad of Examples, Stress Test, and Converse Check

1. **Dimension $n = 1$ (always equality):** Let $a_1 = 3 + 4i$ and $b_1 = 1 - i$. Then $|a_1 \overline{b_1}|^2 = |(3 + 4i)(1 + i)|^2 = |-1 + 7i|^2 = 50 = 25 \cdot 2 = |a_1|^2 |b_1|^2$.
2. **Orthogonal complex pair ($n = 2$, strict inequality):** Let $\mathbf{a} = (1, i)$ and $\mathbf{b} = (i, 1)$. Then $\sum a_j \overline{b_j} = 1(-i) + i(1) = 0$, so $0 < 2 \cdot 2 = 4$.
3. **Complex proportionality ($n = 2$, equality with $\lambda \in \mathbb{C} \setminus \mathbb{R}$):** Let $\mathbf{a} = (2i, -2)$ and $\mathbf{b} = (1, i)$, so $\mathbf{a} = 2i\,\mathbf{b}$. Then $|\sum a_j \overline{b_j}|^2 = |2i(1) + (-2)(-i)|^2 = |4i|^2 = 16 = 8 \cdot 2$.

### Hypothesis Stress Test and Converse Check

| Condition | What Breaks If Dropped | Concrete Counterexample / Note |
| :--- | :--- | :--- |
| Modulus $\lvert \cdot \rvert$ around sum | Sum need not be real, so $\le$ is undefined | $\mathbf{a} = (1, i), \mathbf{b} = (1, 1) \implies \sum a_j \overline{b_j} = 1 + i \notin \mathbb{R}$ |
| Conjugation in $B a_j - C b_j$ | Proof identity $B(AB - \lvert C \rvert^2)$ fails | Cross terms fail to cancel without $\overline{b_j}$ |
| Finite length $n \in \mathbb{N}$ | Infinite sums may diverge unless $\sum \lvert a_j \rvert^2 < \infty$ | $a_j = b_j = 1$ gives divergent series $\sum 1$ |

**Is the converse true?** If equality holds in Theorem 1.35, must $(a_1, \dots, a_n)$ be a *real* scalar multiple of $(b_1, \dots, b_n)$? **No**—Example 3 above shows $\mathbf{a} = 2i\,\mathbf{b}$ achieves equality with a purely imaginary scalar $\lambda = 2i$. Moreover, $|\sum a_j \overline{b_j}| \le \sum |a_j||b_j|$ by the triangle inequality, so Schwarz equality forces both matching complex phases and proportional magnitudes.:sidenote[Compare: complex Schwarz equality needs a complex ratio $\lambda \in \mathbb{C}$, whereas real Cauchy–Schwarz equality only admits $\lambda \in \mathbb{R}$.]

---

## 4. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-complex-schwarz-inequality]]
:::

:::tip[30-Second Takeaway]
The complex Schwarz inequality bounds the squared modulus of $\sum a_j \overline{b_j}$ by $(\sum |a_j|^2)(\sum |b_j|^2)$. Conjugation keeps complex inner products positive-definite, equality characterizes complex linear dependence ($a_j = \lambda b_j$ or $\mathbf{b} = \mathbf{0}$), and setting $a_j, b_j \in \mathbb{R}$ recovers real Cauchy–Schwarz immediately.
:::
