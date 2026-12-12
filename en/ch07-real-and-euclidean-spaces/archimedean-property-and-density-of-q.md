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
  - silvia-companion-1999#Sec1.3.1:p27-29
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
Rudin derives Theorem 1.20 from [[real-field-existence-theorem]] to display the power of the least-upper-bound property. Part (a) rules out "infinitely large" or "infinitesimal" reals: multiples of any positive real surpass any target. Part (b) proves $\mathbb{Q}$ is **dense** in $\mathbb{R}$: between any two distinct reals lies a rational.
:::

**In plain terms:** No matter how tiny your stride $x > 0$ or how far away the goal $y$, finite repetition $nx$ overtakes $y$—so $\mathbb{R}$ has neither infinite giants nor positive infinitesimals.

---

## 1. Formal Statement (Rudin Theorem 1.20)

Recall our standing convention $\mathbb{N} = \{1, 2, 3, \dots\}$ (positive integers).

:::theorem[Archimedean Property and Density of Q in R]{#statement}
Let :hyp[$x \in \mathbb{R}$ and $y \in \mathbb{R}$]{#H1}. Then:

* **(a) Archimedean property:** If :hyp[$x > 0$]{#H2}, then :goal[there is a positive integer $n$ such that $nx > y$]{#G1}.
* **(b) Density of $\mathbb{Q}$ in $\mathbb{R}$:** If :hyp[$x < y$]{#H3}, then :goal[there exists $p \in \mathbb{Q}$ such that $x < p < y$]{#G2}.

(Rudin Theorem 1.20, p. 9.)
:::

Part (a) is called the **archimedean property** of $\mathbb{R}$. Part (b) means **$\mathbb{Q}$ is dense in $\mathbb{R}$**: between any two real numbers lies a rational one.

---

## 2. Immediate Consequences, Alcock §3.5 Connection, and Boundary Check

* **Unboundedness of $\mathbb{N}$:** Setting $x = 1$ in part (a) shows that for every $y \in \mathbb{R}$ there exists $n \in \mathbb{N}$ with $n > y$; hence $\mathbb{N}$ is not bounded above in $\mathbb{R}$.
* **No smallest positive real & arbitrarily small reciprocals:** Setting $y = 1$ and $x = \varepsilon > 0$ in part (a) gives $n \in \mathbb{N}$ with $n\varepsilon > 1$, so $0 < 1/n < \varepsilon$.:sidenote[Alcock (§3.5, p. 42) uses "there is no smallest positive real number" (since $0 < x/2 < x$) as her flagship self-explanation proof; $0 < 1/n < \varepsilon$ strengthens it by placing a rational reciprocal inside $(0, \varepsilon)$.]
* **Why $x > 0$ is necessary in (a):** If $x \le 0$ and $y = 1$, then $nx \le 0 < 1$ for every positive integer $n$.
* **Why $x < y$ is strict in (b):** If $x = y$, no real number $p$ can satisfy $x < p < y$.
* **Converse check (LUB vs. Archimedean):** The LUB property implies the Archimedean property, yet the converse fails: $\mathbb{Q}$ itself is Archimedean while lacking the LUB property ([[ordered-set-and-least-upper-bound-property]]).:sidenote[Non-Archimedean ordered fields exist (e.g., rational functions $\mathbb{R}(t)$ ordered at $\infty$), proving Theorem 1.20(a) genuinely requires completeness.]

---

## 3. Verbatim Formal Proof (Rudin Theorem 1.20, p. 9)

:::proof[Verbatim Proof of Rudin Theorem 1.20]{foldable}
**(a)** Let $A$ be the set of all $nx$, where $n$ runs through the positive integers $\mathbb{N}$. If (a) were false, $y$ would be an upper bound of $A$. Since $A$ is nonempty ($1 \cdot x \in A$) and bounded above, [[real-field-existence-theorem]] yields $\alpha = \sup A$ in $\mathbb{R}$.:sidenote[Bergman Q&A (p. 9): you cannot simply pick "the largest $nx \le y$"; in a non-Archimedean ordered field, all $nx$ can stay strictly below $y$ with no maximum, so $\alpha = \sup A$ is indispensable.]

Since $x > 0$, we have $\alpha - x < \alpha$, so $\alpha - x$ is not an upper bound of $A$. Hence $\alpha - x < mx$ for some positive integer $m$. Adding $x$ to both sides gives $\alpha < (m + 1)x \in A$, contradicting that $\alpha$ is an upper bound of $A$.

**(b)** Since $x < y$, we have $y - x > 0$, so part (a) furnishes a positive integer $n$ such that

$$
n(y - x) > 1.
$$

Apply part (a) again (with $1 > 0$) to obtain positive integers $m_1$ and $m_2$ with $m_1 > nx$ and $m_2 > -nx$.:sidenote[Cummings (§1.8) & Tao (Prop. 5.4.14): first magnify the interval $(x, y)$ by $n$ until its width exceeds $1$, then trap $nx$ between consecutive integers $m - 1$ and $m$.] Then $-m_2 < nx < m_1$. Hence there is an integer $m$ (with $-m_2 \le m \le m_1$) such that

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
Consider the finite set $S = \{k \in \mathbb{Z} \mid -m_2 \le k \le m_1 \text{ and } k > nx\}$. Because $m_1 \in S$, $S$ is nonempty and finite, so it has a least element $m \in S$. By minimality of $m$, we have $m > nx$ and $m - 1 \le nx$ (noting $-m_2 < nx$ forces $m > -m_2$, so $m - 1 \ge -m_2$).
:::

---

## 4. Corollary: Density of the Irrationals

:::corollary[Density of Irrationals in R]{#cor-density-irrationals}
For all $x, y \in \mathbb{R}$ with $x < y$, there exists an irrational number $\gamma \in \mathbb{R} \setminus \mathbb{Q}$ such that $x < \gamma < y$.
:::

:::proof[Shift Proof via Density of Q]{foldable}
Since $x < y$, we have $x - \sqrt{2} < y - \sqrt{2}$. Applying Theorem 1.20(b) to $(x - \sqrt{2}, y - \sqrt{2})$ gives $r \in \mathbb{Q}$ such that
$$
x - \sqrt{2} < r < y - \sqrt{2}.
$$
Adding $\sqrt{2}$ yields $x < r + \sqrt{2} < y$. Put $\gamma = r + \sqrt{2}$. If $\gamma$ were rational, then $\sqrt{2} = \gamma - r$ would be rational (since $\mathbb{Q}$ is closed under subtraction), contradicting [[theorem-irrationality-of-sqrt2]]. Thus $\gamma \in \mathbb{R} \setminus \mathbb{Q}$ with $x < \gamma < y$. $\blacksquare$
:::

:::pitfall[The r = 0 Trap in Scaling Proofs (Silvia Corollary 1.3.4 Oversight)]{#pitfall-zero-scaling}
A classic flawed proof (in Silvia Corollary 1.3.4, p. 29) finds $r \in \mathbb{Q}$ between $x/\sqrt{2}$ and $y/\sqrt{2}$ and sets $\gamma = r\sqrt{2}$. Whenever $x < 0 < y$ (say $x = -1$ and $y = 1$), $r = 0$ satisfies $x/\sqrt{2} < 0 < y/\sqrt{2}$, yet $\gamma = 0 \cdot \sqrt{2} = 0$ is **rational**! Scaling preserves irrationality only when $r \neq 0$ (forcing a subinterval avoiding $0$), whereas the additive shift $\gamma = r + \sqrt{2}$ works uniformly for every $x < y$.
:::

**30-Second Takeaway:** Completeness forces $\mathbb{N}$ to outgrow every real number, which immediately packs both rationals $m/n$ and shifted irrationals $r + \sqrt{2}$ into every open interval $(x, y)$.
