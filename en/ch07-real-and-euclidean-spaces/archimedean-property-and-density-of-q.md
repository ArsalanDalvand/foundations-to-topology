---
uid: MK-33948Q
kind: assertion
subtype: theorem
slug: archimedean-property-and-density-of-q
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۲۰ — خاصیت ارشمیدسی و چگالی اعداد گویا در اعداد حقیقی
title_en: 1.20 — The Archimedean Property and Density of Q in R
aliases: []
slogan_fa: نبود کران بالا برای مضرب‌های طبیعی یک عدد مثبت و وجود عدد گویا میان هر دو عدد حقیقی متمایز
slogan_en: Unboundedness of positive integer multiples and existence of a rational between any two distinct reals
msc_primary: '26A03'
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
  - rudin-pma-3e#Sec1.20:p9
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - real-field-existence-theorem
tags:
  - archimedean-property
  - density-of-rationals
  - least-upper-bound
  - real-numbers
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Rudin derives Theorem 1.20 directly from [[real-field-existence-theorem]] to demonstrate the power of the least-upper-bound property. Part (a) rules out "infinitely large" or "infinitesimal" real numbers: positive integer multiples of any positive real eventually surpass any target. Part (b) shows that $\mathbb{Q}$ is **dense** in $\mathbb{R}$: between any two distinct real numbers lies a rational number.
:::

---

## 1. Formal Statement (Rudin Theorem 1.20)

Recall our standing convention $\mathbb{N} = \{1, 2, 3, \dots\}$ (positive integers).

:::theorem[Archimedean Property and Density of Q in R]{#statement}
Let :hyp[$x \in \mathbb{R}$ and $y \in \mathbb{R}$]{#H1}. Then:

* **(a) Archimedean property:** If :hyp[$x > 0$]{#H2}, then :goal[there is a positive integer $n$ such that $nx > y$]{#G1}.
* **(b) Density of $\mathbb{Q}$ in $\mathbb{R}$:** If :hyp[$x < y$]{#H3}, then :goal[there exists $p \in \mathbb{Q}$ such that $x < p < y$]{#G2}.

(Rudin Theorem 1.20, p. 9.)
:::

Part (a) is called the **archimedean property** of $\mathbb{R}$. Part (b) is expressed by saying that **$\mathbb{Q}$ is dense in $\mathbb{R}$**: between any two real numbers there is a rational one.

---

## 2. Immediate Consequences and Boundary Check

* **Unboundedness of $\mathbb{N}$:** Setting $x = 1$ in part (a) shows that for every $y \in \mathbb{R}$ there exists $n \in \mathbb{N}$ with $n > y$; hence $\mathbb{N}$ is not bounded above in $\mathbb{R}$.
* **Arbitrarily small reciprocals:** Setting $y = 1$ and $x = \varepsilon > 0$ in part (a) yields $n \in \mathbb{N}$ with $n\varepsilon > 1$, so $0 < 1/n < \varepsilon$.
* **Why $x > 0$ is necessary in (a):** If $x \le 0$ and $y = 1$, then $nx \le 0 < 1$ for every positive integer $n$.
* **Why $x < y$ is strict in (b):** If $x = y$, no real number $p$ can satisfy $x < p < y$.

---

## 3. Verbatim Formal Proof (Rudin Theorem 1.20, p. 9)

:::proof[Verbatim Proof of Rudin Theorem 1.20]{foldable}
**(a)** Let $A$ be the set of all $nx$, where $n$ runs through the positive integers $\mathbb{N}$. If (a) were false, then $y$ would be an upper bound of $A$. Since $A$ is nonempty ($1 \cdot x \in A$) and bounded above, [[real-field-existence-theorem]] gives a least upper bound $\alpha = \sup A$ in $\mathbb{R}$.

Since $x > 0$, we have $\alpha - x < \alpha$, so $\alpha - x$ is not an upper bound of $A$. Hence $\alpha - x < mx$ for some positive integer $m$. Adding $x$ to both sides gives $\alpha < (m + 1)x \in A$, which is impossible because $\alpha$ is an upper bound of $A$.

**(b)** Since $x < y$, we have $y - x > 0$, and part (a) furnishes a positive integer $n$ such that

$$
n(y - x) > 1.
$$

Apply part (a) again (with $1 > 0$) to obtain positive integers $m_1$ and $m_2$ such that $m_1 > nx$ and $m_2 > -nx$. Then $-m_2 < nx < m_1$. Hence there is an integer $m$ (with $-m_2 \le m \le m_1$) such that

$$
m - 1 \le nx < m.
$$

Combining these inequalities yields $nx < m \le 1 + nx < ny$. Since $n > 0$, dividing through by $n$ gives

$$
x < \frac{m}{n} < y.
$$

This proves (b), with $p = m/n \in \mathbb{Q}$. $\blacksquare$
:::

:::remark[Why the Integer m Exists in Part (b)]{foldable}
Consider the finite set of integers $S = \{k \in \mathbb{Z} \mid -m_2 \le k \le m_1 \text{ and } k > nx\}$. Because $m_1 \in S$, the set $S$ is nonempty and finite, so it has a least element $m \in S$. By minimality of $m$, we have $m > nx$ and $m - 1 \le nx$ (noting that $-m_2 < nx$ ensures $m > -m_2$, so $m - 1 \ge -m_2$).
:::
