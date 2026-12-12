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
  - silvia-companion-1999#Sec3.1:p76
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-06T01:30:00Z'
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
* **Primary strategy:** Direct verification of parts (a)–(c), a quadratic nonnegativity proof of Cauchy–Schwarz (d) paired with Silvia Excursion 3.1.6, and Rudin's expansion for the triangle inequalities (e)–(f).
* **Three-line roadmap:** Verify norm positivity, definiteness, and scaling $\leftarrow$ expand $|\mathbf{x} - t\mathbf{y}|^2 \ge 0$ at $t = (\mathbf{x}\cdot\mathbf{y})/|\mathbf{y}|^2$ to prove $|\mathbf{x}\cdot\mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$ $\leftarrow$ bound $|\mathbf{x}+\mathbf{y}|^2$ and substitute differences for (f).
:::

**In plain terms:** Slide a point $t\mathbf{y}$ along the line through $\mathbf{y}$ to get as close to $\mathbf{x}$ as possible. Because squared distance $|\mathbf{x} - t\mathbf{y}|^2$ can never drop below zero, the closest distance automatically yields the Cauchy–Schwarz inequality.:sidenote[Geometrically, $t = (\mathbf{x}\cdot\mathbf{y})/|\mathbf{y}|^2$ gives the orthogonal projection of $\mathbf{x}$ onto the line spanned by $\mathbf{y}$.]

---

:::remark[Scratchwork: Why Do We Form the Quadratic |\mathbf{x} - t\mathbf{y}|^2 >= 0?]{foldable}
How would you discover Rudin's argument from scratch? Suppose you want to compare $|\mathbf{x}\cdot\mathbf{y}|$ with $|\mathbf{x}||\mathbf{y}|$ using only sums of squares:

1. **Test a linear combination:** Consider the error vector $\mathbf{x} - t\mathbf{y}$ for a free parameter $t \in \mathbb{R}$. Since every squared norm is nonnegative, $0 \le |\mathbf{x} - t\mathbf{y}|^2$.
2. **Expand into a quadratic in $t$:** Put $A = |\mathbf{y}|^2$, $C = \mathbf{x}\cdot\mathbf{y}$, and $B = |\mathbf{x}|^2$. Expanding gives
   $$
   q(t) = A t^2 - 2C t + B = \sum_{j=1}^k (x_j - t y_j)^2 \ge 0 \quad \text{for all } t \in \mathbb{R}.
   $$
3. **Read off the discriminant or vertex:** A quadratic $At^2 - 2Ct + B \ge 0$ with $A > 0$ has discriminant $\Delta = 4C^2 - 4AB \le 0$, i.e., $C^2 \le AB$. Equivalently, substituting the vertex $t = C/A$ gives $B - C^2/A \ge 0$, or multiplying through by $A$ gives $|A\mathbf{x} - C\mathbf{y}|^2 \ge 0$.
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 1.37, pp. 16–17)

:::::proof[Proof of Euclidean Norm Properties, Cauchy-Schwarz, and Triangle Inequalities]

::::step[[Unpack Def] Step 1: Verify Positivity, Definiteness, and Scaling]{uses="H1,H2" cites="euclidean-space-inner-product-and-norm,ordered-field-and-order-props,theorem-existence-of-nth-roots"}
Let $\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^k$ ($H1$) and $\alpha \in \mathbb{R}$ ($H2$). By [[ordered-field-and-order-props]], $x_i^2 \ge 0$ for each $i$, so $\sum_{i=1}^k x_i^2 \ge 0$ and its nonnegative square root satisfies $|\mathbf{x}| \ge 0$, proving (a).

A sum of nonnegative reals equals $0$ if and only if every term equals $0$. Thus $|\mathbf{x}| = 0 \iff \sum_{i=1}^k x_i^2 = 0 \iff x_i = 0$ for all $i \iff \mathbf{x} = \mathbf{0}$, proving (b). For (c), [[theorem-existence-of-nth-roots]] gives

$$
\begin{aligned}
|\alpha\mathbf{x}| &= \left(\sum_{i=1}^{k} (\alpha x_i)^2\right)^{1/2} \\
&= \left(\alpha^2 \sum_{i=1}^{k} x_i^2\right)^{1/2} = |\alpha||\mathbf{x}|.
\end{aligned}
$$
::::

::::step[[Key Choice] Step 2: Minimize the Quadratic Form for Cauchy–Schwarz]{uses="H1" cites="ordered-field-and-order-props,theorem-complex-schwarz-inequality"}
If $\mathbf{y} = \mathbf{0}$, both sides of (d) equal $0$ and the inequality holds. Suppose $\mathbf{y} \ne \mathbf{0}$, so $|\mathbf{y}|^2 > 0$ by part (b). For every $t \in \mathbb{R}$, part (a) and bilinearity give

$$
\begin{aligned}
0 \le |\mathbf{x} - t\mathbf{y}|^2 &= (\mathbf{x} - t\mathbf{y}) \cdot (\mathbf{x} - t\mathbf{y}) \\
&= |\mathbf{x}|^2 - 2t(\mathbf{x} \cdot \mathbf{y}) + t^2 |\mathbf{y}|^2.
\end{aligned}
$$

Setting $t = (\mathbf{x} \cdot \mathbf{y}) / |\mathbf{y}|^2$ yields

$$
\begin{aligned}
0 &\le |\mathbf{x}|^2 - 2\frac{(\mathbf{x} \cdot \mathbf{y})^2}{|\mathbf{y}|^2}
+ \frac{(\mathbf{x} \cdot \mathbf{y})^2}{|\mathbf{y}|^2} \\
&= |\mathbf{x}|^2 - \frac{(\mathbf{x} \cdot \mathbf{y})^2}{|\mathbf{y}|^2}.
\end{aligned}
$$

Multiplying by $|\mathbf{y}|^2 > 0$ produces $(\mathbf{x} \cdot \mathbf{y})^2 \le |\mathbf{x}|^2 |\mathbf{y}|^2$, and taking nonnegative square roots yields $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$, proving (d).

:::warrant[Alternative Path: Silvia Excursion 3.1.6 via Complex Schwarz]
Silvia (§3.1, Excursion 3.1.6) derives (d) in two lines from [[theorem-complex-schwarz-inequality]] (Rudin Theorem 1.35): embed $a_j = x_j$ and $b_j = y_j$ in $\mathbb{R} \subseteq \mathbb{C}$, so $\overline{b_j} = y_j$ and $|\mathbf{x} \cdot \mathbf{y}|^2 = \left|\sum_{j=1}^k x_j \overline{y_j}\right|^2 \le \left(\sum_{j=1}^k x_j^2\right)\left(\sum_{j=1}^k y_j^2\right) = |\mathbf{x}|^2 |\mathbf{y}|^2$.
:::
::::

::::step[[Algebraic Bound] Step 3: Deduce the Triangle Inequality]{uses="H1"}
Using bilinearity of the inner product and part (d) (in the form $\mathbf{x} \cdot \mathbf{y} \le |\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$), we compute verbatim as in Rudin (p. 17):

$$
\begin{aligned}
|\mathbf{x} + \mathbf{y}|^2 &= (\mathbf{x} + \mathbf{y}) \cdot (\mathbf{x} + \mathbf{y}) \\
&= \mathbf{x} \cdot \mathbf{x} + 2\mathbf{x} \cdot \mathbf{y} + \mathbf{y} \cdot \mathbf{y} \\
&\le |\mathbf{x}|^2 + 2|\mathbf{x}| |\mathbf{y}| + |\mathbf{y}|^2 \\
&= (|\mathbf{x}| + |\mathbf{y}|)^2.
\end{aligned}
$$

Because both $|\mathbf{x} + \mathbf{y}| \ge 0$ and $|\mathbf{x}| + |\mathbf{y}| \ge 0$, taking square roots gives $|\mathbf{x} + \mathbf{y}| \le |\mathbf{x}| + |\mathbf{y}|$, proving (e).:sidenote[Squaring first avoids square roots inside the algebra and turns norm addition into an ordinary inner-product expansion.]
::::

::::step[[Conclude] Step 4: Deduce the Metric Triangle Inequality]{uses="H1" proves="G"}
Replacing $\mathbf{x}$ by $\mathbf{x} - \mathbf{y}$ and $\mathbf{y}$ by $\mathbf{y} - \mathbf{z}$ in part (e), and noting that $(\mathbf{x} - \mathbf{y}) + (\mathbf{y} - \mathbf{z}) = \mathbf{x} - \mathbf{z}$, we obtain
$$
|\mathbf{x} - \mathbf{z}| \le |\mathbf{x} - \mathbf{y}| + |\mathbf{y} - \mathbf{z}|,
$$
which proves (f) and completes all six assertions ($G$). $\blacksquare$
::::

::::step[[Distractor] Omit the Inner Product Cross Term When Squaring]{distractor reason="The Pythagorean identity holds only when x and y are orthogonal; in general the expansion of the squared norm contains the cross term 2(x . y), which must be bounded via Cauchy-Schwarz."}
Expand $|\mathbf{x} + \mathbf{y}|^2 = |\mathbf{x}|^2 + |\mathbf{y}|^2 \le (|\mathbf{x}| + |\mathbf{y}|)^2$ directly without using Cauchy–Schwarz.
::::

:::::

---

## 2. Numeric Proof Trace in $\mathbb{R}^2$: $\mathbf{x} = (1, 2)$, $\mathbf{y} = (3, 4)$

Watch every quantity in Steps 2 and 3 come alive on $\mathbf{x} = (1, 2)$ and $\mathbf{y} = (3, 4)$:

1. **Compute norms and dot product:** $|\mathbf{x}|^2 = 1^2 + 2^2 = 5$, $|\mathbf{y}|^2 = 3^2 + 4^2 = 25$, and $\mathbf{x} \cdot \mathbf{y} = 1\cdot 3 + 2\cdot 4 = 11$.
2. **Evaluate the optimal $t$ in Step 2:** Set $t = \frac{11}{25}$. Then $t\mathbf{y} = \left(\frac{33}{25}, \frac{44}{25}\right)$, so the residual is $\mathbf{x} - t\mathbf{y} = \left(-\frac{8}{25}, \frac{6}{25}\right)$. Its squared norm is
   $$
   |\mathbf{x} - t\mathbf{y}|^2 = \frac{64 + 36}{625} = \frac{4}{25} = 5 - \frac{121}{25} \ge 0.
   $$
   Multiplying by $25$ yields $11^2 = 121 \le 5 \cdot 25 = 125$, so $|\mathbf{x} \cdot \mathbf{y}| = 11 < 5\sqrt{5} \approx 11.18$.
3. **Check Step 3 (triangle inequality):** Here $\mathbf{x} + \mathbf{y} = (4, 6)$, giving $|\mathbf{x} + \mathbf{y}| = \sqrt{52} \approx 7.211 < \sqrt{5} + 5 \approx 7.236$.:sidenote[The remaining gap $4/25$ comes directly from the squared perpendicular component of $\mathbf{x}$ relative to $\mathbf{y}$.]

* **Nature of proof:** Direct algebraic proof (every step is an explicit identity or inequality valid in $\mathbb{R}^k$ for all $k \ge 1$).

:::tip[30-Second Takeaway]
Every step in Theorem 1.37 rests on one idea: expanding $|\mathbf{x} - t\mathbf{y}|^2 \ge 0$ at $t = (\mathbf{x}\cdot\mathbf{y})/|\mathbf{y}|^2$ proves Cauchy–Schwarz (or deduce it directly via Silvia Exc. 3.1.6 from Complex Schwarz), and bounding the cross term $2(\mathbf{x}\cdot\mathbf{y})$ inside $|\mathbf{x}+\mathbf{y}|^2$ unlocks both triangle inequalities.
:::
