---
uid: MK-R1YWWV
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-17
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۱.۱۷ رودین — قانون متوازی‌الاضلاع در فضای اقلیدسی R^k
title_en: Rudin Ex. 1.17 — The Parallelogram Law in R^k
aliases: []
slogan_fa: اثبات اتحاد متوازی‌الاضلاع با بسط ضرب داخلی و تفسیر هندسی آن بر حسب قطرها و ضلع‌های متوازی‌الاضلاع
slogan_en: Proving the parallelogram identity via inner-product expansion and interpreting diagonals vs. sides geometrically
msc_primary: '51M05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Ex1.17:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
rel_applies_theorem:
  - euclidean-space-inner-product-and-norm
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - parallelogram-law
  - euclidean-space
  - inner-product
  - geometry
  - rudin-ch1
  - stage1-english
---

:::question[Exercise 1.17 — The Parallelogram Identity]{#problem}
Prove that

$$
|\mathbf{x} + \mathbf{y}|^2 + |\mathbf{x} - \mathbf{y}|^2 = 2|\mathbf{x}|^2 + 2|\mathbf{y}|^2
$$

if $\mathbf{x} \in \mathbb{R}^k$ and $\mathbf{y} \in \mathbb{R}^k$. Interpret this geometrically, as a statement about parallelograms.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Recall from [[euclidean-space-inner-product-and-norm|Definition 1.36]] that $|\mathbf{u}|^2 = \mathbf{u} \cdot \mathbf{u} = \sum_{i=1}^k u_i^2$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Use bilinearity and symmetry of the Euclidean inner product to expand both $|\mathbf{x} + \mathbf{y}|^2$ and $|\mathbf{x} - \mathbf{y}|^2$, and notice how the cross term $\pm 2(\mathbf{x} \cdot \mathbf{y})$ cancels upon addition.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Expand $(\mathbf{x} + \mathbf{y}) \cdot (\mathbf{x} + \mathbf{y})$ and $(\mathbf{x} - \mathbf{y}) \cdot (\mathbf{x} - \mathbf{y})$ (or verify coordinatewise).
2. Add the two equations to cancel $\pm 2(\mathbf{x} \cdot \mathbf{y})$.
3. Identify the four vertices $\mathbf{0}, \mathbf{x}, \mathbf{x}+\mathbf{y}, \mathbf{y}$ of the parallelogram spanned by $\mathbf{x}$ and $\mathbf{y}$, and relate $|\mathbf{x}+\mathbf{y}|$ and $|\mathbf{x}-\mathbf{y}|$ to its diagonals.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Expanding $|\mathbf{x} \pm \mathbf{y}|^2 = |\mathbf{x}|^2 \pm 2(\mathbf{x} \cdot \mathbf{y}) + |\mathbf{y}|^2$ produces opposite cross terms $\pm 2(\mathbf{x} \cdot \mathbf{y})$ that cancel identically when added.
:::

:::::proof[Algebraic Proof and Geometric Interpretation]{#proof-parallelogram}

::::step[Step 1: Inner-Product Expansion]{#step-1 cites="euclidean-space-inner-product-and-norm"}
By Definition 1.36, $|\mathbf{u}|^2 = \mathbf{u} \cdot \mathbf{u}$ for every $\mathbf{u} \in \mathbb{R}^k$, and the inner product is symmetric ($\mathbf{x} \cdot \mathbf{y} = \mathbf{y} \cdot \mathbf{x}$) and bilinear. Expanding $|\mathbf{x} + \mathbf{y}|^2$ and $|\mathbf{x} - \mathbf{y}|^2$ gives

$$
\begin{aligned}
|\mathbf{x} + \mathbf{y}|^2
&= (\mathbf{x} + \mathbf{y}) \cdot (\mathbf{x} + \mathbf{y}) \\
&= \mathbf{x} \cdot \mathbf{x} + \mathbf{x} \cdot \mathbf{y} + \mathbf{y} \cdot \mathbf{x} + \mathbf{y} \cdot \mathbf{y} \\
&= |\mathbf{x}|^2 + 2(\mathbf{x} \cdot \mathbf{y}) + |\mathbf{y}|^2,
\end{aligned}
$$

and similarly

$$
\begin{aligned}
|\mathbf{x} - \mathbf{y}|^2
&= (\mathbf{x} - \mathbf{y}) \cdot (\mathbf{x} - \mathbf{y}) \\
&= \mathbf{x} \cdot \mathbf{x} - \mathbf{x} \cdot \mathbf{y} - \mathbf{y} \cdot \mathbf{x} + \mathbf{y} \cdot \mathbf{y} \\
&= |\mathbf{x}|^2 - 2(\mathbf{x} \cdot \mathbf{y}) + |\mathbf{y}|^2.
\end{aligned}
$$
::::

::::step[Step 2: Cancellation of Cross Terms]{#step-2 uses="step-1"}
Adding the two identities cancels $+2(\mathbf{x} \cdot \mathbf{y})$ and $-2(\mathbf{x} \cdot \mathbf{y})$, leaving

$$
|\mathbf{x} + \mathbf{y}|^2 + |\mathbf{x} - \mathbf{y}|^2 = 2|\mathbf{x}|^2 + 2|\mathbf{y}|^2.
$$

(Coordinatewise, this also follows directly by summing $(x_i + y_i)^2 + (x_i - y_i)^2 = 2x_i^2 + 2y_i^2$ over $i = 1, \dots, k$.)
::::

::::step[Step 3: Geometric Interpretation for Parallelograms]{#step-3 uses="step-2"}
When $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ ($k \ge 2$) are non-collinear, the points $\mathbf{0}, \mathbf{x}, \mathbf{x} + \mathbf{y}, \mathbf{y}$ form the four vertices of a parallelogram in the $2$-dimensional plane spanned by $\mathbf{x}$ and $\mathbf{y}$:

* Its two pairs of opposite sides are represented by $\mathbf{x}$ (from $\mathbf{0}$ to $\mathbf{x}$, and from $\mathbf{y}$ to $\mathbf{x} + \mathbf{y}$) and $\mathbf{y}$ (from $\mathbf{0}$ to $\mathbf{y}$, and from $\mathbf{x}$ to $\mathbf{x} + \mathbf{y}$). Their side lengths are $|\mathbf{x}|$ and $|\mathbf{y}|$.
* Its two diagonals join $\mathbf{0}$ to $\mathbf{x} + \mathbf{y}$ (the vector $\mathbf{x} + \mathbf{y}$, of length $|\mathbf{x} + \mathbf{y}|$) and $\mathbf{y}$ to $\mathbf{x}$ (the vector $\mathbf{x} - \mathbf{y}$, of length $|\mathbf{x} - \mathbf{y}|$).

Therefore, the identity states that **in any parallelogram, the sum of the squares of the lengths of the two diagonals equals the sum of the squares of the lengths of all four sides**:

$$
(\text{diagonal}_1)^2 + (\text{diagonal}_2)^2 = 2(\text{side}_1)^2 + 2(\text{side}_2)^2.
$$
::::

:::::

:::example[Concrete Numerical Check]
1. **Orthogonal sides (a $3 \times 4$ rectangle):** Take $\mathbf{x} = (3, 0)$ and $\mathbf{y} = (0, 4)$ in $\mathbb{R}^2$. The diagonals are $\mathbf{x} + \mathbf{y} = (3, 4)$ and $\mathbf{x} - \mathbf{y} = (3, -4)$, both of length $5$:
   $$
   \begin{aligned}
   |\mathbf{x} + \mathbf{y}|^2 + |\mathbf{x} - \mathbf{y}|^2
   &= 5^2 + 5^2 = 50 \\
   &= 2(9) + 2(16) = 2|\mathbf{x}|^2 + 2|\mathbf{y}|^2.
   \end{aligned}
   $$
2. **Non-orthogonal sides:** Take $\mathbf{x} = (1, 2)$ and $\mathbf{y} = (2, 1)$ in $\mathbb{R}^2$. Then $\mathbf{x} + \mathbf{y} = (3, 3)$ and $\mathbf{x} - \mathbf{y} = (-1, 1)$, so
   $$
   \begin{aligned}
   |\mathbf{x} + \mathbf{y}|^2 + |\mathbf{x} - \mathbf{y}|^2
   &= (9 + 9) + (1 + 1) = 20 \\
   &= 2(5) + 2(5) = 2|\mathbf{x}|^2 + 2|\mathbf{y}|^2.
   \end{aligned}
   $$
:::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Sign error on the second diagonal:** The vector joining $\mathbf{y}$ to $\mathbf{x}$ is $\mathbf{x} - \mathbf{y}$ (or $\mathbf{y} - \mathbf{x}$ from $\mathbf{x}$ to $\mathbf{y}$); both have the same Euclidean norm $|\mathbf{x} - \mathbf{y}| = |\mathbf{y} - \mathbf{x}|$. Confusing $|\mathbf{x} - \mathbf{y}|^2$ with $|\mathbf{x}|^2 - |\mathbf{y}|^2$ breaks the identity whenever $\mathbf{x} \cdot \mathbf{y} \ne 0$.
2. **Expecting the parallelogram law to hold for all norms:** Not every norm on $\mathbb{R}^k$ satisfies this identity! For example, the $\ell^1$-norm $|\mathbf{x}|_1 = |x_1| + |x_2|$ in $\mathbb{R}^2$ gives $|(1,0) + (0,1)|_1^2 + |(1,0) - (0,1)|_1^2 = 2^2 + 2^2 = 8 \ne 2(1^2) + 2(1^2) = 4$.
:::

:::remark[Big-Picture Insight & Connections]
The parallelogram law is one half of a fundamental duality in functional analysis. Subtracting the two expansions in Step 1 instead of adding them produces the **polarization identity**

$$
\begin{aligned}
\mathbf{x} \cdot \mathbf{y}
= \frac{1}{4}\bigl(|\mathbf{x} + \mathbf{y}|^2 - |\mathbf{x} - \mathbf{y}|^2\bigr),
\end{aligned}
$$

which recovers the inner product solely from the norm. By the Jordan–von Neumann theorem, a norm on a real vector space arises from an inner product if and only if it satisfies the parallelogram law. Specializing to a rectangle ($\mathbf{x} \cdot \mathbf{y} = 0$, so $|\mathbf{x} + \mathbf{y}| = |\mathbf{x} - \mathbf{y}|$) recovers the Pythagorean theorem $|\mathbf{x} + \mathbf{y}|^2 = |\mathbf{x}|^2 + |\mathbf{y}|^2$.
:::
