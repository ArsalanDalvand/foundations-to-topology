---
uid: MK-W21NDQ
kind: proof
subtype: rigorous
slug: proof-cauchy-schwarz-and-triangle-inequality
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۳۷ — برهان نامساوی کوشی-شوارتز و نامساوی مثلثی
title_en: 1.37 — Proof of Cauchy-Schwarz and Triangle Inequalities
aliases: []
slogan_fa: اثبات نامساوی کوشی-شوارتز با نامنفی بودن مجموع مربعات و استنتاج نامساوی مثلثی از بسط نرم
slogan_en: Proving Cauchy-Schwarz via nonnegativity of sums of squares and deducing the triangle inequality
msc_primary: '26D15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 4
verification_tier: L0_schema
proof_methods:
  - direct
sources:
  - rudin-pma-3e#Sec1.37:p16-17
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_proves:
  - theorem-cauchy-schwarz-and-triangle-inequality
rel_requires:
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - cauchy-schwarz
  - triangle-inequality
  - euclidean-norm
  - direct-proof
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Direct verification of parts (a)–(c), a self-contained quadratic nonnegativity proof of the real Cauchy–Schwarz inequality (d), and verbatim Rudin expansion for the triangle inequalities (e)–(f) (Rudin Theorem 1.37, pp. 16–17).
* **Three-line roadmap:** Verify positivity, definiteness, and homogeneity from $\sum_{i=1}^k x_i^2$ $\leftarrow$ expand $|\mathbf{x} - t\mathbf{y}|^2 \ge 0$ at $t = (\mathbf{x}\cdot\mathbf{y})/|\mathbf{y}|^2$ to prove $|\mathbf{x}\cdot\mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$ $\leftarrow$ expand $|\mathbf{x}+\mathbf{y}|^2$ to obtain (e) and substitute differences for (f).
* **Motivation:** Minimizing the nonnegative squared distance $|\mathbf{x} - t\mathbf{y}|^2$ along the line spanned by $\mathbf{y}$ immediately forces the Cauchy–Schwarz bound.
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 1.37, pp. 16–17)

:::::proof[Proof of Euclidean Norm Properties, Cauchy-Schwarz, and Triangle Inequalities]

::::step[Step 1: Verify Positivity, Definiteness, and Scaling]{uses="H1,H2" cites="euclidean-space-inner-product-and-norm,ordered-field-and-order-props,theorem-existence-of-nth-roots"}
Let $\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^k$ ($H1$) and $\alpha \in \mathbb{R}$ ($H2$). By [[ordered-field-and-order-props]], $x_i^2 \ge 0$ for each $i$, so $\sum_{i=1}^k x_i^2 \ge 0$ and its nonnegative square root satisfies $|\mathbf{x}| \ge 0$, proving (a).

A sum of nonnegative real numbers equals $0$ if and only if every term equals $0$, so $|\mathbf{x}| = 0 \iff \sum_{i=1}^k x_i^2 = 0 \iff x_i = 0$ for all $i \iff \mathbf{x} = \mathbf{0}$, proving (b). For (c), [[theorem-existence-of-nth-roots]] gives

$$
\begin{aligned}
|\alpha\mathbf{x}| &= \left(\sum_{i=1}^{k} (\alpha x_i)^2\right)^{1/2} \\
&= \left(\alpha^2 \sum_{i=1}^{k} x_i^2\right)^{1/2} = |\alpha||\mathbf{x}|.
\end{aligned}
$$
::::

::::step[Step 2: Prove the Real Cauchy-Schwarz Inequality]{uses="H1" cites="ordered-field-and-order-props"}
If $\mathbf{y} = \mathbf{0}$, both sides of (d) equal $0$ and the inequality holds trivially. Suppose $\mathbf{y} \ne \mathbf{0}$, so $|\mathbf{y}|^2 > 0$ by part (b). For every real number $t \in \mathbb{R}$, part (a) and bilinearity of the inner product yield

$$
\begin{aligned}
0 \le |\mathbf{x} - t\mathbf{y}|^2 &= (\mathbf{x} - t\mathbf{y}) \cdot (\mathbf{x} - t\mathbf{y}) \\
&= |\mathbf{x}|^2 - 2t(\mathbf{x} \cdot \mathbf{y}) + t^2 |\mathbf{y}|^2.
\end{aligned}
$$

Setting $t = (\mathbf{x} \cdot \mathbf{y}) / |\mathbf{y}|^2$ gives

$$
\begin{aligned}
0 &\le |\mathbf{x}|^2 - 2\frac{(\mathbf{x} \cdot \mathbf{y})^2}{|\mathbf{y}|^2}
+ \frac{(\mathbf{x} \cdot \mathbf{y})^2}{|\mathbf{y}|^2} \\
&= |\mathbf{x}|^2 - \frac{(\mathbf{x} \cdot \mathbf{y})^2}{|\mathbf{y}|^2}.
\end{aligned}
$$

Multiplying by $|\mathbf{y}|^2 > 0$ produces $(\mathbf{x} \cdot \mathbf{y})^2 \le |\mathbf{x}|^2 |\mathbf{y}|^2$, and taking nonnegative square roots yields $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$, proving (d).

:::warrant[Why is this choice of t optimal?]
The expression $q(t) = |\mathbf{y}|^2 t^2 - 2(\mathbf{x}\cdot\mathbf{y})t + |\mathbf{x}|^2$ is a quadratic polynomial in $t$ with positive leading coefficient $|\mathbf{y}|^2$. Its minimum occurs at $t = (\mathbf{x}\cdot\mathbf{y})/|\mathbf{y}|^2$, and requiring $q(t) \ge 0$ there is equivalent to the discriminant condition $4(\mathbf{x}\cdot\mathbf{y})^2 - 4|\mathbf{x}|^2|\mathbf{y}|^2 \le 0$.
:::
::::

::::step[Step 3: Deduce the Triangle Inequality]{uses="H1"}
Using bilinearity of the inner product and part (d) (in the form $\mathbf{x} \cdot \mathbf{y} \le |\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$), we compute verbatim as in Rudin (p. 17):

$$
\begin{aligned}
|\mathbf{x} + \mathbf{y}|^2 &= (\mathbf{x} + \mathbf{y}) \cdot (\mathbf{x} + \mathbf{y}) \\
&= \mathbf{x} \cdot \mathbf{x} + 2\mathbf{x} \cdot \mathbf{y} + \mathbf{y} \cdot \mathbf{y} \\
&\le |\mathbf{x}|^2 + 2|\mathbf{x}| |\mathbf{y}| + |\mathbf{y}|^2 \\
&= (|\mathbf{x}| + |\mathbf{y}|)^2.
\end{aligned}
$$

Because both $|\mathbf{x} + \mathbf{y}| \ge 0$ and $|\mathbf{x}| + |\mathbf{y}| \ge 0$, taking square roots gives $|\mathbf{x} + \mathbf{y}| \le |\mathbf{x}| + |\mathbf{y}|$, proving (e).
::::

::::step[Step 4: Deduce the Metric Triangle Inequality]{uses="H1" proves="G"}
Replacing $\mathbf{x}$ by $\mathbf{x} - \mathbf{y}$ and $\mathbf{y}$ by $\mathbf{y} - \mathbf{z}$ in part (e), and noting that $(\mathbf{x} - \mathbf{y}) + (\mathbf{y} - \mathbf{z}) = \mathbf{x} - \mathbf{z}$, we obtain
$$
|\mathbf{x} - \mathbf{z}| \le |\mathbf{x} - \mathbf{y}| + |\mathbf{y} - \mathbf{z}|,
$$
which proves (f) and completes all six assertions ($G$). $\blacksquare$
::::

::::step[Distractor: Omit the Inner Product Cross Term When Squaring]{distractor reason="The Pythagorean identity holds only when x and y are orthogonal; in general the expansion of the squared norm contains the cross term 2(x . y), which must be bounded via Cauchy-Schwarz."}
Expand $|\mathbf{x} + \mathbf{y}|^2 = |\mathbf{x}|^2 + |\mathbf{y}|^2 \le (|\mathbf{x}| + |\mathbf{y}|)^2$ directly without using Cauchy–Schwarz.
::::

:::::

---

* **Nature of proof:** Direct algebraic proof (every step is an explicit identity or inequality valid in $\mathbb{R}^k$ for all $k \ge 1$).
