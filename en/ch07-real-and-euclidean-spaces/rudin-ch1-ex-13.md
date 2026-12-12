---
uid: MK-NR6K1E
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-13
status: canonical
schema_version: 2.0.0
lang: en
title_fa: «تمرین ۱.۱۳ رودین — نامساوی مثلثی معکوس برای اعداد مختلط»
title_en: "Rudin Ex. 1.13 — Reverse Triangle Inequality in C"
slogan_fa: اثبات ||x| - |y|| <= |x - y| با کاربرد متقارن نامساوی مثلثی و نتیجه‌گیری پیوستگی لیپشیتسی قدر مطلق
slogan_en: Proving ||x| - |y|| <= |x - y| by applying the triangle inequality symmetrically to x = (x - y) + y and y = (y - x) + x.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 2
sources:
  - rudin-pma-3e#Ch1.Ex13:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
rel_applies_theorem:
  - complex-field-and-modulus
tags:
  - complex-numbers
  - reverse-triangle-inequality
  - modulus
  - rudin
  - stage1-english
---

:::question[Exercise 1.13 — Reverse Triangle Inequality]{#problem}
If :hyp[$x, y$ are complex numbers]{#H1}, prove that
$$
\bigl|\lvert x\rvert - \lvert y\rvert\bigr| \le \lvert x - y\rvert.
$$
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Write $x$ as $(x - y) + y$ and apply the triangle inequality (Rudin Theorem 1.33(e) in [[complex-field-and-modulus]]). What upper bound does this give on $|x| - |y|$?
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
To bound $\bigl||x| - |y|\bigr|$, you need *both* $|x| - |y| \le |x - y|$ and $-(|x| - |y|) = |y| - |x| \le |x - y|$. Obtain the second inequality by swapping $x$ and $y$ and noting $|y - x| = |x - y|$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. From $x = (x - y) + y$ and Theorem 1.33(e), deduce $|x| - |y| \le |x - y|$.
2. From $y = (y - x) + x$, Theorem 1.33(e), and $|y - x| = |-1|\cdot|x - y| = |x - y|$ (Theorem 1.33(c)), deduce $|y| - |x| \le |x - y|$.
3. Combine both bounds using the definition of real absolute value on $t = |x| - |y|$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Decompose $x = (x - y) + y$ to bound $|x| - |y|$ from above, then swap $x$ and $y$ to bound $|y| - |x|$ by the exact same quantity $|x - y|$.
:::

:::::proof[Symmetric Triangle-Inequality Proof]

::::step[Step 1: Bound |x| - |y| Above]{uses="H1" cites="complex-field-and-modulus,ordered-field-and-order-props"}
Write $x = (x - y) + y$. Applying the triangle inequality (Rudin Theorem 1.33(e) in [[complex-field-and-modulus]]) to the two complex numbers $x - y$ and $y$ gives
$$
|x| = |(x - y) + y| \le |x - y| + |y|.
$$
Adding $-|y|$ to both sides (Definition 1.17(i) in [[ordered-field-and-order-props]]) yields
$$
|x| - |y| \le |x - y|.
$$
::::

::::step[Step 2: Bound |y| - |x| Above by Symmetry]{uses="H1" cites="complex-field-and-modulus,ordered-field-and-order-props"}
First observe that $y - x = (-1)(x - y)$ (by Proposition 1.16(c) in [[field-axioms-and-arithmetic-props]]), and $|-1| = 1$ (Definition 1.32), so Theorem 1.33(c) in [[complex-field-and-modulus]] gives
$$
|y - x| = |(-1)(x - y)| = |-1| \cdot |x - y| = |x - y|.
$$
Now write $y = (y - x) + x$ and apply Theorem 1.33(e) again:
$$
|y| = |(y - x) + x| \le |y - x| + |x| = |x - y| + |x|.
$$
Subtracting $|x|$ from both sides gives
$$
-(|x| - |y|) = |y| - |x| \le |x - y|.
$$
::::

::::step[Step 3: Combine Both Bounds into the Outer Absolute Value]{uses="H1" cites="complex-field-and-modulus"}
Let $t = |x| - |y| \in \mathbb{R}$. By Definition 1.32 in [[complex-field-and-modulus]], $|t| = t$ if $t \ge 0$ and $|t| = -t$ if $t < 0$.
* If $|x| - |y| \ge 0$, then $\bigl||x| - |y|\bigr| = |x| - |y| \le |x - y|$ by Step 1.
* If $|x| - |y| < 0$, then $\bigl||x| - |y|\bigr| = |y| - |x| \le |x - y|$ by Step 2.

In both cases,
$$
\bigl|\lvert x\rvert - \lvert y\rvert\bigr| \le \lvert x - y\rvert. \quad \blacksquare
$$
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Proving only one direction:** Showing $|x| - |y| \le |x - y|$ alone is incomplete because $|x| - |y|$ can be negative (for instance, when $x = 0, y = 1$, $|x| - |y| = -1$ whereas $\bigl||x| - |y|\bigr| = 1$). Both $t \le |x - y|$ and $-t \le |x - y|$ are needed.
2. **Omitting why $|y - x| = |x - y|$:** While visually familiar, its rigorous justification in Rudin Chapter 1 comes from $y - x = (-1)(x - y)$ and $|zw| = |z||w|$ (Theorem 1.33(c)).
3. **Confusing with $|x + y| \ge |x| - |y|$:** Replacing $y$ by $-y$ in Step 1 gives $|x + y| \ge |x| - |y|$ (and symmetrically $|x + y| \ge \bigl||x| - |y|\bigr|$), which is the additive form of the reverse triangle inequality.
:::

:::remark[Big-Picture Insight & Connections]
The reverse triangle inequality holds in every metric space $(X, d)$ in the form $|d(x, z) - d(y, z)| \le d(x, y)$ (specializing to $z = 0$ and $d(x, y) = |x - y|$ in $\mathbb{C}$). In analysis, it immediately proves that the modulus map $z \mapsto |z|$ is $1$-Lipschitz—hence uniformly continuous—on $\mathbb{C}$ and on $\mathbb{R}^k$, and it is the standard tool for showing that $|z_n| \to |z|$ whenever $z_n \to z$.
:::
