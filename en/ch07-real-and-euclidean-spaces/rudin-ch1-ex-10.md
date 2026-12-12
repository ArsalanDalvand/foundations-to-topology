---
uid: MK-A005DZ
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-10
status: canonical
schema_version: 2.0.0
lang: en
title_fa: «تمرین ۱.۱۰ رودین — ریشه‌های دوم صریح اعداد مختلط و شمارش آن‌ها»
title_en: "Rudin Ex. 1.10 — Explicit Complex Square Roots and Count of Roots"
slogan_fa: فرمول جبری ریشه‌های دوم عدد مختلط w = u + iv برحسب |w| و u و اثبات اینکه هر عدد غیرصفر دقیقاً دو ریشهٔ متمایز دارد
slogan_en: Algebraic formula for complex square roots of w = u + iv via |w| and u, showing every nonzero w has exactly two roots.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
sources:
  - rudin-pma-3e#Ch1.Ex10:p22-23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
  - theorem-existence-of-nth-roots
rel_applies_theorem:
  - theorem-existence-of-nth-roots
  - complex-field-and-modulus
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-existence-and-uniqueness
tags:
  - complex-numbers
  - square-roots
  - algebraic-computation
  - rudin
  - stage1-english
---

:::question[Exercise 1.10 — Complex Square Roots]{#problem}
Suppose :hyp[$z = a + bi$ and $w = u + iv$ with $a, b, u, v \in \mathbb{R}$]{#H1}, and
$$
a = \left(\frac{|w| + u}{2}\right)^{1/2}, \qquad b = \left(\frac{|w| - u}{2}\right)^{1/2}.
$$
Prove that $z^2 = w$ if $v \ge 0$ and that $(\overline{z})^2 = w$ if $v \le 0$. Conclude that every complex number (with one exception!) has two complex square roots.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
First check that the expressions inside both square roots are nonnegative, using $|\operatorname{Re}(w)| \le |w|$ (Theorem 1.33(d) in [[complex-field-and-modulus]]). Then compute $a^2 - b^2$ and $(2ab)^2$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Because $a \ge 0$ and $b \ge 0$, we have $2ab \ge 0$, so $(2ab)^2 = v^2$ yields $2ab = |v|$ rather than $v$. Split into $v \ge 0$ and $v \le 0$ when evaluating $z^2 = (a^2 - b^2) + (2ab)i$ and $(\overline{z})^2 = (a^2 - b^2) - (2ab)i$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Verify $|w| \pm u \ge 0$, so $a, b \ge 0$ are well-defined real numbers via [[theorem-existence-of-nth-roots]].
2. Show $a^2 - b^2 = u$ and $4a^2b^2 = |w|^2 - u^2 = v^2$, whence $2ab = |v|$.
3. Deduce $z^2 = w$ for $v \ge 0$ and $(\overline{z})^2 = w$ for $v \le 0$.
4. Put $\zeta = z$ if $v \ge 0$ and $\zeta = \overline{z}$ if $v < 0$. Show $\pm \zeta$ are distinct when $w \neq 0$, factor $\xi^2 - \zeta^2 = (\xi - \zeta)(\xi + \zeta) = 0$ to rule out a third root, and identify $w = 0$ as the sole exception ($\xi = 0$).
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Because $a, b \ge 0$ force $2ab = |v|$, picking $z$ for $v \ge 0$ or $\overline{z}$ for $v \le 0$ automatically adjusts the sign of the imaginary part; factoring $\xi^2 - \zeta^2 = (\xi - \zeta)(\xi + \zeta) = 0$ then proves no third root can exist.
:::

:::::proof[Verification of Square-Root Formula and Classification of All Roots]

::::step[Step 1: Verify Well-Definedness of a and b]{uses="H1" cites="complex-field-and-modulus,theorem-existence-of-nth-roots"}
By Theorem 1.33(d) in [[complex-field-and-modulus]], $|u| = |\operatorname{Re}(w)| \le |w|$, which means $-|w| \le u \le |w|$. Therefore
$$
\frac{|w| + u}{2} \ge 0 \qquad \text{and} \qquad \frac{|w| - u}{2} \ge 0.
$$
By [[theorem-existence-of-nth-roots]] (together with $0^{1/2} = 0$), the nonnegative real square roots
$$
a = \left(\frac{|w| + u}{2}\right)^{1/2} \ge 0, \qquad b = \left(\frac{|w| - u}{2}\right)^{1/2} \ge 0
$$
are uniquely defined real numbers.
::::

::::step[Step 2: Compute a^2 - b^2 and 2ab]{uses="H1" cites="complex-field-and-modulus"}
Squaring $a$ and $b$ gives $a^2 = \frac{|w| + u}{2}$ and $b^2 = \frac{|w| - u}{2}$, so
$$
a^2 - b^2 = \frac{(|w| + u) - (|w| - u)}{2} = u.
$$
Furthermore, since $|w|^2 = u^2 + v^2$ (Definition 1.32 in [[complex-field-and-modulus]]),
$$
(2ab)^2 = 4 a^2 b^2 = (|w| + u)(|w| - u) = |w|^2 - u^2 = v^2.
$$
Because $a \ge 0$ and $b \ge 0$, we have $2ab \ge 0$. Taking the nonnegative square root of $v^2$ yields
$$
2ab = \sqrt{v^2} = |v|.
$$
::::

::::step[Step 3: Check z^2 and Conjugate-Squared by Sign of v]{uses="H1" cites="strategy-disjunction-and-proof-by-cases,complex-field-and-modulus"}
Using the definition of multiplication in $\mathbb{C}$ and Step 2, we compute:
$$
\begin{aligned}
z^2 &= (a + bi)^2 = (a^2 - b^2) + (2ab)i = u + |v|i, \\
(\overline{z})^2 &= (a - bi)^2 = (a^2 - b^2) - (2ab)i = u - |v|i.
\end{aligned}
$$
* If $v \ge 0$, then $|v| = v$, so $z^2 = u + vi = w$.
* If $v \le 0$, then $-|v| = v$, so $(\overline{z})^2 = u + vi = w$.

(Note that when $v = 0$, both formulas yield $w$: if $u \ge 0$, then $b = 0$ and $z = \overline{z} = \sqrt{u}$; if $u < 0$, then $a = 0$, $b = \sqrt{-u}$, and $z = i\sqrt{-u}$, $\overline{z} = -i\sqrt{-u}$ both square to $u$.)
::::

::::step[Step 4: Count All Complex Square Roots of w]{uses="H1" cites="field-axioms-and-arithmetic-props,strategy-existence-and-uniqueness"}
Let $\zeta = z$ if $v \ge 0$ and $\zeta = \overline{z}$ if $v < 0$. By Step 3, $\zeta^2 = w$, and hence also $(-\zeta)^2 = (-1)^2 \zeta^2 = \zeta^2 = w$.

Suppose $\xi \in \mathbb{C}$ is *any* complex number satisfying $\xi^2 = w$. Then $\xi^2 = \zeta^2$, so
$$
(\xi - \zeta)(\xi + \zeta) = \xi^2 - \zeta^2 = 0.
$$
Since $\mathbb{C}$ is a field, Proposition 1.16(b) in [[field-axioms-and-arithmetic-props]] implies that either $\xi - \zeta = 0$ or $\xi + \zeta = 0$, that is, $\xi \in \{\zeta, -\zeta\}$. Therefore $w$ has *at most two* square roots, namely $\zeta$ and $-\zeta$.

Finally, $\zeta = -\zeta$ holds if and only if $2\zeta = 0$, which holds if and only if $\zeta = 0$ (since $2 \neq 0$ in $\mathbb{C}$), which holds if and only if $w = \zeta^2 = 0$:
* **If $w \neq 0$:** Then $\zeta \neq 0$, so $\zeta \neq -\zeta$, and $w$ has **exactly two distinct** complex square roots, $\zeta$ and $-\zeta$.
* **If $w = 0$ (the unique exception):** Then $\zeta = 0 = -\zeta$, so $0$ is the **only** complex square root of $0$. $\blacksquare$
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Writing $\sqrt{v^2} = v$ without checking signs:** Because $a \ge 0$ and $b \ge 0$, we only know $2ab \ge 0$, so $2ab = \sqrt{v^2} = |v|$. This is precisely why $z^2 = w$ when $v \ge 0$ whereas $(\overline{z})^2 = w$ when $v \le 0$.
2. **Exhibiting two roots without proving there are no others:** Finding $\zeta$ and $-\zeta$ only shows *at least* two roots exist when $w \neq 0$. One still must factor $\xi^2 - \zeta^2 = (\xi - \zeta)(\xi + \zeta) = 0$ in the field $\mathbb{C}$ (Proposition 1.16(b)) to prove *at most* two roots exist.
3. **Forgetting the $v = 0, u < 0$ boundary case:** When $w = u < 0$ lies on the negative real axis, $a = 0$ and $b = \sqrt{-u} > 0$, giving the purely imaginary roots $\pm i\sqrt{-u}$, both of which are still distinct since $w \neq 0$.
:::

:::remark[Big-Picture Insight & Connections]
This exercise solves the quadratic equation $\xi^2 = w$ in $\mathbb{C}$ purely algebraically using only real square roots ([[theorem-existence-of-nth-roots]]), without trigonometric functions or polar angles (compare [[rudin-ch1-ex-11]]). Together with the quadratic formula, it shows that every quadratic polynomial over $\mathbb{C}$ splits into linear factors—the simplest case of the Fundamental Theorem of Algebra.
:::
