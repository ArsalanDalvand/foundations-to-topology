---
uid: MK-E3AY9C
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-09
status: canonical
schema_version: 2.0.0
lang: en
title_fa: «تمرین ۱.۹ رودین — ترتیب واژه‌نامه‌ای روی اعداد مختلط و فقدان خاصیت سوپریمم»
title_en: "Rudin Ex. 1.9 — Dictionary Order on C and Failure of LUB"
slogan_fa: ترتیب واژه‌نامه‌ای روی C یک مجموعهٔ مرتب می‌سازد، اما خاصیت کوچک‌ترین کران بالا را ندارد
slogan_en: Lexicographic order turns C into an ordered set, yet the least-upper-bound property fails on bounded-above subsets.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch1.Ex9:p22
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
  - ordered-set-and-least-upper-bound-property
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-reexpressing-negations-and-contradiction
tags:
  - lexicographic-order
  - ordered-set
  - least-upper-bound-property
  - counterexample
  - rudin
  - stage1-english
---

:::question[Exercise 1.9 — Dictionary Order on C and the LUB Property]{#problem}
Suppose :hyp[$z = a + bi$ and $w = c + di$ with $a, b, c, d \in \mathbb{R}$]{#H1}. Define :hyp[$z < w$ if $a < c$, and also if $a = c$ but $b < d$]{#H2}.
1. Prove that this turns the set $\mathbb{C}$ of all complex numbers into an ordered set. *(This type of order relation is called a dictionary order, or lexicographic order, for obvious reasons.)*
2. Does this ordered set have the least-upper-bound property?
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
For Part 1, check the two defining axioms of an order in Rudin Definition 1.5 ([[ordered-set-and-least-upper-bound-property]]): **trichotomy** and **transitivity**. Use the fact that $\mathbb{R}$ already satisfies trichotomy and transitivity on both the real and imaginary coordinates.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
For Part 2, test a subset bounded above by elements whose real part is $0$ (or $1$), such as the open left half-plane $E = \{a + bi \in \mathbb{C} \mid a < 0\}$. What do all upper bounds of $E$ look like, and can any upper bound be the *least* one?
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **Trichotomy:** Compare $a$ and $c$ in $\mathbb{R}$; if $a = c$, compare $b$ and $d$ in $\mathbb{R}$. Verify that exactly one of $z < w$, $z = w$, $w < z$ holds.
2. **Transitivity:** Given $z < w$ and $w < \zeta = e + fi$, separate into cases ($a < c$, $c < e$, or $a = c = e$).
3. **Failure of LUB:** Show $E = \{a + bi \in \mathbb{C} \mid a < 0\}$ is nonempty and bounded above (for example by $0 + 0i$). Yet any upper bound $\alpha = x + yi$ must satisfy $x \ge 0$, leaving a smaller bound $0 + 0i$ (if $x > 0$) or $0 + (y - 1)i$ (if $x = 0$).
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Dictionary order inherits trichotomy and transitivity coordinate-by-coordinate from $\mathbb{R}$, yet fails the LUB property because the vertical line $\{0 + yi \mid y \in \mathbb{R}\}$ bounds $\{a + bi \mid a < 0\}$ above with no bottom element.
:::

:::::proof[Verification of Ordered-Set Axioms and Counterexample to LUB]

::::step[Step 1: Verify Trichotomy (Rudin Definition 1.5(i))]{uses="H1,H2" cites="ordered-set-and-least-upper-bound-property,complex-field-and-modulus,strategy-disjunction-and-proof-by-cases"}
Let $z = a + bi$ and $w = c + di$ with $a, b, c, d \in \mathbb{R}$. Recall from [[complex-field-and-modulus]] that $z = w$ holds if and only if $a = c$ and $b = d$. By trichotomy in $\mathbb{R}$, exactly one of $a < c$, $c < a$, or $a = c$ holds.

1. If $a < c$, then $z < w$ holds by definition, whereas $z = w$ (requiring $a = c$) and $w < z$ (requiring $c < a$ or $c = a$) both fail.
2. If $c < a$, then $w < z$ holds, whereas $z = w$ and $z < w$ both fail.
3. If $a = c$, then by trichotomy in $\mathbb{R}$ applied to $b$ and $d$, exactly one of $b < d$, $b = d$, or $d < b$ holds:
   * If $b < d$, then $z < w$ holds, while $z = w$ and $w < z$ fail.
   * If $b = d$, then $z = w$ holds, while $z < w$ and $w < z$ fail.
   * If $d < b$, then $w < z$ holds, while $z = w$ and $z < w$ fail.

Thus in all cases, one and only one of $z < w$, $z = w$, $w < z$ is true.
::::

::::step[Step 2: Verify Transitivity (Rudin Definition 1.5(ii))]{uses="H1,H2" cites="ordered-set-and-least-upper-bound-property,strategy-disjunction-and-proof-by-cases"}
Let $z = a + bi$, $w = c + di$, and $\zeta = e + fi$ with $a, b, c, d, e, f \in \mathbb{R}$, and suppose $z < w$ and $w < \zeta$. By definition of $<$, we have $a \le c$ and $c \le e$ in $\mathbb{R}$, hence $a \le e$ by transitivity in $\mathbb{R}$. There are three exhaustive cases:

1. If $a < c$, then $a < c \le e$ gives $a < e$, so $z < \zeta$.
2. If $c < e$, then $a \le c < e$ gives $a < e$, so $z < \zeta$.
3. If $a = c$ and $c = e$, then $a = e$. Moreover, $z < w$ with $a = c$ forces $b < d$, and $w < \zeta$ with $c = e$ forces $d < f$. By transitivity in $\mathbb{R}$, $b < f$, which together with $a = e$ gives $z < \zeta$.

Therefore $<$ is transitive, and $(\mathbb{C}, <)$ is an ordered set.
::::

::::step[Step 3: Disprove the Least-Upper-Bound Property by Counterexample]{uses="H1,H2" cites="ordered-set-and-least-upper-bound-property,strategy-reexpressing-negations-and-contradiction"}
**Answer:** No, $(\mathbb{C}, <)$ does **not** have the least-upper-bound property.

Consider the subset
$$
E = \{\, a + bi \in \mathbb{C} \mid a < 0 \,\}.
$$
1. **$E$ is nonempty:** $-1 + 0i \in E$ because $-1 < 0$.
2. **$E$ is bounded above:** Both $0 + 0i$ and $1 + 0i$ are upper bounds of $E$; indeed, for any $z = a + bi \in E$, we have $a < 0 < 1$, so $z < 0 + 0i < 1 + 0i$.
3. **$E$ has no least upper bound:** Suppose $\alpha = x + yi$ ($x, y \in \mathbb{R}$) is any upper bound of $E$. We claim that $x \ge 0$ and that there exists an upper bound $\gamma$ of $E$ with $\gamma < \alpha$:
   * If $x < 0$, then $z_0 = x + (y + 1)i$ belongs to $E$ because its real part is $x < 0$. Yet $\alpha < z_0$ since they share real part $x$ and $y < y + 1$, contradicting that $\alpha$ bounds $E$ above; hence $x \ge 0$.
   * If $x > 0$, put $\gamma = 0 + 0i$. For every $a + bi \in E$, $a < 0$ implies $a + bi < \gamma$, so $\gamma$ is an upper bound of $E$ satisfying $\gamma < \alpha$ (since $0 < x$).
   * If $x = 0$, put $\gamma = 0 + (y - 1)i$. For every $a + bi \in E$, $a < 0$ implies $a + bi < \gamma$, so $\gamma$ is still an upper bound of $E$, while $\gamma < 0 + yi = \alpha$ (since $y - 1 < y$).

In every case, no upper bound $\alpha$ of $E$ satisfies Definition 1.8(ii) in [[ordered-set-and-least-upper-bound-property]]. Thus $E$ has no supremum in $(\mathbb{C}, <)$, and the least-upper-bound property fails. $\blacksquare$

:::warrant[Could one use the vertical line E_0 = {bi : b in R} instead?]
Yes. The set $E_0 = \{0 + bi \mid b \in \mathbb{R}\}$ is nonempty and bounded above by $1 + 0i$, its upper bounds are precisely $\{x + yi \mid x > 0,\ y \in \mathbb{R}\}$, and for any such $x + yi$ the element $(x/2) + 0i$ is a strictly smaller upper bound.
:::
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Claiming $\sup E = 0 + 0i$:** On the real line, $\sup\{a \in \mathbb{R} \mid a < 0\} = 0$. Under the dictionary order on $\mathbb{C}$, however, $0 + (-1)i$, $0 + (-2)i$, $0 + (-100)i$, and in fact *every* purely imaginary number $0 + di$ is an upper bound of $E = \{a + bi \mid a < 0\}$, with no smallest $d \in \mathbb{R}$.
2. **Neglecting the $a = c$ case in transitivity:** Transitivity requires verifying both the first-coordinate strict jump and the tie-breaking second-coordinate case $a = c = e$.
3. **Confusing ordered set with ordered field:** Unlike [[rudin-ch1-ex-08]], $\mathbb{C}$ *can* be made an ordered set; what fails here is order completeness (the LUB property), and additionally multiplicative compatibility ($i > 0$ since $0 = 0, 1 > 0$, yet $i^2 = -1 < 0$).
:::

:::remark[Big-Picture Insight & Connections]
The failure of the least-upper-bound property here stems from the unboundedness below of the second coordinate $\mathbb{R}$. Whenever a subset $E$ approaches a vertical barrier $x = x_0$ from the left, the entire vertical line $\{x_0 + yi \mid y \in \mathbb{R}\}$ sits above $E$ and lacks a minimum. By contrast, replacing $\mathbb{R} \times \mathbb{R}$ with $[0, 1] \times [0, 1]$ under the lexicographic order *does* yield an ordered set with the least-upper-bound property (the order topology on $[0, 1]^2$, known as the *ordered square*, is compact and connected, though not metrizable).
:::
