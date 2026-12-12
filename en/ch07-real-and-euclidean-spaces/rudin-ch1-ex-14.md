---
uid: MK-FQVHY4
kind: problem
subtype: university_calc
slug: rudin-ch1-ex-14
status: canonical
schema_version: 2.0.0
lang: en
title_fa: «تمرین ۱.۱۴ رودین — محاسبهٔ |1+z|^2 + |1-z|^2 روی دایرهٔ یکه»
title_en: "Rudin Ex. 1.14 — Computing |1 + z|^2 + |1 - z|^2 on the Unit Circle"
slogan_fa: بسط مزدوج مختلط و قانون متوازی‌الاضلاع مقدار ثابت ۴ را برای |1+z|^2 + |1-z|^2 به ازای هر |z| = 1 به دست می‌دهند
slogan_en: Conjugate expansion and the parallelogram law show |1 + z|^2 + |1 - z|^2 equals 4 for every z with |z| = 1.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
  - rudin-pma-3e#Ch1.Ex14:p23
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
  - complex-conjugate
  - parallelogram-law
  - computation
  - rudin
  - stage1-english
---

:::question[Exercise 1.14 — Unit-Circle Sum of Squares]{#problem}
If :hyp[$z$ is a complex number such that $|z| = 1$, that is, such that $z\overline{z} = 1$]{#H1}, compute
$$
|1 + z|^2 + |1 - z|^2.
$$
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Use Definition 1.32 in [[complex-field-and-modulus]]: $|w|^2 = w\overline{w}$ for every $w \in \mathbb{C}$, not $w^2$. Apply this to $w = 1 + z$ and $w = 1 - z$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
By Rudin Theorem 1.31(a) ([[complex-field-and-modulus]]), $\overline{1 + z} = 1 + \overline{z}$ and $\overline{1 - z} = 1 - \overline{z}$ since $\overline{1} = 1$. Expand both products $(1 + z)(1 + \overline{z})$ and $(1 - z)(1 - \overline{z})$ and watch the cross terms cancel.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Compute $|1 + z|^2 = 1 + z + \overline{z} + z\overline{z}$ and $|1 - z|^2 = 1 - z - \overline{z} + z\overline{z}$.
2. Add them to obtain the general identity $|1 + z|^2 + |1 - z|^2 = 2 + 2|z|^2$.
3. Substitute $|z| = 1$ ($z\overline{z} = 1$) to get $4$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

**Answer:** $|1 + z|^2 + |1 - z|^2 = 4$.

:::tip[Key Insight]
Use $|w|^2 = w\overline{w}$ instead of $w^2$; adding $(1 + z)(1 + \overline{z})$ and $(1 - z)(1 - \overline{z})$ cancels the cross terms $\pm(z + \overline{z})$ immediately.
:::

:::::proof[Direct Conjugate Expansion and Geometric Explanation]

::::step[Step 1: Expand Each Squared Modulus via Conjugates]{uses="H1" cites="complex-field-and-modulus"}
By Definition 1.32 in [[complex-field-and-modulus]], $|w|^2 = w\overline{w}$ for every $w \in \mathbb{C}$. Moreover, since $1 \in \mathbb{R}$, we have $\overline{1} = 1$, and Theorem 1.31(a) gives $\overline{1 + z} = 1 + \overline{z}$ and $\overline{1 - z} = 1 - \overline{z}$. Expanding both squared moduli yields:
$$
\begin{aligned}
|1 + z|^2 &= (1 + z)\overline{(1 + z)} = (1 + z)(1 + \overline{z}) = 1 + z + \overline{z} + z\overline{z}, \\
|1 - z|^2 &= (1 - z)\overline{(1 - z)} = (1 - z)(1 - \overline{z}) = 1 - z - \overline{z} + z\overline{z}.
\end{aligned}
$$
::::

::::step[Step 2: Sum and Cancel the Cross Terms]{uses="H1" cites="complex-field-and-modulus,field-axioms-and-arithmetic-props"}
Adding the two expressions cancels $+z + \overline{z}$ against $-z - \overline{z}$:
$$
\begin{aligned}
|1 + z|^2 + |1 - z|^2 &= (1 + 1) + (z + \overline{z} - z - \overline{z}) + 2 z\overline{z} \\
&= 2 + 2 z\overline{z}.
\end{aligned}
$$
Substituting the hypothesis $z\overline{z} = |z|^2 = 1$ gives
$$
|1 + z|^2 + |1 - z|^2 = 2 + 2(1) = 4. \quad \blacksquare
$$

:::warrant[Why is this identity equal to 4 geometrically?]
For arbitrary $u, v \in \mathbb{C}$, the same conjugate calculation proves the parallelogram law $|u + v|^2 + |u - v|^2 = 2|u|^2 + 2|v|^2$. Here $u = 1$ and $v = z$ have $|u| = |v| = 1$, so the parallelogram spanned by $1$ and $z$ is a rhombus of side length $1$ whose diagonals satisfy $|1 + z|^2 + |1 - z|^2 = 4 \cdot 1^2 = 4$.

Equivalently, for $z \neq \pm 1$, the triangle with vertices $-1, z, 1$ is inscribed in the unit circle over the diameter $[-1, 1]$ of length $2$. By Thales's theorem, the angle at $z$ is a right angle, so the Pythagorean theorem gives $|z - (-1)|^2 + |1 - z|^2 = |1 - (-1)|^2 = 2^2 = 4$.
:::
::::

:::::

:::example[Concrete Numerical Check]
Test the non-axis unit-circle point $z = \frac{3}{5} + \frac{4}{5}i$, which satisfies $|z|^2 = \left(\frac{3}{5}\right)^2 + \left(\frac{4}{5}\right)^2 = \frac{9 + 16}{25} = 1$:
$$
\begin{aligned}
|1 + z|^2 &= \left|\frac{8}{5} + \frac{4}{5}i\right|^2 = \left(\frac{8}{5}\right)^2 + \left(\frac{4}{5}\right)^2 = \frac{64 + 16}{25} = \frac{80}{25}, \\
|1 - z|^2 &= \left|\frac{2}{5} - \frac{4}{5}i\right|^2 = \left(\frac{2}{5}\right)^2 + \left(-\frac{4}{5}\right)^2 = \frac{4 + 16}{25} = \frac{20}{25}.
\end{aligned}
$$
Summing the two terms gives $|1 + z|^2 + |1 - z|^2 = \frac{80}{25} + \frac{20}{25} = \frac{100}{25} = 4$, confirming the general result.
:::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Confusing $|w|^2$ with $w^2$:** Writing $|1 + z|^2 = (1 + z)^2 = 1 + 2z + z^2$ is false whenever $z \notin \mathbb{R}$ (for instance, when $z = i$, $|1 + i|^2 = 2$, whereas $(1 + i)^2 = 2i$). Always use $|w|^2 = w\overline{w}$.
2. **Evaluating only at sample points:** Checking $z = 1$ ($2^2 + 0^2 = 4$) or $z = i$ ($2 + 2 = 4$) predicts the answer $4$, but a valid computation must establish the identity for *every* $z$ satisfying $z\overline{z} = 1$.
3. **Degenerate cases $z = \pm 1$:** In the Thales right-triangle picture, $z = 1$ and $z = -1$ collapse the triangle to a segment, yet the algebraic derivation holds unconditionally ($|1 + 1|^2 + |1 - 1|^2 = 4 + 0 = 4$).
:::

:::remark[Big-Picture Insight & Connections]
This calculation is the unit-circle specialization of the **parallelogram law** in $\mathbb{R}^k$ (see [[rudin-ch1-ex-17]]): $|x + y|^2 + |x - y|^2 = 2|x|^2 + 2|y|^2$. In functional analysis, the Jordan–von Neumann theorem proves that a normed vector space comes from an inner product if and only if its norm obeys this parallelogram identity.
:::
