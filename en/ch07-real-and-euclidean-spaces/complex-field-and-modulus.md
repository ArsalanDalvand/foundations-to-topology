---
uid: MK-Z3MJMR
kind: concept
subtype: structure
slug: complex-field-and-modulus
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۲۴–۱.۳۴ — میدان اعداد مختلط، مزدوج مختلط و قدر مطلق
title_en: 1.24–1.34 — The Complex Field, Conjugate, and Modulus
aliases:
  - Complex Numbers
  - Complex Field
  - Rudin 1.24 to 1.34
slogan_fa: ساخت میدان اعداد مختلط از زوج‌های مرتب حقیقی، جایگذاری زیرمیدان حقیقی، مزدوج مختلط و خواص قدر مطلق
slogan_en: Constructing the complex field from ordered pairs of real numbers, subfield embedding of R, complex conjugation, and properties of the modulus
msc_primary: '30A99'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.24-1.34:p12-15
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - field-axioms-and-arithmetic-props
  - ordered-field-and-order-props
  - real-field-existence-theorem
  - theorem-existence-of-nth-roots
tags:
  - complex-numbers
  - complex-conjugate
  - modulus
  - triangle-inequality
  - field-axioms
  - rudin
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
Instead of invoking a mysterious square root of $-1$ by fiat, Rudin 1.24–1.29 constructs the complex field $\mathbb{C}$ algebraically from ordered pairs $(a, b)$ of real numbers. Identifying $(a, 0)$ with $a \in \mathbb{R}$ embeds $\mathbb{R}$ as a subfield of $\mathbb{C}$, while $i = (0, 1)$ satisfies $i^2 = -1$. Conjugation and the Euclidean modulus $|z| = (z\overline{z})^{1/2}$ then supply the metric and inner-product geometry of $\mathbb{C}$.
:::

---

## 1. Construction of the Complex Field (Rudin 1.24–1.29)

:::definition[Complex Numbers and Operations (Rudin 1.24)]{#def-complex}
A :cloze[complex number]{hint="ordered pair of real numbers with componentwise addition and twisted multiplication"} is an ordered pair $(a, b)$ of real numbers, where "ordered" means $(a, b)$ and $(b, a)$ are distinct whenever $a \neq b$. For $x = (a, b)$ and $y = (c, d)$, we write $x = y$ if and only if $a = c$ and $b = d$. We define **addition** and **multiplication** by
$$
x + y = (a + c, b + d), \qquad xy = (ac - bd, ad + bc).
$$
:::

:::theorem[Field Structure of C (Rudin 1.25)]{#thm-1-25}
The definitions of addition and multiplication in Definition 1.24 turn the set $\mathbb{C}$ of all complex numbers into a field ([[field-axioms-and-arithmetic-props]]), with $(0, 0)$ in the role of $0$ and $(1, 0)$ in the role of $1$.
:::

:::proof[Verification of Field Axioms (Rudin 1.25)]{foldable}
Let $x = (a, b)$, $y = (c, d)$, and $z = (e, f)$ be arbitrary elements of $\mathbb{C}$, with $a, b, c, d, e, f \in \mathbb{R}$. We verify every axiom of Definition 1.12 using the field structure of $\mathbb{R}$:

* **(A1) Closure:** Since $a + c, b + d \in \mathbb{R}$, we have $x + y = (a + c, b + d) \in \mathbb{C}$.
* **(A2) Commutativity:** $x + y = (a + c, b + d) = (c + a, d + b) = y + x$.
* **(A3) Associativity:** $(x + y) + z = (a + c, b + d) + (e, f) = (a + c + e, b + d + f) = (a, b) + (c + e, d + f) = x + (y + z)$.
* **(A4) Additive identity:** $x + (0, 0) = (a + 0, b + 0) = (a, b) = x$, and $(0, 0) + x = x$ by (A2).
* **(A5) Additive inverse:** Put $-x = (-a, -b) \in \mathbb{C}$. Then $x + (-x) = (a - a, b - b) = (0, 0)$.
* **(M1) Closure:** Since $ac - bd, ad + bc \in \mathbb{R}$, we have $xy = (ac - bd, ad + bc) \in \mathbb{C}$.
* **(M2) Commutativity:** $xy = (ac - bd, ad + bc) = (ca - db, da + cb) = yx$.
* **(M3) Associativity:** Direct expansion yields
  $$
  \begin{aligned}
  (xy)z &= (ac - bd, ad + bc)(e, f) \\
  &= (ace - bde - adf - bcf, acf - bdf + ade + bce) \\
  &= (a(ce - df) - b(cf + de), a(cf + de) + b(ce - df)) \\
  &= (a, b)(ce - df, cf + de) = x(yz).
  \end{aligned}
  $$
* **(M4) Multiplicative identity:** Because $1 \neq 0$ in $\mathbb{R}$, we have $(1, 0) \neq (0, 0)$, and $(1, 0)(a, b) = (1 \cdot a - 0 \cdot b, 1 \cdot b + 0 \cdot a) = (a, b) = x$.
* **(M5) Multiplicative inverse:** If $x \neq (0, 0)$, then at least one of the real numbers $a, b$ differs from $0$. By Proposition 1.18(d) in [[ordered-field-and-order-props]], $a^2 + b^2 > 0$, so we may define
  $$
  x^{-1} = \left(\frac{a}{a^2 + b^2}, \frac{-b}{a^2 + b^2}\right) \in \mathbb{C}.
  $$
  Multiplying gives
  $$
  x \cdot x^{-1} = \left(\frac{a^2 + b^2}{a^2 + b^2}, \frac{-ab + ba}{a^2 + b^2}\right) = (1, 0).
  $$
* **(D) Distributivity:** Expanding both sides gives
  $$
  \begin{aligned}
  x(y + z) &= (a, b)(c + e, d + f) \\
  &= (ac + ae - bd - bf, ad + af + bc + be) \\
  &= (ac - bd, ad + bc) + (ae - bf, af + be) = xy + xz. \quad \blacksquare
  \end{aligned}
  $$
:::

:::theorem[Subfield Embedding of R into C (Rudin 1.26)]{#thm-1-26}
For any real numbers $a$ and $b$,
$$
(a, 0) + (b, 0) = (a + b, 0), \qquad (a, 0)(b, 0) = (ab, 0).
$$
:::

Because $(a, 0) + (b, 0) = (a + b, 0)$ and $(a, 0)(b, 0) = (ab, 0)$ follow directly from Definition 1.24 (with imaginary parts $0 + 0 = 0$ and $a \cdot 0 + 0 \cdot b = 0$), the complex numbers of the form $(a, 0)$ satisfy the exact same arithmetic laws as the real numbers $a$. Identifying $(a, 0)$ with $a$ embeds $\mathbb{R}$ as a **subfield** of $\mathbb{C}$.

:::definition[The Imaginary Unit i (Rudin 1.27)]{#def-i}
Define $i = (0, 1) \in \mathbb{C}$.
:::

:::theorem[Square of i and Standard Form a + bi (Rudin 1.28–1.29)]{#thm-1-28-29}
1. **(Rudin 1.28):** $i^2 = -1$.
2. **(Rudin 1.29):** If $a$ and $b$ are real, then $(a, b) = a + bi$.
:::

:::proof[Proof of Rudin 1.28 and 1.29]{foldable}
For 1.28, Definition 1.24 gives $i^2 = (0, 1)(0, 1) = (0 \cdot 0 - 1 \cdot 1, 0 \cdot 1 + 1 \cdot 0) = (-1, 0) = -1$ under the identification $(-1, 0) \leftrightarrow -1$.

For 1.29, using the identification $a \leftrightarrow (a, 0)$ and $b \leftrightarrow (b, 0)$ together with $i = (0, 1)$ gives
$$
a + bi = (a, 0) + (b, 0)(0, 1) = (a, 0) + (0, b) = (a, b). \quad \blacksquare
$$
:::

---

## 2. Complex Conjugate and Modulus (Rudin 1.30–1.34)

:::definition[Complex Conjugate, Real Part, and Imaginary Part (Rudin 1.30)]{#def-conjugate}
If $a, b \in \mathbb{R}$ and $z = a + bi$, then the complex number
$$
\overline{z} = a - bi
$$
is called the **conjugate** of $z$. The real numbers $a$ and $b$ are called the **real part** and the **imaginary part** of $z$, written
$$
a = \operatorname{Re}(z), \qquad b = \operatorname{Im}(z).
$$
:::

:::theorem[Properties of Conjugation (Rudin 1.31)]{#thm-1-31}
If $z$ and $w$ are complex numbers, then:
* **(a)** $\overline{z + w} = \overline{z} + \overline{w}$;
* **(b)** $\overline{zw} = \overline{z} \cdot \overline{w}$;
* **(c)** $z + \overline{z} = 2\operatorname{Re}(z)$ and $z - \overline{z} = 2i\operatorname{Im}(z)$;
* **(d)** $z\overline{z}$ is real and positive (except when $z = 0$, in which case $0\overline{0} = 0$).
:::

:::proof[Proof of Rudin 1.31]{foldable}
Write $z = a + bi$ and $w = c + di$ with $a, b, c, d \in \mathbb{R}$.

* **(a)** $\overline{z + w} = \overline{(a + c) + (b + d)i} = (a + c) - (b + d)i = (a - bi) + (c - di) = \overline{z} + \overline{w}$.
* **(b)** $\overline{zw} = \overline{(ac - bd) + (ad + bc)i} = (ac - bd) - (ad + bc)i$, while $\overline{z} \cdot \overline{w} = (a - bi)(c - di) = (ac - bd) - (ad + bc)i$.
* **(c)** $z + \overline{z} = (a + bi) + (a - bi) = 2a = 2\operatorname{Re}(z)$ and $z - \overline{z} = (a + bi) - (a - bi) = 2bi = 2i\operatorname{Im}(z)$.
* **(d)** $z\overline{z} = (a + bi)(a - bi) = a^2 + b^2 \in \mathbb{R}$. By Proposition 1.18(d) in [[ordered-field-and-order-props]], $a^2 + b^2 > 0$ whenever $a \neq 0$ or $b \neq 0$ (i.e., $z \neq 0$), and $0\overline{0} = 0$. $\blacksquare$
:::

:::definition[Absolute Value / Modulus (Rudin 1.32)]{#def-modulus}
If $z$ is a complex number, its **absolute value** (or **modulus**) $|z|$ is the nonnegative square root of $z\overline{z}$; that is,
$$
|z| = (z\overline{z})^{1/2}.
$$
Existence and uniqueness of $|z|$ follow from [[theorem-existence-of-nth-roots]] (with $0^{1/2} = 0$) and Theorem 1.31(d). When $x$ is real, $\overline{x} = x$, so $|x| = \sqrt{x^2}$ agrees with the real absolute value ($|x| = x$ if $x \ge 0$ and $|x| = -x$ if $x < 0$).
:::

:::theorem[Properties of the Complex Modulus (Rudin 1.33)]{#thm-1-33}
Let $z$ and $w$ be complex numbers. Then:
* **(a)** $|z| > 0$ unless $z = 0$, and $|0| = 0$;
* **(b)** $|\overline{z}| = |z|$;
* **(c)** $|zw| = |z||w|$;
* **(d)** $|\operatorname{Re} z| \le |z|$ (and similarly $|\operatorname{Im} z| \le |z|$);
* **(e)** $|z + w| \le |z| + |w|$ *(complex triangle inequality)*.
:::

:::proof[Proof of Rudin 1.33]{foldable}
Put $z = a + bi$ and $w = c + di$ with $a, b, c, d \in \mathbb{R}$.

* **(a)** By Theorem 1.31(d), $z\overline{z} > 0$ if $z \neq 0$ and $0\overline{0} = 0$; taking the nonnegative square root yields $|z| > 0$ when $z \neq 0$ and $|0| = 0$.
* **(b)** $|\overline{z}|^2 = \overline{z}\,\overline{\overline{z}} = \overline{z}z = z\overline{z} = |z|^2$; since both $|\overline{z}|$ and $|z|$ are nonnegative, uniqueness in [[theorem-existence-of-nth-roots]] gives $|\overline{z}| = |z|$.
* **(c)** Expanding gives
  $$
  |zw|^2 = (ac - bd)^2 + (ad + bc)^2 = (a^2 + b^2)(c^2 + d^2) = |z|^2 |w|^2 = (|z||w|)^2.
  $$
  Since $|zw| \ge 0$ and $|z||w| \ge 0$, uniqueness of nonnegative square roots gives $|zw| = |z||w|$.
* **(d)** Since $b^2 \ge 0$, we have $a^2 \le a^2 + b^2$. Taking nonnegative square roots gives $|\operatorname{Re} z| = |a| = \sqrt{a^2} \le \sqrt{a^2 + b^2} = |z|$ (and likewise $b^2 \le a^2 + b^2$ yields $|\operatorname{Im} z| \le |z|$).
* **(e)** Because $\overline{z\overline{w}} = \overline{z}w$ by Theorem 1.31(b), Theorem 1.31(c) gives $z\overline{w} + \overline{z}w = 2\operatorname{Re}(z\overline{w})$. Hence by Theorem 1.31(a), parts (b)–(d), and $|z\overline{w}| = |z||\overline{w}| = |z||w|$:
  $$
  \begin{aligned}
  |z + w|^2 &= (z + w)\overline{(z + w)} = (z + w)(\overline{z} + \overline{w}) \\
  &= z\overline{z} + z\overline{w} + \overline{z}w + w\overline{w} \\
  &= |z|^2 + 2\operatorname{Re}(z\overline{w}) + |w|^2 \\
  &\le |z|^2 + 2|z\overline{w}| + |w|^2 \\
  &= |z|^2 + 2|z||w| + |w|^2 = (|z| + |w|)^2.
  \end{aligned}
  $$
  Since $|z + w| \ge 0$ and $|z| + |w| \ge 0$, taking square roots yields $|z + w| \le |z| + |w|$. $\blacksquare$
:::

:::note[Summation Notation (Rudin 1.34)]
If $x_1, \dots, x_n$ are complex numbers, we write
$$
x_1 + x_2 + \dots + x_n = \sum_{j=1}^{n} x_j.
$$
:::

---

## 3. Quick Litmus Test, Obstruction to Ordering, and Examples

1. **No compatible order on $\mathbb{C}$:** Can $\mathbb{C}$ be made into an ordered field ([[ordered-field-and-order-props]])? No; in any ordered field $1 > 0$ and every nonzero square is positive, whereas $i \neq 0$ satisfies $i^2 = -1 < 0$.
2. **Imaginary part is real:** For $z = a + bi$, $\operatorname{Im}(z) = b \in \mathbb{R}$, not $bi$.
3. **Real vs. complex squares:** For real $x$, $x^2 = |x|^2 \ge 0$; for general complex $z$, $z^2$ may be negative or non-real, whereas $|z|^2 = z\overline{z}$ is always a nonnegative real number.

| Quantity | Formula in $(a, b)$ or $a + bi$ | Example ($z = 3 - 4i$) |
| :--- | :--- | :--- |
| Conjugate $\overline{z}$ | $a - bi$ | $3 + 4i$ |
| Real / Imaginary parts | $\operatorname{Re}(z) = a$, $\operatorname{Im}(z) = b$ | $\operatorname{Re}(z) = 3$, $\operatorname{Im}(z) = -4$ |
| Modulus $\lvert z \rvert$ | $(a^2 + b^2)^{1/2}$ | $\sqrt{9 + 16} = 5$ |
| Multiplicative inverse $z^{-1}$ ($z \neq 0$) | $\overline{z} / \lvert z \rvert^2$ | $\frac{3}{25} + \frac{4}{25}i$ |

:::question[Learner-Generated Example Challenge]
Find two nonzero complex numbers $z$ and $w$ such that $|z + w| = |z| + |w|$, and two nonzero complex numbers $z'$ and $w'$ such that $|z' + w'| < |z'| + |w'|$, checking the exact step in the proof of Theorem 1.33(e) where equality holds or fails.
:::
