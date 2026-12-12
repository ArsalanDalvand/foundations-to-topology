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
  - silvia-companion-1999#Sec1.3.2:p29-32
  - tao-analysis1-2023#Sec5.6:p104-108
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-06T01:30:00Z'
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
In $\mathbb{Q}$, the equation $y^2 = 2$ has no solution ([[theorem-irrationality-of-sqrt2]]). Rudin Theorem 1.21 proves that the completeness of $\mathbb{R}$ ([[real-field-existence-theorem]]) closes every algebraic root gap: every positive real number has a unique positive $n$-th root.
:::

**In plain terms:** Pick any positive target $x > 0$ and any whole-number power $n \ge 1$. On the real line, there is one and only one positive number $y$ whose $n$-th power lands squarely on $x$. In game terms, an adversary chooses any $x > 0$ and $n \in \mathbb{N}$, and you answer with the supremum $y = \sup\{t > 0 \mid t^n < x\}$.:sidenote[Explore how Rudin's supremum $y$ traps $x^{1/n}$ from below in the interactive [[supremum-and-nth-root-visual-lab]].]

---

## 1. Formal Statement (Rudin Theorem 1.21)

:::theorem[Existence and Uniqueness of Positive nth Roots]{#statement}
For every :hyp[real number $x > 0$]{#H1} and every :hyp[positive integer $n > 0$]{#H2}, :goal[there is one and only one positive real number $y$ such that $y^n = x$]{#G} (Rudin Theorem 1.21, p. 10, incorporating Bergman's errata specifying positive $y$).
:::

This unique positive real number $y$ is written $\sqrt[n]{x}$ or $x^{1/n}$. Setting $x = 2$ and $n = 2$ produces $\sqrt{2} \in \mathbb{R}$, which by [[theorem-irrationality-of-sqrt2]] is irrational. To see the supremum approximation and the binomial nudge $y + h$ geometrically, open [[supremum-and-nth-root-visual-lab]].:sidenote[Tao (2023, §5.6) derives the same root by taking $\sup\{t \ge 0 \mid t^n \le x\}$; Rudin uses strict inequality $t^n < x$ so $y \notin E$ cleanly.]

---

## 2. Multiplicativity Corollary and Triad of Examples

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

### Triad of Examples

1. **Irrational root ($x = 2, n = 2$):** $\sqrt{2} \in \mathbb{R} \setminus \mathbb{Q}$ exists even though $y^2 = 2$ fails in $\mathbb{Q}$.
2. **Sub-unit root ($x = 1/4, n = 2$):** $(1/4)^{1/2} = 1/2 > 1/4$. Notice that for $0 < x < 1$, taking $n$-th roots pushes values *upward* ($x < x^{1/n} < 1$).
3. **Odd-order root ($x = 8, n = 3$):** $8^{1/3} = 2$. When $n$ is odd and $x < 0$ (such as $x = -8$), setting $y = -((-x)^{1/n}) = -2$ solves $y^n = x$, though Rudin restricts Theorem 1.21 to $x > 0$.

---

## 3. Hypothesis Stress Test and Converse / Uniqueness Check

| Hypothesis | What Fails If Dropped | Concrete Counterexample / Witness |
| :--- | :--- | :--- |
| $x > 0$ (positivity of $x$) | Zero or no real root exists | $x = 0 \implies y = 0$ (not positive); $x = -4, n = 2$ has no real root since $y^2 \ge 0$ |
| $n \in \mathbb{N}$ ($n > 0$) | Constant map $y^0 = 1$ breaks existence and uniqueness | $n = 0, x = 2$ has no root; $n = 0, x = 1$ has infinitely many |
| $y > 0$ (positivity of $y$) | Uniqueness fails for even $n$ (Bergman erratum) | $x = 4, n = 2 \implies (+2)^2 = (-2)^2 = 4$ |
| LUB property of $\mathbb{R}$ | Existence fails in incomplete ordered fields | In $\mathbb{Q}$, $y^2 = 2$ has no solution |

**Converse and uniqueness check:** Uniqueness proves that $f(y) = y^n$ is injective on $(0, \infty)$, and existence proves it is surjective onto $(0, \infty)$; thus $y \mapsto y^n$ is a bijection $(0, \infty) \to (0, \infty)$ with inverse $x \mapsto x^{1/n}$. Conversely, if $y > 0$ and $y^n = x$ for $n \in \mathbb{N}$, then $x > 0$ automatically by [[ordered-field-and-order-props]]. However, the product rule $(ab)^{1/n} = a^{1/n} b^{1/n}$ does **not** extend to negative $a, b$ for even $n$: $(-1)(-1) = 1$ has square root $1$, whereas $(-1)^{1/2}$ is undefined in $\mathbb{R}$.:sidenote[George Bergman's errata (p. 10) flags Rudin's omission of "positive" in "there is one and only one real $y$" as an essential correction.]

---

## 4. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-existence-of-nth-roots]]
:::

:::tip[30-Second Takeaway]
Completeness of $\mathbb{R}$ guarantees that every positive real $x$ has a unique positive $n$-th root $x^{1/n} = \sup\{t > 0 \mid t^n < x\}$. Positivity of both $x$ and $y$ is essential—$x < 0$ fails even-root existence, $y < 0$ breaks even-root uniqueness, and [[supremum-and-nth-root-visual-lab]] visualizes how $y + h$ eliminates $y^n < x$.
:::
