---
uid: MK-1E4913
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-18
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۱.۱۸ رودین — وجود بردار متعامد ناصفر در R^k و بررسی k = 1
title_en: Rudin Ex. 1.18 — Existence of a Nonzero Orthogonal Vector in R^k
aliases: []
slogan_fa: ساخت صریح بردار ناصفر y متعامد بر x برای k >= 2 (در دو حالت x = 0 و x != 0) و تحلیل شکست گزاره در k = 1
slogan_en: Constructing y != 0 with x . y = 0 for k >= 2 (covering x = 0 and x != 0) and resolving k = 1
msc_primary: '15A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Ex1.18:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
  - field-axioms-and-arithmetic-props
rel_applies_theorem:
  - euclidean-space-inner-product-and-norm
  - field-axioms-and-arithmetic-props
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
tags:
  - orthogonality
  - euclidean-space
  - inner-product
  - dimension
  - rudin-ch1
  - stage1-english
---

:::question[Exercise 1.18 — Existence of a Nonzero Orthogonal Vector]{#problem}
If $k \ge 2$ and $\mathbf{x} \in \mathbb{R}^k$, prove that there exists $\mathbf{y} \in \mathbb{R}^k$ such that $\mathbf{y} \ne \mathbf{0}$ but $\mathbf{x} \cdot \mathbf{y} = 0$.

Is this also true if $k = 1$?
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Write $\mathbf{x} = (x_1, x_2, \dots, x_k)$. Notice that swapping the first two coordinates with one sign flip gives $(-x_2, x_1, 0, \dots, 0)$, whose inner product with $\mathbf{x}$ is always $0$—unless $x_1 = x_2 = 0$, when that vector collapses to $\mathbf{0}$!
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Split into cases so $\mathbf{y} \ne \mathbf{0}$ is guaranteed: handle $\mathbf{x} = \mathbf{0}$ (and any $\mathbf{x}$ with $x_1 = x_2 = 0$) with $\mathbf{y} = (1, 0, \dots, 0)$, and handle $(x_1, x_2) \ne (0, 0)$ with $\mathbf{y} = (-x_2, x_1, 0, \dots, 0)$. For $k = 1$, use Proposition 1.16(b) (no zero divisors in $\mathbb{R}$).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. For $k \ge 2$, cover $\mathbf{x} = \mathbf{0}$ directly by choosing $\mathbf{y} = \mathbf{e}_1 = (1, 0, \dots, 0) \ne \mathbf{0}$.
2. For $\mathbf{x} \ne \mathbf{0}$, split into $(x_1, x_2) \ne (0, 0)$ (take $\mathbf{y} = (-x_2, x_1, 0, \dots, 0)$) and $x_1 = x_2 = 0$ (take $\mathbf{y} = (1, 0, \dots, 0)$).
3. For $k = 1$, prove the statement holds at $x = 0$ and fails for every $x \ne 0$, so the universal claim over $x \in \mathbb{R}^1$ is false.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Swapping the first two coordinates with a sign flip gives $(-x_2, x_1, 0, \dots, 0) \perp \mathbf{x}$, and handling $x_1 = x_2 = 0$ with $\mathbf{e}_1 = (1, 0, \dots, 0)$ guarantees $\mathbf{y} \neq \mathbf{0}$.
:::

:::::proof[Construction for k >= 2 and Counterexample Analysis for k = 1]{#proof-ortho}

::::step[Step 1: Case k >= 2 and x = 0]{#step-1 cites="euclidean-space-inner-product-and-norm"}
Suppose $k \ge 2$ and $\mathbf{x} = \mathbf{0} = (0, 0, \dots, 0) \in \mathbb{R}^k$. Choose the first standard basis vector

$$
\mathbf{y} = (1, 0, \dots, 0) \in \mathbb{R}^k.
$$

Since $y_1 = 1 \ne 0$, we have $\mathbf{y} \ne \mathbf{0}$, and

$$
\mathbf{x} \cdot \mathbf{y} = 0 \cdot 1 + \sum_{i=2}^k 0 \cdot 0 = 0.
$$
::::

::::step[Step 2: Case k >= 2 and x != 0]{#step-2 cites="euclidean-space-inner-product-and-norm"}
Suppose $k \ge 2$ and $\mathbf{x} = (x_1, x_2, \dots, x_k) \ne \mathbf{0}$. Consider two exhaustive subcases for the first two coordinates $(x_1, x_2)$:

* **Subcase 2a ($(x_1, x_2) \ne (0, 0)$):** At least one of $x_1$ or $x_2$ is nonzero. Since $k \ge 2$, we may define

$$
\mathbf{y} = (-x_2, x_1, 0, \dots, 0) \in \mathbb{R}^k,
$$

where coordinates $y_3, \dots, y_k$ are $0$ (absent if $k = 2$). Because either $-x_2 \ne 0$ or $x_1 \ne 0$, we have $\mathbf{y} \ne \mathbf{0}$, and

$$
\mathbf{x} \cdot \mathbf{y} = x_1(-x_2) + x_2 x_1 + \sum_{i=3}^k x_i \cdot 0 = -x_1 x_2 + x_1 x_2 = 0.
$$

* **Subcase 2b ($x_1 = x_2 = 0$):** Take $\mathbf{y} = (1, 0, \dots, 0) \in \mathbb{R}^k$. Then $y_1 = 1 \ne 0$ gives $\mathbf{y} \ne \mathbf{0}$, and

$$
\mathbf{x} \cdot \mathbf{y} = 0 \cdot 1 + 0 \cdot 0 + \sum_{i=3}^k x_i \cdot 0 = 0.
$$

In every case for $k \ge 2$, there exists $\mathbf{y} \in \mathbb{R}^k$ with $\mathbf{y} \ne \mathbf{0}$ and $\mathbf{x} \cdot \mathbf{y} = 0$.
::::

::::step[Step 3: Resolution for k = 1]{#step-3 cites="field-axioms-and-arithmetic-props"}
**No**, the statement is **false** when $k = 1$ (it fails for every $x \ne 0$). In $\mathbb{R}^1 = \mathbb{R}$, the inner product is ordinary real multiplication, $\mathbf{x} \cdot \mathbf{y} = x y$.

* If $x = 0$, choosing $y = 1 \ne 0$ gives $x \cdot y = 0 \cdot 1 = 0$, so a nonzero orthogonal vector exists at $x = 0$.
* If $x \ne 0$ (for instance, $x = 1$), then for every $y \in \mathbb{R}^1$ with $y \ne 0$, [[field-axioms-and-arithmetic-props|Proposition 1.16(b)]] (a field has no zero divisors) implies $x y \ne 0$. Hence **no** nonzero $y \in \mathbb{R}^1$ satisfies $x \cdot y = 0$.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Unconditionally writing $\mathbf{y} = (-x_2, x_1, 0, \dots, 0)$:** If $\mathbf{x} = \mathbf{0}$, or even if $\mathbf{x} = (0, 0, 5) \in \mathbb{R}^3$ ($k \ge 3$ with $x_1 = x_2 = 0$), the formula $(-x_2, x_1, 0, \dots, 0)$ returns $\mathbf{0}$, violating $\mathbf{y} \ne \mathbf{0}$! Always separate $x_1 = x_2 = 0$ (or pick an index $m$ with $x_m \ne 0$ when $\mathbf{x} \ne \mathbf{0}$).
2. **Saying "it is never true for $k = 1$":** Be precise about quantifiers. The universal statement ("for all $x \in \mathbb{R}^1$, there exists $y \ne 0$ with $x y = 0$") is false, because it fails for every $x \ne 0$; at $x = 0$, $y = 1$ still works.
:::

:::remark[Big-Picture Insight & Connections]
In linear algebra terms, the orthogonal complement $\mathbf{x}^\perp = \{\mathbf{y} \in \mathbb{R}^k : \mathbf{x} \cdot \mathbf{y} = 0\}$ is the kernel of the linear functional $\mathbf{y} \mapsto \mathbf{x} \cdot \mathbf{y}$. By rank–nullity, $\dim(\mathbf{x}^\perp) = k$ if $\mathbf{x} = \mathbf{0}$ and $\dim(\mathbf{x}^\perp) = k - 1$ if $\mathbf{x} \ne \mathbf{0}$.

Thus $\dim(\mathbf{x}^\perp) \ge k - 1 \ge 1$ whenever $k \ge 2$, guaranteeing nonzero vectors in $\mathbf{x}^\perp$, whereas for $k = 1$ and $x \ne 0$, $\dim(\mathbf{x}^\perp) = 0$ forces $\mathbf{x}^\perp = \{0\}$. This exact fact powers the construction of infinitely many solutions in [[rudin-ch1-ex-16|Exercise 1.16]] when $k \ge 3$ ($\dim(\mathbf{u}^\perp) = k - 1 \ge 2$).
:::
