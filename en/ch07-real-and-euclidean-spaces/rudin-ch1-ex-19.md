---
uid: MK-FZNRWK
kind: problem
subtype: university_calc
slug: rudin-ch1-ex-19
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۱.۱۹ رودین — کرهٔ آپولونیوس در فضای اقلیدسی R^k
title_en: Rudin Ex. 1.19 — Apollonius Sphere in Euclidean Space R^k
aliases: []
slogan_fa: تبدیل معادلهٔ فاصله‌ای |x - a| = 2|x - b| به معادلهٔ استاندارد کرهٔ |x - c| = r با تکمیل مربع در R^k
slogan_en: Transforming |x - a| = 2|x - b| into the standard sphere |x - c| = r by completing the square in R^k
msc_primary: '51M05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
  - rudin-pma-3e#Ex1.19:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
  - ordered-field-and-order-props
rel_applies_theorem:
  - euclidean-space-inner-product-and-norm
  - theorem-existence-of-nth-roots
tags:
  - apollonius-sphere
  - euclidean-space
  - completing-the-square
  - sphere
  - rudin-ch1
  - stage1-english
---

:::question[Exercise 1.19 — Apollonius Sphere in R^k]{#problem}
Suppose $\mathbf{a} \in \mathbb{R}^k$, $\mathbf{b} \in \mathbb{R}^k$. Find $\mathbf{c} \in \mathbb{R}^k$ and $r > 0$ such that

$$
|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{b}|
$$

if and only if $|\mathbf{x} - \mathbf{c}| = r$.

*(Rudin's stated solution: $3\mathbf{c} = 4\mathbf{b} - \mathbf{a}$, $3r = 2|\mathbf{b} - \mathbf{a}|$.)*
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Because Euclidean norms are nonnegative, $|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{b}|$ is equivalent to $|\mathbf{x} - \mathbf{a}|^2 = 4|\mathbf{x} - \mathbf{b}|^2$. Check separately what happens if $\mathbf{a} = \mathbf{b}$ versus $\mathbf{a} \ne \mathbf{b}$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Expand both $|\mathbf{x} - \mathbf{a}|^2$ and $4|\mathbf{x} - \mathbf{b}|^2$ using $|\mathbf{u} - \mathbf{v}|^2 = |\mathbf{u}|^2 - 2(\mathbf{u}\cdot\mathbf{v}) + |\mathbf{v}|^2$, divide by $3$, and complete the square in $\mathbf{x}$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Square both sides (noting equivalence by nonnegativity) and group $|\mathbf{x}|^2$, $\mathbf{x}$, and constant terms.
2. Read off $\mathbf{c} = \frac{4\mathbf{b} - \mathbf{a}}{3}$ and simplify $|\mathbf{c}|^2 - \frac{4|\mathbf{b}|^2 - |\mathbf{a}|^2}{3}$ into $\frac{4}{9}|\mathbf{b} - \mathbf{a}|^2$.
3. Conclude $3\mathbf{c} = 4\mathbf{b} - \mathbf{a}$ and $3r = 2|\mathbf{b} - \mathbf{a}|$ when $\mathbf{a} \ne \mathbf{b}$ (so $r > 0$), and explicitly record the degenerate case $\mathbf{a} = \mathbf{b}$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

Assuming $\mathbf{a} \ne \mathbf{b}$ (needed for $r > 0$; see Step 3 for the degenerate case $\mathbf{a} = \mathbf{b}$), the unique center $\mathbf{c}$ and radius $r > 0$ are given by

$$
\mathbf{c} = \frac{4\mathbf{b} - \mathbf{a}}{3} \quad (3\mathbf{c} = 4\mathbf{b} - \mathbf{a}),
\qquad
r = \frac{2}{3}|\mathbf{b} - \mathbf{a}| \quad (3r = 2|\mathbf{b} - \mathbf{a}|).
$$

:::tip[Key Insight]
Squaring $|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{b}|$ and dividing by $4 - 1 = 3$ reduces the distance-ratio equation to a quadratic form where completing the square directly reveals center $\mathbf{c}$ and radius $r$.
:::

:::::proof[Derivation by Completing the Square in R^k]{#proof-apollonius}

::::step[Step 1: Square Both Sides and Collect Terms]{#step-1 cites="euclidean-space-inner-product-and-norm,ordered-field-and-order-props"}
Since $|\mathbf{x} - \mathbf{a}| \ge 0$ and $2|\mathbf{x} - \mathbf{b}| \ge 0$, squaring preserves equivalence:

$$
|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{b}|
\iff
|\mathbf{x} - \mathbf{a}|^2 = 4|\mathbf{x} - \mathbf{b}|^2.
$$

Expanding both sides via $|\mathbf{u} - \mathbf{v}|^2 = |\mathbf{u}|^2 - 2(\mathbf{u}\cdot\mathbf{v}) + |\mathbf{v}|^2$ gives

$$
|\mathbf{x}|^2 - 2(\mathbf{a}\cdot\mathbf{x}) + |\mathbf{a}|^2
= 4\bigl(|\mathbf{x}|^2 - 2(\mathbf{b}\cdot\mathbf{x}) + |\mathbf{b}|^2\bigr).
$$

Moving all terms to the right-hand side yields

$$
\begin{aligned}
3|\mathbf{x}|^2 - 2\bigl((4\mathbf{b} - \mathbf{a})\cdot\mathbf{x}\bigr)
+ \bigl(4|\mathbf{b}|^2 - |\mathbf{a}|^2\bigr) = 0,
\end{aligned}
$$

and dividing by $3$ gives

$$
\begin{aligned}
|\mathbf{x}|^2 - 2\left(\frac{4\mathbf{b} - \mathbf{a}}{3}\cdot\mathbf{x}\right)
+ \frac{4|\mathbf{b}|^2 - |\mathbf{a}|^2}{3} = 0.
\end{aligned}
$$
::::

::::step[Step 2: Complete the Square and Compute r^2]{#step-2 uses="step-1" cites="euclidean-space-inner-product-and-norm"}
Define $\mathbf{c} = \frac{4\mathbf{b} - \mathbf{a}}{3}$, so that $3\mathbf{c} = 4\mathbf{b} - \mathbf{a}$. Adding $|\mathbf{c}|^2$ to both sides of the last equation gives

$$
|\mathbf{x} - \mathbf{c}|^2
= |\mathbf{x}|^2 - 2(\mathbf{c}\cdot\mathbf{x}) + |\mathbf{c}|^2
= |\mathbf{c}|^2 - \frac{4|\mathbf{b}|^2 - |\mathbf{a}|^2}{3}.
$$

Simplify the right-hand side:

$$
\begin{aligned}
|\mathbf{c}|^2 - \frac{4|\mathbf{b}|^2 - |\mathbf{a}|^2}{3}
&= \frac{|4\mathbf{b} - \mathbf{a}|^2 - 3\bigl(4|\mathbf{b}|^2 - |\mathbf{a}|^2\bigr)}{9} \\
&= \frac{16|\mathbf{b}|^2 - 8(\mathbf{a}\cdot\mathbf{b}) + |\mathbf{a}|^2 - 12|\mathbf{b}|^2 + 3|\mathbf{a}|^2}{9} \\
&= \frac{4|\mathbf{b}|^2 - 8(\mathbf{a}\cdot\mathbf{b}) + 4|\mathbf{a}|^2}{9} \\
&= \frac{4|\mathbf{b} - \mathbf{a}|^2}{9}
= \left(\frac{2|\mathbf{b} - \mathbf{a}|}{3}\right)^2.
\end{aligned}
$$

Set $r = \frac{2}{3}|\mathbf{b} - \mathbf{a}| \ge 0$. Since $|\mathbf{x} - \mathbf{c}| \ge 0$ and $r \ge 0$, every step above is reversible:

$$
|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{b}|
\iff
|\mathbf{x} - \mathbf{c}|^2 = r^2
\iff
|\mathbf{x} - \mathbf{c}| = r.
$$
::::

::::step[Step 3: Nondegenerate Case (a != b) vs. Degenerate Case (a = b)]{#step-3 uses="step-2" cites="theorem-cauchy-schwarz-and-triangle-inequality"}
* **Nondegenerate case ($\mathbf{a} \ne \mathbf{b}$):** Then $|\mathbf{b} - \mathbf{a}| > 0$, so $r = \frac{2}{3}|\mathbf{b} - \mathbf{a}| > 0$, fulfilling every requirement of the problem with $3\mathbf{c} = 4\mathbf{b} - \mathbf{a}$ and $3r = 2|\mathbf{b} - \mathbf{a}|$.
* **Degenerate case ($\mathbf{a} = \mathbf{b}$):** The equation becomes $|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{a}|$, which holds if and only if $|\mathbf{x} - \mathbf{a}| = 0$, i.e., $\mathbf{x} = \mathbf{a}$. Here the formula gives $\mathbf{c} = \mathbf{a}$ and $r = 0$.
  No pair $(\mathbf{c}, r)$ with $r > 0$ can satisfy $|\mathbf{x} - \mathbf{c}| = r \iff \mathbf{x} = \mathbf{a}$ in $\mathbb{R}^k$ ($k \ge 1$), because any sphere of radius $r > 0$ contains two distinct points $\mathbf{c} \pm r\mathbf{e}_1$. Thus $\mathbf{a} \ne \mathbf{b}$ is an implicit hypothesis for $r > 0$.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Overlooking the implicit hypothesis $\mathbf{a} \ne \mathbf{b}$:** Rudin asks for $r > 0$, which fails when $\mathbf{a} = \mathbf{b}$ because the locus shrinks to the singleton $\{\mathbf{a}\}$ ($r = 0$). Always note $\mathbf{a} \ne \mathbf{b}$ explicitly.
2. **Sign mistake in $\mathbf{c}$:** Note that $\mathbf{c} = \frac{4\mathbf{b} - \mathbf{a}}{3} = \mathbf{b} + \frac{1}{3}(\mathbf{b} - \mathbf{a})$ lies *beyond* $\mathbf{b}$ on the ray from $\mathbf{a}$ through $\mathbf{b}$. The sphere wraps around $\mathbf{b}$, not $\mathbf{a}$, because points on the locus are twice as far from $\mathbf{a}$ as from $\mathbf{b}$.
   As a quick check, both $\mathbf{x}_1 = \mathbf{b} - \frac{1}{3}(\mathbf{b}-\mathbf{a})$ and $\mathbf{x}_2 = \mathbf{b} + (\mathbf{b}-\mathbf{a})$ satisfy $|\mathbf{x}-\mathbf{a}| = 2|\mathbf{x}-\mathbf{b}|$, and their midpoint is $\mathbf{c} = \frac{1}{2}(\mathbf{x}_1 + \mathbf{x}_2) = \frac{4\mathbf{b}-\mathbf{a}}{3}$.
:::

:::remark[Big-Picture Insight & Connections]
In general, for any ratio $\kappa > 0$ with $\kappa \ne 1$, the Apollonius locus $\{\mathbf{x} \in \mathbb{R}^k : |\mathbf{x} - \mathbf{a}| = \kappa|\mathbf{x} - \mathbf{b}|\}$ ($\mathbf{a} \ne \mathbf{b}$) is a $(k-1)$-sphere with center $\mathbf{c} = \frac{\kappa^2\mathbf{b} - \mathbf{a}}{\kappa^2 - 1}$ and radius $r = \frac{\kappa}{|\kappa^2 - 1|}|\mathbf{b} - \mathbf{a}|$. In the limit $\kappa \to 1$, the sphere flattens into the perpendicular bisector hyperplane $(\mathbf{b} - \mathbf{a})\cdot\mathbf{x} = \frac{1}{2}(|\mathbf{b}|^2 - |\mathbf{a}|^2)$.

In complex analysis ($k = 2$), this locus is the level set $|(z - a)/(z - b)| = \kappa$ of a Möbius transformation, illustrating why Möbius maps carry generalized circles to generalized circles.
:::
