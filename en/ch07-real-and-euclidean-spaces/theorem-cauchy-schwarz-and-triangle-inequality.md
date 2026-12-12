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
  - silvia-companion-1999#Sec3.1:p75-77
  - bergman-rudin-notes#p16
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-06T01:30:00Z'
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
How do we turn coordinate lists in [[euclidean-space-inner-product-and-norm]] into true geometry? Rudin Theorem 1.37 establishes six norm inequalities in $\mathbb{R}^k$ that lock down length, angle alignment, and straight-line distance. Parts (a), (b), and (f) supply the exact metric-space axioms for $(\mathbb{R}^k, d)$.
:::

**In plain terms:** A dot product never beats the product of the two vector lengths, and walking straight from $\mathbf{x}$ to $\mathbf{z}$ is never longer than detouring through $\mathbf{y}$. Think of it as an adversarial game: an opponent picks any dimension $k$ and any three points $\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^k$, yet all six bounds hold without exception.:sidenote[Silvia (§3.1, Remark 3.1.7) notes that in $\mathbb{R}^2$, $\mathbf{x}\cdot\mathbf{y} = |\mathbf{x}||\mathbf{y}|\cos\theta$, so Cauchy–Schwarz reflects $|\cos\theta| \le 1$.]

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

## 2. Geometric Equality Conditions, Metric Role, and Bergman Addendum

* **Metric structure (Rudin 1.38, p. 17):** Setting $d(\mathbf{x}, \mathbf{y}) = |\mathbf{x} - \mathbf{y}|$, parts (a), (b), and (f) plus symmetry $|\mathbf{x} - \mathbf{y}| = |\mathbf{y} - \mathbf{x}|$ (from (c) with $\alpha = -1$) make $(\mathbb{R}^k, d)$ a metric space.
* **Geometric equality in Cauchy–Schwarz ($\mathbf{x} \parallel \mathbf{y}$):** Equality $|\mathbf{x} \cdot \mathbf{y}| = |\mathbf{x}| |\mathbf{y}|$ holds if and only if $\mathbf{x}$ and $\mathbf{y}$ are parallel (linearly dependent): either $\mathbf{x} = \mathbf{0}$, $\mathbf{y} = \mathbf{0}$, or $\mathbf{x} = \lambda \mathbf{y}$ for some $\lambda \in \mathbb{R}$ (Silvia §3.1, Remark 3.1.7, corresponding to $\theta = 0$ or $\theta = \pi$).:sidenote[Compare the two equality rules: Cauchy–Schwarz allows any real $\lambda \in \mathbb{R}$, whereas the triangle inequality requires $\lambda \ge 0$.]
* **Geometric equality in Triangle Inequalities (Silvia Theorem 3.1.8):** Equality $|\mathbf{x} + \mathbf{y}| = |\mathbf{x}| + |\mathbf{y}|$ holds if and only if $\mathbf{x} = \mathbf{0}$ or $\mathbf{y} = \lambda \mathbf{x}$ with **$\lambda \ge 0$** (same direction). In part (f), $|\mathbf{x} - \mathbf{z}| = |\mathbf{x} - \mathbf{y}| + |\mathbf{y} - \mathbf{z}|$ holds if and only if $\mathbf{y} = r\mathbf{x} + (1 - r)\mathbf{z}$ for some $r \in [0, 1]$, meaning $\mathbf{y}$ lies on the segment joining $\mathbf{x}$ and $\mathbf{z}$.

:::remark[Bergman Addendum on Unit Direction Vectors]{foldable}
George Bergman's errata/addenda (to p. 16) adds a companion statement **(g)** to Theorem 1.37: assuming $k > 0$, for every $\mathbf{x} \in \mathbb{R}^k$ there exists a unit vector $\mathbf{u} \in \mathbb{R}^k$ with $|\mathbf{u}| = 1$ such that $\mathbf{u} \cdot \mathbf{x} = |\mathbf{x}|$. Indeed, if $\mathbf{x} \ne \mathbf{0}$ take $\mathbf{u} = |\mathbf{x}|^{-1}\mathbf{x}$; if $\mathbf{x} = \mathbf{0}$ take any unit vector $\mathbf{u}$, such as $(1, 0, \dots, 0)$.
:::

---

## 3. Triad of Examples, Stress Test, and Converse Check

1. **Same-ray vectors (equality in both (d) and (e)):** Let $\mathbf{x} = (1, 2)$ and $\mathbf{y} = (2, 4) = 2\mathbf{x}$. Then $|\mathbf{x} \cdot \mathbf{y}| = 10 = \sqrt{5} \cdot \sqrt{20} = |\mathbf{x}||\mathbf{y}|$, and $|\mathbf{x} + \mathbf{y}| = |(3, 6)| = 3\sqrt{5} = |\mathbf{x}| + |\mathbf{y}|$.
2. **Orthogonal vectors (strict in both):** Let $\mathbf{x} = (3, 0)$ and $\mathbf{y} = (0, 4)$. Here $|\mathbf{x} \cdot \mathbf{y}| = 0 < 12 = |\mathbf{x}||\mathbf{y}|$, and $|\mathbf{x} + \mathbf{y}| = 5 < 7 = |\mathbf{x}| + |\mathbf{y}|$.
3. **Opposite vectors (equality in (d), strict in (e)):** Let $\mathbf{x} = (1, 0)$ and $\mathbf{y} = (-1, 0) = -\mathbf{x}$. Here $|\mathbf{x} \cdot \mathbf{y}| = 1 = |\mathbf{x}||\mathbf{y}|$ still holds, yet $|\mathbf{x} + \mathbf{y}| = 0 < 2 = |\mathbf{x}| + |\mathbf{y}|$.

### Hypothesis Stress Test and Converse Check

| Condition or Claim | What Happens If Changed | Counterexample / Witness |
| :--- | :--- | :--- |
| Absolute value in (d) | Dropping $\lvert \cdot \rvert$ allows equality to fail for opposite rays | $\mathbf{x} = (1,0), \mathbf{y} = (-1,0) \implies \mathbf{x}\cdot\mathbf{y} = -1 < 1$ |
| Same-ray $\lambda \ge 0$ in (e) | Negative $\lambda$ breaks triangle-inequality equality | $\mathbf{x} = (1,0), \mathbf{y} = (-2,0) \implies \lvert \mathbf{x}+\mathbf{y} \rvert = 1 < 3$ |
| Real coordinates $\mathbb{R}^k$ | Complex vectors require $\overline{y_i}$ in inner product | $(1, i) \cdot (1, i) = 0$ without conjugation |

**Is the converse true?** Three common converse traps fail:
* Does $|\mathbf{x} \cdot \mathbf{y}| = |\mathbf{x}||\mathbf{y}|$ imply $\mathbf{x} = \mathbf{y}$? **No**—it only implies collinearity ($\mathbf{x} \parallel \mathbf{y}$).
* Does linear dependence ($\mathbf{y} = \lambda \mathbf{x}$) imply $|\mathbf{x} + \mathbf{y}| = |\mathbf{x}| + |\mathbf{y}|$? **No**—only $\lambda \ge 0$ works; opposite rays ($\lambda < 0$) give strict inequality.
* Does every distance $d$ satisfying metric axioms (a), (b), (f) come from a norm satisfying scaling (c)? **No**—the discrete metric $d(x, y) = 1$ ($x \neq y$) is bounded and never scales by $|\alpha|$.:sidenote[Keep this distinction ready for metric topology: every norm induces a metric via $d(\mathbf{x},\mathbf{y})=|\mathbf{x}-\mathbf{y}|$, not vice versa.]

---

## 4. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-cauchy-schwarz-and-triangle-inequality]]
:::

:::tip[30-Second Takeaway]
Theorem 1.37 proves six inequalities that give $\mathbb{R}^k$ its metric structure. Cauchy–Schwarz ($|\mathbf{x}\cdot\mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$) becomes equality on any parallel pair $\mathbf{x} \parallel \mathbf{y}$, whereas triangle-inequality equality ($|\mathbf{x}+\mathbf{y}| = |\mathbf{x}|+|\mathbf{y}|$) requires the **same direction** ($\lambda \ge 0$).
:::
