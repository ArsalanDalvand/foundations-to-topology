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
  - silvia-companion-1999#Sec1.1:p1-10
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
Instead of re-proving arithmetic separately for $\mathbb{Q}$, $\mathbb{R}$, and $\mathbb{C}$, Rudin isolates their shared algebraic core: a **field**. Eleven short axioms—five for addition, five for multiplication, and one distributive law—force cancellation, uniqueness of $0$ and $1$, $0x = 0$, and sign rules.
:::

**In plain terms:** A field is any number system where you can add, subtract, multiply, and divide by nonzero elements using familiar rules—even a tiny two-element system $\{0, 1\}$.

---

## 1. Definition of a Field (Rudin Definition 1.12)

:::definition[Field and Field Axioms (Rudin Definition 1.12)]{#definition}
A :cloze[field]{hint="set with addition and multiplication satisfying axioms A, M, D"} is a set $F$ with two operations, **addition** and **multiplication**, satisfying axioms **(A)**, **(M)**, and **(D)**:

**(A) Axioms for addition**
* **(A1)** If $x, y \in F$, then $x + y \in F$.
* **(A2)** Addition is commutative: $x + y = y + x$ for all $x, y \in F$.
* **(A3)** Addition is associative: $(x + y) + z = x + (y + z)$ for all $x, y, z \in F$.
* **(A4)** $F$ contains an element $0$ such that $0 + x = x$ for every $x \in F$.
* **(A5)** To every $x \in F$ corresponds an element $-x \in F$ such that $x + (-x) = 0$.

**(M) Axioms for multiplication**
* **(M1)** If $x, y \in F$, then $xy \in F$.
* **(M2)** Multiplication is commutative: $xy = yx$ for all $x, y \in F$.
* **(M3)** Multiplication is associative: $(xy)z = x(yz)$ for all $x, y, z \in F$.
* **(M4)** $F$ contains an element $1 \neq 0$ such that $1x = x$ for every $x \in F$.:sidenote[Bergman Q&A (p. 5): without $1 \neq 0$, the trivial singleton $\{z\}$ with $z + z = z$ and $zz = z$ would satisfy every other field axiom.]
* **(M5)** If $x \in F$ and $x \neq 0$, then there exists $1/x \in F$ such that $x \cdot (1/x) = 1$.

**(D) The distributive law**
* **(D)** $x(y + z) = xy + xz$ holds for all $x, y, z \in F$.
:::

Following Rudin Remarks 1.13 (p. 6), we write $x - y$ for $x + (-y)$ and $x/y$ for $x \cdot (1/y)$. Similarly, $x + y + z$, $xyz$, $x^2$, and $2x$ abbreviate $(x + y) + z$, $(xy)z$, $xx$, and $x + x$. The rationals $\mathbb{Q}$ form a field under ordinary arithmetic.

:::remark[Intuition: Axioms vs. Provable Theorems]{#intuition-axioms-vs-theorems}
In an axiomatic field $(F, +, \cdot, 0, 1)$, keep a strict line between the **eleven axioms** and **provable consequences**. Suppose $x + w = x + e = x$. We cannot "subtract $x$ from both sides" until we derive cancellation and inverse uniqueness (Proposition 1.14(a)–(c)) from (A3)–(A5).

Likewise, the zero-product rule (Proposition 1.16(b)) rests on the propositional tautology
$$
[P \Rightarrow (Q \lor R)] \equiv [(P \land \neg Q) \Rightarrow R].
$$
To prove "if $xy = 0$, then $x = 0$ or $y = 0$," assume both $xy = 0$ ($P$) and $x \neq 0$ ($\neg Q$). Multiplying by $1/x$ then yields $y = 1 \cdot y = (x^{-1} x)y = x^{-1}(xy) = x^{-1} \cdot 0 = 0$ ($R$).
:::

:::remark[Bergman Q&A: Why 1 ≠ 0 and Field vs. Vector Space]{#bergman-qa-field foldable}
* **Why explicitly stipulate $1 \neq 0$?** Without (M4)'s inequality $1 \neq 0$, the one-element zero ring $\{z\}$ (with $z + z = z$ and $zz = z$) satisfies every other field axiom with $0 = z = 1$. Requiring $1 \neq 0$ rules out $\{z\}$ once and for all, avoiding constant exceptions in later theorems.
* **Field vs. vector space:** Both structures satisfy (A1)–(A5) for addition. However, a field has an **internal** multiplication $F \times F \to F$ obeying (M1)–(M5) and (D). A vector space only has **external** scalar multiplication $F \times V \to V$; extra vector products like dot or cross products in $\mathbb{R}^3$ fail (M2)–(M5).
:::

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

**(c)** By (D), (A5), and (a), $(-x)y + xy = (-x + x)y = 0y = 0$, so Proposition 1.14(c) gives $(-x)y = -(xy)$.:sidenote[Bergman Q&A (p. 7): do not deduce $(-x)y = (-1 \cdot x)y = -(xy)$ here; the identity $(-1)x = -x$ has not been proved yet and follows afterward by setting $x \mapsto 1$.] The equality $x(-y) = -(xy)$ follows identically.

**(d)** Combining part (c) twice with Proposition 1.14(d) yields $(-x)(-y) = -[x(-y)] = -[-(xy)] = xy$. $\blacksquare$
:::

:::question[Guided Proof Completion: Multiplicative Inverses and Sign Rules]{foldable}
Complete each blank in these derivations adapted from Silvia Excursions 1.1.9 and 1.1.14–1.1.16:

1. **Nonzero inverse and double inverse (Excursion 1.1.9):** Suppose $a \in F \setminus \{0\}$. By (M5), $a^{-1} \in F$ satisfies :cloze[$a \cdot a^{-1} = 1$]{hint="defining equation of multiplicative inverse (M5)"}. If $a^{-1} = 0$, Proposition 1.16(a) gives $a^{-1} \cdot a = 0$, forcing :cloze[$1 = 0$]{hint="transitivity of equality"} and contradicting axiom :cloze[(M4)]{hint="multiplicative identity axiom requiring 1 != 0"}. Thus $a^{-1} \neq 0$, so Proposition 1.15(c)–(d) gives $(a^{-1})^{-1} = a$.
2. **Negating an inverse (Excursion 1.1.9):** By Proposition 1.16(d), $(-(a^{-1}))(-a) = a^{-1} \cdot a = 1$, so $-(a^{-1})$ is a :cloze[multiplicative inverse]{hint="unique by Proposition 1.15(c)"} of $-a$. Uniqueness then yields $-(a^{-1}) = (-a)^{-1}$.
3. **Quotient division and subtraction (Excursions 1.1.14 & 1.1.16):** Let $a \in F$ and $b, c, d \in F \setminus \{0\}$. Proposition 1.16(b) ensures $c \cdot d^{-1} \neq 0$. Applying $(uv)^{-1} = u^{-1}v^{-1}$ and $(d^{-1})^{-1} = d$ turns $(a \cdot b^{-1}) \cdot (c \cdot d^{-1})^{-1}$ into :cloze[$(a \cdot d) \cdot (b \cdot c)^{-1}$]{hint="rearranged fraction (ad)/(bc)"}. Likewise, rewrite $(a + b) - (c - d)$ as $(a + b) + (-(c + (-d)))$. Applying :cloze[$-(x + y) = (-x) + (-y)$]{hint="additive inverse of a sum"} and $-(-d) = d$ (Proposition 1.14(d)) reduces it to $(a + b) + (-c + d)$.
:::

---

## 3. Quick Litmus Test and Examples

1. **Non-triviality check (M4):** Does the structure have $1 \neq 0$? The singleton $\{0\}$ satisfies every other axiom yet fails (M4).
2. **Multiplicative inverse check (M5):** Does *every* nonzero element have an inverse inside the set?
3. **Zero-divisor check:** By Proposition 1.16(b), any structure with nonzero elements satisfying $xy = 0$ cannot be a field.

* **Canonical examples:** $\mathbb{Q}$ (Rudin Remark 1.13(b)), $\mathbb{R}$ ([[real-field-existence-theorem]]), and $\mathbb{C}$ with standard addition and multiplication.
* **Smallest finite field $\mathbb{F}_2 = \{0, 1\}$ (Silvia Remark 1.1.2):** Axiom (M4) forces every field to have at least two elements, yet the axioms do **not** require infiniteness.:sidenote[Alcock (§10.4) stresses that the eleven field axioms govern arithmetic structure alone—completely independent of set size or order.] Defining addition $\oplus$ and multiplication $\otimes$ modulo $2$ via the tables below satisfies all eleven axioms (with $-1 = 1$ and $1^{-1} = 1$):

| $\oplus$ | $0$ | $1$ |
| :--- | :--- | :--- |
| $0$ | $0$ | $1$ |
| $1$ | $1$ | $0$ |

| $\otimes$ | $0$ | $1$ |
| :--- | :--- | :--- |
| $0$ | $0$ | $0$ |
| $1$ | $0$ | $1$ |

* **Non-examples:** The integers $\mathbb{Z}$ fail (M5) because $2 \in \mathbb{Z}$ has no integer inverse. Meanwhile, $\mathbb{Z}/6\mathbb{Z}$ fails both (M5) and Proposition 1.16(b) because $2 \cdot 3 \equiv 0 \pmod{6}$.

:::question[Learner-Generated Example Challenge]
Exhibit a commutative algebraic structure with $1 \neq 0$ that satisfies (A1)–(A5), (M1)–(M4), and (D), has no zero divisors, yet fails to be a field.
:::

**30-Second Takeaway:** A field is a two-operation system with $1 \neq 0$ where every nonzero element has an inverse. Those eleven axioms alone guarantee cancellation, zero-product exclusion, and all sign rules—with no mention of size or order.
