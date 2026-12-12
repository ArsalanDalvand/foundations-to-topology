---
uid: MK-ME31QC
kind: concept
subtype: structure
slug: euclidean-space-inner-product-and-norm
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۳۶ — فضای اقلیدسی، ضرب داخلی و نرم اقلیدسی
title_en: 1.36 — Euclidean Space, Inner Product, and Norm
aliases: []
slogan_fa: تعریف فضای برداری R^k، ضرب داخلی استاندارد و طول اقلیدسی بردارها
slogan_en: Definition of the k-dimensional real vector space R^k, standard inner product, and Euclidean norm
msc_primary: '26B99'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.36:p16
  - silvia-companion-1999#Sec3.1:p74-77
  - bergman-rudin-notes#p16
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-06T01:30:00Z'
rel_requires:
  - real-field-existence-theorem
  - theorem-existence-of-nth-roots
tags:
  - euclidean-space
  - inner-product
  - euclidean-norm
  - vector-space
  - rudin
  - stage1-english
---

:::abstract[Motivation and Mental Picture]
Real analysis needs one geometric stage where limits, spheres, and continuity work in any dimension. Rudin 1.36 builds $\mathbb{R}^k$ from ordered $k$-tuples of reals, adds componentwise scaling, and defines an inner product and Euclidean norm via [[theorem-existence-of-nth-roots]]. This single step turns flat lists of numbers into metric geometry.
:::

**In plain terms:** A point in $\mathbb{R}^k$ is a list of $k$ coordinates. Adding lists shifts positions, the inner product measures how strongly two directions align, and the Euclidean norm measures straight-line length from the origin.:sidenote[Rudin writes $|\mathbf{x}|$ rather than $\|\mathbf{x}\|_2$ for the Euclidean norm, reserving double bars for general normed spaces later.]

---

## 1. Formal Definition (Rudin 1.36)

:::definition[Euclidean k-Space, Inner Product, and Norm]{#definition}
For each positive integer $k$, let $\mathbb{R}^k$ be the set of all ordered $k$-tuples
$$
\mathbf{x} = (x_1, x_2, \dots, x_k),
$$
where $x_1, \dots, x_k \in \mathbb{R}$ are called the **coordinates** of $\mathbf{x}$. Elements of $\mathbb{R}^k$ are called **points** or **vectors** (especially when $k > 1$) and are written in boldface.

For $\mathbf{y} = (y_1, \dots, y_k) \in \mathbb{R}^k$ and $\alpha \in \mathbb{R}$, define **vector addition** and **scalar multiplication** by
$$
\begin{aligned}
\mathbf{x} + \mathbf{y} &= (x_1 + y_1, \dots, x_k + y_k), \\
\alpha\mathbf{x} &= (\alpha x_1, \dots, \alpha x_k).
\end{aligned}
$$
These operations satisfy the commutative, associative, and distributive laws inherited from [[field-axioms-and-arithmetic-props]], making $\mathbb{R}^k$ a :cloze[vector space]{hint="algebraic structure over the real field"} over $\mathbb{R}$. The zero vector is $\mathbf{0} = (0, \dots, 0)$.

Define the **inner product** (or scalar product) of $\mathbf{x}$ and $\mathbf{y}$ by
$$
\mathbf{x} \cdot \mathbf{y} = \sum_{i=1}^{k} x_i y_i
$$
and the **Euclidean norm** of $\mathbf{x}$ by
$$
|\mathbf{x}| = (\mathbf{x} \cdot \mathbf{x})^{1/2} = \left(\sum_{i=1}^{k} x_i^2\right)^{1/2}.
$$
The vector space $\mathbb{R}^k$ equipped with this inner product and norm is called **euclidean $k$-space** (Rudin 1.36, p. 16).
:::

Because $x_i^2 \ge 0$ for every $x_i \in \mathbb{R}$ ([[ordered-field-and-order-props]]), the sum $\sum_{i=1}^k x_i^2$ is nonnegative. When it is positive, its unique positive square root exists by [[theorem-existence-of-nth-roots]]; when it equals $0$, we set $0^{1/2} = 0$.

### Metric and Norm Intuition (Rudin 1.38)

The Euclidean norm $|\mathbf{x}|$ measures distance from $\mathbf{0}$, so $|\mathbf{x} - \mathbf{y}|$ measures the straight-line distance $d(\mathbf{x}, \mathbf{y})$ between any two points $\mathbf{x}$ and $\mathbf{y}$. Think of this in game terms: an adversary names any $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ and scalar $\alpha \in \mathbb{R}$, and the norm guarantees nonnegative distance that scales cleanly as $|\alpha \mathbf{x}| = |\alpha||\mathbf{x}|$.:sidenote[Silvia (§3.1, Remark 3.1.3) notes that ordered pairs $(a,b) = \{\{a\},\{a,b\}\}$ require nesting conventions to make $(a,b,c)$ well-defined.]

---

## 2. Bergman Student Q&A: Vectors vs. Fields and Zero Vectors

:::question[Bergman Q&A 1: Why is R^k (k >= 3) a vector space and NOT a field?]{foldable}
**Student question:** *$\mathbb{R}^k$ satisfies addition axioms (A1)–(A5), and we just defined a product $\mathbf{x} \cdot \mathbf{y}$ (plus the cross product in $\mathbb{R}^3$). Doesn't that make $\mathbb{R}^k$ a field?*

**Bergman's answer (Berkeley M104 Q&A):** No. A field needs an internal multiplication $F \times F \to F$ satisfying (M1)–(M5) and (D). A vector space only has external scalar multiplication $\mathbb{R} \times \mathbb{R}^k \to \mathbb{R}^k$. The dot product outputs a scalar in $\mathbb{R}$, not a vector in $\mathbb{R}^k$, and the cross product in $\mathbb{R}^3$ fails commutativity, associativity, and inverses. In fact, only $\mathbb{R}^1$ and $\mathbb{R}^2 \cong \mathbb{C}$ admit field structures among Euclidean spaces.
:::

:::question[Bergman Q&A 2: Is the zero vector in R^k the same object as in R^m?]{foldable}
**Student question:** *For $k < m$, is $\mathbf{0} \in \mathbb{R}^k$ literally equal to $\mathbf{0} \in \mathbb{R}^m$?*

**Bergman's answer (to Rudin Def. 1.36, p. 16):** Strictly speaking, no. One is a $k$-tuple and the other is an $m$-tuple. Authors only treat them as equal after explicitly identifying $\mathbb{R}^k$ with the subspace of $\mathbb{R}^m$ whose last $m - k$ coordinates equal $0$.:sidenote[See Silvia (§3.1, Ex. 3.1.9) on how Cartesian products $C \times I$ and $I \times C$ differ as embedded subsets of $\mathbb{R}^3$.]
:::

---

## 3. Triad of Examples ($\mathbb{R}^1$, $\mathbb{R}^2$, $\mathbb{R}^k$) and Stress Test

1. **The real line $\mathbb{R}^1$ (Rudin 1.38):** Here $k = 1$ and $\mathbf{x} = (x)$. The norm $|x| = (x^2)^{1/2}$ coincides with the ordinary absolute value, and $x \cdot y = xy$ matches real multiplication.
2. **The plane $\mathbb{R}^2$ (orthogonal nonzero pair):** Take $\mathbf{x} = (3, -4)$ and $\mathbf{y} = (4, 3)$. Then $|\mathbf{x}| = |\mathbf{y}| = \sqrt{9 + 16} = 5$, yet $\mathbf{x} \cdot \mathbf{y} = 12 - 12 = 0$.
3. **Higher-dimensional $\mathbb{R}^k$ ($k = 3$):** Take $\mathbf{x} = (1, 2, -2)$ and $\mathbf{y} = (2, 1, 2)$ in $\mathbb{R}^3$. Both have norm $\sqrt{1 + 4 + 4} = 3$, and $\mathbf{x} \cdot \mathbf{y} = 2 + 2 - 4 = 0$.

### Hypothesis Stress Test and Converse Check

| Condition | What Breaks If Dropped | Concrete Witness |
| :--- | :--- | :--- |
| Matching dimension $k$ | Inner product and sum are undefined | $(1, 2) \in \mathbb{R}^2$ vs. $(1, 2, 0) \in \mathbb{R}^3$ |
| Real coordinates $x_i \in \mathbb{R}$ | $\sum x_i^2$ can be negative or non-real | $(1, i) \in \mathbb{C}^2$ gives $1^2 + i^2 = 0 \neq \lVert (1,i) \rVert^2$ |
| $k \in \mathbb{N}$ ($k \ge 1$) | No coordinates exist to form tuples | Empty product $\mathbb{R}^0 = \{()\}$ lacks unit directions |

**Is the converse true?** Does $\mathbf{x} \cdot \mathbf{y} = 0$ force $\mathbf{x} = \mathbf{0}$ or $\mathbf{y} = \mathbf{0}$? No: $(3, -4) \cdot (4, 3) = 0$ even though both vectors are nonzero. Similarly, $|\mathbf{x}| = |\mathbf{y}|$ does not force $\mathbf{x} = \mathbf{y}$; every vector on the unit circle has norm $1$.

:::question[Learner-Generated Example Challenge]
Construct two nonzero vectors $\mathbf{x}, \mathbf{y} \in \mathbb{R}^3$ such that $\mathbf{x} \cdot \mathbf{y} = 0$ and $|\mathbf{x}| = |\mathbf{y}| = 1$.
:::

| Operation | Inputs | Output Space | Example in $\mathbb{R}^2$ |
| :--- | :--- | :--- | :--- |
| Vector addition $\mathbf{x} + \mathbf{y}$ | $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ | $\mathbb{R}^k$ | $(1, 2) + (3, -1) = (4, 1)$ |
| Scalar multiplication $\alpha\mathbf{x}$ | $\alpha \in \mathbb{R}$, $\mathbf{x} \in \mathbb{R}^k$ | $\mathbb{R}^k$ | $-2(1, 3) = (-2, -6)$ |
| Inner product $\mathbf{x} \cdot \mathbf{y}$ | $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ | $\mathbb{R}$ | $(3, -4) \cdot (4, 3) = 0$ |
| Euclidean norm $\lvert \mathbf{x} \rvert$ | $\mathbf{x} \in \mathbb{R}^k$ | $[0, \infty) \subseteq \mathbb{R}$ | $\lvert (3, -4) \rvert = 5$ |

:::tip[30-Second Takeaway]
Euclidean space $\mathbb{R}^k$ combines a real vector space structure with the dot product $\mathbf{x} \cdot \mathbf{y} \in \mathbb{R}$ and norm $|\mathbf{x}| = (\mathbf{x}\cdot\mathbf{x})^{1/2} \ge 0$. Keep output types straight ($\mathbb{R}^k$ vs. $\mathbb{R}$), remember orthogonal nonzero vectors have dot product $0$, and never treat $\mathbb{R}^k$ ($k \ge 3$) as a field.
:::
