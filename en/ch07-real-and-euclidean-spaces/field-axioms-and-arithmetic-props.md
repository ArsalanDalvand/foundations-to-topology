---
uid: MK-66PMMX
kind: concept
subtype: structure
slug: field-axioms-and-arithmetic-props
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۱۲–۱.۱۶ — اصول موضوع میدان و خواص جبری جمع و ضرب
title_en: 1.12–1.16 — Field Axioms and Arithmetic Properties
aliases:
  - Field Axioms
  - Rudin Definition 1.12
  - Rudin Propositions 1.14 to 1.16
slogan_fa: اصول جمع، ضرب و توزیع‌پذیری در میدان و پیامدهای پایه‌ای مانند قانون حذف و یکتایی همانی
slogan_en: Addition, multiplication, and distributive axioms of a field and their basic arithmetic consequences.
msc_primary: '12J15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec1.12-1.16:p5-7
  - bergman-rudin-notes#p6
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - theorem-irrationality-of-sqrt2
tags:
  - field-axioms
  - algebra
  - cancellation-law
  - rudin
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
Rather than re-proving everyday rules of arithmetic separately for $\mathbb{Q}$, $\mathbb{R}$, and $\mathbb{C}$, Rudin axiomatizes the algebraic structure they all share: a **field**. Eleven short axioms—five for addition, five for multiplication, and one distributive law—already force cancellation, uniqueness of $0$ and $1$, $0x = 0$, and the sign rules for products.
:::

---

## 1. Definition of a Field (Rudin Definition 1.12)

:::definition[Field and Field Axioms (Rudin Definition 1.12)]{#definition}
A :cloze[field]{hint="set with addition and multiplication satisfying axioms A, M, D"} is a set $F$ with two operations, called **addition** and **multiplication**, satisfying the following field axioms **(A)**, **(M)**, and **(D)**:

**(A) Axioms for addition**
* **(A1)** If $x \in F$ and $y \in F$, then their sum $x + y$ is in $F$.
* **(A2)** Addition is commutative: $x + y = y + x$ for all $x, y \in F$.
* **(A3)** Addition is associative: $(x + y) + z = x + (y + z)$ for all $x, y, z \in F$.
* **(A4)** $F$ contains an element $0$ such that $0 + x = x$ for every $x \in F$.
* **(A5)** To every $x \in F$ corresponds an element $-x \in F$ such that $x + (-x) = 0$.

**(M) Axioms for multiplication**
* **(M1)** If $x \in F$ and $y \in F$, then their product $xy$ is in $F$.
* **(M2)** Multiplication is commutative: $xy = yx$ for all $x, y \in F$.
* **(M3)** Multiplication is associative: $(xy)z = x(yz)$ for all $x, y, z \in F$.
* **(M4)** $F$ contains an element $1 \neq 0$ such that $1x = x$ for every $x \in F$.
* **(M5)** If $x \in F$ and $x \neq 0$, then there exists an element $1/x \in F$ such that $x \cdot (1/x) = 1$.

**(D) The distributive law**
* **(D)** $x(y + z) = xy + xz$ holds for all $x, y, z \in F$.
:::

Following Rudin Remarks 1.13 (p. 6), we abbreviate $x + (-y)$ as $x - y$, $x \cdot (1/y)$ as $x/y$, $(x + y) + z$ as $x + y + z$, $(xy)z$ as $xyz$, $xx$ as $x^2$, and $x + x$ as $2x$. The rational numbers $\mathbb{Q}$ with usual addition and multiplication form a field.

---

## 2. Arithmetic Consequences (Rudin Propositions 1.14–1.16)

:::theorem[Additive Consequences (Rudin Proposition 1.14)]{#prop-1-14}
The axioms for addition imply the following statements for all $x, y, z \in F$:
* **(a)** If $x + y = x + z$, then $y = z$ (cancellation law).
* **(b)** If $x + y = x$, then $y = 0$ (uniqueness of $0$ in A4).
* **(c)** If $x + y = 0$, then $y = -x$ (uniqueness of $-x$ in A5).
* **(d)** $-(-x) = x$.
:::

:::proof[Proof of Rudin Proposition 1.14]{foldable}
If $x + y = x + z$, then axioms (A) give:
$$
\begin{aligned}
y &= 0 + y = (-x + x) + y = -x + (x + y) \\
  &= -x + (x + z) = (-x + x) + z = 0 + z = z,
\end{aligned}
$$
proving **(a)**. Taking $z = 0$ in (a) gives **(b)**. Taking $z = -x$ in (a) gives **(c)**. Since $-x + x = 0$, applying (c) with $-x$ in place of $x$ gives **(d)**. $\blacksquare$
:::

As George Bergman notes in his *Errata and Addenda* (p. 6), Rudin also uses the identity $-(x + y) = (-x) + (-y)$ implicitly in later arguments; it follows directly from Proposition 1.14(c) since $(x + y) + ((-x) + (-y)) = 0$.

:::theorem[Multiplicative Consequences (Rudin Proposition 1.15)]{#prop-1-15}
The axioms for multiplication imply the following statements for all $x, y, z \in F$:
* **(a)** If $x \neq 0$ and $xy = xz$, then $y = z$.
* **(b)** If $x \neq 0$ and $xy = x$, then $y = 1$.
* **(c)** If $x \neq 0$ and $xy = 1$, then $y = 1/x$.
* **(d)** If $x \neq 0$, then $1/(1/x) = x$.
:::

The proof of Proposition 1.15 mirrors Proposition 1.14 step for step, replacing $+$ with $\cdot$, $0$ with $1$, and $-x$ with $1/x$ (requiring $x \neq 0$ to invoke M5).

:::theorem[Distributive and Sign Rules (Rudin Proposition 1.16)]{#prop-1-16}
The field axioms imply the following statements for any $x, y, z \in F$:
* **(a)** $0x = 0$.
* **(b)** If $x \neq 0$ and $y \neq 0$, then $xy \neq 0$.
* **(c)** $(-x)y = -(xy) = x(-y)$.
* **(d)** $(-x)(-y) = xy$.
:::

:::proof[Proof of Rudin Proposition 1.16]{foldable}
**(a)** By (D) and (A4), $0x + 0x = (0 + 0)x = 0x$. Proposition 1.14(b) then implies $0x = 0$.

**(b)** Assume $x \neq 0$ and $y \neq 0$, but $xy = 0$. By (M5), (M3), and part (a):
$$
\begin{aligned}
1 &= \left(\frac{1}{y}\right)\left(\frac{1}{x}\right)xy \\
  &= \left(\frac{1}{y}\right)\left(\frac{1}{x}\right)0 = 0,
\end{aligned}
$$
contradicting $1 \neq 0$ in (M4). Thus $xy \neq 0$.

**(c)** By (D), (A5), and (a), $(-x)y + xy = (-x + x)y = 0y = 0$, so Proposition 1.14(c) gives $(-x)y = -(xy)$. The equality $x(-y) = -(xy)$ follows identically.

**(d)** Combining part (c) twice with Proposition 1.14(d) yields $(-x)(-y) = -[x(-y)] = -[-(xy)] = xy$. $\blacksquare$
:::

---

## 3. Quick Litmus Test and Examples

1. **Non-triviality check (M4):** Does the structure have $1 \neq 0$? The singleton $\{0\}$ satisfies every other axiom yet fails (M4).
2. **Multiplicative inverse check (M5):** Does *every* nonzero element have an inverse inside the set?
3. **Zero-divisor check:** By Proposition 1.16(b), any structure with nonzero elements satisfying $xy = 0$ cannot be a field.

* **Canonical examples:** $\mathbb{Q}$ (Rudin Remark 1.13(b)), $\mathbb{R}$ ([[real-field-existence-theorem]]), and $\mathbb{C}$ with standard addition and multiplication.
* **Non-examples:** The integers $\mathbb{Z}$ fail (M5) because $2 \in \mathbb{Z}$ has no integer multiplicative inverse; $\mathbb{Z}/6\mathbb{Z}$ fails (M5) and Proposition 1.16(b) because $2 \cdot 3 \equiv 0 \pmod{6}$.

:::question[Learner-Generated Example Challenge]
Exhibit a commutative algebraic structure with $1 \neq 0$ that satisfies (A1)–(A5), (M1)–(M4), and (D), has no zero divisors, yet fails to be a field.
:::
