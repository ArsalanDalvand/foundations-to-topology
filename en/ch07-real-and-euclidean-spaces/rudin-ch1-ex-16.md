---
uid: MK-BWXFT2
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-16
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۱.۱۶ رودین — نقاط هم‌فاصله از دو نقطه در فضای اقلیدسی R^k
title_en: Rudin Ex. 1.16 — Equidistant Points from Two Points in Euclidean Space R^k
aliases: []
slogan_fa: بررسی شمار نقاط z با شرط فاصلهٔ برابر r از x و y در ابعاد k >= 3، k = 2 و k = 1 بر حسب مقایسهٔ 2r و d
slogan_en: Classifying solutions to |z - x| = |z - y| = r across dimensions k >= 3, k = 2, and k = 1 via 2r vs. d
msc_primary: '51K05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex1.16:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
  - theorem-cauchy-schwarz-and-triangle-inequality
  - theorem-existence-of-nth-roots
rel_applies_theorem:
  - theorem-cauchy-schwarz-and-triangle-inequality
  - theorem-existence-of-nth-roots
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-existence-and-uniqueness
tags:
  - euclidean-space
  - spheres
  - orthogonality
  - dimension
  - rudin-ch1
  - stage1-english
---

:::question[Exercise 1.16 — Equidistant Points at Radius r in R^k]{#problem}
Suppose $k \ge 3$, $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$, $|\mathbf{x} - \mathbf{y}| = d > 0$, and $r > 0$. Prove:

**(a)** If $2r > d$, there are infinitely many $\mathbf{z} \in \mathbb{R}^k$ such that $|\mathbf{z} - \mathbf{x}| = |\mathbf{z} - \mathbf{y}| = r$.

**(b)** If $2r = d$, there is exactly one such $\mathbf{z}$.

**(c)** If $2r < d$, there is no such $\mathbf{z}$.

How must these statements be modified if $k$ is $2$ or $1$?
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Center coordinates at the midpoint $\mathbf{m} = \frac{1}{2}(\mathbf{x} + \mathbf{y})$ by writing $\mathbf{z} = \mathbf{m} + \mathbf{w}$ and $\mathbf{u} = \frac{1}{2}(\mathbf{y} - \mathbf{x})$, so that $|\mathbf{u}| = d/2 > 0$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Expand $|\mathbf{w} + \mathbf{u}|^2 = r^2$ and $|\mathbf{w} - \mathbf{u}|^2 = r^2$. Subtracting and adding them reduces the system $|\mathbf{z} - \mathbf{x}| = |\mathbf{z} - \mathbf{y}| = r$ to two transparent conditions: $\mathbf{w} \cdot \mathbf{u} = 0$ and $|\mathbf{w}|^2 = r^2 - d^2/4$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Establish the equivalence $|\mathbf{z}-\mathbf{x}| = |\mathbf{z}-\mathbf{y}| = r \iff \mathbf{w}\cdot\mathbf{u} = 0$ and $|\mathbf{w}|^2 = r^2 - d^2/4$ for every $k \ge 1$.
2. Resolve (c) ($r^2 - d^2/4 < 0$) and (b) ($r^2 - d^2/4 = 0 \implies \mathbf{w} = \mathbf{0}$) uniformly for all $k \ge 1$.
3. For (a) ($2r > d$) when $k \ge 3$, build a $1$-parameter family of distinct solutions from two linearly independent vectors orthogonal to $\mathbf{u}$. Then solve $\mathbf{w}\cdot\mathbf{u} = 0$ explicitly for $k = 2$ (two points) and $k = 1$ (zero points).
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Center coordinates at the midpoint $\mathbf{m} = \frac{1}{2}(\mathbf{x} + \mathbf{y})$; adding and subtracting $|\mathbf{w} \pm \mathbf{u}|^2 = r^2$ turns the two sphere equations into $\mathbf{w} \cdot \mathbf{u} = 0$ and $|\mathbf{w}|^2 = r^2 - d^2/4$.
:::

:::::proof[Complete Analysis Across Dimensions k >= 3, k = 2, and k = 1]{#proof-equidistant}

::::step[Step 1: Midpoint Reduction Valid for Every k >= 1]{#step-1 cites="euclidean-space-inner-product-and-norm"}
Let $\mathbf{m} = \frac{1}{2}(\mathbf{x} + \mathbf{y})$ and $\mathbf{u} = \frac{1}{2}(\mathbf{y} - \mathbf{x})$. Then $\mathbf{x} = \mathbf{m} - \mathbf{u}$, $\mathbf{y} = \mathbf{m} + \mathbf{u}$, and $|\mathbf{u}| = \frac{1}{2}|\mathbf{y} - \mathbf{x}| = d/2 > 0$. Writing any $\mathbf{z} \in \mathbb{R}^k$ as $\mathbf{z} = \mathbf{m} + \mathbf{w}$ (with $\mathbf{w} = \mathbf{z} - \mathbf{m}$), we have $\mathbf{z} - \mathbf{x} = \mathbf{w} + \mathbf{u}$ and $\mathbf{z} - \mathbf{y} = \mathbf{w} - \mathbf{u}$.

Because norms are nonnegative, $|\mathbf{z} - \mathbf{x}| = |\mathbf{z} - \mathbf{y}| = r$ holds if and only if $|\mathbf{w} + \mathbf{u}|^2 = r^2$ and $|\mathbf{w} - \mathbf{u}|^2 = r^2$, i.e.,

$$
|\mathbf{w}|^2 + 2(\mathbf{w} \cdot \mathbf{u}) + \frac{d^2}{4} = r^2,
\qquad
|\mathbf{w}|^2 - 2(\mathbf{w} \cdot \mathbf{u}) + \frac{d^2}{4} = r^2.
$$

Subtracting the second equation from the first yields $4(\mathbf{w} \cdot \mathbf{u}) = 0$, and adding them yields $2|\mathbf{w}|^2 + d^2/2 = 2r^2$. Conversely, these two conditions reproduce both squared-norm equations. Hence, for every $k \ge 1$,

$$
|\mathbf{z} - \mathbf{x}| = |\mathbf{z} - \mathbf{y}| = r
\iff
\mathbf{w} \cdot \mathbf{u} = 0
\quad \text{and} \quad
|\mathbf{w}|^2 = r^2 - \frac{d^2}{4}.
$$
::::

::::step[Step 2: Parts (c) and (b) Hold Unchanged for All k >= 1]{#step-2 uses="step-1" cites="theorem-cauchy-schwarz-and-triangle-inequality"}
* **Proof of (c) ($2r < d$):** Here $r < d/2$, so $r^2 - d^2/4 < 0$. By [[theorem-cauchy-schwarz-and-triangle-inequality|Theorem 1.37(a)]], $|\mathbf{w}|^2 \ge 0$ for every $\mathbf{w} \in \mathbb{R}^k$. Thus no $\mathbf{z} \in \mathbb{R}^k$ satisfies $|\mathbf{w}|^2 = r^2 - d^2/4$. (Equivalently, the triangle inequality Theorem 1.37(f) would force $d = |\mathbf{x} - \mathbf{y}| \le |\mathbf{x} - \mathbf{z}| + |\mathbf{z} - \mathbf{y}| = 2r < d$, a contradiction.)
* **Proof of (b) ($2r = d$):** Here $r = d/2$, so $r^2 - d^2/4 = 0$. By Theorem 1.37(b), $|\mathbf{w}|^2 = 0$ holds if and only if $\mathbf{w} = \mathbf{0}$. Moreover, $\mathbf{w} = \mathbf{0}$ satisfies $\mathbf{0} \cdot \mathbf{u} = 0$. Hence $\mathbf{z} = \mathbf{m} = \frac{1}{2}(\mathbf{x} + \mathbf{y})$ is the **unique** solution in $\mathbb{R}^k$ for every $k \ge 1$.
::::

::::step[Step 3: Part (a) for k >= 3 — Infinitely Many Solutions]{#step-3 uses="step-1" cites="theorem-existence-of-nth-roots"}
Assume $k \ge 3$ and $2r > d$. Then $r^2 - d^2/4 > 0$, so by [[theorem-existence-of-nth-roots|Theorem 1.21]] there exists a unique $\rho = \sqrt{r^2 - d^2/4} > 0$.

Since $|\mathbf{u}| = d/2 > 0$, we have $\mathbf{u} = (u_1, \dots, u_k) \ne \mathbf{0}$, so $u_m \ne 0$ for some index $m \in \{1, \dots, k\}$. Because $k \ge 3$, we can pick two distinct indices $p, q \in \{1, \dots, k\} \setminus \{m\}$. Define $\mathbf{v}^{(1)}, \mathbf{v}^{(2)} \in \mathbb{R}^k$ by

$$
v^{(1)}_i =
\begin{cases}
-u_p & \text{if } i = m, \\
u_m & \text{if } i = p, \\
0 & \text{otherwise},
\end{cases}
\qquad
v^{(2)}_i =
\begin{cases}
-u_q & \text{if } i = m, \\
u_m & \text{if } i = q, \\
0 & \text{otherwise}.
\end{cases}
$$

Then $\mathbf{v}^{(1)} \cdot \mathbf{u} = (-u_p)u_m + u_m u_p = 0$ and $\mathbf{v}^{(2)} \cdot \mathbf{u} = (-u_q)u_m + u_m u_q = 0$.

For every $t \in \mathbb{R}$, set $\mathbf{v}_t = \mathbf{v}^{(1)} + t \mathbf{v}^{(2)}$. Its $p$-th coordinate is $u_m \ne 0$, so $\mathbf{v}_t \ne \mathbf{0}$ and $|\mathbf{v}_t| > 0$; also $\mathbf{v}_t \cdot \mathbf{u} = 0$. Define

$$
\mathbf{w}_t = \frac{\rho}{|\mathbf{v}_t|} \mathbf{v}_t,
\qquad
\mathbf{z}_t = \mathbf{m} + \mathbf{w}_t.
$$

Then $\mathbf{w}_t \cdot \mathbf{u} = 0$ and $|\mathbf{w}_t| = \rho$, so $|\mathbf{z}_t - \mathbf{x}| = |\mathbf{z}_t - \mathbf{y}| = r$ by Step 1.

Finally, the $p$-th and $q$-th coordinates of $\mathbf{w}_t$ are $w_{t,p} = \rho u_m / |\mathbf{v}_t| \ne 0$ and $w_{t,q} = \rho t u_m / |\mathbf{v}_t|$, so $w_{t,q} / w_{t,p} = t$. Hence $\mathbf{z}_t = \mathbf{z}_s \implies \mathbf{w}_t = \mathbf{w}_s \implies t = s$. Because $\mathbb{R}$ is infinite, there are infinitely many distinct solutions $\mathbf{z}_t \in \mathbb{R}^k$.
::::

::::step[Step 4: Modifications for k = 2 and k = 1]{#step-4 uses="step-1,step-2" cites="field-axioms-and-arithmetic-props,theorem-existence-of-nth-roots"}
Parts (b) and (c) require **no modification** for $k = 2$ or $k = 1$ (by Step 2). Only part (a) ($2r > d$, where $\rho = \sqrt{r^2 - d^2/4} > 0$) changes:

* **Case $k = 2$ (Exactly two solutions):** Write $\mathbf{u} = (u_1, u_2) \ne (0,0)$ and $\mathbf{w} = (w_1, w_2)$. Every solution to $u_1 w_1 + u_2 w_2 = 0$ has the form $\mathbf{w} = s(-u_2, u_1)$ for a unique $s \in \mathbb{R}$ (explicitly, $s = w_2/u_1$ if $u_1 \ne 0$, or $s = -w_1/u_2$ if $u_1 = 0$ and $u_2 \ne 0$).
  Since $|(-u_2, u_1)| = |\mathbf{u}| = d/2$, the condition $|\mathbf{w}|^2 = \rho^2$ becomes $s^2 (d^2/4) = \rho^2$, yielding $s = \pm \frac{2\rho}{d} = \pm \frac{\sqrt{4r^2 - d^2}}{d}$. Because $\rho > 0$, these two values of $s$ are distinct, giving **exactly two** points $\mathbf{z}_\pm = \mathbf{m} \pm \frac{\sqrt{4r^2 - d^2}}{d}(-u_2, u_1)$.
* **Case $k = 1$ (No solution):** Here $\mathbf{u} = u_1 \in \mathbb{R}$ with $u_1 \ne 0$, and $\mathbf{w} = w_1 \in \mathbb{R}$. The condition $w_1 u_1 = 0$ forces $w_1 = 0$ (by Proposition 1.16(b)), which gives $|w_1|^2 = 0 \ne \rho^2 > 0$. Thus there is **no** such $z \in \mathbb{R}^1$ when $2r > d$.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Assuming $u_1 \ne 0$ in Step 3 without checking:** Writing $\mathbf{v}^{(1)} = (-u_2, u_1, 0, \dots, 0)$ fails if $u_1 = u_2 = 0$ (for example, $\mathbf{u} = (0, 0, 1)$ in $\mathbb{R}^3$). Choosing an index $m$ with $u_m \ne 0$ first avoids division by zero or degenerate zero vectors.
2. **Omitting the $k = 1$ case $2r > d$:** In $\mathbb{R}^1$, two circles of radius $r$ around $x$ and $y$ degenerate to $\{x - r, x + r\}$ and $\{y - r, y + r\}$. They intersect only when $x + r = y - r$ or $y + r = x - r$, forcing $2r = |x - y| = d$; when $2r > d$, they are disjoint.
:::

:::remark[Big-Picture Insight & Connections]
Geometrically, the locus $\{ \mathbf{z} \in \mathbb{R}^k : |\mathbf{z} - \mathbf{x}| = |\mathbf{z} - \mathbf{y}| = r \}$ is the $(k-1)$-sphere of radius $\rho = \sqrt{r^2 - d^2/4}$ centered at $\mathbf{m}$ intersected with the bisecting hyperplane $\mathbf{w} \cdot \mathbf{u} = 0$. This intersection is a $(k-2)$-dimensional sphere $S^{k-2}$ of radius $\rho$.

When $k \ge 3$, $k - 2 \ge 1$, so $S^{k-2}$ is an infinite circle or higher sphere. When $k = 2$, $S^0$ consists of $2$ points; when $k = 1$, the hyperplane $\mathbf{w} \cdot \mathbf{u} = 0$ is the single point $\{\mathbf{m}\}$, at distance $d/2 \ne r$ from $\mathbf{x}$ and $\mathbf{y}$.
:::
