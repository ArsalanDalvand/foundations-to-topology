---
uid: MK-YGJM0P
kind: assertion
subtype: theorem
slug: theorem-cauchy-schwarz-and-triangle-inequality
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۳۷ — نامساوی کوشی-شوارتز و نامساوی مثلثی در فضای اقلیدسی
title_en: 1.37 — Cauchy-Schwarz and Triangle Inequalities in R^k
aliases: []
slogan_fa: کران‌داری ضرب داخلی با حاصل‌ضرب نرم‌ها و خواص متری نرم اقلیدسی در R^k
slogan_en: Inner product bound by product of norms and metric norm properties in Euclidean space R^k
msc_primary: '26D15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.37:p16-17
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
tags:
  - cauchy-schwarz
  - triangle-inequality
  - euclidean-norm
  - metric-space
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
The Euclidean norm on $\mathbb{R}^k$ ([[euclidean-space-inner-product-and-norm]]) behaves geometrically like length in two and three dimensions. Rudin Theorem 1.37 establishes its six foundational inequalities, culminating in the Cauchy–Schwarz inequality and the triangle inequality. Parts (a), (b), and (f) supply the exact axioms needed to treat $\mathbb{R}^k$ as a metric space.
:::

---

## 1. Formal Statement (Rudin Theorem 1.37)

:::theorem[Properties of the Euclidean Norm and Cauchy-Schwarz Inequality]{#statement}
Suppose :hyp[$\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^k$]{#H1} and :hyp[$\alpha \in \mathbb{R}$]{#H2}. Then :goal[all six relations hold]{#G}:

* **(a)** $|\mathbf{x}| \ge 0$;
* **(b)** $|\mathbf{x}| = 0$ if and only if $\mathbf{x} = \mathbf{0}$;
* **(c)** $|\alpha\mathbf{x}| = |\alpha| |\mathbf{x}|$;
* **(d)** $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$ *(Cauchy–Schwarz inequality)*;
* **(e)** $|\mathbf{x} + \mathbf{y}| \le |\mathbf{x}| + |\mathbf{y}|$ *(triangle inequality)*;
* **(f)** $|\mathbf{x} - \mathbf{z}| \le |\mathbf{x} - \mathbf{y}| + |\mathbf{y} - \mathbf{z}|$ *(metric triangle inequality)*.

(Rudin Theorem 1.37, p. 16.)
:::

---

## 2. Metric Role, Equality Cases, and Bergman Addendum

* **Metric structure (Rudin 1.38, p. 17):** Defining $d(\mathbf{x}, \mathbf{y}) = |\mathbf{x} - \mathbf{y}|$, parts (a), (b), and (f) together with symmetry $|\mathbf{x} - \mathbf{y}| = |\mathbf{y} - \mathbf{x}|$ (from part (c) with $\alpha = -1$) show that $(\mathbb{R}^k, d)$ is a metric space.
* **Equality in Cauchy–Schwarz:** Equality $|\mathbf{x} \cdot \mathbf{y}| = |\mathbf{x}| |\mathbf{y}|$ occurs if and only if $\mathbf{x}$ and $\mathbf{y}$ are linearly dependent (one is a real scalar multiple of the other).

:::remark[Bergman Addendum on Unit Direction Vectors]{foldable}
George Bergman's errata/addenda (to p. 16) adds a companion statement **(g)** to Theorem 1.37: assuming $k > 0$, for every $\mathbf{x} \in \mathbb{R}^k$ there exists a unit vector $\mathbf{u} \in \mathbb{R}^k$ with $|\mathbf{u}| = 1$ such that $\mathbf{u} \cdot \mathbf{x} = |\mathbf{x}|$. Indeed, if $\mathbf{x} \ne \mathbf{0}$ take $\mathbf{u} = |\mathbf{x}|^{-1}\mathbf{x}$; if $\mathbf{x} = \mathbf{0}$ take any unit vector $\mathbf{u}$, such as $(1, 0, \dots, 0)$.
:::

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-cauchy-schwarz-and-triangle-inequality]]
:::
