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
sources:
  - rudin-pma-3e#Sec1.36:p16
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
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
Real analysis moves seamlessly from the real line $\mathbb{R}$ to higher-dimensional spaces $\mathbb{R}^k$. Rudin 1.36 equips the set of ordered $k$-tuples of real numbers with componentwise vector operations, a scalar-valued inner product, and a Euclidean length (norm) whose existence relies directly on [[theorem-existence-of-nth-roots]]. This structure provides the canonical geometric model for metric spaces.
:::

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
These operations satisfy the commutative, associative, and distributive laws (inherited from [[field-axioms-and-arithmetic-props]]), making $\mathbb{R}^k$ a :cloze[vector space]{hint="algebraic structure over the real field"} over $\mathbb{R}$. The zero element (origin or null vector) is $\mathbf{0} = (0, \dots, 0)$.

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

Because $x_i^2 \ge 0$ for every $x_i \in \mathbb{R}$ ([[ordered-field-and-order-props]]), the sum $\sum_{i=1}^k x_i^2$ is nonnegative. When this sum is positive, its unique positive square root exists by [[theorem-existence-of-nth-roots]]; when it is $0$, we set $0^{1/2} = 0$.

---

## 2. Quick Litmus Test

1. **Matching dimension:** Both $\mathbf{x}$ and $\mathbf{y}$ must belong to the same $\mathbb{R}^k$ before forming $\mathbf{x} + \mathbf{y}$ or $\mathbf{x} \cdot \mathbf{y}$.
2. **Output type discipline:** Vector addition $\mathbf{x} + \mathbf{y}$ and scalar multiplication $\alpha\mathbf{x}$ return vectors in $\mathbb{R}^k$, whereas $\mathbf{x} \cdot \mathbf{y} \in \mathbb{R}$ and $|\mathbf{x}| \in [0, \infty)$ are real scalars.
3. **Zero-product caution:** Unlike multiplication in $\mathbb{R}$, the inner product $\mathbf{x} \cdot \mathbf{y}$ can equal $0$ even when neither $\mathbf{x}$ nor $\mathbf{y}$ is $\mathbf{0}$.

---

## 3. Canonical Cases, Examples, and Comparison

* **The real line $\mathbb{R}^1$ and plane $\mathbb{R}^2$ (Rudin 1.38, p. 17):** $\mathbb{R}^1 = \mathbb{R}$ is called the *real line*, where $|x| = (x^2)^{1/2}$ coincides with the ordinary absolute value. $\mathbb{R}^2$ is called the *plane*, where $|\mathbf{x}| = (x_1^2 + x_2^2)^{1/2}$ is the Pythagorean distance from $\mathbf{0}$.
* **Orthogonal nonzero vectors:** In $\mathbb{R}^2$, let $\mathbf{x} = (3, -4)$ and $\mathbf{y} = (4, 3)$. Then $\mathbf{x} \cdot \mathbf{y} = 12 - 12 = 0$, while $|\mathbf{x}| = |\mathbf{y}| = \sqrt{9 + 16} = 5$.

:::question[Learner-Generated Example Challenge]
Construct two nonzero vectors $\mathbf{x}, \mathbf{y} \in \mathbb{R}^3$ such that $\mathbf{x} \cdot \mathbf{y} = 0$ and $|\mathbf{x}| = |\mathbf{y}| = 1$.
:::

| Operation | Inputs | Output Space | Example in $\mathbb{R}^2$ |
| :--- | :--- | :--- | :--- |
| Vector addition $\mathbf{x} + \mathbf{y}$ | $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ | $\mathbb{R}^k$ | $(1, 2) + (3, -1) = (4, 1)$ |
| Scalar multiplication $\alpha\mathbf{x}$ | $\alpha \in \mathbb{R}$, $\mathbf{x} \in \mathbb{R}^k$ | $\mathbb{R}^k$ | $-2(1, 3) = (-2, -6)$ |
| Inner product $\mathbf{x} \cdot \mathbf{y}$ | $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ | $\mathbb{R}$ | $(3, -4) \cdot (4, 3) = 0$ |
| Euclidean norm $\lvert \mathbf{x} \rvert$ | $\mathbf{x} \in \mathbb{R}^k$ | $[0, \infty) \subseteq \mathbb{R}$ | $\lvert (3, -4) \rvert = 5$ |
